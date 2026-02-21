"""
快速检查向量化状态
"""
import sys
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import chromadb

print("=" * 60)
print("向量化状态检查")
print("=" * 60)

try:
    # 检查L3数据库（精细片段级）
    client = chromadb.PersistentClient(path="./vector_db")
    collection = client.get_collection("langchain")
    count_l3 = collection.count()

    # 检查L1数据库（章节级）
    client_l1 = chromadb.PersistentClient(path="./vector_db_l1")
    collection_l1 = client_l1.get_collection("chroma_l1")
    count_l1 = collection_l1.count()

    # 检查L2数据库（语义单元级）
    client_l2 = chromadb.PersistentClient(path="./vector_db_l2")
    collection_l2 = client_l2.get_collection("chroma_l2")
    count_l2 = collection_l2.count()

    total = count_l1 + count_l2 + count_l3

    print(f"\n数据库状态：")
    print(f"  L1（章节级）：{count_l1} 个文档")
    print(f"  L2（语义单元级）：{count_l2} 个文档")
    print(f"  L3（精细片段级）：{count_l3} 个文档")
    print(f"  总计：{total} 个文档")

    # 检查是否有file_category元数据
    sample = collection.get(limit=1, include=['metadatas'])
    if sample['metadatas']:
        meta = sample['metadatas'][0]
        print(f"\n元数据示例：")
        print(f"  文件类别：{meta.get('file_category', '未设置')}")
        print(f"  内容类型：{meta.get('content_type', '未设置')}")
        print(f"  章节：{meta.get('chapter', '未知')}")

    # 检查文件类别分布
    print(f"\n文件类别分布：")
    categories = ['content', 'exercise', 'answer']
    for cat in categories:
        results = collection.get(
            where={"file_category": cat},
            limit=1,
            include=['metadatas']
        )
        if results['metadatas']:
            count = len(collection.get(where={"file_category": cat})['ids'])
            cat_name = {'content': '正文', 'exercise': '习题', 'answer': '答案'}.get(cat, cat)
            print(f"  {cat_name}（{cat}）：{count} 个文档")
        else:
            cat_name = {'content': '正文', 'exercise': '习题', 'answer': '答案'}.get(cat, cat)
            print(f"  {cat_name}（{cat}）：0 个文档")

    print("\n" + "=" * 60)
    if total > 10000:
        print("✅ 向量化已完成！")
    elif total > 0:
        print(f"⏳ 向量化进行中...（已完成 {total}/10800）")
    else:
        print("❌ 向量化尚未开始")
    print("=" * 60)

except Exception as e:
    print(f"❌ 错误：{str(e)}")
    print("\n可能的原因：")
    print("1. 向量化尚未完成")
    print("2. 数据库文件损坏")
    print("3. 正在被其他进程占用")
