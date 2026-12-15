@echo off
setlocal
cd /d "%~dp0"
echo.
echo === Narrador do Mestre da Taverna: instalacao (vozes da Microsoft) ===
echo.

where py >nul 2>nul
if errorlevel 1 goto sempy
py -3.11 --version >nul 2>nul
if errorlevel 1 goto sempy

echo Removendo versoes antigas do narrador...
if exist ".venv" rmdir /s /q ".venv"
if exist "modelos" rmdir /s /q "modelos"
if exist "vozes" rmdir /s /q "vozes"
if exist "__pycache__" rmdir /s /q "__pycache__"
if exist "motor_onnx.py" del /q "motor_onnx.py"
if exist "diagnostico.py" del /q "diagnostico.py"
if exist "diagnostico.bat" del /q "diagnostico.bat"

py -3.11 -m venv .venv
if errorlevel 1 goto erro
set "PY=.venv\Scripts\python.exe"
"%PY%" -m pip install --upgrade pip
"%PY%" -m pip install edge-tts sounddevice soundfile pyperclip numpy
if errorlevel 1 goto erro
echo.
echo Instalacao concluida. Teste com testar_voz.bat e jogue com iniciar_narrador.bat.
pause
exit /b 0

:sempy
echo Nao encontrei o Python 3.11. Instale com o comando abaixo e rode este arquivo de novo:
echo     winget install Python.Python.3.11
pause
exit /b 1

:erro
echo.
echo Algo deu errado na instalacao. Copie as mensagens acima e mande para o Claude.
pause
exit /b 1
