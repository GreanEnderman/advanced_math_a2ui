"""
测试改进后的习题检索
"""
import asyncio
import sys
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from app.services.rag_service import RAGService

async def test_improved_search():
    """测试改进后的习题检索"""
    print("=" * 60)
    print("测试改进后的习题检索")
    print("=" * 60)

    rag = RAGService()

    # 测试查询
    test_queries = [
        "给我出几道习题",
        "总练习题",
        "练习题",
        "什么是极限"  # 对照组：非习题查询
    ]

    for query in test_queries:
        print(f"\n查询：{query}")
        print("-" * 60)

        # 检测是否是习题查询
        exercise_keywords = ['习题', '练习', '练习题', '做题', '例题', '总练习']
        is_exercise_query = any(kw in query for kw in exercise_keywords)
        print(f"习题查询：{'是' if is_exercise_query else '否'}")

        if is_exercise_query:
            # 使用专用检索
            docs = await rag.search_similar(query, k=3, only_exercises=True)
            print(f"专用检索结果：{len(docs)} 个")

            if docs:
                doc = docs[0]
                cat = doc.metadata.get('file_category', '未知')
                cat_name = {'content': '正文', 'exercise': '习题', 'answer': '答案'}.get(cat, cat)
                print(f"  第一个结果：{cat_name} - {doc.metadata.get('chapter', '未知')}")
                print(f"  内容预览：{doc.page_content[:100].replace(chr(10), ' ')}...")
            else:
                print("  未找到结果")
        else:
            # 使用普通检索
            docs = await rag.search_similar(query, k=3, include_exercises=False, include_answers=False)
            print(f"普通检索结果：{len(docs)} 个")

            if docs:
                doc = docs[0]
                cat = doc.metadata.get('file_category', '未知')
                cat_name = {'content': '正文', 'exercise': '习题', 'answer': '答案'}.get(cat, cat)
                print(f"  第一个结果：{cat_name} - {doc.metadata.get('chapter', '未知')}")

    print("\n" + "=" * 60)
    print("测试完成")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(test_improved_search())
