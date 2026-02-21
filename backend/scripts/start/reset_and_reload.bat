@echo off
echo ====================================
echo AhaTutor 重置并重新加载教材
echo ====================================
echo.

echo [1/4] 检查后端进程...
tasklist | findstr python >nul
if %errorlevel% == 0 (
    echo 检测到Python进程正在运行
    echo 请先手动关闭后端服务（按Ctrl+C）
    echo.
    pause
    goto :check_again
) else (
    echo 后端未运行，继续...
)

:check_again
echo.
echo [2/4] 删除向量数据库...
if exist vector_db (
    rd /s /q vector_db
    echo 向量数据库已删除
) else (
    echo 向量数据库不存在，跳过
)

echo.
echo [3/4] 重新加载教材...
call venv\Scripts\activate.bat
python reload_textbook.py

echo.
echo [4/4] 启动后端服务...
echo.
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

pause
