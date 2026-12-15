' Roda o sincronizar-git.ps1 sem abrir nenhuma janela.
' Usado pela tarefa agendada "RPG - sincronizar GitHub".
Dim pasta
pasta = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
CreateObject("WScript.Shell").Run "powershell.exe -NoProfile -NonInteractive -ExecutionPolicy Bypass -File """ & pasta & "\sincronizar-git.ps1""", 0, False
