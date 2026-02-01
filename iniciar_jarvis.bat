@echo off
REM Script para iniciar Jarvis automáticamente
cd /d "C:\Users\ariel\Downloads\Programacion\jarvis"
call .venv\Scripts\activate.bat
python -m jarvis_core.main
pause
