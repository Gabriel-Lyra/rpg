"""Narrador do Mestre da Taverna com as vozes neurais da Microsoft (via edge-tts).

Fica de olho na área de transferência. Quando a página copia um texto marcado
com §MDT§, pede o áudio ao serviço de leitura em voz alta do Microsoft Edge e toca no seu PC.
A voz, a velocidade e o tom vêm da página (Menu → Voz); o config.json vale quando a página não manda.

Uso:
    python narrador.py                  # modo normal, esperando a página
    python narrador.py --teste          # fala um trecho de exemplo com a voz do config.json
    python narrador.py --teste "texto"  # fala o texto que você passar
    python narrador.py --vozes          # lista as vozes em português e inglês
"""
import asyncio
import io
import json
import queue
import re
import sys
import threading
import time
import traceback
from pathlib import Path

BASE = Path(__file__).resolve().parent
MARCA = "§MDT§"
PARAR = "§MDT-STOP§"
AMOSTRAS = {
    "pt": "A garoa escorre pelas telhas de ardósia de Brackwater. Lá dentro, a lareira estala, e o taberneiro "
          "ergue os olhos para o recém-chegado. Porta aberta deixa entrar frio e cobrador, resmunga ele. Os dois saem caro.",
    "en": "Autumn drizzle runs down the slate roofs of Brackwater. Inside, the hearth crackles, and the innkeeper "
          "looks up at the newcomer. An open door lets in the cold and the debt collector, he mutters. Both cost dearly.",
}


def carregar_config():
    with open(BASE / "config.json", encoding="utf-8") as f:
        return json.load(f)


# ---------- texto ----------

def dividir_trechos(texto, limite=400):
    """Quebra um texto em trechos de até `limite` caracteres, cortando em fim de frase."""
    texto = re.sub(r"\s+", " ", texto).strip()
    if not texto:
        return []
    frases = re.split(r"(?<=[.!?…])\s+", texto)
    trechos, atual = [], ""
    for fr in frases:
        while len(fr) > limite:
            corte = max(fr.rfind(",", 0, limite), fr.rfind(";", 0, limite))
            if corte < limite // 2:
                corte = fr.rfind(" ", 0, limite)
            if corte <= 0:
                corte = limite
            pedaco, fr = fr[: corte + 1].strip(), fr[corte + 1:].strip()
            if atual:
                trechos.append(atual)
                atual = ""
            trechos.append(pedaco)
        if not fr:
            continue
        if atual and len(atual) + 1 + len(fr) > limite:
            trechos.append(atual)
            atual = fr
        else:
            atual = (atual + " " + fr).strip()
    if atual:
        trechos.append(atual)
    return trechos


def ler_mensagem(texto):
    """Interpreta o que a página copiou. Devolve ('falar', pedido), ('parar', None) ou None.

    pedido = {"paragrafos": [...], "voz": ..., "velocidade": ..., "tom": ...} (os três últimos podem faltar)
    """
    if not isinstance(texto, str):
        return None
    texto = texto.strip()
    if texto.startswith(PARAR):
        return ("parar", None)
    if not texto.startswith(MARCA):
        return None
    try:
        dados = json.loads(texto[len(MARCA):])
    except json.JSONDecodeError:
        return None
    paragrafos = [str(l.get("t", "")).strip() for l in dados.get("linhas", []) if isinstance(l, dict)]
    paragrafos = [p for p in paragrafos if p]
    if not paragrafos:
        return None
    pedido = {"paragrafos": paragrafos}
    for k in ("voz", "velocidade", "tom"):
        if isinstance(dados.get(k), str) and dados[k].strip():
            pedido[k] = dados[k].strip()
    return ("falar", pedido)


def formato_percentual(v):
    """Aceita '-5%', '-5' ou -5 e devolve '-5%'."""
    s = str(v).strip().rstrip("%")
    n = int(float(s))
    return f"{n:+d}%"


def formato_hz(v):
    s = str(v).strip().lower().rstrip("hz")
    n = int(float(s))
    return f"{n:+d}Hz"


# ---------- voz ----------

class Narrador:
    def __init__(self, cfg):
        import numpy as np
        import sounddevice as sd
        import soundfile as sf
        import edge_tts

        self.np, self.sd, self.sf, self.edge = np, sd, sf, edge_tts
        self.cfg = cfg
        self.fila = queue.Queue()
        self.geracao = 0  # muda a cada novo pedido, para descartar o que ficou para trás
        threading.Thread(target=self._tocar, daemon=True).start()

    async def _sintetizar(self, texto, voz, velocidade, tom):
        com = self.edge.Communicate(texto, voz, rate=formato_percentual(velocidade), pitch=formato_hz(tom))
        dados = bytearray()
        async for parte in com.stream():
            if parte["type"] == "audio":
                dados.extend(parte["data"])
        if not dados:
            raise RuntimeError("o serviço não devolveu áudio")
        audio, sr = self.sf.read(io.BytesIO(bytes(dados)), dtype="float32")
        if audio.ndim > 1:
            audio = audio.mean(axis=1)
        return audio, sr

    def falar(self, pedido):
        self.parar()
        minha = self.geracao
        voz = pedido.get("voz") or self.cfg.get("voz", "pt-BR-AntonioNeural")
        vel = pedido.get("velocidade") or self.cfg.get("velocidade", "+0%")
        tom = pedido.get("tom") or self.cfg.get("tom", "+0Hz")
        limite = int(self.cfg.get("max_caracteres_por_trecho", 400))
        pausa = float(self.cfg.get("pausa_entre_paragrafos", 0.35))
        print(f"Narrando com {voz} ({formato_percentual(vel)}, {formato_hz(tom)})...")
        for paragrafo in pedido["paragrafos"]:
            for trecho in dividir_trechos(paragrafo, limite):
                if minha != self.geracao:
                    return
                t0 = time.time()
                try:
                    audio, sr = asyncio.run(self._sintetizar(trecho, voz, vel, tom))
                except Exception as e:
                    print(f"  Falhou ({e.__class__.__name__}: {e}). Confira a internet e o nome da voz.")
                    continue
                if minha != self.geracao:
                    return
                print(f"  {len(audio) / sr:.1f}s de fala em {time.time() - t0:.1f}s")
                self.fila.put((minha, audio, sr))
            self.fila.put((minha, self.np.zeros(int(24000 * pausa), dtype="float32"), 24000))

    def parar(self):
        self.geracao += 1
        try:
            while True:
                self.fila.get_nowait()
        except queue.Empty:
            pass
        self.sd.stop()

    def _tocar(self):
        while True:
            ger, audio, sr = self.fila.get()
            if ger != self.geracao or audio.size == 0:
                continue
            try:
                self.sd.play(audio, sr)
                self.sd.wait()
            except Exception:
                traceback.print_exc()


def listar_vozes():
    import edge_tts

    vozes = asyncio.run(edge_tts.list_voices())
    for v in sorted(vozes, key=lambda x: x["ShortName"]):
        nome = v["ShortName"]
        if nome.startswith(("pt-BR", "en-US", "en-GB")) or "Multilingual" in nome:
            print(f"{nome:40s} {v.get('Gender', '')}")


def main():
    cfg = carregar_config()
    if len(sys.argv) >= 2 and sys.argv[1] == "--vozes":
        listar_vozes()
        return
    if len(sys.argv) >= 2 and sys.argv[1] == "--teste":
        n = Narrador(cfg)
        lingua = "pt" if cfg.get("voz", "").startswith("pt") else "en"
        texto = " ".join(sys.argv[2:]) or AMOSTRAS[lingua]
        n.falar({"paragrafos": [texto]})
        while not n.fila.empty():
            time.sleep(0.2)
        time.sleep(0.3)
        n.sd.wait()
        return

    import pyperclip

    n = Narrador(cfg)
    print("Narrador pronto. Clique em 'Narrar no PC' na página (ou aperte N). Ctrl+C para sair.\n")
    try:
        ultimo = pyperclip.paste()
    except Exception:
        ultimo = ""
    anterior = ultimo if not (ultimo or "").startswith("§MDT") else ""
    while True:
        try:
            atual = pyperclip.paste()
        except Exception:
            time.sleep(0.5)
            continue
        if atual != ultimo:
            ultimo = atual
            msg = ler_mensagem(atual)
            if msg is None:
                anterior = atual
            else:
                if cfg.get("restaurar_area_de_transferencia", True):
                    try:
                        pyperclip.copy(anterior)
                        ultimo = anterior
                    except Exception:
                        pass
                if msg[0] == "parar":
                    print("Parado.")
                    n.parar()
                else:
                    threading.Thread(target=n.falar, args=(msg[1],), daemon=True).start()
        time.sleep(0.35)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nAté a próxima sessão.")
