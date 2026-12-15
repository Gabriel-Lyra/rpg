# Envia a pasta do RPG para o GitHub (Gabriel-Lyra/rpg).
# Roda sozinho pelo Agendador de Tarefas do Windows a cada 10 minutos (tarefa "RPG - sincronizar GitHub").
# So faz commit quando algum arquivo mudou.
Set-Location -LiteralPath $PSScriptRoot
git add -A
git diff --cached --quiet
if ($LASTEXITCODE -ne 0) {
    git commit -q -m ("Sincronizacao automatica " + (Get-Date -Format "yyyy-MM-dd HH:mm"))
}
git pull -q --rebase --autostash
git push -q
