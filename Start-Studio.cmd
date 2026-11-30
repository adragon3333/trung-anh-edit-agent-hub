@echo off
chcp 65001 >nul
cd /d "%~dp0"
set "HUB_PYTHON=%~dp0.venv\Scripts\python.exe"
if not exist "%HUB_PYTHON%" (
  echo Chay powershell -ExecutionPolicy Bypass -File .\Setup-Windows.ps1 truoc. Xem README.md.
  pause
  exit /b 1
)
"%HUB_PYTHON%" launch.py
pause
