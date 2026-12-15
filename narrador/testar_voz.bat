@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" goto falta
".venv\Scripts\python.exe" -c "import edge_tts, sounddevice, soundfile, pyperclip" >nul 2>nul
if errorlevel 1 goto falta
title Narrador do Mestre da Taverna
echo Falando um trecho de exemplo com a voz do config.json...
".venv\Scripts\python.exe" narrador.py --teste
pause
exit /b 0

:falta
echo A instalacao esta faltando ou e de uma versao antiga do narrador.
echo Rode instalar.bat primeiro e depois abra este arquivo de novo.
pause
exit /b 1
