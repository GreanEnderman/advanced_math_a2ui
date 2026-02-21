"""
快速路由测试 - 查看路由决策信息
"""
import requests
import json

API_URL = "http://localhost:8000/api/chat"

print("=" * 60)
print("智能路由快速测试")
print("=" * 60)

# 测试用例
test_cases = [
    ("什么是导数？", "简单问题 - 预期: direct"),
    ("请证明导数的四则运算法则", "复杂问题 - 预期: rag"),
]

for query, description in test_cases:
    print(f"\n{description}")
    print(f"问题: {query}")
    print("-" * 60)

    try:
        response = requests.post(API_URL, json={
            "message": query,
            "enable_router": True,
            "routing_debug": True
        }, timeout=30)

        if response.status_code == 200:
            result = response.json()

            # 显示路由决策
            if result.get('routing_decision'):
                routing = result['routing_decision']
                print(f"路由策略: {routing['strategy']}")
                print(f"是否使用RAG: {routing['use_rag']}")
                print(f"是否使用上下文: {routing['use_context']}")
                print(f"路由理由: {routing['reason']}")
                print(f"置信度: {routing['confidence']:.2f}")
                print(f"路由延迟: {routing.get('latency_ms', 0):.2f}ms")
                print(f"问题复杂度: {routing['analysis']['complexity']}")
                print(f"是否追问: {routing['analysis']['is_followup']}")
                print(f"Sources数量: {len(result.get('sources', []))}")
            else:
                print("未找到路由决策信息！路由可能未启用。")
        else:
            print(f"请求失败: {response.status_code}")
            print(response.text)

    except Exception as e:
        print(f"错误: {e}")

print("\n" + "=" * 60)
print("测试完成")
print("=" * 60)
