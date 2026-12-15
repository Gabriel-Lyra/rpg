# RPG com o Claude: Mestre da Taverna

Campanha solo de fantasia clássica, com regras de D&D 5e simplificadas. O jogo roda no artifact **Mestre da Taverna**, aberto dentro do Claude (app do Claude no PC, navegador ou celular).

## Onde a campanha vive
| Lugar | Papel | Atualizado quando |
|---|---|---|
| Artifact Mestre da Taverna | **Cópia principal**, igual em todos os aparelhos. | A cada turno, automaticamente. |
| Esta pasta (`D:\Customizations\Programing\RPG`) | Espelho em Markdown. | Quando a campanha abre no app do Claude deste PC, ao encerrar a sessão e no "Salvar no PC agora". Grava pela extensão Filesystem do Claude. |
| GitHub (`Gabriel-Lyra/rpg`) | Histórico e ponte para o Projeto. | A cada 10 minutos, pela tarefa agendada "RPG - sincronizar GitHub", se algo mudou. |
| Projeto "RPG" no claude.ai | Conhecimento para os chats de manutenção. | Sincroniza sozinho com o GitHub. |

Jogou no celular? Na próxima vez que a campanha abrir no app do Claude deste PC, a pasta se atualiza sozinha.

Os arquivos em `campanhas/` são gerados pelo artifact. **Edições feitas à mão aqui são sobrescritas** no próximo salvamento. Para corrigir a ficha, use Menu → "Editar ficha" no jogo.

## Montagem (uma vez só)
1. **Extensão Filesystem:** no app do Claude, libere esta pasta (`D:\Customizations\Programing\RPG`) nas pastas permitidas da extensão Filesystem e reinicie o app.
2. **Git:** já configurado (`git push` com a conta Gabriel-Lyra pelo Git Credential Manager).
3. **Tarefa agendada:** no PowerShell, rode uma vez:
   ```
   $a = New-ScheduledTaskAction -Execute "wscript.exe" -Argument '"D:\Customizations\Programing\RPG\sincronizar-oculto.vbs"'
   $t = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 10)
   Register-ScheduledTask -TaskName "RPG - sincronizar GitHub" -Action $a -Trigger $t
   ```

## Jogando
1. Abra o artifact Mestre da Taverna no app do Claude (no PC) ou no celular. A voz do Claude funciona nos dois.
2. Para encerrar, use Menu → **Encerrar sessão**.

Não jogue pelo chat do Projeto: o chat não escreve no artifact, e as duas versões da história se separam.

## Combinado
- **Não leia as seções 🔒 Segredos do Mestre** nos arquivos da campanha.

## Estrutura
```
RPG/
  LEIA-ME.md
  sincronizar-git.ps1          → desfaz o pacote do jogo e envia a pasta para o GitHub
  sincronizar-oculto.vbs       → roda o script acima sem abrir janela (é o que a tarefa chama)
  .gitignore, .gitattributes
  projeto/
    instrucoes-do-projeto.md   → instruções do Projeto "RPG"
    regras-da-casa.md          → regras da casa
    tecnicas-de-narracao.md    → guia de narração
  campanhas/
    _modelo/                   → modelo vazio
    <nome-da-campanha>/        → gerado pelo artifact
```
