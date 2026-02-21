"""
向量数据库迁移脚本 - 从单层索引迁移到三层索引

阶段2优化：层次化索引

L1: 章节级 (chunk_size=2500, overlap=200)
L2: 语义单元级 (chunk_size=1000, overlap=150)
L3: 精细片段级 (chunk_size=500, overlap=100)

使用方法:
    python migrate_to_hierarchical.py
"""

import asyncio
import sys
import os
import shutil
from datetime import datetime

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.rag_service import RAGService


def backup_vector_db():
    """备份现有向量数据库"""
    src_path = "./vector_db"
    if not os.path.exists(src_path):
        print("⚠️  现有向量数据库不存在，跳过备份")
        return None

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = f"./vector_db_backup_{timestamp}"

    try:
        shutil.copytree(src_path, backup_path)
        print(f"✅ 已备份现有向量数据库到: {backup_path}")
        return backup_path
    except Exception as e:
        print(f"❌ 备份失败: {str(e)}")
        return None


def clear_vector_dbs():
    """清理所有向量数据库"""
    paths = ["./vector_db", "./vector_db_l1", "./vector_db_l2"]

    for path in paths:
        if os.path.exists(path):
            try:
                shutil.rmtree(path)
                print(f"🗑️  已清理: {path}")
            except Exception as e:
                print(f"⚠️  清理失败 {path}: {str(e)}")


async def migrate_textbook(rag_service: RAGService, textbook_path: str, textbook_name: str) -> dict:
    """
    迁移单个教材

    Args:
        rag_service: RAG服务实例
        textbook_path: 教材路径
        textbook_name: 教材名称

    Returns:
        迁移结果
    """
    try:
        if not os.path.exists(textbook_path):
            return {
                "success": False,
                "message": f"教材路径不存在: {textbook_path}"
            }

        # 获取所有markdown文件
        import glob
        md_files = glob.glob(os.path.join(textbook_path, "*.md"))
        md_files.sort()

        if not md_files:
            return {
                "success": False,
                "message": f"没有找到markdown文件: {textbook_path}"
            }

        print(f"\n📚 开始处理教材: {textbook_name}")
        print(f"   找到 {len(md_files)} 个文件")

        results = {
            "success": True,
            "textbook": textbook_name,
            "files": [],
            "total_chunks_l1": 0,
            "total_chunks_l2": 0,
            "total_chunks_l3": 0,
            "total_chunks": 0
        }

        # 处理每个文件
        for md_file in md_files:
            filename = os.path.basename(md_file)
            chapter = filename.replace('.md', '')

            print(f"   处理: {filename}...", end=" ")

            try:
                # 使用新的三层索引构建方法
                result = await rag_service.build_hierarchical_index(
                    md_path=md_file,
                    textbook_name=textbook_name,
                    chapter=chapter
                )

                if result.get("success"):
                    details = result.get("details", {})
                    l1_chunks = details.get("L1", {}).get("chunks", 0)
                    l2_chunks = details.get("L2", {}).get("chunks", 0)
                    l3_chunks = details.get("L3", {}).get("chunks", 0)
                    total = l1_chunks + l2_chunks + l3_chunks

                    results["total_chunks_l1"] += l1_chunks
                    results["total_chunks_l2"] += l2_chunks
                    results["total_chunks_l3"] += l3_chunks
                    results["total_chunks"] += total

                    results["files"].append({
                        "filename": filename,
                        "success": True,
                        "chunks": total,
                        "l1": l1_chunks,
                        "l2": l2_chunks,
                        "l3": l3_chunks
                    })

                    print(f"✅ (L1:{l1_chunks}, L2:{l2_chunks}, L3:{l3_chunks}, 总:{total})")
                else:
                    print(f"❌ 失败: {result.get('message', '未知错误')}")
                    results["files"].append({
                        "filename": filename,
                        "success": False,
                        "error": result.get("message")
                    })

            except Exception as e:
                print(f"❌ 异常: {str(e)}")
                results["files"].append({
                    "filename": filename,
                    "success": False,
                    "error": str(e)
                })

        return results

    except Exception as e:
        return {
            "success": False,
            "message": f"迁移失败: {str(e)}"
        }


async def main():
    """主函数"""
    print("=" * 70)
    print("向量数据库迁移 - 单层索引 → 三层索引")
    print("=" * 70)

    # 步骤1: 备份现有数据库
    print("\n📦 步骤 1/4: 备份现有向量数据库")
    print("-" * 70)
    backup_path = backup_vector_db()

    # 步骤2: 清理现有数据库
    print("\n🗑️  步骤 2/4: 清理现有向量数据库")
    print("-" * 70)
    confirm = input("确认要清理现有向量数据库吗？(yes/no): ").strip().lower()
    if confirm not in ["yes", "y"]:
        print("❌ 用户取消操作")
        return

    clear_vector_dbs()

    # 步骤3: 初始化RAG服务
    print("\n🔧 步骤 3/4: 初始化RAG服务（创建三层索引）")
    print("-" * 70)
    rag_service = RAGService()
    print("✅ RAG服务初始化完成")

    # 步骤4: 迁移教材
    print("\n📚 步骤 4/4: 迁移教材到三层索引")
    print("-" * 70)

    # 配置教材路径
    textbooks = [
        {
            "path": "./data/textbooks/advanced_math",
            "name": "高等数学（下册）"
        }
    ]

    all_results = []
    for textbook in textbooks:
        result = await migrate_textbook(
            rag_service,
            textbook["path"],
            textbook["name"]
        )
        all_results.append(result)

    # 打印总结
    print("\n" + "=" * 70)
    print("📊 迁移完成总结")
    print("=" * 70)

    total_files = 0
    total_chunks_l1 = 0
    total_chunks_l2 = 0
    total_chunks_l3 = 0
    total_chunks = 0

    for result in all_results:
        if result.get("success"):
            files = [f for f in result.get("files", []) if f.get("success")]
            total_files += len(files)
            total_chunks_l1 += result.get("total_chunks_l1", 0)
            total_chunks_l2 += result.get("total_chunks_l2", 0)
            total_chunks_l3 += result.get("total_chunks_l3", 0)
            total_chunks += result.get("total_chunks", 0)

    print(f"\n✅ 成功处理文件: {total_files} 个")
    print(f"📊 索引统计:")
    print(f"   L1 (章节级):     {total_chunks_l1:,} 个块")
    print(f"   L2 (语义单元级): {total_chunks_l2:,} 个块")
    print(f"   L3 (精细片段级): {total_chunks_l3:,} 个块")
    print(f"   总计:            {total_chunks:,} 个块")

    if backup_path:
        print(f"\n💾 备份位置: {backup_path}")
        print("   如有问题，可以从备份恢复")

    print("\n✨ 迁移完成！现在可以使用混合检索功能了")

    # 可选：测试检索
    print("\n" + "-" * 70)
    test_query = input("是否测试混合检索功能？(yes/no): ").strip().lower()
    if test_query in ["yes", "y"]:
        print("\n🔍 测试混合检索")
        print("-" * 70)

        test_queries = [
            "多元函数微分学的主要内容是什么？",  # 概览性问题
            "什么是多元函数的极限？",  # 概念性问题
            "邻域的定义是什么？"  # 细节性问题
        ]

        for query in test_queries:
            print(f"\n查询: {query}")
            docs = await rag_service.hybrid_search(query, k=3)

            print(f"检索到 {len(docs)} 个结果:")
            for i, doc in enumerate(docs, 1):
                level = doc.metadata.get("level", "L3")
                content_type = doc.metadata.get("content_type", "unknown")
                preview = doc.page_content[:100].replace("\n", " ")
                print(f"  [{i}] [{level}] [{content_type}] {preview}...")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n⚠️  用户中断操作")
    except Exception as e:
        print(f"\n\n❌ 发生错误: {str(e)}")
        import traceback
        traceback.print_exc()
