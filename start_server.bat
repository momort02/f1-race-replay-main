@echo off
REM Double-click this file to start the F1 Race Replay web prototype (Windows)
SETLOCAL
cd /d "%~dp0"

REM Prefer Python from .venv if present
if exist ".venv\Scripts\python.exe" (
  set "PYTHON=%~dp0\.venv\Scripts\python.exe"
) else (
  set "PYTHON=python"
)

REM Check if FastAPI is available, otherwise install requirements (first run)
"%PYTHON%" -c "import fastapi" 2>nul
if errorlevel 1 (
  echo Installing Python dependencies (this may take a few minutes)...
  "%PYTHON%" -m pip install -r requirements.txt
)

echo Starting server...
start "F1 Replay Server" cmd /k "%PYTHON% -m uvicorn backend.app.main:app --reload"
timeout /t 1 >nul
start "" "http://localhost:8000"
echo Server started. A new terminal window was opened for logs. Close it to stop the server.
pause