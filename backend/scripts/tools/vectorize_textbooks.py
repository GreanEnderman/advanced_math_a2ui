"""
教材向量化脚本
使用三层层次化索引方案对高等数学教材进行向量化
"""
import asyncio
import os
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from app.services.rag_service import RAGService

# 设置控制台编码为 UTF-8
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')


async def vectorize_textbooks():
    """
    对教材目录下的所有 Markdown 文件进行向量化
    使用三层层次化索引方案
    """
    # 初始化 RAG 服务
    print("初始化 RAG 服务...")
    rag_service = RAGService()

    # 教材目录
    textbooks_dir = "./data/textbooks/advanced_math"

    if not os.path.exists(textbooks_dir):
        print(f"错误：教材目录不存在：{textbooks_dir}")
        return

    # 获取所有 Markdown 文件
    import glob
    md_files = glob.glob(os.path.join(textbooks_dir, "*.md"))
    md_files.sort()

    if not md_files:
        print(f"错误：在 {textbooks_dir} 中没有找到 Markdown 文件")
        return

    print(f"\n找到 {len(md_files)} 个 Markdown 文件")
    print("=" * 60)

    # 统计信息
    total_files = len(md_files)
    success_count = 0
    failed_count = 0
    total_chunks_l1 = 0
    total_chunks_l2 = 0
    total_chunks_l3 = 0

    # 处理每个文件
    for i, md_file in enumerate(md_files, 1):
        filename = os.path.basename(md_file)
        chapter = filename.replace('.md', '')

        print(f"\n[{i}/{total_files}] 处理：{filename}")
        print("-" * 60)

        try:
            # 方案1：检测文件类别
            from app.services.rag_service import detect_file_category
            file_category = detect_file_category(filename)
            category_name = {'content': '正文', 'exercise': '习题', 'answer': '答案'}.get(file_category, '未知')
            print(f"  文件类别: {category_name}")

            # 使用三层层次化索引进行向量化（方案1：传入文件类别）
            result = await rag_service.build_hierarchical_index(
                md_path=md_file,
                textbook_name="高等数学",
                chapter=chapter,
                file_category=file_category  # 方案1：传入文件类别
            )

            if result.get("success"):
                success_count += 1

                # 统计各层级的 chunk 数量
                details = result.get("details", {})
                total_chunks_l1 += details.get("L1", {}).get("chunks", 0)
                total_chunks_l2 += details.get("L2", {}).get("chunks", 0)
                total_chunks_l3 += details.get("L3", {}).get("chunks", 0)

                # 输出详细信息
                print(f"  [OK] 成功")
                for level in ["L1", "L2", "L3"]:
                    if level in details:
                        level_info = details[level]
                        if level_info.get("success"):
                            chunks = level_info.get("chunks", 0)
                            filtered = level_info.get("filtered", 0)
                            level_name = '章节级' if level == 'L1' else '语义单元级' if level == 'L2' else '精细片段级'
                            print(f"    {level}（{level_name}）：{chunks} 个文本块（过滤 {filtered} 个）")
                        else:
                            print(f"    [X] {level} 失败：{level_info.get('error', '未知错误')}")

            else:
                failed_count += 1
                print(f"  [X] 失败：{result.get('message', '未知错误')}")

        except Exception as e:
            failed_count += 1
            print(f"  [X] 异常：{str(e)}")
            import traceback
            traceback.print_exc()

    # 输出总结
    print("\n" + "=" * 60)
    print("向量化完成！")
    print("=" * 60)
    print(f"总文件数：{total_files}")
    print(f"成功：{success_count}")
    print(f"失败：{failed_count}")
    print(f"\n各层级文本块统计：")
    print(f"  L1（章节级）：{total_chunks_l1} 个")
    print(f"  L2（语义单元级）：{total_chunks_l2} 个")
    print(f"  L3（精细片段级）：{total_chunks_l3} 个")
    print(f"  总计：{total_chunks_l1 + total_chunks_l2 + total_chunks_l3} 个")
    print(f"\n向量数据库位置：")
    print(f"  L1：{os.path.join(os.path.dirname('./vector_db'), 'vector_db_l1')}")
    print(f"  L2：{os.path.join(os.path.dirname('./vector_db'), 'vector_db_l2')}")
    print(f"  L3：{'./vector_db'}")


if __name__ == "__main__":
    print("=" * 60)
    print("高等数学教材向量化工具")
    print("三层层次化索引方案")
    print("=" * 60)
    asyncio.run(vectorize_textbooks())
