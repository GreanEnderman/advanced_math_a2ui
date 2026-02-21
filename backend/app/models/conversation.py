"""
Conversation 数据模型
"""
from sqlalchemy import String, DateTime, JSON
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
import uuid
from app.db.database import Base


class Conversation(Base):
    """对话会话模型"""
    __tablename__ = "conversations"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
        index=True
    )
    title: Mapped[str] = mapped_column(String(255), default="新对话")
    user_id: Mapped[str | None] = mapped_column(String(36), nullable=True, index=True)  # 用户ID（可选）
    tags: Mapped[dict | None] = mapped_column(JSON, nullable=True)  # 标签数组
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    def __repr__(self):
        return f"<Conversation(id={self.id}, title={self.title})>"
