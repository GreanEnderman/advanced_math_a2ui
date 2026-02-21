# Backend 维护脚本

## 核心脚本说明

### 1️⃣ clear_and_reload.py
**用途**：清除向量数据库并重新加载所有教材
**场景**：教材内容更新后，完全重建向量数据库
**运行**：`python clear_and_reload.py`

### 2️⃣ reload_textbook.py
**用途**：快速重新加载教材（追加模式）
**场景**：添加新章节或更新内容
**运行**：`python reload_textbook.py`

### 3️⃣ reset_and_reload_clean.py
**用途**：带验证的完整重置和重载
**场景**：需要详细的加载报告和质量验证
**运行**：`python reset_and_reload_clean.py`

### 🔧 check_all_chapters.py
**用途**：检查向量数据库中的章节分布
**场景**：验证所有章节是否正确加载
**运行**：`python check_all_chapters.py`

### 🔧 debug_chapters.py
**用途**：调试每个文件的加载情况
**场景**：排查为什么某些文件没有被加载
**运行**：`python debug_chapters.py`

---

## 常用操作

### 日常更新
```bash
python reload_textbook.py
```

### 完全重建
```bash
python clear_and_reload.py
```

### 验证加载
```bash
python check_all_chapters.py
```

### 调试问题
```bash
python debug_chapters.py
```

---

## 教材目录

教材文件位于：`backend/data/textbooks/advanced_math/`

当前包含 23 个章节文件：
- 00_前言.md
- 01_第8章 多元函数微分学及其应用.md
- 02-22: 各章节内容及练习题

---

## 向量数据库

数据库位置：`backend/vector_db/chroma.sqlite3`

当前状态：
- 总文件数：23 个
- 有效文本块：1313 个
- 过滤无效块：64 个
