import re
import os

# --- 你只需要修改这里 ---
INPUT_FILENAME = 'advanced_math1.md'        # 你的大文件名
OUTPUT_FOLDER = '../backend/data/textbooks/advanced_math' # 存放结果的文件夹名
# -----------------------

def split_markdown_by_chapters(input_file, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    if not os.path.exists(input_file):
        print(f"错误：找不到文件 {input_file}，请检查文件名是否正确。")
        return

    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # 匹配标题的规则：匹配以 # 开头，且包含“第xx章”、“第xx节”或“Chapter”的行
    chapter_pattern = r'^(#\s+(?:第[一二三四五六七八九十百\d]+[章节]|Chapter\s+\d+).*)$'
    parts = re.split(chapter_pattern, content, flags=re.MULTILINE)

    if parts[0].strip():
        with open(os.path.join(output_dir, '00_前言.md'), 'w', encoding='utf-8') as f:
            f.write(parts[0].strip())

    count = 0
    for i in range(1, len(parts), 2):
        title = parts[i].strip()
        body = parts[i+1].strip()
        safe_title = re.sub(r'[\\/:*?"<>|]', '_', title.replace('#', '').strip())
        file_name = f"{i//2 + 1:02d}_{safe_title}.md"
        with open(os.path.join(output_dir, file_name), 'w', encoding='utf-8') as f:
            f.write(title + "\n\n" + body)
        print(f"成功导出: {file_name}")
        count += 1
    print(f"\n处理完成！共生成 {count} 个章节文件。")

if __name__ == "__main__":
    split_markdown_by_chapters(INPUT_FILENAME, OUTPUT_FOLDER)