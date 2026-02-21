@echo off
chcp 65001 >nul
echo ================================
echo   AhaTutor Backend Server
echo ================================
echo.
echo Starting backend server...
echo.

cd /d "%~dp0backend"
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
) else if exist venv\bin\activate (
    echo Error: Unix venv detected. Please run start.sh instead.
    pause
    exit /b 1
) else (
    echo Error: Virtual environment not found!
    echo Please create venv first.
    pause
    exit /b 1
)

python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

pause
