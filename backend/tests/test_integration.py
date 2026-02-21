"""
集成测试 - 会话生命周期
测试完整的会话创建、对话、修改、删除流程
"""
import pytest
import httpx
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import AsyncSessionLocal, Base, engine
from app.services.conversation_service import ConversationService
from app.services.message_service import MessageService
from app.schemas.conversation import ConversationCreate
from app.models.message import MessageRole


@pytest.fixture(scope="function")
async def db_session():
    """创建测试数据库会话"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as session:
        yield session

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


class TestSessionLifecycle:
    """会话生命周期集成测试"""

    @pytest.mark.asyncio
    async def test_complete_session_lifecycle(self, db_session: AsyncSession):
        """测试完整的会话生命周期：创建、对话、更新、删除"""
        # === 1. 创建会话 ===
        create_data = ConversationCreate(
            title="数学辅导会话",
            user_id="student_001",
            tags=["数学", "微积分"]
        )

        conversation = await ConversationService.create_conversation(
            db_session, create_data
        )

        assert conversation.id is not None
        assert conversation.title == "数学辅导会话"
        assert conversation.user_id == "student_001"
        assert conversation.tags == ["数学", "微积分"]

        # 使用 MessageService 统计消息数量
        message_count = await MessageService.count_messages(db_session, conversation.id)
        assert message_count == 0

        session_id = conversation.id

        # === 2. 第一轮对话 ===
        # 用户消息
        msg1 = await MessageService.append_message(
            db_session,
            session_id,
            MessageRole.USER,
            [{"text": "什么是导数？"}]
        )

        assert msg1.role == MessageRole.USER
        assert msg1.parts["parts"][0]["text"] == "什么是导数？"

        # AI 回复
        msg2 = await MessageService.append_message(
            db_session,
            session_id,
            MessageRole.MODEL,
            [{"text": "导数是描述函数变化率的概念..."}]
        )

        assert msg2.role == MessageRole.MODEL

        # 验证消息计数
        message_count = await MessageService.count_messages(db_session, session_id)
        assert message_count == 2

        # === 3. 第二轮对话 ===
        msg3 = await MessageService.append_message(
            db_session,
            session_id,
            MessageRole.USER,
            [{"text": "它有哪些应用？"}]
        )

        msg4 = await MessageService.append_message(
            db_session,
            session_id,
            MessageRole.MODEL,
            [{"text": "导数在物理、工程、经济学等领域有广泛应用..."}]
        )

        # 验证消息计数
        message_count = await MessageService.count_messages(db_session, session_id)
        assert message_count == 4

        # === 4. 获取完整历史 ===
        history = await MessageService.get_history(db_session, session_id)

        assert len(history) == 4
        assert history[0].role == MessageRole.USER
        assert history[0].parts["parts"][0]["text"] == "什么是导数？"
        assert history[1].role == MessageRole.MODEL
        assert history[2].role == MessageRole.USER
        assert history[2].parts["parts"][0]["text"] == "它有哪些应用？"
        assert history[3].role == MessageRole.MODEL

        # === 5. 更新会话元数据 ===
        from app.schemas.conversation import ConversationUpdate

        update_data = ConversationUpdate(
            title="微积分深入学习",
            tags=["数学", "微积分", "导数"]
        )

        updated = await ConversationService.update_conversation(
            db_session, session_id, update_data
        )

        assert updated.title == "微积分深入学习"
        assert updated.tags == ["数学", "微积分", "导数"]

        # === 6. 验证级联删除 ===
        success = await ConversationService.delete_conversation(
            db_session, session_id
        )

        assert success is True

        # 验证会话已删除
        conversation = await ConversationService.get_conversation(
            db_session, session_id
        )
        assert conversation is None

        # 验证消息已级联删除
        message_count = await MessageService.count_messages(
            db_session, session_id
        )
        assert message_count == 0

    @pytest.mark.asyncio
    async def test_session_with_multiple_turns(self, db_session: AsyncSession):
        """测试多轮对话会话"""
        # 创建会话
        create_data = ConversationCreate(title="多轮对话测试")
        conversation = await ConversationService.create_conversation(
            db_session, create_data
        )
        session_id = conversation.id

        # 进行 10 轮对话
        questions = [
            "什么是函数？",
            "什么是极限？",
            "什么是连续性？",
            "什么是导数？",
            "什么是积分？",
            "导数和积分有什么关系？",
            "什么是微分方程？",
            "什么是偏导数？",
            "什么是梯度？",
            "什么是链式法则？"
        ]

        for i, question in enumerate(questions):
            # 用户消息
            await MessageService.append_message(
                db_session,
                session_id,
                MessageRole.USER,
                [{"text": question}]
            )

            # AI 回复
            await MessageService.append_message(
                db_session,
                session_id,
                MessageRole.MODEL,
                [{"text": f"这是关于 {question} 的回答..."}]
            )

        # 验证消息数量
        count = await MessageService.count_messages(db_session, session_id)
        assert count == 20  # 10 轮 × 2 条消息

        # 验证历史记录
        history = await MessageService.get_history(db_session, session_id)
        assert len(history) == 20

        # 验证第一条和最后一条用户消息
        assert history[0].parts["parts"][0]["text"] == questions[0]
        # 最后一条是 MODEL 的回复，倒数第二条才是最后的用户消息
        assert history[-2].parts["parts"][0]["text"] == questions[-1]

    @pytest.mark.asyncio
    async def test_session_auto_touch(self, db_session: AsyncSession):
        """测试会话自动更新时间戳"""
        import time

        # 创建会话
        create_data = ConversationCreate(title="测试会话")
        conversation = await ConversationService.create_conversation(
            db_session, create_data
        )

        created_at = conversation.created_at
        updated_at = conversation.updated_at

        # 等待至少 1 秒以确保时间戳变化
        await asyncio.sleep(1.0)

        # 添加消息（应该自动 touch）
        await MessageService.append_message(
            db_session,
            conversation.id,
            MessageRole.USER,
            [{"text": "测试消息"}]
        )

        # 重新获取会话
        updated = await ConversationService.get_conversation(
            db_session, conversation.id
        )

        # created_at 不应该改变
        assert updated.created_at == created_at

        # updated_at 应该更新
        assert updated.updated_at > updated_at

    @pytest.mark.asyncio
    async def test_empty_session_deletion(self, db_session: AsyncSession):
        """测试删除空会话"""
        # 创建空会话
        create_data = ConversationCreate(title="空会话")
        conversation = await ConversationService.create_conversation(
            db_session, create_data
        )

        # 直接删除（没有消息）
        success = await ConversationService.delete_conversation(
            db_session, conversation.id
        )

        assert success is True

        # 验证删除
        found = await ConversationService.get_conversation(
            db_session, conversation.id
        )
        assert found is None

    @pytest.mark.asyncio
    async def test_session_statistics(self, db_session: AsyncSession):
        """测试会话统计信息"""
        # 创建会话
        create_data = ConversationCreate(title="统计测试")
        conversation = await ConversationService.create_conversation(
            db_session, create_data
        )
        session_id = conversation.id

        # 添加消息
        await MessageService.append_message(
            db_session, session_id, MessageRole.USER,
            [{"text": "Question 1"}]
        )
        await MessageService.append_message(
            db_session, session_id, MessageRole.MODEL,
            [{"text": "Answer 1"}]
        )
        await MessageService.append_message(
            db_session, session_id, MessageRole.USER,
            [{"text": "Question 2"}]
        )

        # 获取统计
        message_count = await MessageService.count_messages(db_session, session_id)
        assert message_count == 3

        # 使用服务获取历史
        history = await MessageService.get_history(db_session, session_id)

        # 统计角色分布
        user_count = sum(1 for msg in history if msg.role == MessageRole.USER)
        model_count = sum(1 for msg in history if msg.role == MessageRole.MODEL)

        assert user_count == 2
        assert model_count == 1


# 导入 asyncio 用于 sleep
import asyncio
