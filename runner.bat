@echo off
rem Creates .venv (if missing), activates it and installs requirements.
start powershell.exe -ExecutionPolicy Bypass -NoExit -Command ^
    "if (-not (Test-Path '.venv\Scripts\Activate.ps1')) { python -m venv .venv }; " ^
    ". '.venv\Scripts\Activate.ps1'; " ^
    "pip install -r requirements.txt"
