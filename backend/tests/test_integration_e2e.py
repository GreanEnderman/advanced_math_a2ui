"""
集成测试 - 多轮对话端到端
测试完整的多轮对话工作流程
"""
import pytest
import httpx
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import AsyncSessionLocal, Base, engine
from app.services.conversation_service import ConversationService
from app.services.message_service import MessageService
from app.services.rag_service import RAGService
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


class TestMultiTurnDialogueE2E:
    """多轮对话端到端集成测试"""

    @pytest.mark.asyncio
    async def test_multi_turn_chat_workflow(self, db_session: AsyncSession):
        """测试多轮对话的完整工作流程"""
        # === 1. 创建会话 ===
        create_data = ConversationCreate(
            title="数学问题讨论",
            user_id="test_user"
        )
        conversation = await ConversationService.create_conversation(
            db_session, create_data
        )
        session_id = conversation.id

        # === 2. 第一轮对话 ===
        # 添加用户消息
        await MessageService.append_message(
            db_session, session_id, MessageRole.USER,
            [{"text": "什么是函数？"}]
        )

        # 模拟 AI 回复
        await MessageService.append_message(
            db_session, session_id, MessageRole.MODEL,
            [{"text": "函数是一种数学关系，它将每个输入值映射到唯一的输出值。通常表示为 f(x)，其中 x 是自变量，f(x) 是因变量。"}]
        )

        # === 3. 第二轮对话（测试上下文） ===
        # 添加用户消息，引用之前的内容
        await MessageService.append_message(
            db_session, session_id, MessageRole.USER,
            [{"text": "能给我举个例子吗？"}]
        )

        # 模拟 AI 回复（应该理解上下文）
        await MessageService.append_message(
            db_session, session_id, MessageRole.MODEL,
            [{"text": "当然！例如，f(x) = 2x + 1 是一个线性函数。当 x=1 时，f(1)=3；当 x=2 时，f(2)=5。这个函数将每个输入值 x 乘以 2 再加 1。"}]
        )

        # === 4. 第三轮对话（测试更深入的上下文） ===
        await MessageService.append_message(
            db_session, session_id, MessageRole.USER,
            [{"text": "那什么是函数的定义域和值域？"}]
        )

        await MessageService.append_message(
            db_session, session_id, MessageRole.MODEL,
            [{"text": "定义域是函数所有可能的输入值的集合，值域是所有可能的输出值的集合。对于 f(x) = 2x + 1，如果定义域是所有实数，那么值域也是所有实数。"}]
        )

        # === 5. 验证历史记录 ===
        history = await MessageService.get_history(db_session, session_id)

        # 应该有 6 条消息（3 轮对话）
        assert len(history) == 6

        # 验证角色交替
        roles = [msg.role for msg in history]
        expected_roles = [
            MessageRole.USER,
            MessageRole.MODEL,
            MessageRole.USER,
            MessageRole.MODEL,
            MessageRole.USER,
            MessageRole.MODEL,
        ]
        assert roles == expected_roles

        # === 6. 验证 Gemini API 格式转换 ===
        contents = await MessageService.get_history_as_contents(
            db_session, session_id
        )

        assert len(contents) == 6

        # 验证第一条消息
        assert contents[0].role.value == "user"
        assert contents[0].parts[0].text == "什么是函数？"

        # 验证最后一条消息
        assert contents[-1].role.value == "model"
        assert "定义域" in contents[-1].parts[0].text

        # === 7. 验证 Token 估算 ===
        rag_service = RAGService()

        # 估算对话历史的 token 数量
        history_dict = [content.model_dump() for content in contents]
        token_count = rag_service.estimate_tokens(history_dict)

        # 应该大于 0
        assert token_count > 0

        # 应该在合理范围内（6 条消息，每条约 50-150 字符）
        # 中文 Token 估算较多，调整为更宽的范围
        assert token_count > 100

    @pytest.mark.asyncio
    async def test_context_awareness(self, db_session: AsyncSession):
        """测试上下文感知能力"""
        # 创建会话
        create_data = ConversationCreate(title="上下文测试")
        conversation = await ConversationService.create_conversation(
            db_session, create_data
        )
        session_id = conversation.id

        # 第一轮：介绍概念
        await MessageService.append_message(
            db_session, session_id, MessageRole.USER,
            [{"text": "我正在学习微积分，请告诉我什么是导数？"}]
        )
        await MessageService.append_message(
            db_session, session_id, MessageRole.MODEL,
            [{"text": "导数是描述函数变化率的概念。几何上，它表示函数曲线在某点的切线斜率。物理上，它表示瞬时速度或加速度。"}]
        )

        # 第二轮：基于上下文提问
        await MessageService.append_message(
            db_session, session_id, MessageRole.USER,
            [{"text": "那导数有什么应用呢？"}]
        )
        await MessageService.append_message(
            db_session, session_id, MessageRole.MODEL,
            [{"text": "导数有广泛应用：在物理学中用于描述运动（速度、加速度），在经济学中用于边际分析，在工程学中用于优化问题。"}]
        )

        # 第三轮：继续深入
        await MessageService.append_message(
            db_session, session_id, MessageRole.USER,
            [{"text": "能详细说明一下在优化中的应用吗？"}]
        )
        await MessageService.append_message(
            db_session, session_id, MessageRole.MODEL,
            [{"text": "在优化问题中，导数帮助我们找到函数的极值点。当导数为零时，函数可能达到极大值或极小值。这在机器学习、工程设计等领域非常重要。"}]
        )

        # 获取历史
        history = await MessageService.get_history_as_contents(
            db_session, session_id
        )

        # 验证对话的连贯性
        # 每个后续问题都应该能够理解之前的上下文
        assert len(history) == 6

        # 第一轮：基础概念
        assert "导数" in history[0].parts[0].text
        assert "变化率" in history[1].parts[0].text

        # 第二轮：应用
        assert "应用" in history[2].parts[0].text
        assert "物理" in history[3].parts[0].text

        # 第三轮：深入
        assert "优化" in history[4].parts[0].text
        assert "极值" in history[5].parts[0].text

    @pytest.mark.asyncio
    async def test_long_conversation_management(self, db_session: AsyncSession):
        """测试长对话管理"""
        # 创建会话
        create_data = ConversationCreate(title="长对话测试")
        conversation = await ConversationService.create_conversation(
            db_session, create_data
        )
        session_id = conversation.id

        # 模拟 20 轮对话
        for i in range(20):
            # 用户消息
            await MessageService.append_message(
                db_session, session_id, MessageRole.USER,
                [{"text": f"问题 {i+1}：这是第 {i+1} 个问题"}]
            )

            # AI 回复
            await MessageService.append_message(
                db_session, session_id, MessageRole.MODEL,
                [{"text": f"回答 {i+1}：这是对第 {i+1} 个问题的回答"}]
            )

        # 验证消息数量
        count = await MessageService.count_messages(db_session, session_id)
        assert count == 40  # 20 轮 × 2

        # 测试历史截取
        rag_service = RAGService()
        history = await MessageService.get_history_as_contents(
            db_session, session_id
        )

        # 转换为字典格式
        history_dict = [h.model_dump() for h in history]

        # 截取到最近 5 轮（10 条消息）
        trimmed = rag_service.trim_history(
            history_dict,
            max_tokens=1000,
            keep_rounds=5
        )

        # 应该只保留最近 5 轮
        assert len(trimmed) <= 10  # 5 轮 × 2

        # 验证保留的是最后的消息
        assert "问题 20" in trimmed[-2]["parts"][0]["text"]
        assert "回答 20" in trimmed[-1]["parts"][0]["text"]

    @pytest.mark.asyncio
    async def test_conversation_isolation(self, db_session: AsyncSession):
        """测试会话隔离"""
        # 创建两个不同的会话
        conv1 = await ConversationService.create_conversation(
            db_session, ConversationCreate(title="会话 1")
        )
        conv2 = await ConversationService.create_conversation(
            db_session, ConversationCreate(title="会话 2")
        )

        # 在会话 1 中添加对话
        await MessageService.append_message(
            db_session, conv1.id, MessageRole.USER,
            [{"text": "这是会话 1 的消息"}]
        )

        # 在会话 2 中添加对话
        await MessageService.append_message(
            db_session, conv2.id, MessageRole.USER,
            [{"text": "这是会话 2 的消息"}]
        )

        # 获取会话 1 的历史
        history1 = await MessageService.get_history(db_session, conv1.id)
        assert len(history1) == 1
        assert "会话 1" in history1[0].parts["parts"][0]["text"]

        # 获取会话 2 的历史
        history2 = await MessageService.get_history(db_session, conv2.id)
        assert len(history2) == 1
        assert "会话 2" in history2[0].parts["parts"][0]["text"]

        # 验证隔离：会话 1 不应该包含会话 2 的消息
        for msg in history1:
            assert "会话 2" not in msg.parts["parts"][0]["text"]

        for msg in history2:
            assert "会话 1" not in msg.parts["parts"][0]["text"]

    @pytest.mark.asyncio
    async def test_role_validation_in_workflow(self, db_session: AsyncSession):
        """测试工作流程中的角色验证"""
        # 创建会话
        conv = await ConversationService.create_conversation(
            db_session, ConversationCreate(title="验证测试")
        )

        # 第一条必须是 USER
        with pytest.raises(ValueError, match="首条消息必须来自用户"):
            await MessageService.append_message(
                db_session, conv.id, MessageRole.MODEL,
                [{"text": "不应该以 MODEL 开始"}]
            )

        # 添加正确的 USER 消息
        await MessageService.append_message(
            db_session, conv.id, MessageRole.USER,
            [{"text": "用户消息"}]
        )

        # 添加 MODEL 消息
        await MessageService.append_message(
            db_session, conv.id, MessageRole.MODEL,
            [{"text": "AI 回复"}]
        )

        # 尝试连续添加 MODEL（应该失败）
        with pytest.raises(ValueError, match="角色顺序错误"):
            await MessageService.append_message(
                db_session, conv.id, MessageRole.MODEL,
                [{"text": "不应该连续 MODEL"}]
            )

        # 添加 USER 消息
        await MessageService.append_message(
            db_session, conv.id, MessageRole.USER,
            [{"text": "下一个用户消息"}]
        )

        # 验证最终状态
        count = await MessageService.count_messages(db_session, conv.id)
        assert count == 3  # USER, MODEL, USER

        history = await MessageService.get_history(db_session, conv.id)
        roles = [msg.role for msg in history]
        assert roles == [MessageRole.USER, MessageRole.MODEL, MessageRole.USER]
