@echo off
title EcoPulse Backend Server
cd /d "%~dp0backend"
echo ===================================================
echo   EcoPulse Environmental Pollution Monitoring API
echo   Neon PostgreSQL Cloud + Open-Meteo Real-Time
echo ===================================================
echo Server starting at http://127.0.0.1:8000 ...

python main.py
if %ERRORLEVEL% NEQ 0 (
    py main.py
)
pause
