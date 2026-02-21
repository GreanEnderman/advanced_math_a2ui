"""
路由服务单元测试

测试智能路由的各个组件：
- ComplexityAnalyzer: 问题复杂度分析
- FollowupDetector: 追问检测
- RouterService: 路由决策
"""
import pytest
from app.services.router_service import (
    ComplexityAnalyzer,
    FollowupDetector,
    RouterService,
    router_service
)


class TestComplexityAnalyzer:
    """测试问题复杂度分析器"""

    def test_simple_definition_questions(self):
        """测试简单定义类问题"""
        test_cases = [
            ("什么是导数？", "simple"),
            ("什么是函数？", "simple"),
            ("如何定义极限？", "simple"),
            ("微积分的概念是什么？", "simple"),
            ("What is a derivative?", "simple"),
        ]

        for query, expected_complexity in test_cases:
            result = ComplexityAnalyzer.analyze(query)
            assert result["complexity"] == expected_complexity, \
                f"Query '{query}' classified as {result['complexity']}, expected {expected_complexity}"
            assert result["confidence"] >= 0.5

    def test_complex_proof_questions(self):
        """测试复杂证明类问题"""
        test_cases = [
            ("请证明导数的四则运算法则，并举例说明", "complex"),
            ("推导泰勒公式的完整过程", "complex"),
            ("计算不定积分 ∫x²dx 并说明步骤", "complex"),
            ("解释拉格朗日中值定理的原理和应用", "complex"),
        ]

        for query, expected_complexity in test_cases:
            result = ComplexityAnalyzer.analyze(query)
            assert result["complexity"] == expected_complexity, \
                f"Query '{query}' classified as {result['complexity']}, expected {expected_complexity}"
            assert len(result["reasons"]) > 0

    def test_complex_comparison_questions(self):
        """测试复杂对比类问题"""
        test_cases = [
            ("比较定积分和不定积分的区别", "complex"),
            ("对比拉格朗日中值定理和柯西中值定理的差异", "complex"),
            ("说明连续和可导的关系和差异", "complex"),
        ]

        for query, expected_complexity in test_cases:
            result = ComplexityAnalyzer.analyze(query)
            assert result["complexity"] == expected_complexity

    def test_complex_exercise_questions(self):
        """测试需要例题的复杂问题"""
        test_cases = [
            ("给我几道关于导数的练习题", "complex"),
            ("求一些微积分的例题", "complex"),
            ("有没有关于极限的习题？", "complex"),
        ]

        for query, expected_complexity in test_cases:
            result = ComplexityAnalyzer.analyze(query)
            assert result["complexity"] == expected_complexity

    def test_medium_questions(self):
        """测试中等复杂度问题"""
        test_cases = [
            ("导数有哪些性质？", "medium"),
            ("函数的类型有哪些？", "medium"),
            ("极限和连续的关系是什么？", "medium"),
        ]

        for query, expected_complexity in test_cases:
            result = ComplexityAnalyzer.analyze(query)
            assert result["complexity"] == expected_complexity

    def test_empty_query(self):
        """测试空问题"""
        result = ComplexityAnalyzer.analyze("")
        assert result["complexity"] == "simple"
        assert result["confidence"] == 1.0

    def test_whitespace_query(self):
        """测试空白问题"""
        result = ComplexityAnalyzer.analyze("   ")
        assert result["complexity"] == "simple"

    def test_long_query_complexity(self):
        """测试长问题会提升复杂度"""
        short_query = "什么是导数"
        long_query = "什么是导数？请详细说明导数的定义、几何意义、物理意义以及在实际问题中的应用，并举例说明"

        short_result = ComplexityAnalyzer.analyze(short_query)
        long_result = ComplexityAnalyzer.analyze(long_query)

        # 长问题的得分应该更高
        assert long_result["score"] >= short_result["score"]

    def test_return_structure(self):
        """测试返回值结构"""
        result = ComplexityAnalyzer.analyze("测试问题")

        assert "complexity" in result
        assert "confidence" in result
        assert "reasons" in result
        assert "score" in result
        assert isinstance(result["confidence"], float)
        assert 0 <= result["confidence"] <= 1
        assert isinstance(result["reasons"], list)
        assert isinstance(result["score"], int)


class TestFollowupDetector:
    """测试追问检测器"""

    def test_no_history(self):
        """测试没有历史记录的情况"""
        result = FollowupDetector.detect("它是什么？", [])

        assert result["is_followup"] is False
        assert result["confidence"] == 1.0
        assert result["method"] == "no_history"
        assert result["related_topic"] is None

    def test_reference_words_chinese(self):
        """测试中文指代词检测"""
        test_cases = [
            "它有哪些性质？",
            "这个怎么用？",
            "那个是什么意思？",
            "它们有什么区别？",
        ]

        history = [
            {"role": "user", "parts": [{"text": "什么是函数？"}]},
            {"role": "model", "parts": [{"text": "函数是一种..."}]}
        ]

        for query in test_cases:
            result = FollowupDetector.detect(query, history)
            assert result["is_followup"] is True, f"Query '{query}' should be detected as followup"
            assert any("指代词" in reason for reason in result["reasons"])

    def test_reference_words_english(self):
        """测试英文指代词检测"""
        test_cases = [
            "What is this?",
            "How to use that?",
            "What are these?",
        ]

        history = [
            {"role": "user", "parts": [{"text": "What is a function?"}]},
            {"role": "model", "parts": [{"text": "A function is..."}]}
        ]

        for query in test_cases:
            result = FollowupDetector.detect(query, history)
            assert result["is_followup"] is True

    def test_followup_patterns(self):
        """测试追问模式检测"""
        test_cases = [
            ("那它有什么特点？", "承接词开头"),
            ("具体说说它的应用", "要求展开"),
            ("还有其他性质吗？", "追问其他"),
            ("然后呢？", "承接词开头"),
        ]

        history = [
            {"role": "user", "parts": [{"text": "什么是函数？"}]},
            {"role": "model", "parts": [{"text": "函数是一种..."}]}
        ]

        for query, expected_pattern in test_cases:
            result = FollowupDetector.detect(query, history)
            assert result["is_followup"] is True, f"Query '{query}' should be followup"
            assert any(expected_pattern in reason or reason in expected_pattern
                      for reason in result["reasons"]), \
                f"Expected pattern '{expected_pattern}' not found in {result['reasons']}"

    def test_short_query_with_reference(self):
        """测试短问题加指代词"""
        history = [
            {"role": "user", "parts": [{"text": "什么是函数？"}]},
            {"role": "model", "parts": [{"text": "函数是一种..."}]}
        ]

        result = FollowupDetector.detect("它呢？", history)
        assert result["is_followup"] is True

    def test_non_followup_questions(self):
        """测试非追问问题"""
        test_cases = [
            "什么是函数？",
            "如何计算导数？",
            "证明拉格朗日中值定理",
        ]

        history = [
            {"role": "user", "parts": [{"text": "你好"}]},
            {"role": "model", "parts": [{"text": "你好！有什么可以帮你的？"}]}
        ]

        for query in test_cases:
            result = FollowupDetector.detect(query, history)
            # 这些问题没有明显的追问特征
            assert result["confidence"] < 0.7 or not result["is_followup"]

    def test_related_topic_extraction(self):
        """测试相关话题提取"""
        history = [
            {"role": "user", "parts": [{"text": "请详细解释导数的定义和几何意义"}]},
            {"role": "model", "parts": [{"text": "导数的定义是..."}]}
        ]

        result = FollowupDetector.detect("它有什么应用？", history)

        # 应该提取到相关话题
        assert result["related_topic"] is not None
        assert "导数" in result["related_topic"]

    def test_return_structure(self):
        """测试返回值结构"""
        history = [
            {"role": "user", "parts": [{"text": "测试"}]},
        ]

        result = FollowupDetector.detect("它是什么？", history)

        assert "is_followup" in result
        assert "confidence" in result
        assert "method" in result
        assert "related_topic" in result
        assert "reasons" in result
        assert isinstance(result["is_followup"], bool)
        assert isinstance(result["confidence"], float)
        assert 0 <= result["confidence"] <= 1


class TestRouterService:
    """测试路由服务"""

    def test_followup_routes_to_context_only(self):
        """测试追问路由到 context_only"""
        router = RouterService()

        history = [
            {"role": "user", "parts": [{"text": "什么是函数？"}]},
            {"role": "model", "parts": [{"text": "函数是一种映射关系..."}]}
        ]

        result = router.route("它有哪些性质？", history)

        assert result["strategy"] == RouterService.STRATEGY_CONTEXT_ONLY
        assert result["use_rag"] is False
        assert result["use_context"] is True
        assert result["analysis"]["is_followup"] is True

    def test_simple_question_routes_to_direct(self):
        """测试简单问题路由到 direct"""
        router = RouterService()

        result = router.route("什么是导数？", [])

        assert result["strategy"] == RouterService.STRATEGY_DIRECT
        assert result["use_rag"] is False
        assert result["use_context"] is False
        assert result["analysis"]["complexity"] == "simple"

    def test_complex_question_routes_to_rag(self):
        """测试复杂问题路由到 RAG"""
        router = RouterService()

        result = router.route("请证明导数的四则运算法则并举例说明", [])

        assert result["strategy"] == RouterService.STRATEGY_RAG
        assert result["use_rag"] is True
        assert result["analysis"]["complexity"] == "complex"

    def test_medium_question_routes_to_rag(self):
        """测试中等复杂度问题路由到 RAG"""
        router = RouterService()

        result = router.route("函数有哪些类型？", [])

        # 中等问题默认使用 RAG（保守策略）
        assert result["strategy"] == RouterService.STRATEGY_RAG
        assert result["use_rag"] is True

    def test_low_confidence_fallback_to_rag(self):
        """测试低置信度回退到 RAG"""
        router = RouterService()

        # 构造一个低置信度的场景
        # 空历史 + 中等复杂度问题
        result = router.route("函数有哪些特点？", [], enable_rag_fallback=True)

        # 如果置信度 < 0.6，应该回退到 RAG
        if result["confidence"] < 0.6:
            assert result["strategy"] == RouterService.STRATEGY_RAG
            assert "回退" in result["reason"]

    def test_followup_priority_over_complexity(self):
        """测试追问优先于复杂度"""
        router = RouterService()

        history = [
            {"role": "user", "parts": [{"text": "什么是函数？"}]},
            {"role": "model", "parts": [{"text": "函数是一种..."}]}
        ]

        # 即使是复杂问题，如果是追问也应该使用 context_only
        result = router.route("详细解释它的证明过程", history)

        assert result["strategy"] == RouterService.STRATEGY_CONTEXT_ONLY
        assert result["analysis"]["is_followup"] is True

    def test_return_structure(self):
        """测试返回值结构"""
        router = RouterService()

        result = router.route("测试问题", [])

        required_keys = [
            "strategy", "use_rag", "use_context",
            "reason", "confidence", "latency_ms", "analysis"
        ]

        for key in required_keys:
            assert key in result, f"Missing key: {key}"

        assert result["strategy"] in [
            RouterService.STRATEGY_DIRECT,
            RouterService.STRATEGY_CONTEXT_ONLY,
            RouterService.STRATEGY_RAG
        ]
        assert isinstance(result["use_rag"], bool)
        assert isinstance(result["use_context"], bool)
        assert isinstance(result["confidence"], float)
        assert 0 <= result["confidence"] <= 1
        assert isinstance(result["latency_ms"], (int, float))

        # 检查 analysis 子结构
        assert "is_followup" in result["analysis"]
        assert "complexity" in result["analysis"]
        assert "complexity_reasons" in result["analysis"]
        assert "followup_reasons" in result["analysis"]

    def test_stats_tracking(self):
        """测试统计信息追踪"""
        router = RouterService()

        # 重置统计
        router.reset_stats()

        # 执行不同类型的路由
        router.route("什么是导数？", [])  # direct
        router.route("它是什么？", [{"role": "user", "parts": [{"text": "测试"}]}])  # context_only
        router.route("证明导数的四则运算法则", [])  # rag

        stats = router.get_stats()

        assert stats["total_routes"] == 3
        assert stats["direct_count"] >= 1
        assert stats["context_only_count"] >= 1
        assert stats["rag_count"] >= 1

        # 检查百分比
        assert "direct_rate" in stats
        assert "context_only_rate" in stats
        assert "rag_rate" in stats
        assert abs(stats["direct_rate"] + stats["context_only_rate"] + stats["rag_rate"] - 100) < 0.1

    def test_latency_measurement(self):
        """测试延迟测量"""
        router = RouterService()

        result = router.route("什么是导数？", [])

        # 路由决策应该很快（< 10ms）
        assert result["latency_ms"] < 10
        assert result["latency_ms"] >= 0


class TestGlobalRouterService:
    """测试全局路由服务实例"""

    def test_global_instance_exists(self):
        """测试全局实例存在"""
        assert router_service is not None
        assert isinstance(router_service, RouterService)

    def test_global_instance_works(self):
        """测试全局实例可以正常工作"""
        result = router_service.route("什么是导数？", [])

        assert result["strategy"] in [
            RouterService.STRATEGY_DIRECT,
            RouterService.STRATEGY_CONTEXT_ONLY,
            RouterService.STRATEGY_RAG
        ]


class TestEdgeCases:
    """测试边界情况"""

    def test_very_long_query(self):
        """测试超长问题"""
        long_query = "什么是导数？" * 100

        result = ComplexityAnalyzer.analyze(long_query)
        # 长问题应该被识别为复杂问题
        assert result["complexity"] in ["medium", "complex"]

    def test_special_characters(self):
        """测试特殊字符"""
        special_queries = [
            "什么是导数？@#$%",
            "证明：f(x) = x² 的导数",
            "比较 ∫ 和 d/dx 的区别",
        ]

        for query in special_queries:
            result = ComplexityAnalyzer.analyze(query)
            assert "complexity" in result
            assert "confidence" in result

    def test_mixed_language(self):
        """测试中英混合"""
        mixed_queries = [
            "什么是 derivative？",
            "How to 计算 derivative？",
            "Prove the 导数法则",
        ]

        for query in mixed_queries:
            result = ComplexityAnalyzer.analyze(query)
            assert "complexity" in result

    def test_query_with_only_punctuation(self):
        """测试只有标点符号的问题"""
        result = ComplexityAnalyzer.analyze("。。。")
        assert result["complexity"] == "simple"

    def test_empty_history_in_router(self):
        """测试空历史记录的路由"""
        router = RouterService()

        result = router.route("什么是导数？", [])

        # 空历史时，use_context 应该是 False
        if result["strategy"] == RouterService.STRATEGY_DIRECT:
            assert result["use_context"] is False
