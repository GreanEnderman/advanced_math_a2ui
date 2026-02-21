## Why

当前系统只支持单轮对话，无法维护对话历史上下文。在辅导场景中，多轮对话是核心需求，学生和辅导老师需要通过连续的问答来深入探讨问题。实现多轮对话功能可以让系统记住之前的对话内容，提供更连贯、更有针对性的辅导体验。

## What Changes

- **新增对话历史管理功能**
  - 在客户端和后端维护对话历史记录（conversation history）
  - 支持添加、查询和更新对话会话

- **扩展内容生成接口**
  - 修改 `generateContent` API 请求格式，支持传入完整的对话历史 `contents` 数组
  - 每个 `Content` 对象包含 `role`（user/model）和 `parts`（消息内容）
  - 支持 `role` 字段自动交替（user → model → user...）

- **新增会话管理 API**
  - 创建会话（POST /sessions）
  - 获取会话历史（GET /sessions/:id/history）
  - 更新会话历史（PUT /sessions/:id/history）
  - 删除会话（DELETE /sessions/:id）

- **流式响应增强**
  - 在流式模式下，支持将模型的响应自动追加到对话历史中

## Capabilities

### New Capabilities
- `conversation-history`: 管理多轮对话的上下文历史，包括会话创建、历史记录追加、查询和删除
- `multi-turn-generation`: 基于对话历史生成连贯的多轮回复，支持标准模式和流式模式

### Modified Capabilities
- `content-generation`: 扩展现有的内容生成功能，支持传入对话历史参数

## Impact

- **后端 API**: 需要修改现有的内容生成接口，添加会话管理和历史存储
- **数据库**: 需要新增 `conversations` 和 `messages` 表来持久化对话历史
- **前端**: 需要维护对话状态，在每次请求时携带完整历史
- **依赖**: 可能需要引入状态管理库（如 Redux 或 Zustand）来管理对话状态
- **性能**: 随着对话轮次增加，上下文长度增长，需要考虑历史记录的截取或总结策略
