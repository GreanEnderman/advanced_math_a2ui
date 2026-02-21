"""
检查向量数据库中的所有章节
"""
import asyncio
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.rag_service import rag_service

async def check_all_chapters():
    """检查数据库中所有章节的分布"""
    print("=" * 60)
    print("检查向量数据库中的章节分布")
    print("=" * 60)

    # 测试查询，收集所有章节
    test_queries = [
        "第八章",
        "第九章",
        "第十章",
        "第十一章",
        "第十二章",
        "第十三章",
        "多元函数",
        "重积分",
        "曲线积分",
        "无穷级数",
        "微分方程",
        "差分方程"
    ]

    all_chapters = set()
    chapter_samples = {}

    print("\n检索各个章节...")
    for query in test_queries:
        docs = await rag_service.search_similar(query, k=5)
        for doc in docs:
            chapter = doc.metadata.get('chapter', '未知章节')
            all_chapters.add(chapter)

            # 保存每个章节的示例
            if chapter not in chapter_samples and chapter != '未知章节':
                chapter_samples[chapter] = doc.page_content[:100].replace('\n', ' ')

    # 显示所有找到的章节
    print(f"\n找到 {len(all_chapters)} 个不同的章节:")
    sorted_chapters = sorted(all_chapters)
    for i, chapter in enumerate(sorted_chapters, 1):
        if chapter in chapter_samples:
            preview = chapter_samples[chapter]
            print(f"  [{i:02d}] {chapter}")
            print(f"      {preview}...")
        else:
            print(f"  [{i:02d}] {chapter} (未知章节)")

    # 检查是否有缺失
    expected_files = [
        "00_前言",
        "01_第8章 多元函数微分学及其应用",
        "02_第8章总练习题",
        "03_第9章 重 积 分",
        "04_第9章总练习题",
        "05_第10章 曲线积分和曲面积分",
        "06_第10章总练习题",
        "07_第11章 无穷级数",
        "08_第11章总练习题",
        "09_第12章 微分方程",
        "10_第12章总练习题",
        "11_第13章 差分方程",
        "12_第8章",
        "13_第8章总练习题",
        "14_第9章",
        "15_第9章总练习题",
        "16_第10章",
        "17_第10章总练习题",
        "18_第11章",
        "19_第11章总练习题",
        "20_第12章",
        "21_第12章总练习题",
        "22_第13章"
    ]

    print(f"\n预期有 {len(expected_files)} 个章节文件")
    print(f"实际找到 {len(all_chapters)} 个章节")

    missing = set(expected_files) - all_chapters
    if missing:
        print(f"\n缺失的章节 ({len(missing)} 个):")
        for f in sorted(missing):
            print(f"  - {f}")
    else:
        print(f"\n所有章节都已加载！")

    print("\n" + "=" * 60)

if __name__ == "__main__":
    asyncio.run(check_all_chapters())
