@echo off
setlocal
title Dompic STUDIO - Local API Bridge
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (
  echo Python was not found. Install Python 3.11 or 3.12 and try again.
  pause
  exit /b 1
)
python local_api_bridge.py
pause
