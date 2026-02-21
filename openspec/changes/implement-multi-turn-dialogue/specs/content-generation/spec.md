## MODIFIED Requirements

### Requirement: 生成内容请求格式
现有的内容生成接口 SHALL 扩展支持可选的 `contents` 参数，用于传入多轮对话历史。

**变更说明**: 原接口仅支持单条用户消息，现扩展为支持完整的对话历史数组。

#### Scenario: 单轮对话（向后兼容）
- **WHEN** 用户发送 POST 请求到 `/generate`，仅包含单条 `content` 对象
- **THEN** 系统按原有逻辑处理，生成回复
- **AND** 保持向后兼容，现有客户端无需修改

#### Scenario: 多轮对话（新功能）
- **WHEN** 用户发送 POST 请求到 `/generate`，包含 `contents` 数组（多条历史消息）
- **THEN** 系统基于对话历史生成上下文相关的回复
- **AND** 返回的 `content` 对象包含 `role: "model"` 字段

### Requirement: 响应格式扩展
内容生成响应 SHALL 包含 `role` 字段，标识消息的来源（user 或 model）。

**变更说明**: 原响应仅包含 `content.parts`，现增加 `role` 字段以支持多轮对话。

#### Scenario: 标准响应包含 role
- **WHEN** 系统返回生成的内容
- **THEN** 响应对象包含 `role: "model"`、`parts` 和 `finishReason` 字段
- **AND** `role` 字段用于追加到客户端的对话历史

#### Scenario: 流式响应包含 role
- **WHEN** 系统以流式模式返回生成内容
- **THEN** 每个 SSE 事件包含 `role: "model"` 字段
- **AND** 最后一个事件包含完整的 `finishReason` 和 `usageMetadata`

### Requirement: 流式生成支持多轮
现有的流式生成接口 SHALL 支持传入 `contents` 历史数组。

**变更说明**: 原流式接口仅支持单轮，现扩展为支持多轮对话上下文。

#### Scenario: 流式多轮生成
- **WHEN** 用户发送 POST 请求到 `/stream`，包含 `contents` 数组
- **THEN** 系统基于对话历史流式生成回复
- **AND** 每个 SSE 事件包含上下文相关的生成片段

#### Scenario: 流式响应收集
- **WHEN** 客户端接收所有 SSE 事件
- **THEN** 客户端将所有片段拼接为完整内容
- **AND** 将完整消息追加到本地历史，`role` 设为 "model"

### Requirement: Token 计数扩展
Token 计数接口 SHALL 支持计算 `contents` 数组的总 token 数量。

**变更说明**: 扩展 token 计数功能以支持多轮对话历史。

#### Scenario: 计算历史 token 数量
- **WHEN** 用户发送 POST 请求到 `/count-tokens`，包含 `contents` 数组
- **THEN** 系统计算整个对话历史的总 token 数量
- **AND** 返回 `totalTokens` 字段，包含 user 和 model 消息的 token 总和

#### Scenario: 估算单条消息 token
- **WHEN** 用户传入单条 `content` 对象
- **THEN** 系统返回该消息的 token 数量
- **AND** 保持向后兼容性
