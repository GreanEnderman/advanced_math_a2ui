"""
重置并重新加载教材（带过滤）
"""
import os
import sys
import shutil
import asyncio

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def reset_vector_db():
    """删除向量数据库"""
    db_path = "./vector_db"

    if os.path.exists(db_path):
        try:
            shutil.rmtree(db_path)
            print("[OK] 向量数据库已删除")
            return True
        except PermissionError:
            print("[错误] 无法删除向量数据库")
            print("请先关闭后端服务，然后运行此脚本")
            return False
        except Exception as e:
            print(f"[错误] 删除失败: {e}")
            return False
    else:
        print("[提示] 向量数据库不存在，将创建新的")
        return True

async def reload_with_filtering():
    """重新加载教材（带内容过滤）"""
    from app.services.rag_service import rag_service

    textbook_dir = './data/textbooks/advanced_math'
    textbook_name = '高等数学（下册）'

    if not os.path.exists(textbook_dir):
        print(f"[错误] 教材目录不存在: {textbook_dir}")
        return False

    print(f"\n[加载] 正在加载教材: {textbook_name}")
    print(f"[提示] 教材目录: {textbook_dir}")
    print("[提示] 这可能需要几分钟，请耐心等待...\n")

    result = await rag_service.load_markdown_directory(textbook_dir, textbook_name)

    if result["success"]:
        print(f"[成功] 加载完成!")
        print(f"  - 加载文件数: {result['files_count']} 个")
        print(f"  - 有效文本块: {result['chunks']} 个")
        if 'filtered' in result:
            print(f"  - 过滤无效块: {result['filtered']} 个")

        # 显示每个文件的加载情况
        if result.get("loaded_files"):
            print(f"\n[详情] 各章节加载情况:")
            for file_info in result["loaded_files"]:
                print(f"  - {file_info['filename']}: {file_info['chunks']} 个文本块")

        if result.get("failed_files"):
            print(f"\n[警告] 以下文件加载失败:")
            for failed in result["failed_files"]:
                print(f"  - {failed['filename']}: {failed['error']}")

        # 测试检索
        print("\n[测试] 检索功能验证:")
        test_queries = [
            ("极限", "数学概念"),
            ("微分", "数学概念"),
            ("积分", "数学概念")
        ]

        all_ok = True
        for query, category in test_queries:
            docs = await rag_service.search_similar(query, k=2)
            if len(docs) > 0:
                # 检查内容质量
                valid_count = 0
                for doc in docs:
                    content = doc.page_content.strip()
                    if len(content) > 30 and not content.startswith("![image]"):
                        valid_count += 1

                status = "OK" if valid_count > 0 else "FAIL"
                chapter = docs[0].metadata.get('chapter', '未知章节') if docs else '未知'
                print(f"  [{status}] '{query}': {len(docs)} 条结果, {valid_count} 条有效 (来自: {chapter})")
                if valid_count == 0:
                    all_ok = False
            else:
                print(f"  [FAIL] '{query}': 未找到结果")
                all_ok = False

        return all_ok
    else:
        print(f"[失败] {result['message']}")
        return False

async def main():
    print("="*60)
    print("AhaTutor - 重置并重新加载教材")
    print("="*60)
    print()

    # 步骤1: 重置向量数据库
    print("[步骤 1/2] 重置向量数据库")
    if not reset_vector_db():
        return

    # 步骤2: 重新加载
    print("\n[步骤 2/2] 重新加载教材（带内容过滤）")
    success = await reload_with_filtering()

    if success:
        print("\n" + "="*60)
        print("[完成] 重置成功!")
        print("="*60)
        print("\n现在可以启动后端服务了:")
        print("  python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000")
    else:
        print("\n" + "="*60)
        print("[失败] 重置失败，请检查错误信息")
        print("="*60)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n[取消] 操作已取消")
