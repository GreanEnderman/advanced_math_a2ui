"""
测试 Gemini 官方 API 流式输出功能

这个脚本测试修复后的 Gemini API 流式输出功能，
验证是否正确使用了官方的 streamGenerateContent 方法。
"""
import asyncio
import sys
import os

# 设置 UTF-8 编码输出（Windows 兼容）
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(__file__))

from app.services.rag_service import rag_service


async def test_gemini_stream():
    """测试 Gemini 流式输出"""

    print("=" * 60)
    print("测试 Gemini 官方 API 流式输出")
    print("=" * 60)

    # 测试问题
    test_query = "请简单解释一下什么是微积分？"

    print(f"\n测试问题: {test_query}\n")
    print("-" * 60)
    print("开始接收流式响应...")
    print("-" * 60)

    try:
        # 使用流式聊天（使用 RAG 测试实际场景）
        full_response = ""
        chunk_count = 0

        async for response_chunk in rag_service.chat_stream(
            query=test_query,
            use_rag=True,  # 使用 RAG 测试真实场景
            mode="quick"
        ):
            if response_chunk["type"] == "chunk":
                chunk_count += 1
                content = response_chunk["content"]
                full_response += content
                # 实时打印收到的内容块
                print(content, end="", flush=True)

            elif response_chunk["type"] == "done":
                print("\n" + "-" * 60)
                print(f"流式输出完成！共收到 {chunk_count} 个内容块")
                print(f"总响应长度: {len(full_response)} 字符")
                print("-" * 60)

                if "sources" in response_chunk:
                    print(f"来源数量: {len(response_chunk['sources'])}")

            elif response_chunk["type"] == "error":
                print("\n" + "-" * 60)
                print(f"[错误] {response_chunk['message']}")
                print("-" * 60)
                return False

        print("\n" + "=" * 60)
        print("[成功] 流式输出测试成功！")
        print("=" * 60)
        return True

    except Exception as e:
        print("\n" + "=" * 60)
        print(f"[失败] 测试失败: {str(e)}")
        print("=" * 60)
        import traceback
        traceback.print_exc()
        return False


async def test_gemini_non_stream():
    """测试 Gemini 非流式输出（对比）"""

    print("\n\n")
    print("=" * 60)
    print("测试 Gemini 官方 API 非流式输出（对比）")
    print("=" * 60)

    test_query = "请简单解释一下什么是微分？"

    print(f"\n测试问题: {test_query}\n")
    print("-" * 60)

    try:
        # 使用非流式聊天
        result = await rag_service.chat(
            query=test_query,
            use_rag=True,
            mode="quick"
        )

        print("非流式响应:")
        print("-" * 60)
        print(result.get("answer", "无响应"))
        print("-" * 60)
        print(f"响应长度: {len(result.get('answer', ''))} 字符")

        print("\n" + "=" * 60)
        print("[成功] 非流式输出测试成功！")
        print("=" * 60)
        return True

    except Exception as e:
        print("\n" + "=" * 60)
        print(f"[失败] 测试失败: {str(e)}")
        print("=" * 60)
        import traceback
        traceback.print_exc()
        return False


async def main():
    """主测试函数"""

    # 检查配置
    from app.config import settings

    print(f"当前 API Provider: {settings.API_PROVIDER}")
    print(f"当前模型: {settings.LLM_MODEL}")

    if settings.API_PROVIDER != "official":
        print("\n[警告] 当前未使用官方 Gemini API")
        print(f"   设置 API_PROVIDER=official 以测试官方 API 流式输出\n")

    # 测试非流式（对比）
    await test_gemini_non_stream()

    # 等待一下
    await asyncio.sleep(1)

    # 测试流式
    await test_gemini_stream()


if __name__ == "__main__":
    asyncio.run(main())
