@echo off
chcp 65001 >nul
echo ====================================
echo AhaTutor Quick Start
echo ====================================
echo.

echo [1/2] Starting Backend Service...
start cmd /k "cd backend && call venv\Scripts\activate.bat && python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
echo Waiting for backend to start...
timeout /t 3 /nobreak >nul

echo [2/2] Starting Frontend Service...
start cmd /k "cd production-frontend && npm run dev"

echo.
echo ====================================
echo Services Started!
echo Backend API: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo Frontend: http://localhost:5173
echo ====================================
echo.
pause
