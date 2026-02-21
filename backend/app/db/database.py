"""
数据库配置和初始化
"""
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from app.config import settings

# 创建异步引擎
# SQLite 需要额外配置以支持外键约束
from sqlalchemy import event

engine = create_async_engine(
    settings.DATABASE_URL,
    echo=False,  # 设置为 True 可查看 SQL 语句
    connect_args={
        "check_same_thread": False,  # 允许多线程访问
    }
)


# 为每个新连接启用外键约束（仅 SQLite）
@event.listens_for(engine.sync_engine, "connect")
def set_sqlite_pragma(dbapi_conn, connection_record):
    """为 SQLite 启用外键约束"""
    cursor = dbapi_conn.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

# 创建异步 Session 工厂
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)

# 声明式基类
class Base(DeclarativeBase):
    """所有模型的基类"""
    pass


async def get_db() -> AsyncSession:
    """
    依赖注入：获取数据库 Session

    使用方式：
    ```python
    @router.get("/conversations")
    async def list_conversations(db: AsyncSession = Depends(get_db)):
        ...
    ```
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


async def init_db():
    """
    初始化数据库：创建所有表

    使用方式：
    ```python
    from app.db.database import init_db
    await init_db()
    ```
    """
    async with engine.begin() as conn:
        # 导入所有模型以确保它们被注册到 Base.metadata
        from app.models.conversation import Conversation
        from app.models.message import Message

        # 创建所有表
        await conn.run_sync(Base.metadata.create_all)
