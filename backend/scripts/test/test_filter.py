"""
测试过滤功能
"""
import asyncio
import sys
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from app.services.rag_service import RAGService

async def test_filters():
    """测试过滤功能"""
    print("=" * 60)
    print("测试过滤功能")
    print("=" * 60)

    rag = RAGService()

    # 测试查询
    query = "极限的定义"

    print(f"\n查询：{query}")
    print("-" * 60)

    # 测试1：不包含习题（默认）
    print("\n【测试1】不包含习题（默认行为）")
    docs1 = await rag.search_similar(query, k=3, include_exercises=False, include_answers=False)
    print(f"结果数量：{len(docs1)}")
    if docs1:
        print(f"第一个结果：")
        print(f"  章节：{docs1[0].metadata.get('chapter', '未知')}")
        print(f"  文件类别：{docs1[0].metadata.get('file_category', '未知')}")
        print(f"  内容类型：{docs1[0].metadata.get('content_type', '未知')}")

    # 测试2：包含习题
    print("\n【测试2】包含习题")
    docs2 = await rag.search_similar(query, k=3, include_exercises=True, include_answers=True)
    print(f"结果数量：{len(docs2)}")
    if docs2:
        print(f"第一个结果：")
        print(f"  章节：{docs2[0].metadata.get('chapter', '未知')}")
        print(f"  文件类别：{docs2[0].metadata.get('file_category', '未知')}")
        print(f"  内容类型：{docs2[0].metadata.get('content_type', '未知')}")

    # 测试3：混合检索 + 过滤
    print("\n【测试3】混合检索 + 不包含习题")
    docs3 = await rag.hybrid_search(query, k=3, include_exercises=False, include_answers=False)
    print(f"结果数量：{len(docs3)}")
    if docs3:
        print(f"第一个结果：")
        print(f"  章节：{docs3[0].metadata.get('chapter', '未知')}")
        print(f"  层级：{docs3[0].metadata.get('level', '未知')}")
        print(f"  文件类别：{docs3[0].metadata.get('file_category', '未知')}")
        print(f"  内容类型：{docs3[0].metadata.get('content_type', '未知')}")

    # 统计查询结果中的文件类别
    print("\n【统计】查询结果中的文件类别分布")
    all_docs = await rag.search_similar(query, k=20, include_exercises=True, include_answers=True)
    categories = {}
    for doc in all_docs:
        cat = doc.metadata.get('file_category', 'unknown')
        categories[cat] = categories.get(cat, 0) + 1

    for cat, count in categories.items():
        cat_name = {'content': '正文', 'exercise': '习题', 'answer': '答案'}.get(cat, cat)
        print(f"  {cat_name}：{count} 个")

    print("\n" + "=" * 60)
    print("✅ 过滤功能测试完成！")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(test_filters())
