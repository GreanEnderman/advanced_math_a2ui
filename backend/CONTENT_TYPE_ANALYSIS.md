# 习题与正文区分方案对比分析

## 方案1：文件名区分

### ✅ 优点

| 维度 | 说明 |
|------|------|
| **准确性高** | 根据文件命名模式（`*习题*.md`, `*答案*.md`）区分，误判率极低 |
| **实现简单** | 只需在加载文件时添加一个判断 |
| **性能好** | 不需要在内容处理时额外检测 |
| **易于维护** | 规则清晰，容易理解和修改 |
| **支持批量处理** | 可以一次性标记整个文件的类型 |

### ❌ 缺点

| 维度 | 说明 |
|------|------|
| **依赖文件命名** | 如果文件命名不规范会失效 |
| **粒度较粗** | 整个文件标记为同一类型，无法处理文件内混合内容 |
| **不够灵活** | 如果正文文件中也包含练习题，无法区分 |

### 📝 实现示例

```python
def detect_file_type(filename: str) -> str:
    """根据文件名检测文件类型"""
    exercise_keywords = ['习题', '答案', '练习', '练习题', 'exercise', 'answer']
    if any(kw in filename for kw in exercise_keywords):
        return 'exercise_file'
    return 'content_file'

# 在向量化时使用
for md_file in md_files:
    filename = os.path.basename(md_file)
    file_type = detect_file_type(filename)

    # 添加到元数据
    metadata["file_type"] = file_type
```

---

## 方案2：增强内容识别

### ✅ 优点

| 维度 | 说明 |
|------|------|
| **粒度细** | 可以精确到每个文本块 |
| **灵活性强** | 能够处理文件内混合内容的情况 |
| **智能化** | 基于内容语义判断，更接近人类理解 |
| **适应性好** | 不依赖文件命名规则 |

### ❌ 缺点

| 维度 | 说明 |
|------|------|
| **实现复杂** | 需要设计更复杂的规则或模型 |
| **准确率波动** | 规则设计不当容易误判 |
| **性能开销** | 每个文本块都需要检测 |
| **维护困难** | 规则增多后难以维护和调试 |

### 📝 实现示例

```python
def detect_content_type_v2(text: str, context: dict = None) -> str:
    """
    增强版内容类型检测

    Args:
        text: 文本内容
        context: 上下文信息（如文件类型、前后内容等）
    """
    text = text.strip()
    context = context or {}

    # 1. 优先使用文件类型信息
    if context.get('file_type') == 'exercise_file':
        # 即使在习题文件中，也要排除解析部分
        if text.startswith("解析") or text.startswith("答案解析"):
            return 'answer_explanation'
        return 'exercise'

    # 2. 在正文中，避免误判编号内容为习题
    if re.match(r'^定义\s*\d+', text):
        return "definition"
    if re.match(r'^定理\s*\d+', text) or re.match(r'^引理\s*\d+', text):
        return "theorem"
    if re.match(r'^例\s*\d+', text):
        return "example"
    if text.startswith("证明") or text.startswith("证："):
        return "proof"

    # 3. 检测明确的习题标识
    if "练习" in text[:50] or "习题" in text[:50]:
        return "exercise"

    # 4. 检测题目特征（需要排除定义定理的编号）
    # 如果以"1. "开头，但前面没有"定义"、"定理"等词
    if re.match(r'^\d+\.', text):
        # 检查前文是否有定义/定理的上下文
        if context.get('prev_content_type') in ['definition', 'theorem']:
            return 'general'  # 可能是定义的延续
        return "exercise"

    return "general"
```

---

## 方案3：元数据过滤检索

### ✅ 优点

| 维度 | 说明 |
|------|------|
| **无需重新向量化** | 可以在现有数据库基础上使用 |
| **灵活性最高** | 用户可以根据需要动态过滤 |
| **不影响存储** | 不改变原有数据结构 |
| **易于扩展** | 可以组合多个过滤条件 |
| **用户体验好** | 让用户决定是否包含习题 |

### ❌ 缺点

| 维度 | 说明 |
|------|------|
| **依赖现有标记** | 如果内容类型标记不准确，过滤效果差 |
| **不解决根本问题** | 只是治标不治本 |
| **需要API支持** | 需要在检索API中暴露过滤选项 |

### 📝 实现示例

```python
async def search_similar(
    self,
    query: str,
    k: int = 3,
    include_exercises: bool = True,
    include_answers: bool = True
) -> List[Document]:
    """
    带过滤选项的相似度搜索

    Args:
        query: 查询文本
        k: 返回结果数量
        include_exercises: 是否包含习题
        include_answers: 是否包含答案解析
    """
    # 构建过滤条件
    where = {"$and": []}

    if not include_exercises:
        where["$and"].append({"content_type": {"$ne": "exercise"}})

    if not include_answers:
        where["$and"].append({"content_type": {"$ne": "answer_explanation"}})

    # 执行搜索
    if where["$and"]:
        results = self.vector_store_l3.similarity_search(
            query,
            k=k,
            filter=where if where["$and"] else None
        )
    else:
        results = self.vector_store_l3.similarity_search(query, k=k)

    return results
```

---

## 📊 综合对比

| 维度 | 方案1：文件名区分 | 方案2：增强内容识别 | 方案3：元数据过滤 |
|------|------------------|---------------------|------------------|
| **准确性** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| **实现难度** | ⭐ 简单 | ⭐⭐⭐⭐ 复杂 | ⭐⭐ 中等 |
| **性能** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| **灵活性** | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **维护成本** | ⭐ 低 | ⭐⭐⭐⭐ 高 | ⭐⭐ 中等 |
| **需要重新向量化** | ✅ 是 | ✅ 是 | ❌ 否 |
| **用户体验** | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

---

## 🎯 推荐方案

### **组合方案：方案1 + 方案3**（最优）

**实施步骤：**

1. **第一步：实现方案1（文件名区分）**
   - 在向量化时标记文件类型
   - 需要重新向量化（一次性成本）

2. **第二步：实现方案3（元数据过滤）**
   - 在检索API中暴露过滤选项
   - 无需重新向量化

3. **可选：方案2的部分功能**
   - 仅针对特殊场景实现精细化识别
   - 如区分"习题题目"和"答案解析"

**优点：**
- ✅ 结合了方案1的准确性和方案3的灵活性
- ✅ 实现难度适中
- ✅ 用户可以根据需要选择是否包含习题
- ✅ 为未来扩展留下空间

---

## 🚀 具体实施建议

### 短期（立即实施）

```python
# 1. 添加文件类型检测
def detect_file_category(filename: str) -> str:
    """文件分为三大类"""
    if '习题' in filename or '练习' in filename:
        return 'exercise'
    if '答案' in filename:
        return 'answer'
    return 'content'

# 2. 在向量化时标记
metadata["file_category"] = detect_file_category(filename)

# 3. 在API中添加过滤参数
@app.get("/chat")
async def chat(
    query: str,
    include_exercises: bool = False,  # 默认不检索习题
    include_answers: bool = False     # 默认不检索答案
):
    ...
```

### 中期（优化体验）

- 在前端添加复选框让用户选择是否包含习题/答案
- 添加"练习模式"，专门检索习题并过滤答案

### 长期（智能化）

- 使用LLM辅助判断内容类型
- 实现更细粒度的内容分类（如公式、图表、代码等）

---

## 📋 总结

| 场景 | 推荐方案 |
|------|----------|
| **快速见效** | 方案3（元数据过滤） |
| **长期可靠** | 方案1（文件名区分） |
| **最佳体验** | 方案1 + 方案3 组合 |
| **精细化管理** | 方案2（增强内容识别） |

**我的建议：先实施方案1+方案3的组合，根据实际效果再考虑是否需要方案2。**
