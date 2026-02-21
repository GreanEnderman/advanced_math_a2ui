"""
单元测试 - 服务层
"""
import pytest
import asyncio
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import AsyncSessionLocal, Base, engine
from app.models.conversation import Conversation
from app.models.message import Message, MessageRole
from app.services.conversation_service import ConversationService
from app.services.message_service import MessageService
from app.schemas.conversation import ConversationCreate, ConversationUpdate


@pytest.fixture(scope="function")
async def db_session():
    """创建测试数据库会话"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as session:
        yield session

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


class TestConversationService:
    """ConversationService 测试"""

    @pytest.mark.asyncio
    async def test_create_conversation(self, db_session: AsyncSession):
        """测试创建会话"""
        data = ConversationCreate(
            title="Test Session",
            user_id="user123",
            tags=["test"]
        )

        conv = await ConversationService.create_conversation(db_session, data)

        assert conv.id is not None
        assert conv.title == "Test Session"
        assert conv.user_id == "user123"
        assert conv.tags == ["test"]

    @pytest.mark.asyncio
    async def test_get_conversation(self, db_session: AsyncSession):
        """测试获取会话"""
        # 创建会话
        data = ConversationCreate(title="Test")
        conv = await ConversationService.create_conversation(db_session, data)

        # 获取会话
        found = await ConversationService.get_conversation(db_session, conv.id)

        assert found is not None
        assert found.id == conv.id
        assert found.title == "Test"

    @pytest.mark.asyncio
    async def test_get_nonexistent_conversation(self, db_session: AsyncSession):
        """测试获取不存在的会话"""
        found = await ConversationService.get_conversation(
            db_session, "nonexistent-id"
        )
        assert found is None

    @pytest.mark.asyncio
    async def test_list_conversations(self, db_session: AsyncSession):
        """测试列出会话"""
        # 创建多个会话
        for i in range(3):
            data = ConversationCreate(title=f"Session {i}")
            await ConversationService.create_conversation(db_session, data)

        # 列出会话
        conversations = await ConversationService.list_conversations(
            db_session, limit=10
        )

        assert len(conversations) >= 3

    @pytest.mark.asyncio
    async def test_update_conversation(self, db_session: AsyncSession):
        """测试更新会话"""
        # 创建会话
        data = ConversationCreate(title="Original Title")
        conv = await ConversationService.create_conversation(db_session, data)

        # 更新会话
        update_data = ConversationUpdate(
            title="Updated Title",
            tags=["updated"]
        )
        updated = await ConversationService.update_conversation(
            db_session, conv.id, update_data
        )

        assert updated.title == "Updated Title"
        assert updated.tags == ["updated"]

    @pytest.mark.asyncio
    async def test_delete_conversation(self, db_session: AsyncSession):
        """测试删除会话"""
        # 创建会话
        data = ConversationCreate(title="To Delete")
        conv = await ConversationService.create_conversation(db_session, data)

        # 删除会话
        success = await ConversationService.delete_conversation(
            db_session, conv.id
        )

        assert success is True

        # 验证已删除
        found = await ConversationService.get_conversation(db_session, conv.id)
        assert found is None

    @pytest.mark.asyncio
    async def test_delete_nonexistent_conversation(self, db_session: AsyncSession):
        """测试删除不存在的会话"""
        success = await ConversationService.delete_conversation(
            db_session, "nonexistent-id"
        )
        assert success is False


class TestMessageService:
    """MessageService 测试"""

    @pytest.mark.asyncio
    async def test_append_message(self, db_session: AsyncSession):
        """测试追加消息"""
        # 创建会话
        conv_data = ConversationCreate(title="Test")
        conv = await ConversationService.create_conversation(db_session, conv_data)

        # 追加消息
        msg = await MessageService.append_message(
            db_session,
            conv.id,
            MessageRole.USER,
            [{"text": "Hello"}]
        )

        assert msg.id is not None
        assert msg.conversation_id == conv.id
        assert msg.role == MessageRole.USER

    @pytest.mark.asyncio
    async def test_validate_role_order_first_message(self, db_session: AsyncSession):
        """测试第一条消息必须是 user"""
        conv_data = ConversationCreate(title="Test")
        conv = await ConversationService.create_conversation(db_session, conv_data)

        # 尝试添加 model 作为第一条消息（应该失败）
        with pytest.raises(ValueError, match="首条消息必须来自用户"):
            await MessageService.append_message(
                db_session,
                conv.id,
                MessageRole.MODEL,
                [{"text": "Should fail"}]
            )

    @pytest.mark.asyncio
    async def test_validate_role_order_alternating(self, db_session: AsyncSession):
        """测试角色交替验证"""
        conv_data = ConversationCreate(title="Test")
        conv = await ConversationService.create_conversation(db_session, conv_data)

        # 添加 user 消息
        await MessageService.append_message(
            db_session,
            conv.id,
            MessageRole.USER,
            [{"text": "User message"}]
        )

        # 尝试再次添加 user（应该失败）
        with pytest.raises(ValueError, match="角色顺序错误"):
            await MessageService.append_message(
                db_session,
                conv.id,
                MessageRole.USER,  # 错误：连续相同角色
                [{"text": "Should fail"}]
            )

    @pytest.mark.asyncio
    async def test_get_history(self, db_session: AsyncSession):
        """测试获取历史"""
        # 创建会话和消息
        conv_data = ConversationCreate(title="Test")
        conv = await ConversationService.create_conversation(db_session, conv_data)

        await MessageService.append_message(
            db_session, conv.id, MessageRole.USER,
            [{"text": "First"}]
        )
        await MessageService.append_message(
            db_session, conv.id, MessageRole.MODEL,
            [{"text": "Second"}]
        )

        # 获取历史
        history = await MessageService.get_history(db_session, conv.id)

        assert len(history) == 2
        assert history[0].role == MessageRole.USER
        assert history[1].role == MessageRole.MODEL

    @pytest.mark.asyncio
    async def test_get_history_as_contents(self, db_session: AsyncSession):
        """测试获取历史并转换为 Contents 格式"""
        # 创建会话和消息
        conv_data = ConversationCreate(title="Test")
        conv = await ConversationService.create_conversation(db_session, conv_data)

        await MessageService.append_message(
            db_session, conv.id, MessageRole.USER,
            [{"text": "Hello"}]
        )

        # 获取历史（Contents 格式）
        contents = await MessageService.get_history_as_contents(
            db_session, conv.id
        )

        assert len(contents) == 1
        assert contents[0].role.value == "user"  # Gemini API 格式
        assert len(contents[0].parts) == 1
        assert contents[0].parts[0].text == "Hello"

    @pytest.mark.asyncio
    async def test_count_messages(self, db_session: AsyncSession):
        """测试统计消息数量"""
        # 创建会话和消息
        conv_data = ConversationCreate(title="Test")
        conv = await ConversationService.create_conversation(db_session, conv_data)

        await MessageService.append_message(
            db_session, conv.id, MessageRole.USER,
            [{"text": "First"}]
        )
        await MessageService.append_message(
            db_session, conv.id, MessageRole.MODEL,
            [{"text": "Second"}]
        )
        await MessageService.append_message(
            db_session, conv.id, MessageRole.USER,
            [{"text": "Third"}]
        )

        # 统计消息
        count = await MessageService.count_messages(db_session, conv.id)

        assert count == 3
