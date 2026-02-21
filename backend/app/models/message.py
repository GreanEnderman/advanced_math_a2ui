"""
Message 数据模型
"""
from sqlalchemy import String, DateTime, JSON, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
import uuid
import enum
from app.db.database import Base


class MessageRole(str, enum.Enum):
    """消息角色枚举"""
    USER = "user"
    MODEL = "model"


class Message(Base):
    """对话消息模型"""
    __tablename__ = "messages"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
        index=True
    )
    conversation_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("conversations.id", ondelete="CASCADE"),
        index=True
    )
    role: Mapped[MessageRole] = mapped_column(SQLEnum(MessageRole), nullable=False)
    parts: Mapped[dict] = mapped_column(JSON, nullable=False)  # 消息内容（支持多模态）
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
    extra_meta: Mapped[dict | None] = mapped_column(JSON, nullable=True)  # 额外元数据（如 token 计数）

    def __repr__(self):
        return f"<Message(id={self.id}, conversation_id={self.conversation_id}, role={self.role})>"
