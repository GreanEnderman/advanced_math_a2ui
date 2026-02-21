"""
验证向量数据库
"""
import os
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from app.services.rag_service import RAGService


async def verify_vector_database():
    """验证向量数据库"""
    print("=" * 60)
    print("向量数据库验证")
    print("=" * 60)

    # 初始化 RAG 服务
    rag_service = RAGService()

    # 检查各层级的向量数据库
    db_paths = {
        "L1（章节级）": rag_service.vector_store_l1._persist_directory,
        "L2（语义单元级）": rag_service.vector_store_l2._persist_directory,
        "L3（精细片段级）": rag_service.vector_store_l3._persist_directory
    }

    total_chunks = 0

    for level_name, db_path in db_paths.items():
        print(f"\n{level_name}")
        print("-" * 60)
        print(f"路径: {db_path}")

        if os.path.exists(db_path):
            # 获取集合信息
            vector_store = {
                "L1（章节级）": rag_service.vector_store_l1,
                "L2（语义单元级）": rag_service.vector_store_l2,
                "L3（精细片段级）": rag_service.vector_store_l3
            }[level_name]

            try:
                # 获取文档数量
                collection = vector_store._collection
                count = collection.count()
                total_chunks += count
                print(f"状态: 存在")
                print(f"文档数量: {count}")

                # 获取一些示例文档
                if count > 0:
                    results = collection.get(limit=3, include=['metadatas', 'documents'])
                    print(f"\n示例文档:")
                    for i, (doc, metadata) in enumerate(zip(results['documents'], results['metadatas']), 1):
                        print(f"  [{i}] {metadata.get('chapter', '未知章节')}")
                        print(f"      层级: {metadata.get('level', 'N/A')}")
                        print(f"      内容类型: {metadata.get('content_type', 'N/A')}")
                        print(f"      有公式: {metadata.get('has_formula', False)}")
                        preview = doc[:100].replace('\n', ' ')
                        print(f"      预览: {preview}...")
            except Exception as e:
                print(f"状态: 错误 - {str(e)}")
        else:
            print(f"状态: 不存在")

    print("\n" + "=" * 60)
    print("总结")
    print("=" * 60)
    print(f"总文本块数: {total_chunks}")
    print(f"L1（章节级）: {rag_service.vector_store_l1._collection.count()} 个")
    print(f"L2（语义单元级）: {rag_service.vector_store_l2._collection.count()} 个")
    print(f"L3（精细片段级）: {rag_service.vector_store_l3._collection.count()} 个")

    # 测试检索功能
    print("\n" + "=" * 60)
    print("测试检索功能")
    print("=" * 60)

    test_queries = [
        "什么是极限",
        "导数的计算方法",
        "定积分的应用"
    ]

    for query in test_queries:
        print(f"\n查询: {query}")
        print("-" * 60)

        # 传统检索（仅 L3）
        docs_traditional = rag_service.vector_store_l3.similarity_search(query, k=2)
        print(f"传统检索 (L3): {len(docs_traditional)} 个结果")
        if docs_traditional:
            doc = docs_traditional[0]
            print(f"  第一个结果: {doc.metadata.get('chapter', '未知')}")

        # 混合检索
        docs_hybrid = await rag_service.hybrid_search(query, k=2)
        print(f"混合检索: {len(docs_hybrid)} 个结果")

        if docs_hybrid:
            print(f"第一个结果来源:")
            doc = docs_hybrid[0]
            print(f"  章节: {doc.metadata.get('chapter', '未知')}")
            print(f"  层级: {doc.metadata.get('level', 'N/A')}")
            print(f"  内容类型: {doc.metadata.get('content_type', 'N/A')}")


if __name__ == "__main__":
    asyncio.run(verify_vector_database())
