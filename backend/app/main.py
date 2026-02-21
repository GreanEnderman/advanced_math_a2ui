from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import chat, sessions
from app.config import settings
from app.db.database import init_db

app = FastAPI(
    title="AhaTutor API",
    description="基于RAG的高等数学辅导系统",
    version="0.1.0"
)

# CORS配置 - 开发模式允许所有来源
from starlette.middleware.cors import CORSMiddleware as StarletteCORSMiddleware

class CORSMiddleware(StarletteCORSMiddleware):
    """自定义CORS中间件，支持开发模式允许所有来源"""
    async def is_allowed_origin(self, origin: str | None) -> bool:
        return True  # 开发模式允许所有来源（包括 file://）

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(chat.router)
app.include_router(sessions.router)

@app.on_event("startup")
async def startup_event():
    """应用启动时初始化数据库"""
    await init_db()
    print("[OK] Database initialized!")

@app.get("/")
async def root():
    return {
        "message": "Welcome to AhaTutor API",
        "docs": "/docs",
        "version": "0.1.0"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
