"""
重新加载教材到向量数据库
"""
import asyncio
import sys
import os

# 添加路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.rag_service import rag_service

async def reload():
    # 获取教材目录
    textbook_dir = './data/textbooks/advanced_math'
    textbook_name = '高等数学（下册）'

    print(f"正在加载教材: {textbook_name}")
    print(f"教材目录: {textbook_dir}")
    print("-" * 50)

    result = await rag_service.load_markdown_directory(textbook_dir, textbook_name)

    print("-" * 50)
    if result["success"]:
        print(f"[OK] {result['message']}")
        print(f"\n加载详情:")
        for file_info in result.get("loaded_files", []):
            print(f"  - {file_info['filename']}: {file_info['chunks']} 个文本块")

        if result.get("failed_files"):
            print(f"\n[ERROR] 以下文件加载失败:")
            for failed in result["failed_files"]:
                print(f"  - {failed['filename']}: {failed['error']}")
    else:
        print(f"[ERROR] 加载失败: {result['message']}")

    # 测试检索
    print("\n" + "=" * 50)
    print("测试检索功能:")
    test_query = "什么是极限"
    docs = await rag_service.search_similar(test_query, k=3)
    print(f"查询: '{test_query}'")
    print(f"找到 {len(docs)} 条结果")

    for i, doc in enumerate(docs):
        preview = doc.page_content[:100].replace('\n', ' ')
        chapter = doc.metadata.get('chapter', '未知章节')
        print(f"  [{i+1}] [{chapter}] {preview}...")

if __name__ == "__main__":
    asyncio.run(reload())
