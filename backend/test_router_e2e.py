"""
智能路由端到端测试脚本

测试完整的路由功能，包括：
1. 简单问题 → direct 策略
2. 复杂问题 → rag 策略
3. 追问 → context_only 策略
"""
import asyncio
import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.router_service import RouterService


def print_separator(title=""):
    """打印分隔线"""
    print("\n" + "=" * 80)
    if title:
        print(f"  {title}")
        print("=" * 80)


def test_complexity_analyzer():
    """测试复杂度分析器"""
    print_separator("测试 1: 问题复杂度分析")

    test_cases = [
        ("什么是导数？", "simple"),
        ("请证明导数的四则运算法则，并举例说明", "complex"),
        ("它有哪些性质？", "medium"),
    ]

    for query, expected in test_cases:
        result = router_service.complexity_analyzer.analyze(query)
        status = "[OK]" if result["complexity"] == expected else "[FAIL]"
        print(f"{status} '{query[:30]}...' -> {result['complexity']} (预期: {expected})")
        print(f"   理由: {', '.join(result['reasons'])}")
        print(f"   置信度: {result['confidence']:.2f}")


def test_followup_detector():
    """测试追问检测器"""
    print_separator("测试 2: 追问检测")

    history = [
        {"role": "user", "parts": [{"text": "什么是函数？"}]},
        {"role": "model", "parts": [{"text": "函数是一种映射关系"}]}
    ]

    test_cases = [
        ("它有哪些性质？", True),
        ("什么是导数？", False),
        ("那它有什么应用？", True),
    ]

    for query, expected in test_cases:
        result = router_service.followup_detector.detect(query, history)
        status = "[OK]" if result["is_followup"] == expected else "[FAIL]"
        print(f"{status} '{query}' -> 追问: {result['is_followup']} (预期: {expected})")
        print(f"   理由: {', '.join(result['reasons'])}")


def test_routing_decisions():
    """测试路由决策"""
    print_separator("测试 3: 路由决策")

    test_cases = [
        {
            "query": "什么是导数？",
            "history": [],
            "expected_strategy": "direct"
        },
        {
            "query": "请证明导数的四则运算法则",
            "history": [],
            "expected_strategy": "rag"
        },
        {
            "query": "它有哪些性质？",
            "history": [
                {"role": "user", "parts": [{"text": "什么是函数？"}]},
                {"role": "model", "parts": [{"text": "函数是..."}]}
            ],
            "expected_strategy": "context_only"
        },
    ]

    for i, test_case in enumerate(test_cases, 1):
        result = router_service.route(
            test_case["query"],
            test_case["history"]
        )

        expected = test_case["expected_strategy"]
        status = "[OK]" if result["strategy"] == expected else "[FAIL]"

        print(f"\n测试 {i}:")
        print(f"  问题: {test_case['query']}")
        print(f"  {status} 策略: {result['strategy']} (预期: {expected})")
        print(f"  use_rag: {result['use_rag']}, use_context: {result['use_context']}")
        print(f"  理由: {result['reason']}")
        print(f"  置信度: {result['confidence']:.2f}")
        print(f"  延迟: {result['latency_ms']:.2f}ms")


def test_router_statistics():
    """测试路由统计"""
    print_separator("测试 4: 路由统计")

    # 重置统计
    router_service.reset_stats()

    # 执行一些路由
    test_queries = [
        ("什么是导数？", []),
        ("请证明导数的四则运算法则", []),
        ("它有哪些性质？", [
            {"role": "user", "parts": [{"text": "什么是函数？"}]},
            {"role": "model", "parts": [{"text": "函数是..."}]}
        ]),
    ]

    for query, history in test_queries:
        router_service.route(query, history)

    # 获取统计
    stats = router_service.get_stats()

    print(f"总路由次数: {stats['total_routes']}")
    print(f"直接回答: {stats['direct_count']} ({stats.get('direct_rate', 0)}%)")
    print(f"仅上下文: {stats['context_only_count']} ({stats.get('context_only_rate', 0)}%)")
    print(f"使用RAG: {stats['rag_count']} ({stats.get('rag_rate', 0)}%)")


def test_performance():
    """测试路由性能"""
    print_separator("测试 5: 路由性能")

    import time

    test_queries = [
        "什么是导数？",
        "请证明导数的四则运算法则",
        "它有哪些性质？",
    ] * 100  # 100次

    history = []

    start = time.time()
    for query in test_queries:
        router_service.route(query, history)
    elapsed = (time.time() - start) * 1000

    print(f"总查询数: {len(test_queries)}")
    print(f"总耗时: {elapsed:.2f}ms")
    print(f"平均延迟: {elapsed / len(test_queries):.2f}ms")
    print(f"吞吐量: {len(test_queries) / elapsed * 1000:.2f} 查询/秒")


def main():
    """主测试函数"""
    print_separator("智能路由端到端测试")

    # 创建全局路由服务实例
    global router_service
    router_service = RouterService()

    print(f"\n路由服务已初始化")
    print(f"支持策略: {RouterService.STRATEGY_DIRECT}, {RouterService.STRATEGY_CONTEXT_ONLY}, {RouterService.STRATEGY_RAG}")

    # 运行测试
    test_complexity_analyzer()
    test_followup_detector()
    test_routing_decisions()
    test_router_statistics()
    test_performance()

    print_separator("测试完成")
    print("\n所有测试已完成！")


if __name__ == "__main__":
    main()
