"""
完整测试chat流程
"""
import asyncio
import sys
import traceback
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from app.services.rag_service import RAGService

async def test_full_chat():
    """完整测试chat流程"""
    print("=" * 60)
    print("完整测试chat流程")
    print("=" * 60)

    rag = RAGService()
    query = "给我几道习题"

    print(f"\n1. 查询：{query}")

    try:
        print("\n2. 调用 chat() 方法...")
        result = await rag.chat(query, use_rag=True, mode="quick")

        print("✓ chat() 执行成功")
        print(f"\n结果：")
        print(f"  retrieval_method: {result.get('retrieval_method')}")
        print(f"  mode: {result.get('mode')}")
        print(f"  sources数量: {len(result.get('sources', []))}")
        print(f"  answer长度: {len(result.get('answer', ''))}")

        if result.get('sources'):
            print(f"\n  第一个来源：")
            source = result['sources'][0]
            print(f"    章节: {source.get('chapter')}")
            print(f"    内容类型: {source.get('content_type')}")

        print(f"\n  回答预览：")
        answer = result.get('answer', '')
        preview = answer[:200].replace('\n', ' ')
        print(f"    {preview}...")

        print("\n✅ 测试通过！")

    except Exception as e:
        print(f"\n✗ 错误：{str(e)}")
        print("\n完整错误堆栈：")
        traceback.print_exc()

    print("\n" + "=" * 60)

if __name__ == "__main__":
    asyncio.run(test_full_chat())
