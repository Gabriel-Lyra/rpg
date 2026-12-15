# Narrador do PC (vozes da Microsoft)

Narra o Mestre da Taverna com as vozes neurais da Microsoft, as mesmas do "Ler em voz alta" do Edge. Não usa a sua placa de vídeo nem pesa na CPU, mas **precisa de internet**.

A página não consegue falar direto com o seu PC, então a ponte é a área de transferência: o botão **Narrar no PC** copia o texto com uma marca, este programa percebe, pede o áudio à Microsoft e toca. Depois ele devolve à área de transferência o que estava lá antes.

## Instalar (uma vez)
1. Precisa do **Python 3.11**. Se não tiver: `winget install Python.Python.3.11`
2. Dê dois cliques em `instalar.bat`. Ele também apaga as versões antigas do narrador (Chatterbox e Kokoro).
3. Dê dois cliques em `testar_voz.bat` para ouvir um trecho.

## Jogar
1. Abra `iniciar_narrador.bat` e deixe a janela aberta.
2. Na página, em **Menu → Motor de voz**, escolha **Microsoft, no meu PC** e escolha a voz, a velocidade e o tom ali mesmo.
3. Em cada turno, clique em **Narrar no PC** ou aperte **N**. **Parar** interrompe.

A página só pode copiar para a área de transferência quando você clica ou aperta uma tecla, então a narração automática não funciona neste modo.

## Vozes
A voz escolhida na página vale para tudo: narração e falas. O `config.json` só vale no `testar_voz.bat` ou se a página não mandar voz. Para ver todas as vozes disponíveis, rode `listar_vozes.bat`.

- Português: `pt-BR-AntonioNeural`, `pt-BR-ThalitaMultilingualNeural`, `pt-BR-FranciscaNeural`.
- Inglês: `en-US-AndrewMultilingualNeural`, `en-US-BrianMultilingualNeural`, `en-GB-RyanNeural`, `en-GB-ThomasNeural`, entre outras.
- As vozes "Multilingual" também leem português, mas com sotaque.

## Aviso
O programa usa o serviço de leitura em voz alta do Microsoft Edge por meio do projeto edge-tts, que não é um uso oficial. A Microsoft pode mudar ou bloquear isso a qualquer momento.

## Problemas comuns
- **"Falhou ... Confira a internet e o nome da voz"**: sem internet, nome de voz errado ou serviço fora do ar.
- **Nada toca**: confira o dispositivo de saída padrão do Windows.
