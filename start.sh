#!/bin/bash

echo "===================================="
echo "AhaTutor 快速启动脚本"
echo "===================================="
echo ""

echo "[1/2] 启动后端服务..."
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

echo "等待后端启动..."
sleep 3

echo "[2/2] 启动前端服务..."
cd ../frontend
npm run dev &
FRONTEND_PID=$!

echo ""
echo "===================================="
echo "服务已启动！"
echo "后端API: http://localhost:8000"
echo "API文档: http://localhost:8000/docs"
echo "前端页面: http://localhost:5173"
echo "===================================="
echo ""
echo "按 Ctrl+C 停止所有服务"

# 等待两个进程
wait $BACKEND_PID $FRONTEND_PID
