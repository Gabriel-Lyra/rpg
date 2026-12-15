# Sincroniza a pasta do RPG.
# Roda sozinho pelo Agendador de Tarefas do Windows a cada 10 minutos (tarefa "RPG - sincronizar GitHub").
# 1) A pagina do jogo grava um pacote campanhas\_sync-<id>.json (uma gravacao so, pela extensao Filesystem).
#    Este script separa o pacote nos arquivos .md da campanha e apaga o pacote.
# 2) Envia para o GitHub, se algo mudou.
Set-Location -LiteralPath $PSScriptRoot
$utf8 = New-Object System.Text.UTF8Encoding $false

Get-ChildItem -LiteralPath (Join-Path $PSScriptRoot "campanhas") -Filter "_sync-*.json" -File -ErrorAction SilentlyContinue | ForEach-Object {
    try {
        $pacote = [System.IO.File]::ReadAllText($_.FullName, $utf8) | ConvertFrom-Json
        $destino = Join-Path (Join-Path $PSScriptRoot "campanhas") $pacote.pasta
        New-Item -ItemType Directory -Force -Path $destino | Out-Null
        foreach ($arq in $pacote.arquivos.PSObject.Properties) {
            [System.IO.File]::WriteAllText((Join-Path $destino $arq.Name), [string]$arq.Value, $utf8)
        }
        Remove-Item -LiteralPath $_.FullName
    } catch {
        Write-Warning ("Pacote invalido: " + $_.Exception.Message)
    }
}

git add -A
git diff --cached --quiet
if ($LASTEXITCODE -ne 0) {
    git commit -q -m ("Sincronizacao automatica " + (Get-Date -Format "yyyy-MM-dd HH:mm"))
}
git pull -q --rebase --autostash
git push -q
