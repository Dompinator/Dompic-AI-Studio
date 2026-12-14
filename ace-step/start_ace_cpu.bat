@echo off
setlocal
title Dompic STUDIO - ACE-Step CPU Server

set "ACE_DIR=%LOCALAPPDATA%\Dompic\ACE-Step-1.5"

where git >nul 2>nul
if errorlevel 1 (
  echo Git for Windows is required. Install it from https://git-scm.com/download/win
  pause
  exit /b 1
)

where uv >nul 2>nul
if errorlevel 1 (
  echo.
  echo uv was not found. Install it using the official instructions:
  echo https://docs.astral.sh/uv/getting-started/installation/
  echo Then close this window and run this file again.
  pause
  exit /b 1
)

if not exist "%ACE_DIR%\." (
  if not exist "%LOCALAPPDATA%\Dompic" mkdir "%LOCALAPPDATA%\Dompic"
  echo Cloning the official ACE-Step 1.5 repository...
  git clone https://github.com/ACE-Step/ACE-Step-1.5.git "%ACE_DIR%"
  if errorlevel 1 (
    echo Could not clone ACE-Step. Check your internet connection and try again.
    pause
    exit /b 1
  )
)

cd /d "%ACE_DIR%"
if errorlevel 1 (
  echo Could not open the ACE-Step folder: %ACE_DIR%
  pause
  exit /b 1
)

echo.
echo Installing/checking ACE-Step dependencies. This may take a while...
uv sync
if errorlevel 1 (
  echo Dependency installation failed. See the error above.
  pause
  exit /b 1
)

echo.
echo Starting ACE-Step API in CPU-only mode.
echo CUDA is hidden for this process. No GPU overclocking or voltage changes are made.
echo The first launch may download several gigabytes of model files.
echo Keep this window open while using Dompic STUDIO.
echo.

set "CUDA_VISIBLE_DEVICES="
set "ACESTEP_INIT_LLM=false"
uv run acestep-api

echo.
echo ACE-Step has stopped.
pause
