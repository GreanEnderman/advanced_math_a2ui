## Context

### 当前状态
AhaTutor 是一个基于 RAG（检索增强生成）的高等数学辅导系统，目前仅支持单轮对话模式：
- 前端发送单条消息给后端 `/api/chat` 接口
- 后端调用 RAG 服务生成回复，不保存任何对话历史
- 使用 FastAPI 框架，ChromaDB 作为向量数据库
- LLM 使用 Gemini API（通过中转站或官方 API）

### 约束条件
- 需要保持向后兼容，现有单轮对话 API 继续工作
- 后端使用 Python FastAPI，前端技术栈未明确（需考虑通用性）
- 没有现有的关系型数据库，需要引入新的持久化方案
- 需要支持流式和非流式两种模式
- 需要支持多模态内容（文本、图片等）

### 利益相关者
- 用户：需要连贯的多轮对话体验
- 开发团队：需要清晰、可维护的实现方案
- 运维团队：需要考虑性能和资源消耗

## Goals / Non-Goals

### Goals
- **实现多轮对话功能**：支持维护完整的对话历史上下文
- **会话管理**：提供创建、查询、更新、删除会话的能力
- **向后兼容**：现有单轮对话 API 无需修改即可继续使用
- **流式支持**：流式和非流式模式都支持多轮对话
- **上下文管理**：自动处理上下文窗口超限，支持截取和总结策略
- **并发控制**：防止同一会话的并发生成请求导致数据混乱

### Non-Goals
- **不实现用户认证系统**：会话管理不包含用户身份验证（可后续添加）
- **不实现实时协作**：不支持多用户同时参与同一会话
- **不实现消息编辑**：不支持修改已发送的历史消息
- **不实现跨设备同步**：会话数据仅存储在服务器端，客户端自行管理

## Decisions

### 1. 数据库选择：SQLite + SQLAlchemy

**决策**：使用 SQLite 作为持久化存储，通过 SQLAlchemy ORM 管理数据模型。

**理由**：
- **轻量级**：SQLite 是嵌入式数据库，无需额外部署服务，降低运维复杂度
- **易于迁移**：单文件存储，便于备份和迁移
- **性能足够**：对于会话和消息的读写性能完全满足需求
- **ORM 支持**：SQLAlchemy 提供类型安全的查询接口，代码更易维护
- **后续可扩展**：如需更高并发，可平滑迁移到 PostgreSQL

**替代方案考虑**：
- **PostgreSQL**：功能强大但需要额外部署，对于 MVP 阶段过于复杂
- **ChromaDB 元数据**：ChromaDB 支持元数据存储，但不适合结构化关系数据（外键、事务）
- **JSON 文件**：简单但缺乏并发控制，容易导致数据损坏

### 2. 数据模型设计：会话与消息分离

**决策**：采用两张表——`conversations`（会话）和 `messages`（消息），使用外键关联。

**数据模型**：

```python
# conversations 表
- id: String (Primary Key, UUID)
- title: String (会话标题)
- user_id: Optional[String] (用户ID，未来扩展)
- tags: Optional[JSON] (标签数组)
- created_at: DateTime
- updated_at: DateTime

# messages 表
- id: String (Primary Key, UUID)
- conversation_id: String (Foreign Key → conversations.id)
- role: Enum ("user" | "model")
- parts: JSON (消息内容，支持多模态)
- created_at: DateTime
- metadata: Optional[JSON] (额外元数据，如 token 计数)
```

**理由**：
- **规范化设计**：符合数据库范式，避免数据冗余
- **灵活扩展**：`parts` 使用 JSON 存储，支持多模态内容（文本、图片、文件引用）
- **高效查询**：通过 `conversation_id` 索引快速获取完整历史
- **独立管理**：可以单独操作会话元数据（更新标题）而不影响消息

**存储位置**：`./backend/data/conversations.db`

### 3. API 设计：扩展现有端点 + 新增会话路由

**决策**：采用"扩展 + 新增"的策略，保持向后兼容。

#### 3.1 扩展现有的 `/api/chat` 和 `/api/chat/stream`

**变更**：
- 新增可选参数 `session_id: Optional[str]`
- 新增可选参数 `contents: Optional[List[Content]]`（直接传入历史）
- 请求验证逻辑：`session_id` 和 `contents` 二选一，都不提供则视为单轮对话

**向后兼容逻辑**：
```python
if not session_id and not contents:
    # 单轮对话模式（原有逻辑）
    result = await rag_service.chat(message, ...)
    return result

elif session_id:
    # 多轮对话：从数据库加载历史
    history = await db.get_messages(session_id)
    contents = history + [new_user_message]
    result = await generate_with_history(contents)
    await db.append_message(session_id, model_response)
    return result

else:
    # 多轮对话：使用传入的 contents
    result = await generate_with_history(contents)
    return result
```

#### 3.2 新增会话管理路由

```python
# 会话管理
POST   /api/sessions                    # 创建会话
GET    /api/sessions                    # 获取会话列表（支持 ?userId= &tag=）
GET    /api/sessions/:id                # 获取会话详情
PATCH  /api/sessions/:id                # 更新会话元数据（title, tags）
DELETE /api/sessions/:id                # 删除会话及历史
GET    /api/sessions/:id/history        # 获取会话消息历史（支持 ?limit= &offset=）
PUT    /api/sessions/:id/history        # 追加消息到历史
```

**理由**：
- **渐进式迁移**：现有前端无需修改，新功能逐步添加
- **RESTful 设计**：遵循 REST 规范，资源路径清晰
- **灵活性**：支持客户端自行管理历史（传入 `contents`）或服务器托管（使用 `session_id`）

### 4. 对话历史与 Gemini API 集成

**决策**：完全遵循 Gemini API 的 `contents` 数组格式，在 RAG 检索后组装完整历史发送给 LLM。

**请求格式**：
```python
contents = [
    {"role": "user", "parts": [{"text": "你好"}]},
    {"role": "model", "parts": [{"text": "你好！有什么我可以帮助你的吗？"}]},
    {"role": "user", "parts": [{"text": current_message}]}
]
```

**RAG 检索集成**：
```python
async def generate_with_history(contents):
    # 仅对最后一条用户消息进行 RAG 检索
    last_user_message = contents[-1]["parts"][0]["text"]
    context = await rag_service.retrieve(last_user_message)

    # 构造增强的系统提示
    enhanced_contents = [
        {"role": "system", "parts": [{"text": f"参考以下内容回答：{context}"}]},
        *contents
    ]

    # 调用 Gemini API
    response = await gemini_client.generate_content(enhanced_contents)
    return response
```

**理由**：
- **API 兼容**：直接使用 Gemini 的标准格式，无需转换层
- **上下文连贯**：LLM 能够看到完整对话历史，生成更连贯的回复
- **RAG 增强**：仅对当前问题检索，避免重复检索历史问题

### 5. 上下文窗口管理策略

**决策**：实现两级策略——自动截取（默认）+ 可选总结。

**5.1 自动截取（默认）**
```python
MAX_CONTEXT_TOKENS = 100000  # Gemini 2.5 Flash 限制

def trim_history(contents):
    total_tokens = estimate_tokens(contents)
    if total_tokens <= MAX_CONTEXT_TOKENS:
        return contents

    # 保留最近 20 轮对话（40 条消息）
    trimmed = contents[-40:]
    return trimmed
```

**5.2 可选总结（用户启用）**
```python
async def summarize_history(contents):
    # 对旧消息进行总结
    old_messages = contents[:-20]
    summary = await llm.summarize(old_messages)

    # 返回总结 + 最近消息
    return [
        {"role": "system", "parts": [{"text": f"对话历史总结：{summary}"}]},
        *contents[-20:]
    ]
```

**理由**：
- **简单有效**：自动截取实现简单，覆盖大部分场景
- **用户可控**：提供 `summarize=true` 参数给用户选择
- **性能考虑**：总结功能需要额外 LLM 调用，默认不启用

### 6. 并发控制：基于会话的锁机制

**决策**：使用内存锁（`asyncio.Lock`）防止同一会话的并发生成请求。

**实现**：
```python
from asyncio import Lock

session_locks = {}  # session_id -> Lock

async def get_lock(session_id: str) -> Lock:
    if session_id not in session_locks:
        session_locks[session_id] = Lock()
    return session_locks[session_id]

# 在生成接口中使用
lock = await get_lock(session_id)
if lock.locked():
    raise HTTPException(409, "会话忙碌，请稍后重试")

async with lock:
    # 执行生成逻辑
    result = await generate_with_history(contents)
    await db.append_message(session_id, result)
    return result
```

**理由**：
- **防止混乱**：避免并发请求导致消息顺序错乱
- **简单可靠**：内存锁对于单实例应用足够，无需分布式锁
- **用户体验**：返回 409 状态码，客户端可提示用户等待

**替代方案**：
- **请求队列**：实现复杂，可能导致请求堆积
- **数据库事务**：无法解决 LLM 生成的并发问题

### 7. Token 计数：估算 + API 返回值

**决策**：使用 tiktoken 库估算中文 token，结合 Gemini API 返回的 `usageMetadata`。

**实现**：
```python
import tiktoken

encoder = tiktoken.get_encoding("cl100k_base")

def estimate_tokens(contents: List[Content]) -> int:
    total = 0
    for content in contents:
        for part in content["parts"]:
            if "text" in part:
                total += len(encoder.encode(part["text"]))
    return total

# 新增 /api/count-tokens 端点
@router.post("/count-tokens")
async def count_tokens(contents: List[Content]):
    estimated = estimate_tokens(contents)
    return {"totalTokens": estimated}
```

**理由**：
- **快速估算**：tiktoken 比 API 调用更快，适合前端预检
- **API 确认**：Gemini API 响应包含准确的 `usageMetadata.promptTokenCount`

### 8. 流式响应处理

**决策**：流式生成时，先收集完整响应再追加到历史，支持中断恢复。

**实现**：
```python
@router.post("/api/chat/stream")
async def chat_stream(request: ChatRequest):
    session_id = request.session_id

    async def generate():
        full_response = ""
        try:
            async for chunk in rag_service.chat_stream_with_history(contents):
                yield chunk
                full_response += chunk["content"]

            # 流式完成后追加到历史
            if session_id:
                await db.append_message(session_id, {
                    "role": "model",
                    "parts": [{"text": full_response}]
                })

        except Exception as e:
            # 标记会话为 incomplete 状态
            if session_id:
                await db.update_session_status(session_id, "incomplete")
            yield {"type": "error", "message": str(e)}

    return StreamingResponse(generate(), media_type="text/event-stream")
```

**理由**：
- **原子性**：完整响应追加到历史，避免部分消息
- **错误处理**：中断时标记状态，客户端可重新生成

## Risks / Trade-offs

### 风险 1：上下文窗口超限导致语义丢失
**描述**：自动截取旧消息可能丢失重要的上下文信息，导致 LLM 无法理解早期对话。

**缓解措施**：
- 默认保留最近 20 轮对话（覆盖大部分场景）
- 提供总结选项，保留关键信息
- 在文档中说明限制，建议用户适时开启新会话

### 风险 2：并发锁导致的性能问题
**描述**：内存锁在高并发场景下可能导致请求排队。

**缓解措施**：
- 单实例应用，内存锁足够使用
- 未来如需扩展，可迁移到 Redis 分布式锁
- 客户端实现重试逻辑，提升用户体验

### 风险 3：数据库写入失败导致历史不一致
**描述**：LLM 生成成功但数据库写入失败，导致历史缺失。

**缓解措施**：
- 使用数据库事务确保原子性
- 写入失败时返回错误，客户端可重试
- 考虑实现"先写后生成"策略（增加延迟但更安全）

### 风险 4：Token 估算不准确
**描述**：tiktoken 对中文的估算可能与 Gemini API 实际计数有偏差。

**缓解措施**：
- 估算值仅用于前端预检，不作为严格限制
- API 调用后使用 `usageMetadata` 更新准确值
- 在日志中记录估算误差，持续优化

### 权衡 1：SQLite vs PostgreSQL
**选择**：SQLite（当前） vs PostgreSQL（未来）

**权衡**：
- SQLite：部署简单，但单实例写入可能成为瓶颈
- PostgreSQL：支持高并发和分布式，但需要额外维护

**决策**：当前使用 SQLite，监控性能指标，后续按需迁移。

### 权衡 2：内存锁 vs 分布式锁
**选择**：内存锁（当前） vs Redis 锁（未来）

**权衡**：
- 内存锁：简单快速，但不支持多实例
- Redis 锁：支持分布式，但增加依赖复杂度

**决策**：当前使用内存锁，单实例部署无需分布式锁。

## Migration Plan

### 阶段 1：基础设施搭建（第 1-2 周）
1. **引入依赖**
   - 添加 `sqlalchemy`、`aiosqlite` 到 `requirements.txt`
   - 配置数据库连接字符串

2. **创建数据模型**
   - 实现 `Conversation` 和 `Message` SQLAlchemy 模型
   - 编写数据库初始化脚本

3. **实现数据库服务层**
   - `ConversationService`: 会话 CRUD 操作
   - `MessageService`: 消息追加、查询、分页

### 阶段 2：API 实现（第 3-4 周）
1. **扩展聊天接口**
   - 修改 `/api/chat` 支持 `session_id` 参数
   - 修改 `/api/chat/stream` 支持流式历史追加
   - 实现历史加载和生成逻辑

2. **新增会话管理路由**
   - 实现 `/api/sessions` 的所有 CRUD 端点
   - 添加请求验证和错误处理

3. **实现并发控制**
   - 添加会话锁机制
   - 实现 409 冲突响应

### 阶段 3：上下文管理与优化（第 5 周）
1. **实现 Token 计数**
   - 集成 tiktoken 库
   - 添加 `/api/count-tokens` 端点

2. **实现上下文窗口管理**
   - 自动截取逻辑
   - 可选总结功能

3. **测试与调优**
   - 单元测试：数据模型、服务层
   - 集成测试：API 端到端测试
   - 性能测试：并发请求、长对话场景

### 阶段 4：前端适配（第 6 周）
1. **前端状态管理**
   - 实现会话列表和历史记录管理
   - 自动发送 `session_id` 给后端

2. **UI 更新**
   - 会话切换界面
   - 历史消息展示

3. **向后兼容测试**
   - 验证旧版前端仍可正常使用单轮对话

### 回滚策略
- **数据库回滚**：保留 `conversations.db` 备份，出问题可恢复
- **API 回滚**：通过功能开关（feature flag）控制多轮对话功能
- **前端回滚**：保留旧版 UI 路由，用户可选择使用旧界面

## Open Questions

1. **多模态内容存储**
   - 问题：图片等大文件应如何存储？数据库 BLOB 还是对象存储？
   - 影响：数据库大小和备份策略
   - 建议：第一阶段仅支持文本，多模态后续扩展

2. **会话过期策略**
   - 问题：多久未使用的会话应被清理？
   - 影响：数据库大小和查询性能
   - 建议：默认不清理，提供手动删除功能

3. **总结功能实现**
   - 问题：总结使用哪个 LLM？是否需要单独的模型？
   - 影响：API 调用成本和总结质量
   - 建议：使用现有的 Gemini Flash 模型，成本低速度快

4. **前端状态管理**
   - 问题：前端使用什么状态管理库？Redux、Zustand 还是其他？
   - 影响：前端开发工作量
   - 建议：与前端团队确认，再决定实现细节

5. **并发锁粒度**
   - 问题：是锁整个会话还是仅锁生成操作？
   - 影响：用户体验和并发性能
   - 建议：仅锁生成操作，允许同时查询历史
