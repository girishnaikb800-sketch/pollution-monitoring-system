@echo off
title Register EcoPulse One-Click Backend Launcher
echo =========================================================
echo   Registering ecopulse-start:// Protocol for Browser
echo   (Allows Admin Dashboard "Start Backend" 1-click launch)
echo =========================================================

set "TARGET_BAT=%~dp0start_backend.bat"

reg add "HKCU\Software\Classes\ecopulse-start" /ve /d "URL:EcoPulse Backend Launcher" /f
reg add "HKCU\Software\Classes\ecopulse-start" /v "URL Protocol" /d "" /f
reg add "HKCU\Software\Classes\ecopulse-start\shell\open\command" /ve /d "cmd /c start \"EcoPulse Backend\" \"%TARGET_BAT%\"" /f

echo.
echo [OK] One-click browser launcher registered successfully!
echo Now clicking "Start Backend" in the Admin Dashboard will start the server.
pause
