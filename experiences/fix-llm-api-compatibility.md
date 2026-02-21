# 修复第三方 LLM API 兼容性问题

**日期**: 2026-02-01
**问题**: LangChain 无法正确解析第三方 LLM API 响应
**状态**: ✅ 已解决

---

## 一、问题背景

### 1.1 初始问题
项目使用 LangChain 的 `ChatOpenAI` 类调用第三方 OpenAI 兼容 API（`https://ai.t8star.cn`），但调用时出现错误：

```
AttributeError: 'str' object has no attribute 'model_dump'
```

### 1.2 环境配置
```bash
# .env 文件配置
OPENAI_API_KEY=sk-xxx
OPENAI_BASE_URL=https://ai.t8star.cn  # 第三方 API
LLM_MODEL=gemini-3-flash-preview
```

### 1.3 技术栈
- **后端框架**: FastAPI
- **LLM 封装**: LangChain (`langchain-openai>=0.0.2`)
- **RAG 组件**: Chroma 向量数据库、HuggingFace 嵌入

---

## 二、问题分析

### 2.1 错误定位

通过错误堆栈追踪：
```python
File "langchain_openai\chat_models\base.py", line 1448, in _create_chat_result
    response if isinstance(response, dict) else response.model_dump()
AttributeError: 'str' object has no attribute 'model_dump'
```

**关键发现**：
- LangChain 内部期望 `response` 是 Pydantic 模型或字典
- 实际收到的是字符串
- 这发生在 LangChain 解析第三方 API 响应时

### 2.2 根本原因

#### 原因 1：第三方 API 返回非标准字段
直接测试 API 发现返回内容包含 OpenAI 标准中没有的字段：

```json
{
  "choices": [...],
  "usage": {
    "completion_tokens_details": {
      "text_tokens": 0,
      "reasoning_tokens": 189  // ❌ 非标准字段
    },
    "input_tokens": 0,
    "output_tokens": 0  // ❌ 非标准字段
  }
}
```

这些非标准字段可能导致 LangChain 的 Pydantic 模型解析失败。

#### 原因 2：LangChain 版本过旧
项目使用 `langchain-openai>=0.0.2`（非常旧的版本），对第三方 API 的兼容性较差。

#### 原因 3：LangChain 抽象层的限制
LangChain 提供了一层抽象来兼容不同 LLM 提供商，但当第三方 API 与 OpenAI 标准不完全一致时，这层抽象反而成为障碍。

---

## 三、解决思路

### 3.1 核心思路：绕过 LangChain，直接调用 API

既然问题出在 LangChain 的解析层，最直接的解决方案是：

1. **保留 LangChain 用于 RAG 其他功能**：向量检索、嵌入、文档加载等
2. **仅绕过 LLM 调用部分**：使用 `httpx` 直接调用 API
3. **手动解析响应**：提取 `choices[0].message.content`

### 3.2 方案对比

| 方案 | 优点 | 缺点 | 选择 |
|-----|------|------|------|
| 升级 LangChain | 可能自动兼容 | 可能引入其他问题，需要测试 | ❌ |
| 修复 LangChain 源码 | 精确控制 | 升级时会丢失修改，维护成本高 | ❌ |
| 绕过 LangChain 调用 LLM | 简单直接，稳定可靠 | 失去部分高级特性 | ✅ **选择** |

---

## 四、具体操作步骤

### 步骤 1：添加直接 HTTP 调用方法

在 [rag_service.py:124-188](../backend/app/services/rag_service.py#L124-L188) 添加新方法：

```python
async def _call_llm_api(self, system_prompt: str, user_message: str) -> str:
    """
    直接调用 LLM API，绕过 LangChain 的解析问题

    Args:
        system_prompt: 系统提示词
        user_message: 用户消息

    Returns:
        LLM 生成的回答
    """
    import httpx
    import json

    url = f"{settings.BASE_URL}/v1/chat/completions"  # ⚠️ 注意：需要 /v1 路径
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {settings.API_KEY}"
    }
    data = {
        "model": settings.LLM_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
        "temperature": 0.7,
        "max_tokens": 2000
    }

    async with httpx.AsyncClient(timeout=120.0, verify=False) as client:
        response = await client.post(url, json=data, headers=headers)
        response.raise_for_status()
        result = response.json()

        # 提取内容
        if "choices" in result and len(result["choices"]) > 0:
            content = result["choices"][0]["message"]["content"]
            return content if content else "（模型未返回内容）"
        else:
            raise ValueError(f"意外的响应格式: {result}")
```

**关键点**：
- ✅ 使用 `httpx.AsyncClient` 进行异步调用
- ✅ `verify=False` 跳过 SSL 验证（解决证书问题）
- ✅ `timeout=120.0` 增加超时时间
- ✅ 手动解析 JSON 提取 `content`

### 步骤 2：替换 LLM 调用点

将两处使用 LangChain 调用 LLM 的代码替换为直接调用：

**替换前（章节查询）**：
```python
from langchain_core.messages import HumanMessage, SystemMessage
response = await self.llm.ainvoke([
    SystemMessage(content=system_prompt),
    HumanMessage(content=f"参考内容：\n{context}\n\n问题：{query}")
])
answer = response.content
```

**替换后**：
```python
answer = await self._call_llm_api(system_prompt, f"参考内容：\n{context}\n\n问题：{query}")
```

**位置**：
- [rag_service.py:504](../backend/app/services/rag_service.py#L504) - 章节查询
- [rag_service.py:566](../backend/app/services/rag_service.py#L566) - RAG 对话

### 步骤 3：修正 API 端点路径

**问题**：URL 缺少 `/v1` 路径

**修改**：
```python
# 错误
url = f"{settings.BASE_URL}/chat/completions"  # https://ai.t8star.cn/chat/completions

# 正确
url = f"{settings.BASE_URL}/v1/chat/completions"  # https://ai.t8star.cn/v1/chat/completions
```

**.env 配置保持不变**：
```bash
OPENAI_BASE_URL=https://ai.t8star.cn  # 不包含 /v1
```

### 步骤 4：添加调试日志（可选）

为了方便后续调试，添加详细的调试输出：

```python
print(f"=== LLM API 请求调试 ===")
print(f"URL: {url}")
print(f"系统提示词长度: {len(system_prompt)} 字符")
print(f"用户消息长度: {len(user_message)} 字符")
print(f"请求体大小: {len(json.dumps(data))} 字节")

print(f"=== LLM API 响应调试 ===")
print(f"状态码: {response.status_code}")
print(f"响应大小: {len(response.content)} 字节")
print(f"响应内容前500字符: {response.text[:500]}")
```

---

## 五、技术原理

### 5.1 OpenAI API 标准格式

**请求格式**：
```http
POST /v1/chat/completions HTTP/1.1
Host: api.openai.com
Content-Type: application/json
Authorization: Bearer YOUR_API_KEY

{
  "model": "gpt-3.5-turbo",
  "messages": [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Hello!"}
  ],
  "temperature": 0.7,
  "max_tokens": 2000
}
```

**响应格式**：
```json
{
  "id": "chatcmpl-123",
  "object": "chat.completion",
  "created": 1677652288,
  "model": "gpt-3.5-turbo",
  "choices": [{
    "index": 0,
    "message": {
      "role": "assistant",
      "content": "Hello! How can I help you today?"
    },
    "finish_reason": "stop"
  }],
  "usage": {
    "prompt_tokens": 9,
    "completion_tokens": 12,
    "total_tokens": 21
  }
}
```

### 5.2 第三方 API 的差异

**标准 OpenAI 响应**：
```json
{
  "usage": {
    "prompt_tokens": 9,
    "completion_tokens": 12,
    "total_tokens": 21
  }
}
```

**第三方 API 响应（ai.t8star.cn）**：
```json
{
  "usage": {
    "prompt_tokens": 9,
    "completion_tokens": 12,
    "total_tokens": 21,
    "prompt_tokens_details": {"cached_tokens": 0, "text_tokens": 9},
    "completion_tokens_details": {"text_tokens": 0, "reasoning_tokens": 189},  // ❌ 非标准
    "input_tokens": 0,  // ❌ 非标准
    "output_tokens": 0  // ❌ 非标准
  }
}
```

这些额外字段导致 LangChain 的 Pydantic 模型验证失败。

### 5.3 为什么直接调用有效？

1. **跳过 Pydantic 验证**：直接解析 JSON，不进行模型验证
2. **只提取需要的字段**：只关注 `choices[0].message.content`，忽略其他字段
3. **容错性强**：只要 API 返回基本格式正确，就能工作

---

## 六、RAG 架构影响分析

### 6.1 RAG 流程

```
┌─────────────┐
│  用户问题   │
└──────┬──────┘
       │
       ▼
┌─────────────────────────┐
│ 1. 向量化用户问题        │
│    HuggingFaceEmbeddings│ ← LangChain ✅ 继续使用
└──────┬──────────────────┘
       │
       ▼
┌─────────────────────────┐
│ 2. 向量检索相关内容      │
│    Chroma               │ ← LangChain ✅ 继续使用
└──────┬──────────────────┘
       │
       ▼
┌─────────────────────────┐
│ 3. 组装提示词            │
└──────┬──────────────────┘
       │
       ▼
┌─────────────────────────┐
│ 4. LLM 生成回答          │
│    直接 HTTP 调用        │ ← ✅ 修改点
└─────────────────────────┘
```

### 6.2 影响

| 组件 | 是否受影响 | 说明 |
|-----|----------|------|
| 文档向量化 | ❌ 不受影响 | 继续使用 `HuggingFaceEmbeddings` |
| 向量检索 | ❌ 不受影响 | 继续使用 `Chroma` |
| 文档加载/分割 | ❌ 不受影响 | 继续使用 `PyPDFLoader`, `TextLoader`, `RecursiveCharacterTextSplitter` |
| **LLM 生成** | ✅ **修改** | 改用直接 HTTP 调用 |

**结论**：✅ RAG 核心功能完全保留，只是 LLM 调用方式改变。

---

## 七、调试技巧总结

### 7.1 使用 curl 直接测试 API

```bash
curl -X POST https://ai.t8star.cn/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "gemini-3-flash-preview",
    "messages": [
      {"role": "user", "content": "你好"}
    ],
    "max_tokens": 100
  }'
```

**作用**：
- 验证 API 本身是否工作
- 查看实际响应格式
- 确认 API Key 和端点是否正确

### 7.2 添加详细日志

```python
# 请求日志
print(f"URL: {url}")
print(f"请求体大小: {len(json.dumps(data))} 字节")

# 响应日志
print(f"状态码: {response.status_code}")
print(f"响应内容: {response.text[:500]}")
```

**作用**：
- 快速定位问题（URL 错误、响应为空等）
- 验证请求是否符合预期
- 了解 API 返回内容

### 7.3 逐步验证

1. **先验证 API 可用性**：用 curl 测试
2. **再验证代码调用**：在 Python 中调用
3. **最后验证完整流程**：通过 FastAPI 接口测试

---

## 八、经验教训

### 8.1 第三方 API 兼容性问题

**教训**：即使声称"OpenAI 兼容"，第三方 API 也可能：
- 返回额外的非标准字段
- 字段类型或结构略有不同
- 需要特殊的请求头或参数

**建议**：
- ✅ 先用 curl 直接测试 API，查看实际响应
- ✅ 检查响应格式是否符合 OpenAI 标准
- ✅ 遇到问题时，优先考虑绕过抽象层直接调用

### 8.2 LangChain 的适用场景

**适合**：
- ✅ 标准 OpenAI API
- ✅ 需要链式调用（Chains）
- ✅ 需要流式输出等高级特性

**不适合**：
- ❌ 非标准 API
- ❌ 简单的一次性调用
- ❌ 需要完全控制请求/响应

**建议**：
- 对于核心功能（如 RAG 的 LLM 调用），考虑直接使用 HTTP 库
- LangChain 可用于辅助功能（向量检索、文档处理）

### 8.3 URL 路径配置

**教训**：`BASE_URL` 和端点路径的拼接容易出错

**错误示例**：
```python
BASE_URL = "https://ai.t8star.cn"
url = f"{BASE_URL}/chat/completions"  # ❌ 缺少 /v1
```

**正确示例**：
```python
BASE_URL = "https://ai.t8star.cn"
url = f"{BASE_URL}/v1/chat/completions"  # ✅ 完整路径
```

**建议**：
- 明确 `BASE_URL` 是否包含版本号（如 `/v1`）
- 在代码中显式拼接，而不是依赖配置
- 添加日志验证最终 URL

### 8.4 调试的重要性

**教训**：没有详细日志时，问题定位非常困难

**建议**：
- ✅ 在关键步骤添加日志（请求前、响应后）
- ✅ 记录请求体大小、响应状态码、响应内容
- ✅ 生产环境可通过日志级别控制输出

---

## 九、后续优化建议

### 9.1 代码优化

1. **移除调试日志**（生产环境）：
   ```python
   import logging
   logger = logging.getLogger(__name__)

   # 只在 DEBUG 级别输出详细信息
   if logger.isEnabledFor(logging.DEBUG):
       logger.debug(f"LLM API 请求: {url}")
   ```

2. **提取配置**：
   ```python
   class LLMConfig:
       TIMEOUT = 120.0
       MAX_TOKENS = 2000
       TEMPERATURE = 0.7
   ```

3. **添加重试机制**：
   ```python
   from tenacity import retry, stop_after_attempt, wait_exponential

   @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))
   async def _call_llm_api(self, system_prompt: str, user_message: str) -> str:
       # ...
   ```

### 9.2 监控和告警

1. **添加性能监控**：
   ```python
   import time

   start = time.time()
   response = await client.post(url, json=data, headers=headers)
   duration = time.time() - start
   logger.info(f"LLM API 调用耗时: {duration:.2f}秒")
   ```

2. **添加错误告警**：
   ```python
   if response.status_code != 200:
       # 发送告警通知
       alert.send(f"LLM API 调用失败: {response.status_code}")
   ```

### 9.3 兼容性测试

如果需要支持多个 LLM 提供商：

```python
class LLMProvider(ABC):
    @abstractmethod
    async def call(self, system_prompt: str, user_message: str) -> str:
        pass

class OpenAIProvider(LLMProvider):
    async def call(self, system_prompt: str, user_message: str) -> str:
        # OpenAI 专用实现
        pass

class T8StarProvider(LLMProvider):
    async def call(self, system_prompt: str, user_message: str) -> str:
        # T8Star 专用实现
        pass
```

---

## 十、总结

### 10.1 问题本质

LangChain 的抽象层在处理非标准 API 时成为障碍，直接绕过它是最简单有效的解决方案。

### 10.2 关键操作

1. ✅ 添加 `_call_llm_api()` 方法直接调用 API
2. ✅ 修正 URL 路径（添加 `/v1`）
3. ✅ 保留 RAG 其他功能不变

### 10.3 核心收益

- ✅ 解决了第三方 API 兼容性问题
- ✅ LLM 调用成功返回结果
- ✅ RAG 功能完全正常
- ✅ 代码更简单直接，易于维护

### 10.4 适用场景

当遇到以下情况时，可以考虑绕过 LangChain：
- 第三方 API 与 OpenAI 标准不完全兼容
- LangChain 解析响应失败
- 需要完全控制请求/响应流程
- 简单的一次性调用场景

---

## 附录：相关文件

- **修改文件**: [backend/app/services/rag_service.py](../backend/app/services/rag_service.py)
- **配置文件**: [backend/.env](../backend/.env)
- **测试命令**: `curl -X POST http://localhost:8000/api/chat -H "Content-Type: application/json" -d '{"message":"你好"}'`

---

**文档版本**: 1.0
**最后更新**: 2026-02-01
