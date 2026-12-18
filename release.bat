@echo off
title Publish Gemini Grammar Fix
cd /d "%~dp0"
where python >nul 2>&1 || (echo Install Python from python.org first. & pause & exit /b 1)
if not exist .venv\Scripts\python.exe (
  echo Setting up build tools (first time only)...
  python -m venv .venv || goto :err
  .venv\Scripts\python.exe -m pip install --upgrade pip >nul
  .venv\Scripts\python.exe -m pip install -r requirements.txt || goto :err
)
.venv\Scripts\python.exe release.py
pause
exit /b 0
:err
echo Setup failed - see messages above.
pause
exit /b 1
