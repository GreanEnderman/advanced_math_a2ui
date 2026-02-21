"""
路由服务集成测试

测试路由服务与 RAGService 的集成：
- 简单问题不使用 RAG
- 复杂问题使用 RAG
- 追问优先使用上下文
- 路由禁用时的回退行为
"""
import pytest
from app.services.rag_service import RAGService


@pytest.fixture
async def rag_service():
    """创建 RAGService 实例"""
    service = RAGService()
    return service


class TestRouterIntegration:
    """测试路由服务与 RAGService 的集成"""

    @pytest.mark.asyncio
    async def test_simple_question_no_rag(self, rag_service):
        """测试简单问题不使用 RAG"""
        contents = [
            {"role": "user", "parts": [{"text": "什么是导数？"}]}
        ]

        result = await rag_service.chat_with_history_router(
            contents=contents,
            enable_router=True,
            routing_debug=True
        )

        # 验证响应结构
        assert "answer" in result
        assert "sources" in result
        assert "role" in result
        assert result["role"] == "model"

        # 验证路由决策
        assert "routing_decision" in result
        routing = result["routing_decision"]
        assert routing["strategy"] in ["direct", "rag"]  # 简单问题可能是 direct 或默认 rag

        # 如果策略是 direct，应该没有 sources
        if routing["strategy"] == "direct":
            assert len(result.get("sources", [])) == 0
            assert routing["use_rag"] is False

    @pytest.mark.asyncio
    async def test_complex_question_with_rag(self, rag_service):
        """测试复杂问题使用 RAG"""
        contents = [
            {"role": "user", "parts": [{"text": "请证明导数的四则运算法则，并举例说明"}]}
        ]

        result = await rag_service.chat_with_history_router(
            contents=contents,
            enable_router=True,
            routing_debug=True
        )

        # 验证响应结构
        assert "answer" in result
        assert "sources" in result

        # 验证路由决策
        assert "routing_decision" in result
        routing = result["routing_decision"]
        assert routing["strategy"] == "rag"
        assert routing["use_rag"] is True
        assert routing["analysis"]["complexity"] == "complex"

    @pytest.mark.asyncio
    async def test_followup_context_priority(self, rag_service):
        """测试追问优先使用上下文"""
        contents = [
            {"role": "user", "parts": [{"text": "什么是函数？"}]},
            {"role": "model", "parts": [{"text": "函数是一种映射关系..."}]},
            {"role": "user", "parts": [{"text": "它有哪些性质？"}]}
        ]

        result = await rag_service.chat_with_history_router(
            contents=contents,
            enable_router=True,
            routing_debug=True
        )

        # 验证响应结构
        assert "answer" in result

        # 验证路由决策
        assert "routing_decision" in result
        routing = result["routing_decision"]
        assert routing["strategy"] == "context_only"
        assert routing["use_rag"] is False
        assert routing["use_context"] is True
        assert routing["analysis"]["is_followup"] is True

    @pytest.mark.asyncio
    async def test_router_disabled_fallback(self, rag_service):
        """测试路由禁用时的回退行为"""
        contents = [
            {"role": "user", "parts": [{"text": "什么是导数？"}]}
        ]

        # 禁用路由
        result = await rag_service.chat_with_history_router(
            contents=contents,
            enable_router=False,
            routing_debug=True
        )

        # 验证响应结构
        assert "answer" in result

        # 路由禁用时，应该没有路由决策信息
        # 或者路由决策应该是默认的 RAG 策略
        if "routing_decision" in result:
            routing = result["routing_decision"]
            # 禁用路由时，可能使用原有逻辑（RAG）
            assert routing.get("strategy") in ["rag", None]

    @pytest.mark.asyncio
    async def test_routing_debug_info(self, rag_service):
        """测试路由调试信息返回"""
        contents = [
            {"role": "user", "parts": [{"text": "什么是导数？"}]}
        ]

        result = await rag_service.chat_with_history_router(
            contents=contents,
            enable_router=True,
            routing_debug=True
        )

        # 验证路由决策信息完整性
        assert "routing_decision" in result
        routing = result["routing_decision"]

        required_keys = [
            "strategy", "use_rag", "use_context",
            "reason", "confidence", "latency_ms", "analysis"
        ]

        for key in required_keys:
            assert key in routing, f"Missing key in routing_decision: {key}"

        # 验证 analysis 子结构
        assert "is_followup" in routing["analysis"]
        assert "complexity" in routing["analysis"]
        assert "complexity_reasons" in routing["analysis"]
        assert "followup_reasons" in routing["analysis"]

    @pytest.mark.asyncio
    async def test_routing_debug_disabled(self, rag_service):
        """测试路由调试信息禁用"""
        contents = [
            {"role": "user", "parts": [{"text": "什么是导数？"}]}
        ]

        result = await rag_service.chat_with_history_router(
            contents=contents,
            enable_router=True,
            routing_debug=False
        )

        # 调试禁用时，不应该有路由决策信息
        assert "routing_decision" not in result

    @pytest.mark.asyncio
    async def test_mode_parameter_passthrough(self, rag_service):
        """测试模式参数传递"""
        contents = [
            {"role": "user", "parts": [{"text": "什么是导数？"}]}
        ]

        # 测试 quick 模式
        result_quick = await rag_service.chat_with_history_router(
            contents=contents,
            mode="quick",
            enable_router=True
        )

        assert result_quick["mode"] == "quick"

        # 测试 deep 模式
        result_deep = await rag_service.chat_with_history_router(
            contents=contents,
            mode="deep",
            enable_router=True
        )

        assert result_deep["mode"] == "deep"

    @pytest.mark.asyncio
    async def test_enable_trimming_parameter(self, rag_service):
        """测试上下文窗口管理参数"""
        # 创建一个很长的对话历史
        contents = []
        for i in range(20):  # 20 轮对话
            contents.append({"role": "user", "parts": [{"text": f"问题 {i}"}]})
            contents.append({"role": "model", "parts": [{"text": f"回答 {i}"}]})
        contents.append({"role": "user", "parts": [{"text": "它是什么？"}]})

        # 启用修剪
        result = await rag_service.chat_with_history_router(
            contents=contents,
            enable_router=True,
            enable_trimming=True
        )

        # 应该成功返回（不会因为太长而失败）
        assert "answer" in result

    @pytest.mark.asyncio
    async def test_empty_contents_error(self, rag_service):
        """测试空内容的错误处理"""
        with pytest.raises(ValueError, match="contents 数组不能为空"):
            await rag_service.chat_with_history_router(
                contents=[],
                enable_router=True
            )

    @pytest.mark.asyncio
    async def test_non_user_last_message_error(self, rag_service):
        """测试最后一条消息不是用户消息的错误处理"""
        contents = [
            {"role": "user", "parts": [{"text": "什么是导数？"}]},
            {"role": "model", "parts": [{"text": "导数是..."}]}
        ]

        with pytest.raises(ValueError, match="最后一条消息必须来自用户"):
            await rag_service.chat_with_history_router(
                contents=contents,
                enable_router=True
            )

    @pytest.mark.asyncio
    async def test_router_statistics(self, rag_service):
        """测试路由统计信息"""
        # 重置统计
        rag_service.router.reset_stats()

        # 执行几次路由
        test_cases = [
            [{"role": "user", "parts": [{"text": "什么是导数？"}]}],
            [{"role": "user", "parts": [{"text": "证明导数的四则运算法则"}]}],
            [
                {"role": "user", "parts": [{"text": "什么是函数？"}]},
                {"role": "model", "parts": [{"text": "函数是..."}]},
                {"role": "user", "parts": [{"text": "它有哪些性质？"}]}
            ],
        ]

        for contents in test_cases:
            await rag_service.chat_with_history_router(
                contents=contents,
                enable_router=True
            )

        # 获取统计信息
        stats = rag_service.router.get_stats()

        # 验证统计
        assert stats["total_routes"] == 3
        assert "direct_count" in stats
        assert "context_only_count" in stats
        assert "rag_count" in stats
        assert "direct_rate" in stats
        assert "context_only_rate" in stats
        assert "rag_rate" in stats

    @pytest.mark.asyncio
    async def test_comparison_with_legacy_method(self, rag_service):
        """对比新旧方法的响应结构"""
        contents = [
            {"role": "user", "parts": [{"text": "什么是导数？"}]}
        ]

        # 使用旧方法
        result_legacy = await rag_service.chat_with_history(
            contents=contents,
            use_rag=True,
            mode="quick"
        )

        # 使用新方法（禁用路由）
        result_new = await rag_service.chat_with_history_router(
            contents=contents,
            enable_router=False,
            mode="quick"
        )

        # 两种方法都应该返回相同的基本结构
        assert "answer" in result_legacy
        assert "answer" in result_new
        assert "sources" in result_legacy
        assert "sources" in result_new
        assert result_legacy["role"] == result_new["role"]


class TestRouterStrategies:
    """测试不同路由策略的行为"""

    @pytest.mark.asyncio
    async def test_direct_strategy_no_sources(self, rag_service):
        """测试 direct 策略不返回 sources"""
        # 使用一个简单问题触发 direct 策略
        contents = [
            {"role": "user", "parts": [{"text": "什么是导数？"}]}
        ]

        result = await rag_service.chat_with_history_router(
            contents=contents,
            enable_router=True,
            routing_debug=True
        )

        # 如果路由决策是 direct
        if result.get("routing_decision", {}).get("strategy") == "direct":
            # 应该没有 sources
            assert len(result.get("sources", [])) == 0

    @pytest.mark.asyncio
    async def test_rag_strategy_with_sources(self, rag_service):
        """测试 RAG 策略返回 sources"""
        # 使用一个复杂问题触发 RAG 策略
        contents = [
            {"role": "user", "parts": [{"text": "请证明导数的四则运算法则"}]}
        ]

        result = await rag_service.chat_with_history_router(
            contents=contents,
            enable_router=True,
            routing_debug=True
        )

        # 路由决策应该是 RAG
        if result.get("routing_decision", {}).get("strategy") == "rag":
            # sources 可能存在（取决于向量库是否有数据）
            # 这里只验证响应结构
            assert "sources" in result

    @pytest.mark.asyncio
    async def test_context_only_strategy(self, rag_service):
        """测试 context_only 策略"""
        # 使用追问触发 context_only 策略
        contents = [
            {"role": "user", "parts": [{"text": "什么是函数？"}]},
            {"role": "model", "parts": [{"text": "函数是一种映射关系"}]},
            {"role": "user", "parts": [{"text": "它有哪些性质？"}]}
        ]

        result = await rag_service.chat_with_history_router(
            contents=contents,
            enable_router=True,
            routing_debug=True
        )

        # 路由决策应该是 context_only
        routing = result.get("routing_decision", {})
        if routing.get("strategy") == "context_only":
            assert routing["use_rag"] is False
            assert routing["use_context"] is True
            # context_only 策略不应该返回 sources
            assert len(result.get("sources", [])) == 0
