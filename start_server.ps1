# Double-click or run this PowerShell script to start the F1 Race Replay web prototype (Windows)
$proj = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $proj

$venv = Join-Path $proj ".venv\Scripts\python.exe"
if (Test-Path $venv) { $python = $venv } else { $python = "python" }

try {
    & $python -c "import fastapi" 2>$null
} catch {
    Write-Host "Installing Python dependencies (may take a few minutes)..."
    & $python -m pip install -r requirements.txt
}

Write-Host "Starting server..."
# Start server in a new terminal window so logs stay visible
Start-Process -FilePath "cmd.exe" -ArgumentList "/k", "$python -m uvicorn backend.app.main:app --reload"
Start-Process "http://localhost:8000"
Write-Host "Launched server and opened the browser."