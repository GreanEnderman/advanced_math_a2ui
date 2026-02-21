"""
Conversation 服务层 - 会话管理业务逻辑
"""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc, delete
from typing import Optional, List
from datetime import datetime

from app.models.conversation import Conversation
from app.schemas.conversation import ConversationCreate, ConversationUpdate


class ConversationService:
    """会话管理服务"""

    @staticmethod
    async def create_conversation(
        db: AsyncSession,
        data: ConversationCreate
    ) -> Conversation:
        """
        创建新会话

        Args:
            db: 数据库 Session
            data: 会话创建数据

        Returns:
            Conversation: 创建的会话对象
        """
        conversation = Conversation(
            title=data.title or "新对话",
            user_id=data.user_id,
            tags=data.tags or []
        )
        db.add(conversation)
        await db.commit()
        await db.refresh(conversation)
        return conversation

    @staticmethod
    async def get_conversation(
        db: AsyncSession,
        conversation_id: str
    ) -> Optional[Conversation]:
        """
        获取会话详情

        Args:
            db: 数据库 Session
            conversation_id: 会话 ID

        Returns:
            Conversation | None: 会话对象，不存在则返回 None
        """
        result = await db.execute(
            select(Conversation).where(Conversation.id == conversation_id)
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def list_conversations(
        db: AsyncSession,
        user_id: Optional[str] = None,
        tag: Optional[str] = None,
        sort_by: str = "updated_at",
        limit: int = 100,
        offset: int = 0
    ) -> List[Conversation]:
        """
        获取会话列表

        Args:
            db: 数据库 Session
            user_id: 用户 ID 过滤（可选）
            tag: 标签过滤（可选）
            sort_by: 排序字段（created_at, updated_at）
            limit: 返回数量限制
            offset: 偏移量

        Returns:
            List[Conversation]: 会话列表
        """
        query = select(Conversation)

        # 过滤条件
        if user_id:
            query = query.where(Conversation.user_id == user_id)

        if tag:
            # JSON 字段查询：tags 数组包含指定 tag
            query = query.where(Conversation.tags.contains(tag))

        # 排序
        if sort_by == "created_at":
            query = query.order_by(desc(Conversation.created_at))
        else:  # updated_at (default)
            query = query.order_by(desc(Conversation.updated_at))

        # 分页
        query = query.limit(limit).offset(offset)

        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def update_conversation(
        db: AsyncSession,
        conversation_id: str,
        data: ConversationUpdate
    ) -> Optional[Conversation]:
        """
        更新会话元数据

        Args:
            db: 数据库 Session
            conversation_id: 会话 ID
            data: 更新数据

        Returns:
            Conversation | None: 更新后的会话对象，不存在则返回 None
        """
        conversation = await ConversationService.get_conversation(db, conversation_id)
        if not conversation:
            return None

        # 更新字段
        if data.title is not None:
            conversation.title = data.title
        if data.tags is not None:
            conversation.tags = data.tags

        conversation.updated_at = datetime.utcnow()
        await db.commit()
        await db.refresh(conversation)
        return conversation

    @staticmethod
    async def delete_conversation(
        db: AsyncSession,
        conversation_id: str
    ) -> bool:
        """
        删除会话及其所有消息

        Args:
            db: 数据库 Session
            conversation_id: 会话 ID

        Returns:
            bool: 是否删除成功
        """
        conversation = await ConversationService.get_conversation(db, conversation_id)
        if not conversation:
            return False

        # CASCADE 删除会自动删除关联的消息
        await db.delete(conversation)
        await db.commit()
        return True

    @staticmethod
    async def touch_conversation(
        db: AsyncSession,
        conversation_id: str
    ) -> bool:
        """
        更新会话的 updated_at 时间戳（用于标记会话活动）

        Args:
            db: 数据库 Session
            conversation_id: 会话 ID

        Returns:
            bool: 是否更新成功
        """
        conversation = await ConversationService.get_conversation(db, conversation_id)
        if not conversation:
            return False

        conversation.updated_at = datetime.utcnow()
        await db.commit()
        return True
