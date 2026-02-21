@echo off
chcp 65001 >nul
echo ================================
echo   React A2UI Demo
echo ================================
echo.
echo Starting development server...
echo.

cd /d "%~dp0"

if not exist node_modules (
    echo Installing dependencies...
    call npm install
    echo.
)

call npm run dev

pause
