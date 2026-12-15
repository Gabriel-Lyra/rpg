@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" goto falta
".venv\Scripts\python.exe" narrador.py --vozes
pause
exit /b 0

:falta
echo Rode instalar.bat primeiro.
pause
exit /b 1
