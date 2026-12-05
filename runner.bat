set CURRENT_DIR=%cd%

start powershell.exe -ExecutionPolicy Bypass -NoExit -Command ^
    "if (-not (Test-Path '.venv\Scripts\Activate.ps1')) { python -m venv .venv }; " ^
    ". '.venv\Scripts\Activate.ps1'; "