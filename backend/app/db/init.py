"""
数据库初始化脚本

运行此脚本来创建所有数据库表：
    python -m app.db.init
"""
import asyncio
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from app.db.database import init_db
from app.config import settings


async def main():
    """初始化数据库"""
    print(f"Initializing database: {settings.DATABASE_URL}")

    try:
        await init_db()
        print("[OK] Database initialized successfully!")
        print(f"[OK] Database file location: ./backend/data/conversations.db")
    except Exception as e:
        print(f"[ERROR] Database initialization failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
