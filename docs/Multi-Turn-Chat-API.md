# 多轮对话 API 使用文档

## 概述

AhaTutor API 现已支持多轮对话功能，同时保持向后兼容单轮对话模式。

**功能开关**：可通过环境变量 `ENABLE_MULTI_TURN=true` 启用（默认启用）

---

## API 端点

### 1. 单轮对话（原有模式）

**端点**: `POST /api/chat`

向后兼容的单轮对话模式，无需会话管理。

**请求示例**:
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "什么是微积分？",
    "use_rag": true,
    "mode": "quick"
  }'
```

**响应**:
```json
{
  "answer": "微积分是研究函数的微分、积分...",
  "sources": [...],
  "mode": "quick",
  "role": "model"
}
```

---

### 2. 多轮对话（使用 session_id）

**端点**: `POST /api/chat`

通过 `session_id` 自动维护对话历史。

#### 2.1 创建会话

```bash
curl -X POST http://localhost:8000/api/sessions \
  -H "Content-Type: application/json" \
  -d '{
    "title": "数学辅导",
    "tags": ["微积分", "学习"]
  }'
```

**响应**:
```json
{
  "id": "abc-123-def",
  "title": "数学辅导",
  "tags": ["微积分", "学习"],
  "created_at": "2024-02-09T12:00:00",
  "updated_at": "2024-02-09T12:00:00"
}
```

#### 2.2 进行多轮对话

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "abc-123-def",
    "message": "什么是导数？",
    "use_rag": true
  }'
```

系统会自动：
1. 加载会话历史
2. 验证角色交替
3. 基于历史生成回复
4. 将回复保存到历史

#### 2.3 获取对话历史

```bash
curl http://localhost:8000/api/sessions/abc-123-def/history
```

**响应**:
```json
[
  {
    "id": "msg-1",
    "conversation_id": "abc-123-def",
    "role": "user",
    "parts": [{"text": "什么是导数？"}],
    "created_at": "2024-02-09T12:00:00"
  },
  {
    "id": "msg-2",
    "conversation_id": "abc-123-def",
    "role": "model",
    "parts": [{"text": "导数是描述函数变化率..."}],
    "created_at": "2024-02-09T12:00:01"
  }
]
```

---

### 3. 多轮对话（直接传入 contents）

**端点**: `POST /api/chat`

客户端自行管理历史，直接传入完整对话。

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [
      {"role": "user", "parts": [{"text": "你好"}]},
      {"role": "model", "parts": [{"text": "你好！有什么可以帮你的？"}]},
      {"role": "user", "parts": [{"text": "什么是导数？"}]}
    ],
    "use_rag": true
  }'
```

---

### 4. 流式多轮对话

**端点**: `POST /api/chat/stream`

支持 Server-Sent Events (SSE) 流式响应。

```bash
curl -N http://localhost:8000/api/chat/stream \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "abc-123-def",
    "message": "继续解释",
    "use_rag": true
  }'
```

**SSE 响应流**:
```
data: {"type": "chunk", "content": "导数"}
data: {"type": "chunk", "content": "是"}
data: {"type": "done", "sources": [...]}
```

---

### 5. Token 计数

**端点**: `POST /api/count-tokens`

估算对话历史的 token 数量，用于前端预检。

```bash
curl -X POST http://localhost:8000/api/count-tokens \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [
      {"role": "user", "parts": [{"text": "Hello"}]},
      {"role": "model", "parts": [{"text": "Hi"}]}
    ]
  }'
```

**响应**:
```json
{
  "total_tokens": 5,
  "estimated": true
}
```

---

## 会话管理端点

### 创建会话
```bash
POST /api/sessions
Content-Type: application/json

{
  "title": "会话标题",
  "user_id": "user123",
  "tags": ["标签1", "标签2"]
}
```

### 获取会话列表
```bash
GET /api/sessions?userId=user123&tag=数学&sortBy=updated_at&limit=10&offset=0
```

### 获取会话详情
```bash
GET /api/sessions/{session_id}
```

### 更新会话
```bash
PATCH /api/sessions/{session_id}
Content-Type: application/json

{
  "title": "新标题",
  "tags": ["新标签"]
}
```

### 删除会话
```bash
DELETE /api/sessions/{session_id}
```

### 追加消息
```bash
PUT /api/sessions/{session_id}/history
Content-Type: application/json

{
  "role": "user",
  "parts": [{"text": "消息内容"}]
}
```

---

## 错误处理

| HTTP 状态码 | 描述 | 示例 |
|------------|------|------|
| 400 Bad Request | 请求参数错误 | 角色顺序错误、消息为空 |
| 404 Not Found | 资源不存在 | 会话不存在 |
| 409 Conflict | 并发冲突 | 会话正在处理中 |
| 503 Service Unavailable | 功能禁用 | 多轮对话功能已禁用 |

---

## Gemini API 格式

多轮对话遵循 Gemini API 的 `contents` 数组格式：

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [{"text": "你好"}]
    },
    {
      "role": "model",
      "parts": [{"text": "你好！"}]
    },
    {
      "role": "user",
      "parts": [
        {"text": "这是什么？"},
        {"inline_data": {"mime_type": "image/jpeg", "data": "base64..."}}
      ]
    }
  ]
}
```

**角色规则**:
- `user`: 用户消息
- `model`: AI 模型回复
- 必须交替：user → model → user → model...

**Part 类型**:
- `{"text": "..."}`: 文本内容
- `{"inline_data": {...}}`: 内嵌数据（图片等）
- `{"file_data": {...}}`: 文件引用

---

## 上下文窗口管理

系统自动管理对话长度：

1. **默认策略**: 保留最近 20 轮对话（40 条消息）
2. **Token 限制**: 超过 100K tokens 自动截取
3. **可选总结**: 启用后对旧消息进行总结

---

## 并发控制

- 同一会话的并发生成请求会被阻止（返回 409 Conflict）
- 客户端应等待当前请求完成后再发送新请求
- 使用 `session_id` 模式自动处理并发控制

---

## 示例代码

### Python 客户端示例

```python
import httpx
import json

async def multi_turn_chat():
    async with httpx.AsyncClient() as client:
        # 1. 创建会话
        response = await client.post(
            "http://localhost:8000/api/sessions",
            json={"title": "数学学习"}
        )
        session = response.json()
        session_id = session["id"]

        # 2. 第一轮对话
        response = await client.post(
            "http://localhost:8000/api/chat",
            json={
                "session_id": session_id,
                "message": "什么是导数？"
            }
        )
        result1 = response.json()
        print(f"AI: {result1['answer']}")

        # 3. 第二轮对话（基于上下文）
        response = await client.post(
            "http://localhost:8000/api/chat",
            json={
                "session_id": session_id,
                "message": "它有哪些应用？"
            }
        )
        result2 = response.json()
        print(f"AI: {result2['answer']}")

        # 4. 查看历史
        response = await client.get(
            f"http://localhost:8000/api/sessions/{session_id}/history"
        )
        messages = response.json()
        print(f"Total messages: {len(messages)}")

if __name__ == "__main__":
    import asyncio
    asyncio.run(multi_turn_chat())
```

---

## 更新日志

**v0.2.0** (2024-02-09)
- ✨ 新增多轮对话功能
- ✨ 新增会话管理 API
- ✨ 支持 Gemini API 格式
- ✨ 添加并发控制
- ✨ Token 计数端点
- ✨ 上下文窗口管理
- ✨ 完全向后兼容

**v0.1.0**
- 初始版本，单轮对话
