@echo off
setlocal
cd /d "%~dp0"
".venv\Scripts\python.exe" -m jupyterlab --ServerApp.ip=127.0.0.1
pause
