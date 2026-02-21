"""
检查习题内容和检索情况
"""
import asyncio
import sys
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from app.services.rag_service import RAGService
import chromadb

async def check_exercise_content():
    """检查习题内容和检索"""
    print("=" * 60)
    print("习题内容和检索检查")
    print("=" * 60)

    # 1. 检查数据库中的习题内容
    print("\n【1】数据库中的习题内容统计")
    print("-" * 60)

    client = chromadb.PersistentClient(path="./vector_db")
    collection = client.get_collection("langchain")

    # 统计各文件类别
    categories = ['content', 'exercise', 'answer']
    for cat in categories:
        results = collection.get(
            where={"file_category": cat},
            include=['metadatas']
        )
        count = len(results['ids'])
        cat_name = {'content': '正文', 'exercise': '习题', 'answer': '答案'}.get(cat, cat)
        print(f"{cat_name}（{cat}）：{count} 个文档")

    # 2. 查看习题文件的实际内容
    print("\n【2】习题文件示例内容")
    print("-" * 60)

    exercise_docs = collection.get(
        where={"file_category": "exercise"},
        limit=3,
        include=['metadatas', 'documents']
    )

    for i, (doc, meta) in enumerate(zip(exercise_docs['documents'], exercise_docs['metadatas']), 1):
        print(f"\n示例 {i}:")
        print(f"  章节：{meta.get('chapter', '未知')}")
        print(f"  文件类别：{meta.get('file_category', '未知')}")
        print(f"  内容类型：{meta.get('content_type', '未知')}")
        print(f"  内容预览：{doc[:150].replace(chr(10), ' ')}...")

    # 3. 测试检索
    print("\n\n【3】测试检索习题相关查询")
    print("-" * 60)

    rag = RAGService()

    test_queries = [
        "习题",
        "练习题",
        "给我出几道练习题",
        "总练习题",
        "做练习"
    ]

    for query in test_queries:
        print(f"\n查询：{query}")
        print("-" * 40)

        # 不包含习题（默认）
        docs_no_exercise = await rag.search_similar(
            query, k=3,
            include_exercises=False,
            include_answers=False
        )
        print(f"  不包含习题：{len(docs_no_exercise)} 个结果")

        # 包含习题
        docs_with_exercise = await rag.search_similar(
            query, k=3,
            include_exercises=True,
            include_answers=True
        )
        print(f"  包含习题：{len(docs_with_exercise)} 个结果")

        if docs_with_exercise:
            doc = docs_with_exercise[0]
            cat = doc.metadata.get('file_category', '未知')
            cat_name = {'content': '正文', 'exercise': '习题', 'answer': '答案'}.get(cat, cat)
            print(f"  第一个结果：{cat_name} - {doc.metadata.get('chapter', '未知')}")
            print(f"  内容预览：{doc.page_content[:100].replace(chr(10), ' ')}...")

    # 4. 检查习题文件名列表
    print("\n\n【4】习题文件列表")
    print("-" * 60)

    import os
    import glob
    textbooks_dir = "./data/textbooks/advanced_math"

    if os.path.exists(textbooks_dir):
        md_files = glob.glob(os.path.join(textbooks_dir, "*.md"))
        exercise_files = [f for f in md_files if '习题' in f or '练习' in f]
        exercise_files.sort()

        print(f"找到 {len(exercise_files)} 个习题文件：")
        for f in exercise_files:
            filename = os.path.basename(f)
            print(f"  - {filename}")
    else:
        print(f"教材目录不存在：{textbooks_dir}")

    # 5. 直接查看习题文件内容
    if exercise_files:
        print("\n\n【5】习题文件内容示例")
        print("-" * 60)

        # 读取第一个习题文件
        sample_file = exercise_files[0]
        print(f"文件：{os.path.basename(sample_file)}")
        print(f"内容预览：")

        with open(sample_file, 'r', encoding='utf-8') as f:
            content = f.read()
            # 显示前500个字符
            preview = content[:500].replace('\n', ' ')
            print(preview)
            print(f"...（总共 {len(content)} 个字符）")

    print("\n" + "=" * 60)
    print("检查完成")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(check_exercise_content())
