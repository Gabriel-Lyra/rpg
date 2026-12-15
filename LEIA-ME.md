# RPG com o Claude: Mestre da Taverna

Campanha solo de fantasia clássica, com regras de D&D 5e simplificadas. O jogo roda no artifact **Mestre da Taverna**.

## Onde a campanha vive
| Lugar | Papel | Atualizado quando |
|---|---|---|
| Artifact Mestre da Taverna | **Cópia principal.** Funciona no PC, no celular e no navegador. | A cada turno, automaticamente. |
| Esta pasta (`D:\Customizations\Programing\RPG`) | Espelho em Markdown. | A cada turno, quando o jogo está aberto no **app instalado** no PC. |
| GitHub (`Gabriel-Lyra/rpg`) | Histórico e ponte para o Projeto. | Ao **encerrar a sessão** ou em "Salvar no PC agora", no app instalado. |
| Projeto "RPG" no claude.ai | Conhecimento para os chats de manutenção. | Quando o repositório do GitHub é sincronizado no Projeto. |

Os arquivos em `campanhas/` são gerados pelo artifact. **Edições feitas à mão aqui são sobrescritas** no próximo salvamento. Para corrigir a ficha, use Menu → "Editar ficha" no jogo.

## Jogando
1. Abra o artifact Mestre da Taverna: no PC, pelo app instalado; no celular, pelo app do Claude.
2. Para encerrar, use Menu → **Encerrar sessão**. No PC, isso grava o diário, atualiza esta pasta e envia para o GitHub.
3. Depois de jogar no celular, abra o app no PC e toque em Menu → "Salvar no PC agora" para atualizar esta pasta e o GitHub.

Não jogue pelo chat do Projeto: o chat não escreve no artifact, e as duas versões da história se separam.

## Montagem do Git (uma vez só)
No PowerShell, dentro desta pasta:
```
git init -b main
git remote add origin https://github.com/Gabriel-Lyra/rpg.git
git add -A
git commit -m "Campanha inicial"
git push -u origin main
```
O primeiro `push` pode abrir a janela de login do GitHub. Depois disso, o artifact envia sozinho.

## Combinado
- **Não leia as seções 🔒 Segredos do Mestre** nos arquivos da campanha.

## Estrutura
```
RPG/
  LEIA-ME.md
  .gitignore
  projeto/
    instrucoes-do-projeto.md   → instruções do Projeto "RPG"
    regras-da-casa.md          → regras da casa
    tecnicas-de-narracao.md    → guia de narração
  campanhas/
    _modelo/                   → modelo vazio
    <nome-da-campanha>/        → gerado pelo artifact
  narrador/                    → narração por voz no PC (o .venv não vai para o Git)
```
