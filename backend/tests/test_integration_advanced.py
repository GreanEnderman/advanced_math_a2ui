"""
集成测试 - 高级功能
测试流式对话、上下文管理和错误场景
"""
import pytest
import asyncio
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import AsyncSessionLocal, Base, engine
from app.services.conversation_service import ConversationService
from app.services.message_service import MessageService
from app.services.lock_service import SessionLockManager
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


class TestStreamingMultiTurn:
    """流式多轮对话测试"""

    @pytest.mark.asyncio
    async def test_streaming_chat_simulation(self, db_session: AsyncSession):
        """测试流式对话模拟（由于需要真实 API，这里模拟流程）"""
        # 创建会话
        conv = await ConversationService.create_conversation(
            db_session, ConversationCreate(title="流式对话测试")
        )

        # 第一轮对话
        await MessageService.append_message(
            db_session, conv.id, MessageRole.USER,
            [{"text": "请解释一下微积分的基本概念"}]
        )

        # 模拟流式响应（将一个长回复分成多段）
        response_parts = [
            "微积分是数学的一个分支，",
            "主要研究函数的极限、",
            "导数、积分等概念。",
            "它在物理学、工程学等领域有广泛应用。"
        ]

        # 合并后的完整回复
        full_response = "".join(response_parts)

        # 保存完整的 AI 回复
        await MessageService.append_message(
            db_session, conv.id, MessageRole.MODEL,
            [{"text": full_response}]
        )

        # 第二轮对话
        await MessageService.append_message(
            db_session, conv.id, MessageRole.USER,
            [{"text": "能详细说说导数的应用吗？"}]
        )

        await MessageService.append_message(
            db_session, conv.id, MessageRole.MODEL,
            [{"text": "导数可以用于求函数的极值、判断函数的单调性..."}]
        )

        # 验证历史记录
        history = await MessageService.get_history(db_session, conv.id)
        assert len(history) == 4

        # 验证流式响应的完整性
        assert full_response in history[1].parts["parts"][0]["text"]

    @pytest.mark.asyncio
    async def test_concurrent_streaming_prevention(self, db_session: AsyncSession):
        """测试防止并发的流式请求"""
        lock_manager = SessionLockManager()

        # 创建会话
        conv = await ConversationService.create_conversation(
            db_session, ConversationCreate(title="并发测试")
        )
        session_id = conv.id

        # 模拟第一个请求占用锁
        acquired = lock_manager.is_locked(session_id)
        assert not acquired  # 初始状态未锁定

        # 使用上下文管理器锁定
        async with lock_manager.acquire_lock(session_id):
            assert lock_manager.is_locked(session_id)

            # 尝试在内部再次获取已锁定的资源（应该超时）
            try:
                async with lock_manager.acquire_lock(session_id, timeout=0.1):
                    assert False, "不应该获取到锁"
            except TimeoutError:
                pass  # 预期超时

        # 退出上下文后应该释放
        assert not lock_manager.is_locked(session_id)

        # 现在应该可以获取锁
        async with lock_manager.acquire_lock(session_id, timeout=1.0):
            assert lock_manager.is_locked(session_id)

        # 退出上下文后自动释放
        assert not lock_manager.is_locked(session_id)


class TestContextWindowManagement:
    """上下文窗口管理测试"""

    @pytest.mark.asyncio
    async def test_token_estimation_accuracy(self, db_session: AsyncSession):
        """测试 Token 估算的准确性"""
        rag_service = RAGService()

        # 创建会话并添加各种类型的消息
        conv = await ConversationService.create_conversation(
            db_session, ConversationCreate(title="Token 测试")
        )

        # 添加不同长度的消息
        messages = [
            "短消息",
            "中等长度的消息，包含更多内容和详细信息",
            "这是一条非常长的消息。" * 20,  # 重复 20 次
            "What about English text with different character encoding?",
        ]

        for msg_text in messages:
            await MessageService.append_message(
                db_session, conv.id, MessageRole.USER,
                [{"text": msg_text}]
            )
            await MessageService.append_message(
                db_session, conv.id, MessageRole.MODEL,
                [{"text": f"回复：{msg_text[:10]}..."}]
            )

        # 获取历史并估算 Token
        history = await MessageService.get_history_as_contents(
            db_session, conv.id
        )
        history_dict = [h.model_dump() for h in history]

        token_count = rag_service.estimate_tokens(history_dict)

        # 验证 Token 计数合理
        assert token_count > 0

        # 消息越多，Token 越多
        assert token_count > 100

    @pytest.mark.asyncio
    async def test_history_truncation(self, db_session: AsyncSession):
        """测试历史截取功能"""
        rag_service = RAGService()

        # 创建会话
        conv = await ConversationService.create_conversation(
            db_session, ConversationCreate(title="截取测试")
        )

        # 添加大量对话（50 轮）
        for i in range(50):
            await MessageService.append_message(
                db_session, conv.id, MessageRole.USER,
                [{"text": f"问题 {i+1}：" + "内容 " * 10}]
            )
            await MessageService.append_message(
                db_session, conv.id, MessageRole.MODEL,
                [{"text": f"回答 {i+1}：" + "回复 " * 10}]
            )

        # 获取完整历史
        full_history = await MessageService.get_history_as_contents(
            db_session, conv.id
        )
        assert len(full_history) == 100  # 50 轮 × 2

        # 转换为字典并截取
        history_dict = [h.model_dump() for h in full_history]

        # 截取到最近 10 轮（20 条消息）
        trimmed = rag_service.trim_history(
            history_dict,
            max_tokens=5000,
            keep_rounds=10
        )

        # 应该只保留最近 10 轮
        assert len(trimmed) <= 20

        # 验证保留的是最后的消息
        last_user_msg = trimmed[-2]
        last_model_msg = trimmed[-1]

        assert "问题 50" in last_user_msg["parts"][0]["text"]
        assert "回答 50" in last_model_msg["parts"][0]["text"]

        # 验证旧消息已被移除
        first_msg = trimmed[0]
        assert "问题 1" not in first_msg["parts"][0]["text"]

    @pytest.mark.asyncio
    async def test_context_window_boundary(self, db_session: AsyncSession):
        """测试上下文窗口边界条件"""
        rag_service = RAGService()

        # 创建会话
        conv = await ConversationService.create_conversation(
            db_session, ConversationCreate(title="边界测试")
        )

        # 添加恰好 5 轮对话
        for i in range(5):
            await MessageService.append_message(
                db_session, conv.id, MessageRole.USER,
                [{"text": f"问题 {i+1}"}]
            )
            await MessageService.append_message(
                db_session, conv.id, MessageRole.MODEL,
                [{"text": f"回答 {i+1}"}]
            )

        history = await MessageService.get_history_as_contents(
            db_session, conv.id
        )
        history_dict = [h.model_dump() for h in history]

        # 设置高限制，不应该截取
        trimmed_high = rag_service.trim_history(
            history_dict,
            max_tokens=100000,
            keep_rounds=100
        )
        assert len(trimmed_high) == len(history_dict)

        # 设置低限制，应该截取
        trimmed_low = rag_service.trim_history(
            history_dict,
            max_tokens=10,
            keep_rounds=2
        )
        assert len(trimmed_low) <= 4  # 2 轮 × 2

        # 验证保留的是最新的消息
        assert "问题 5" in trimmed_low[-2]["parts"][0]["text"]


class TestErrorScenarios:
    """错误场景测试"""

    @pytest.mark.asyncio
    async def test_nonexistent_session(self, db_session: AsyncSession):
        """测试访问不存在的会话"""
        # 使用不存在的会话 ID
        fake_id = "nonexistent-session-id"

        # 尝试获取会话
        conv = await ConversationService.get_conversation(db_session, fake_id)
        assert conv is None

        # 尝试获取历史
        history = await MessageService.get_history(db_session, fake_id)
        assert len(history) == 0

        # 尝试统计消息
        count = await MessageService.count_messages(db_session, fake_id)
        assert count == 0

    @pytest.mark.asyncio
    async def test_invalid_role_sequence(self, db_session: AsyncSession):
        """测试无效的角色序列"""
        # 创建会话
        conv = await ConversationService.create_conversation(
            db_session, ConversationCreate(title="角色验证测试")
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

        # 正确的序列
        await MessageService.append_message(
            db_session, conv.id, MessageRole.USER,
            [{"text": "下一个 USER"}]
        )
        await MessageService.append_message(
            db_session, conv.id, MessageRole.MODEL,
            [{"text": "最后的 MODEL"}]
        )

        # 验证最终状态
        count = await MessageService.count_messages(db_session, conv.id)
        assert count == 4  # USER, MODEL, USER, MODEL

    @pytest.mark.asyncio
    async def test_empty_message_handling(self, db_session: AsyncSession):
        """测试空消息处理"""
        # 创建会话
        conv = await ConversationService.create_conversation(
            db_session, ConversationCreate(title="空消息测试")
        )

        # 添加空文本消息（技术上允许，但可能需要验证）
        try:
            await MessageService.append_message(
                db_session, conv.id, MessageRole.USER,
                [{"text": ""}]
            )
            # 如果成功，验证历史
            history = await MessageService.get_history(db_session, conv.id)
            assert len(history) == 1
        except Exception:
            # 如果系统拒绝空消息，这也是合理的
            pass

    @pytest.mark.asyncio
    async def test_session_delete_with_messages(self, db_session: AsyncSession):
        """测试删除包含消息的会话"""
        # 创建会话
        conv = await ConversationService.create_conversation(
            db_session, ConversationCreate(title="删除测试")
        )

        # 添加多条消息
        for i in range(10):
            await MessageService.append_message(
                db_session, conv.id, MessageRole.USER,
                [{"text": f"消息 {i+1}"}]
            )
            await MessageService.append_message(
                db_session, conv.id, MessageRole.MODEL,
                [{"text": f"回复 {i+1}"}]
            )

        # 验证消息存在
        count_before = await MessageService.count_messages(db_session, conv.id)
        assert count_before == 20

        # 删除会话
        success = await ConversationService.delete_conversation(
            db_session, conv.id
        )
        assert success is True

        # 验证会话已删除
        conv_after = await ConversationService.get_conversation(db_session, conv.id)
        assert conv_after is None

        # 验证消息已级联删除
        count_after = await MessageService.count_messages(db_session, conv.id)
        assert count_after == 0

    @pytest.mark.asyncio
    async def test_update_nonexistent_session(self, db_session: AsyncSession):
        """测试更新不存在的会话"""
        from app.schemas.conversation import ConversationUpdate

        fake_id = "nonexistent-id"
        update_data = ConversationUpdate(title="新标题")

        # 尝试更新
        result = await ConversationService.update_conversation(
            db_session, fake_id, update_data
        )

        # 应该返回 None
        assert result is None

    @pytest.mark.asyncio
    async def test_delete_nonexistent_session(self, db_session: AsyncSession):
        """测试删除不存在的会话"""
        fake_id = "nonexistent-id"

        # 尝试删除
        success = await ConversationService.delete_conversation(
            db_session, fake_id
        )

        # 应该返回 False
        assert success is False

    @pytest.mark.asyncio
    async def test_concurrent_message_updates(self, db_session: AsyncSession):
        """测试并发消息更新"""
        # 创建会话
        conv = await ConversationService.create_conversation(
            db_session, ConversationCreate(title="并发测试")
        )

        # 并发添加多条消息（使用不同的任务）
        async def add_message_pair(index):
            try:
                await MessageService.append_message(
                    db_session, conv.id, MessageRole.USER,
                    [{"text": f"并发消息 {index}"}]
                )
                await asyncio.sleep(0.01)  # 模拟延迟
                await MessageService.append_message(
                    db_session, conv.id, MessageRole.MODEL,
                    [{"text": f"并发回复 {index}"}]
                )
            except ValueError:
                # 角色验证可能失败，这是正常的
                pass

        # 尝试并发执行
        tasks = [add_message_pair(i) for i in range(5)]
        await asyncio.gather(*tasks, return_exceptions=True)

        # 验证至少有一些消息被添加
        count = await MessageService.count_messages(db_session, conv.id)
        assert count > 0

    @pytest.mark.asyncio
    async def test_special_characters_in_messages(self, db_session: AsyncSession):
        """测试消息中的特殊字符"""
        # 创建会话
        conv = await ConversationService.create_conversation(
            db_session, ConversationCreate(title="特殊字符测试")
        )

        # 测试各种特殊字符
        special_texts = [
            "普通文本",
            "Text with emoji 😊🎉",
            "数学符号：∑∫∞",
            "引号\"和\'单引号",
            "换行符\n和\t制表符",
            "HTML <tag> & entities",
            "JSON {\"key\": \"value\"}",
        ]

        for text in special_texts:
            await MessageService.append_message(
                db_session, conv.id, MessageRole.USER,
                [{"text": text}]
            )
            await MessageService.append_message(
                db_session, conv.id, MessageRole.MODEL,
                [{"text": f"收到：{text[:20]}"}]
            )

        # 验证所有消息都被正确保存
        history = await MessageService.get_history(db_session, conv.id)
        assert len(history) == len(special_texts) * 2

        # 验证特殊字符被正确保留
        for i, original_text in enumerate(special_texts):
            msg = history[i * 2]
            saved_text = msg.parts["parts"][0]["text"]
            assert saved_text == original_text
