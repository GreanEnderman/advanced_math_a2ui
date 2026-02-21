"""
智能路由 API 测试脚本

直接测试运行中的后端 API，对比路由启用前后的效果
"""
import requests
import json
import time

# API 配置
BASE_URL = "http://localhost:8000"
CHAT_ENDPOINT = f"{BASE_URL}/api/chat"
SESSION_ENDPOINT = f"{BASE_URL}/api/sessions"


def print_separator(title=""):
    """打印分隔线"""
    print("\n" + "=" * 80)
    if title:
        print(f"  {title}")
        print("=" * 80)


def test_simple_question():
    """测试简单问题 - 应该使用 direct 策略（不使用 RAG）"""
    print_separator("测试 1: 简单问题（预期: direct 策略）")

    query = "什么是导数？"

    # 不使用路由
    print(f"\n[不使用路由] 问题: {query}")
    start = time.time()
    response_no_router = requests.post(CHAT_ENDPOINT, json={
        "message": query,
        "use_rag": True,  # 传统模式，使用 RAG
        "enable_router": False
    })
    time_no_router = (time.time() - start) * 1000

    if response_no_router.status_code == 200:
        result = response_no_router.json()
        print(f"  响应时间: {time_no_router:.0f}ms")
        print(f"  回答长度: {len(result['answer'])} 字符")
        print(f"  Sources 数量: {len(result.get('sources', []))}")
        print(f"  回答预览: {result['answer'][:100]}...")
    else:
        print(f"  错误: {response_no_router.status_code}")

    # 使用路由
    print(f"\n[使用路由] 问题: {query}")
    start = time.time()
    response_with_router = requests.post(CHAT_ENDPOINT, json={
        "message": query,
        "enable_router": True,
        "routing_debug": True  # 返回路由决策信息
    })
    time_with_router = (time.time() - start) * 1000

    if response_with_router.status_code == 200:
        result = response_with_router.json()
        print(f"  响应时间: {time_with_router:.0f}ms")
        print(f"  回答长度: {len(result['answer'])} 字符")
        print(f"  Sources 数量: {len(result.get('sources', []))}")

        # 显示路由决策
        if result.get('routing_decision'):
            routing = result['routing_decision']
            print(f"  路由策略: {routing['strategy']}")
            print(f"  路由理由: {routing['reason']}")
            print(f"  路由置信度: {routing['confidence']:.2f}")
            print(f"  路由延迟: {routing.get('latency_ms', 0):.2f}ms")

        print(f"  回答预览: {result['answer'][:100]}...")

        # 对比
        speedup = ((time_no_router - time_with_router) / time_no_router * 100) if time_no_router > 0 else 0
        print(f"\n  速度提升: {speedup:+.1f}%")
    else:
        print(f"  错误: {response_with_router.status_code}")


def test_complex_question():
    """测试复杂问题 - 应该使用 rag 策略"""
    print_separator("测试 2: 复杂问题（预期: rag 策略）")

    query = "请证明导数的四则运算法则，并举例说明"

    # 不使用路由
    print(f"\n[不使用路由] 问题: {query}")
    start = time.time()
    response_no_router = requests.post(CHAT_ENDPOINT, json={
        "message": query,
        "use_rag": True,
        "enable_router": False
    })
    time_no_router = (time.time() - start) * 1000

    if response_no_router.status_code == 200:
        result = response_no_router.json()
        print(f"  响应时间: {time_no_router:.0f}ms")
        print(f"  Sources 数量: {len(result.get('sources', []))}")

    # 使用路由
    print(f"\n[使用路由] 问题: {query}")
    start = time.time()
    response_with_router = requests.post(CHAT_ENDPOINT, json={
        "message": query,
        "enable_router": True,
        "routing_debug": True
    })
    time_with_router = (time.time() - start) * 1000

    if response_with_router.status_code == 200:
        result = response_with_router.json()
        print(f"  响应时间: {time_with_router:.0f}ms")
        print(f"  Sources 数量: {len(result.get('sources', []))}")

        if result.get('routing_decision'):
            routing = result['routing_decision']
            print(f"  路由策略: {routing['strategy']}")
            print(f"  路由理由: {routing['reason']}")
            print(f"  复杂度: {routing['analysis']['complexity']}")

        speedup = ((time_no_router - time_with_router) / time_no_router * 100) if time_no_router > 0 else 0
        print(f"\n  速度变化: {speedup:+.1f}%")


def test_followup_question():
    """测试追问 - 应该使用 context_only 策略"""
    print_separator("测试 3: 追问（预期: context_only 策略）")

    # 创建会话
    session_response = requests.post(SESSION_ENDPOINT, json={"title": "路由测试"})
    if session_response.status_code != 200:
        print("创建会话失败")
        return

    session_id = session_response.json().get("id")
    print(f"\n创建会话: {session_id}")

    # 第一轮：基础问题
    query1 = "什么是函数？"
    print(f"\n[第一轮] 问题: {query1}")
    response1 = requests.post(CHAT_ENDPOINT, json={
        "message": query1,
        "session_id": session_id,
        "enable_router": False
    })

    if response1.status_code == 200:
        result1 = response1.json()
        print(f"  回答: {result1['answer'][:80]}...")

    # 第二轮：追问
    query2 = "它有哪些性质？"
    print(f"\n[第二轮 - 追问] 问题: {query2}")

    # 不使用路由
    print(f"\n[不使用路由]")
    start = time.time()
    response2_no_router = requests.post(CHAT_ENDPOINT, json={
        "message": query2,
        "session_id": session_id,
        "use_rag": True,  # 即使是追问也使用 RAG
        "enable_router": False
    })
    time_no_router = (time.time() - start) * 1000

    if response2_no_router.status_code == 200:
        result = response2_no_router.json()
        print(f"  响应时间: {time_no_router:.0f}ms")
        print(f"  Sources 数量: {len(result.get('sources', []))}")

    # 使用路由
    print(f"\n[使用路由]")
    start = time.time()
    response2_with_router = requests.post(CHAT_ENDPOINT, json={
        "message": query2,
        "session_id": session_id,
        "enable_router": True,
        "routing_debug": True
    })
    time_with_router = (time.time() - start) * 1000

    if response2_with_router.status_code == 200:
        result = response2_with_router.json()
        print(f"  响应时间: {time_with_router:.0f}ms")
        print(f"  Sources 数量: {len(result.get('sources', []))}")

        if result.get('routing_decision'):
            routing = result['routing_decision']
            print(f"  路由策略: {routing['strategy']}")
            print(f"  是否追问: {routing['analysis']['is_followup']}")
            print(f"  路由理由: {routing['reason']}")

        speedup = ((time_no_router - time_with_router) / time_no_router * 100) if time_no_router > 0 else 0
        print(f"\n  速度提升: {speedup:+.1f}%")
        print(f"  注意: context_only 策略不会进行向量检索，应该更快")


def test_batch_questions():
    """批量测试 - 对比整体性能"""
    print_separator("测试 4: 批量性能对比")

    test_queries = [
        "什么是导数？",  # simple
        "什么是极限？",  # simple
        "什么是函数？",  # simple
        "它有什么性质？",  # followup
        "如何计算导数？",  # medium
        "请证明拉格朗日中值定理",  # complex
    ]

    print(f"\n测试问题数量: {len(test_queries)}")

    # 不使用路由
    print("\n[不使用路由]")
    start = time.time()
    for query in test_queries:
        requests.post(CHAT_ENDPOINT, json={
            "message": query,
            "use_rag": True,
            "enable_router": False
        })
    time_no_router = (time.time() - start) * 1000

    print(f"  总耗时: {time_no_router:.0f}ms")
    print(f"  平均耗时: {time_no_router / len(test_queries):.0f}ms/问题")

    # 使用路由
    print("\n[使用路由]")
    start = time.time()
    for query in test_queries:
        requests.post(CHAT_ENDPOINT, json={
            "message": query,
            "enable_router": True,
            "routing_debug": False
        })
    time_with_router = (time.time() - start) * 1000

    print(f"  总耗时: {time_with_router:.0f}ms")
    print(f"  平均耗时: {time_with_router / len(test_queries):.0f}ms/问题")

    speedup = ((time_no_router - time_with_router) / time_no_router * 100) if time_no_router > 0 else 0
    print(f"\n  整体速度提升: {speedup:+.1f}%")


def check_backend():
    """检查后端是否运行"""
    try:
        response = requests.get(f"{BASE_URL}/api/health", timeout=2)
        if response.status_code == 200:
            print("后端服务运行正常")
            return True
    except Exception as e:
        print(f"后端服务未运行或无法访问: {e}")
        print(f"\n请先启动后端服务:")
        print(f"  cd backend")
        print(f"  python -m uvicorn app.main:app --reload")
        return False


def main():
    """主测试函数"""
    print_separator("智能路由 API 测试")

    # 检查后端
    if not check_backend():
        return

    print("\n确保后端已启动，正在运行测试...\n")

    try:
        # 运行测试
        test_simple_question()
        test_complex_question()
        test_followup_question()
        test_batch_questions()

        print_separator("测试完成")

        print("\n使用建议:")
        print("1. 简单问题应该看到速度提升（跳过向量检索）")
        print("2. 复杂问题会使用 RAG（有 sources）")
        print("3. 追问优先使用上下文（不检索）")
        print("4. 查看 routing_decision 字段了解路由决策")

    except Exception as e:
        print(f"\n测试过程中出错: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
