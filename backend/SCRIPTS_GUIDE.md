# Backend 脚本文件说明

## 📁 脚本分类

### ✅ **必要脚本**（建议保留）

#### 1. **clear_and_reload.py** ⭐⭐⭐⭐⭐
- **用途**：清除向量数据库并重新加载所有教材
- **何时使用**：教材内容更新后，需要完全重建向量数据库
- **推荐度**：⭐⭐⭐⭐⭐ 高度推荐
- **保留建议**：✅ **必须保留** - 这是最重要的维护脚本

#### 2. **reload_textbook.py** ⭐⭐⭐⭐
- **用途**：快速重新加载教材（追加模式）
- **何时使用**：添加新章节或更新内容时
- **推荐度**：⭐⭐⭐⭐ 推荐
- **保留建议**：✅ **建议保留** - 日常更新使用

#### 3. **reset_and_reload_clean.py** ⭐⭐⭐⭐
- **用途**：带验证的重置和重新加载
- **何时使用**：需要验证加载质量时
- **推荐度**：⭐⭐⭐⭐ 推荐
- **保留建议**：✅ **建议保留** - 提供详细的加载报告

---

### 🔧 **调试脚本**（可选择性保留）

#### 4. **check_all_chapters.py** ⭐⭐⭐
- **用途**：检查向量数据库中包含哪些章节
- **何时使用**：验证所有章节是否正确加载
- **推荐度**：⭐⭐⭐ 一般
- **保留建议**：🤔 **可选** - 调试问题时有用

#### 5. **debug_chapters.py** ⭐⭐⭐
- **用途**：调试每个文件的加载情况
- **何时使用**：排查为什么某些文件没有被加载
- **推荐度**：⭐⭐⭐ 一般
- **保留建议**：🤔 **可选** - 调试工具

#### 6. **test_db_chapters.py** ⭐⭐
- **用途**：测试向量数据库的章节检索功能
- **何时使用**：验证检索功能是否正常
- **推荐度**：⭐⭐ 较低
- **保留建议**：❌ **可删除** - 功能已被 check_all_chapters.py 替代

---

### ❌ **临时测试脚本**（建议删除）

#### 7-14. 以下脚本都是临时测试文件
- `test_db.py` - 早期数据库测试
- `test_specific_chapters.py` - 特定章节测试
- `comprehensive_test.py` - 全面测试
- `check_chroma.py` - Chroma 测试
- `check_db_content.py` - 数据库内容检查
- `check_vector_content.py` - 向量内容检查
- `start_and_load.py` - 旧版本启动脚本
- `reload_all_chapters.py` - 被 clear_and_reload.py 替代

**保留建议**：❌ **建议删除** - 这些都是临时调试脚本

---

## 🗂️ 推荐的文件组织

### 方案 1：最小化（推荐）
```
backend/
├── clear_and_reload.py          # 主维护脚本
├── reload_textbook.py            # 快速更新脚本
└── reset_and_reload_clean.py     # 带验证的完整重载
```

### 方案 2：保留调试工具
```
backend/
├── clear_and_reload.py          # 主维护脚本
├── reload_textbook.py            # 快速更新
├── reset_and_reload_clean.py     # 完整重载
└── utils/                        # 创建工具目录
    ├── check_all_chapters.py     # 调试工具
    └── debug_chapters.py         # 调试工具
```

---

## 📋 清理命令

### 删除所有临时测试脚本
```bash
cd backend
rm test_db.py test_specific_chapters.py comprehensive_test.py
rm check_chroma.py check_db_content.py check_vector_content.py
rm start_and_load.py reload_all_chapters.py test_db_chapters.py
```

### 创建 utils 目录并移动调试脚本
```bash
mkdir -p utils
mv check_all_chapters.py debug_chapters.py utils/
```

---

## 💡 总结

| 脚本名称 | 保留 | 原因 |
|---------|------|------|
| `clear_and_reload.py` | ✅ 必须保留 | 主要维护工具 |
| `reload_textbook.py` | ✅ 建议保留 | 日常更新使用 |
| `reset_and_reload_clean.py` | ✅ 建议保留 | 提供详细报告 |
| `check_all_chapters.py` | 🤔 可选 | 调试工具 |
| `debug_chapters.py` | 🤔 可选 | 调试工具 |
| 其他 9 个脚本 | ❌ 建议删除 | 临时测试文件 |

**最终建议**：保留 3-5 个核心脚本，删除其余临时测试文件。
