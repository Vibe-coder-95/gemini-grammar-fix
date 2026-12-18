@echo off
title Gemini Grammar Fix - debug mode
cd /d "%~dp0"
taskkill /f /im GeminiGrammarFix.exe >nul 2>&1
if not exist .venv\Scripts\python.exe (
  echo Run release.bat once first - it installs the build tools.
  pause & exit /b 1
)
echo Running from source with a console window - errors show here.
.venv\Scripts\python.exe gemini_grammar_fix.py --no-install
pause
