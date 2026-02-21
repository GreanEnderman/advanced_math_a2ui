"""
Message 服务层 - 消息管理业务逻辑
"""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import List, Optional
from datetime import datetime

from app.models.message import Message, MessageRole
from app.schemas.conversation import MessageCreate, Content
from app.services.conversation_service import ConversationService


class MessageService:
    """消息管理服务"""

    @staticmethod
    async def append_message(
        db: AsyncSession,
        conversation_id: str,
        role: MessageRole,
        parts: List[dict],
        extra_meta: Optional[dict] = None
    ) -> Message:
        """
        追加消息到会话

        Args:
            db: 数据库 Session
            conversation_id: 会话 ID
            role: 消息角色（user/model）
            parts: 消息内容（Part 对象列表）
            extra_meta: 额外元数据（可选）

        Returns:
            Message: 创建的消息对象

        Raises:
            ValueError: 角色顺序验证失败
        """
        # 验证角色顺序
        await MessageService.validate_role_order(db, conversation_id, role)

        message = Message(
            conversation_id=conversation_id,
            role=role,
            parts={"parts": parts},  # 存储为字典格式
            extra_meta=extra_meta or {}
        )
        db.add(message)
        await db.commit()
        await db.refresh(message)

        # 自动更新会话的 updated_at 时间戳
        await ConversationService.touch_conversation(db, conversation_id)

        return message

    @staticmethod
    async def get_history(
        db: AsyncSession,
        conversation_id: str,
        limit: int = 100,
        offset: int = 0
    ) -> List[Message]:
        """
        获取会话消息历史

        Args:
            db: 数据库 Session
            conversation_id: 会话 ID
            limit: 返回数量限制
            offset: 偏移量

        Returns:
            List[Message]: 消息列表（按时间升序）
        """
        result = await db.execute(
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.created_at.asc())
            .limit(limit)
            .offset(offset)
        )
        return list(result.scalars().all())

    @staticmethod
    async def get_history_as_contents(
        db: AsyncSession,
        conversation_id: str,
        limit: int = 100,
        offset: int = 0
    ) -> List[Content]:
        """
        获取会话历史并转换为 Gemini API 格式的 Contents

        Args:
            db: 数据库 Session
            conversation_id: 会话 ID
            limit: 返回数量限制
            offset: 偏移量

        Returns:
            List[Content]: Gemini API 格式的消息列表
        """
        messages = await MessageService.get_history(
            db, conversation_id, limit, offset
        )

        # 转换为 Gemini API 格式
        from app.schemas.conversation import Part, MessageRole as SchemaRole

        contents = []
        for msg in messages:
            parts_data = msg.parts.get("parts", [])

            # 将字典转换为 Part 对象
            parts = [Part(**part) for part in parts_data]

            content = Content(
                role=SchemaRole(msg.role.value),
                parts=parts
            )
            contents.append(content)

        return contents

    @staticmethod
    async def validate_role_order(
        db: AsyncSession,
        conversation_id: str,
        new_role: MessageRole
    ) -> None:
        """
        验证角色交替顺序

        Args:
            db: 数据库 Session
            conversation_id: 会话 ID
            new_role: 新消息的角色

        Raises:
            ValueError: 角色顺序错误
        """
        # 获取最后一条消息
        result = await db.execute(
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.created_at.desc())
            .limit(1)
        )
        last_message = result.scalar_one_or_none()

        # 如果是第一条消息，必须是 user
        if last_message is None:
            if new_role != MessageRole.USER:
                raise ValueError("首条消息必须来自用户（user）")
            return

        # 验证角色交替
        if last_message.role == new_role:
            raise ValueError(
                f"角色顺序错误：连续两条消息不能是相同的角色（{new_role.value}）"
            )

    @staticmethod
    async def count_messages(
        db: AsyncSession,
        conversation_id: str
    ) -> int:
        """
        统计会话的消息数量

        Args:
            db: 数据库 Session
            conversation_id: 会话 ID

        Returns:
            int: 消息总数
        """
        result = await db.execute(
            select(func.count(Message.id))
            .where(Message.conversation_id == conversation_id)
        )
        return result.scalar() or 0

    @staticmethod
    async def get_last_message(
        db: AsyncSession,
        conversation_id: str
    ) -> Optional[Message]:
        """
        获取会话的最后一条消息

        Args:
            db: 数据库 Session
            conversation_id: 会话 ID

        Returns:
            Message | None: 最后一条消息
        """
        result = await db.execute(
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.created_at.desc())
            .limit(1)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def delete_messages(
        db: AsyncSession,
        conversation_id: str
    ) -> int:
        """
        删除会话的所有消息

        Args:
            db: 数据库 Session
            conversation_id: 会话 ID

        Returns:
            int: 删除的消息数量
        """
        # CASCADE 删除会自动处理，这里提供手动删除的选项
        result = await db.execute(
            delete(Message).where(Message.conversation_id == conversation_id)
        )
        await db.commit()
        return result.rowcount
