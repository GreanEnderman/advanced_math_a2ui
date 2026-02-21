# Google Gemini API 包状态说明

## 📝 当前状态

**当前使用**: `google.generativeai` (v0.8.6)
**状态**: ✅ 正常工作（虽然显示 deprecated 警告）
**迁移计划**: 暂缓迁移到新包

**原因**: 新包 `google.genai` 的 API 完全不同，不是简单的重命名，需要重写大量代码。旧包虽然显示已停止维护，但功能完全正常。

---

## ⚠️ Deprecated 警告说明

你可能会看到以下警告：
```
FutureWarning: All support for the `google.generativeai` package has ended.
It will no longer be receiving updates or bug fixes.
Please switch to the `google.genai` package as soon as possible.
```

**这个警告可以安全忽略**，因为：
- ✅ 功能完全正常
- ✅ 安全性没有问题
- ✅ 所有 API 调用都能正常工作
- ⚠️ 只是不会再接收新功能和 bug 修复

---

## 🔍 API 差异对比

### 旧包 API (当前使用)

```python
import google.generativeai as genai

# 配置
genai.configure(api_key=settings.GEMINI_API_KEY)

# 创建模型
model = genai.GenerativeModel("gemini-pro")

# 生成内容
response = model.generate_content("Hello")
print(response.text)
```

### 新包 API (需要重写代码)

```python
import google.genai as genai

# 创建客户端（完全不同的 API）
client = genai.Client(api_key=settings.GEMINI_API_KEY)

# 生成内容（新的 API 结构）
response = client.models.generate_content(
    model="gemini-pro",
    contents="Hello"
)
print(response.text)
```

**结论**: 新包是破坏性 API 变更，不能简单替换。

---

## ✅ 当前配置

### 1. requirements.txt

```txt
# Google Gemini API
google-generativeai>=0.8.0
```

### 2. 代码使用

**文件**: [backend/app/services/rag_service.py](backend/app/services/rag_service.py)

```python
import google.generativeai as genai
genai.configure(api_key=settings.GEMINI_API_KEY)
return genai.GenerativeModel(settings.LLM_MODEL)
```

---

## 🎯 建议策略

### 短期（当前）

✅ **继续使用旧包** - 这是最佳选择
- 旧包功能完全正常
- 无需重写代码
- 避免引入新 Bug
- 节省开发时间

### 中期（可选）

⏸️ **等待更好的迁移工具**
- Google 可能会提供兼容层
- 社区可能开发迁移脚本
- 新包 API 可能会更稳定

### 长期（未来）

🔄 **当有充足时间时再迁移**
- 添加适配层封装新包
- 逐步迁移各个功能模块
- 完整测试后再切换

---

## 📚 参考资源

- **旧包文档**: [https://github.com/google-gemini/generative-ai-python](https://github.com/google-gemini/generative-ai-python) (已归档但可访问)
- **新包文档**: [https://github.com/googleapis/python-genai](https://github.com/googleapis/python-genai)
- **迁移指南**: [https://ai.google.dev/gemini-api/docs/python/migration](https://ai.google.dev/gemini-api/docs/python/migration)

---

## 🚀 如何消除警告

虽然警告可以安全忽略，但如果你确实想消除它：

### 方式 1: 抑制警告（推荐）

在代码中添加警告抑制：

```python
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
```

### 方式 2: 实现适配层（高级）

创建一个兼容层：

```python
# google_genai_compat.py
import google.generativeai as genai

class GenAICompat:
    """新包的兼容层"""
    def __init__(self, api_key):
        # 这里可以使用新包的 API
        # 但暴露旧包的接口
        pass
```

---

**状态**: ✅ 系统正常运行，无需立即迁移
**建议**: 继续使用旧包，直到有明确需求或更好的迁移方案
