"""
单元测试 - 数据模型
"""
import pytest
import asyncio
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import AsyncSessionLocal, Base, engine
from app.models.conversation import Conversation
from app.models.message import Message, MessageRole


@pytest.fixture(scope="function")
async def db_session():
    """创建测试数据库会话"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as session:
        yield session

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


class TestConversationModel:
    """Conversation 模型测试"""

    @pytest.mark.asyncio
    async def test_create_conversation(self, db_session: AsyncSession):
        """测试创建会话"""
        conv = Conversation(
            title="Test Session",
            user_id="user123",
            tags=["test", "unit"]
        )
        db_session.add(conv)
        await db_session.commit()
        await db_session.refresh(conv)

        assert conv.id is not None
        assert conv.title == "Test Session"
        assert conv.user_id == "user123"
        assert conv.tags == ["test", "unit"]
        assert conv.created_at is not None
        assert conv.updated_at is not None

    @pytest.mark.asyncio
    async def test_conversation_defaults(self, db_session: AsyncSession):
        """测试会话默认值"""
        conv = Conversation()
        db_session.add(conv)
        await db_session.commit()
        await db_session.refresh(conv)

        assert conv.title == "新对话"  # 默认标题
        assert conv.user_id is None
        assert conv.tags is None or conv.tags == []

    @pytest.mark.asyncio
    async def test_update_conversation(self, db_session: AsyncSession):
        """测试更新会话"""
        conv = Conversation(title="Original Title")
        db_session.add(conv)
        await db_session.commit()
        await db_session.refresh(conv)

        original_updated = conv.updated_at

        # 等待一小段时间确保 updated_at 变化
        import time
        time.sleep(0.01)

        conv.title = "Updated Title"
        conv.tags = ["updated"]
        await db_session.commit()
        await db_session.refresh(conv)

        assert conv.title == "Updated Title"
        assert conv.tags == ["updated"]
        assert conv.updated_at >= original_updated


class TestMessageModel:
    """Message 模型测试"""

    @pytest.mark.asyncio
    async def test_create_message(self, db_session: AsyncSession):
        """测试创建消息"""
        # 先创建会话
        conv = Conversation(title="Test")
        db_session.add(conv)
        await db_session.commit()
        await db_session.refresh(conv)

        # 创建消息
        msg = Message(
            conversation_id=conv.id,
            role=MessageRole.USER,
            parts={"parts": [{"text": "Hello"}]}
        )
        db_session.add(msg)
        await db_session.commit()
        await db_session.refresh(msg)

        assert msg.id is not None
        assert msg.conversation_id == conv.id
        assert msg.role == MessageRole.USER
        assert msg.parts == {"parts": [{"text": "Hello"}]}
        assert msg.created_at is not None

    @pytest.mark.asyncio
    async def test_message_role_enum(self, db_session: AsyncSession):
        """测试消息角色枚举"""
        conv = Conversation(title="Test")
        db_session.add(conv)
        await db_session.commit()

        msg_user = Message(
            conversation_id=conv.id,
            role=MessageRole.USER,
            parts={"parts": [{"text": "User message"}]}
        )
        msg_model = Message(
            conversation_id=conv.id,
            role=MessageRole.MODEL,
            parts={"parts": [{"text": "Model response"}]}
        )
        db_session.add_all([msg_user, msg_model])
        await db_session.commit()

        assert msg_user.role.value == "user"
        assert msg_model.role.value == "model"

    @pytest.mark.asyncio
    async def test_message_metadata(self, db_session: AsyncSession):
        """测试消息元数据"""
        conv = Conversation(title="Test")
        db_session.add(conv)
        await db_session.commit()

        msg = Message(
            conversation_id=conv.id,
            role=MessageRole.USER,
            parts={"parts": [{"text": "Test"}]},
            extra_meta={"tokens": 10, "model": "gemini"}
        )
        db_session.add(msg)
        await db_session.commit()
        await db_session.refresh(msg)

        assert msg.extra_meta == {"tokens": 10, "model": "gemini"}


class TestCascadeDelete:
    """级联删除测试"""

    @pytest.mark.asyncio
    async def test_cascade_delete_conversation(self, db_session: AsyncSession):
        """测试删除会话时级联删除消息"""
        # 创建会话和消息
        conv = Conversation(title="Test")
        db_session.add(conv)
        await db_session.commit()
        await db_session.refresh(conv)

        msg = Message(
            conversation_id=conv.id,
            role=MessageRole.USER,
            parts={"parts": [{"text": "Test"}]}
        )
        db_session.add(msg)
        await db_session.commit()
        await db_session.refresh(msg)

        message_id = msg.id

        # 删除会话
        await db_session.delete(conv)
        await db_session.commit()

        # 验证消息也被删除
        from sqlalchemy import select
        result = await db_session.execute(
            select(Message).where(Message.id == message_id)
        )
        deleted_msg = result.scalar_one_or_none()

        assert deleted_msg is None, "消息应该被级联删除"


class TestRelationships:
    """关系测试"""

    @pytest.mark.asyncio
    async def test_conversation_messages_relation(self, db_session: AsyncSession):
        """测试会话和消息的关系"""
        # 创建会话
        conv = Conversation(title="Test Session")
        db_session.add(conv)
        await db_session.commit()
        await db_session.refresh(conv)

        # 创建多条消息
        msg1 = Message(
            conversation_id=conv.id,
            role=MessageRole.USER,
            parts={"parts": [{"text": "First"}]}
        )
        msg2 = Message(
            conversation_id=conv.id,
            role=MessageRole.MODEL,
            parts={"parts": [{"text": "Second"}]}
        )
        db_session.add_all([msg1, msg2])
        await db_session.commit()

        # 验证关系
        assert msg1.conversation_id == conv.id
        assert msg2.conversation_id == conv.id
        assert conv.id is not None
