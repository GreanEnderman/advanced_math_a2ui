"""
检查数据库中的内容类型分布
"""
from app.services.rag_service import RAGService

rag_service = RAGService()

# 检查L3数据库（包含最多的文档）
collection = rag_service.vector_store_l3._collection

# 获取所有文档的元数据（分批获取以避免内存问题）
batch_size = 1000
offset = 0
content_types = {}

while True:
    batch = collection.get(limit=batch_size, offset=offset, include=['metadatas'])
    if not batch['metadatas']:
        break

    for metadata in batch['metadatas']:
        content_type = metadata.get('content_type', 'unknown')
        content_types[content_type] = content_types.get(content_type, 0) + 1

    offset += batch_size
    print(f"已处理 {offset} 条文档...")

    if len(batch['metadatas']) < batch_size:
        break

print("\n" + "=" * 60)
print("内容类型统计")
print("=" * 60)
total = sum(content_types.values())
for content_type, count in sorted(content_types.items(), key=lambda x: -x[1]):
    percentage = (count / total) * 100
    print(f"{content_type}: {count} ({percentage:.1f}%)")

print(f"\n总计: {total} 个文档")
