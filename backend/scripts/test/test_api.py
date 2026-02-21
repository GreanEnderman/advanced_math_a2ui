"""
后端API测试脚本
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    """测试健康检查"""
    print("=" * 50)
    print("测试 1: 健康检查")
    print("=" * 50)
    response = requests.get(f"{BASE_URL}/api/health")
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.json()}")
    print()

def test_textbooks():
    """测试教材列表"""
    print("=" * 50)
    print("测试 2: 教材列表")
    print("=" * 50)
    response = requests.get(f"{BASE_URL}/api/textbooks")
    print(f"状态码: {response.status_code}")
    result = response.json()
    print(f"响应: {json.dumps(result, indent=2, ensure_ascii=False)}")
    print()

def test_chat_quick():
    """测试聊天接口 - 速通模式"""
    print("=" * 50)
    print("测试 3: 聊天接口（速通模式）")
    print("=" * 50)

    data = {
        "message": "什么是极限",
        "use_rag": True,
        "use_hybrid_search": False,
        "mode": "quick"
    }

    print(f"请求: {json.dumps(data, ensure_ascii=False)}")
    print("正在处理...")

    response = requests.post(
        f"{BASE_URL}/api/chat",
        json=data,
        timeout=60
    )

    print(f"状态码: {response.status_code}")

    if response.status_code == 200:
        result = response.json()
        print(f"\n回答: {result.get('answer', '无回答')[:200]}...")
        print(f"\n来源数量: {len(result.get('sources', []))}")
        print(f"检索方法: {result.get('retrieval_method', 'unknown')}")
        print(f"模式: {result.get('mode', 'unknown')}")
    else:
        print(f"错误: {response.text}")
    print()

def test_chat_deep():
    """测试聊天接口 - 深度模式"""
    print("=" * 50)
    print("测试 4: 聊天接口（深度模式）")
    print("=" * 50)

    data = {
        "message": "什么是定积分",
        "use_rag": True,
        "use_hybrid_search": False,
        "mode": "deep"
    }

    print(f"请求: {json.dumps(data, ensure_ascii=False)}")
    print("正在处理...")

    response = requests.post(
        f"{BASE_URL}/api/chat",
        json=data,
        timeout=60
    )

    print(f"状态码: {response.status_code}")

    if response.status_code == 200:
        result = response.json()
        print(f"\n回答: {result.get('answer', '无回答')[:200]}...")
        print(f"\n来源数量: {len(result.get('sources', []))}")
        print(f"检索方法: {result.get('retrieval_method', 'unknown')}")
        print(f"模式: {result.get('mode', 'unknown')}")
    else:
        print(f"错误: {response.text}")
    print()

def test_chat_hybrid():
    """测试聊天接口 - 混合检索"""
    print("=" * 50)
    print("测试 5: 聊天接口（混合检索）")
    print("=" * 50)

    data = {
        "message": "多元函数的主要内容是什么",
        "use_rag": True,
        "use_hybrid_search": True,
        "mode": "quick"
    }

    print(f"请求: {json.dumps(data, ensure_ascii=False)}")
    print("正在处理...")

    response = requests.post(
        f"{BASE_URL}/api/chat",
        json=data,
        timeout=60
    )

    print(f"状态码: {response.status_code}")

    if response.status_code == 200:
        result = response.json()
        print(f"\n回答: {result.get('answer', '无回答')[:200]}...")
        print(f"\n来源数量: {len(result.get('sources', []))}")
        print(f"检索方法: {result.get('retrieval_method', 'unknown')}")
        print(f"模式: {result.get('mode', 'unknown')}")

        # 显示来源详情
        sources = result.get('sources', [])
        if sources:
            print(f"\n来源详情:")
            for i, source in enumerate(sources[:3], 1):
                print(f"  [{i}] {source.get('textbook', '未知')} - {source.get('chapter', '未知章节')}")
    else:
        print(f"错误: {response.text}")
    print()

if __name__ == "__main__":
    try:
        # 测试1：健康检查
        test_health()

        # 测试2：教材列表
        test_textbooks()

        # 测试3：速通模式聊天
        test_chat_quick()

        # 测试4：深度模式聊天
        test_chat_deep()

        # 测试5：混合检索
        test_chat_hybrid()

        print("=" * 50)
        print("✅ 所有测试完成！")
        print("=" * 50)

    except requests.exceptions.ConnectionError:
        print("❌ 错误：无法连接到后端服务")
        print("请确保后端服务正在运行：http://localhost:8000")
    except Exception as e:
        print(f"❌ 测试失败: {str(e)}")
