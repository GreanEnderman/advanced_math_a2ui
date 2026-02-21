## ADDED Requirements

### Requirement: 基于历史生成内容
系统 SHALL 支持传入完整的对话历史（`contents` 数组）来生成上下文相关的回复。

#### Scenario: 多轮对话生成
- **WHEN** 用户发送 POST 请求到 `/generate`，包含 `contents` 数组（多条 user 和 model 消息）
- **THEN** 系统基于整个对话历史生成回复
- **AND** 回复内容与历史上下文保持连贯性
- **AND** 返回 200 OK 和生成的 `content` 对象

#### Scenario: 空历史处理
- **WHEN** 用户传入空的 `contents` 数组
- **THEN** 系统返回 400 Bad Request 并提示至少需要一条用户消息

#### Scenario: 历史格式验证
- **WHEN** `contents` 数组中的消息缺少 `role` 或 `parts` 字段
- **THEN** 系统返回 400 Bad Request 并列出格式错误

### Requirement: 角色自动管理
系统 SHALL 自动验证并维护对话历史中 user 和 model 角色的交替顺序。

#### Scenario: 验证角色交替
- **WHEN** 用户提交的 `contents` 数组包含连续的相同角色（如两条 user 消息）
- **THEN** 系统返回 400 Bad Request 并提示角色顺序错误
- **AND** 错误信息指明具体位置（索引）

#### Scenario: 首条消息角色验证
- **WHEN** `contents` 数组的首条消息 `role` 为 "model"
- **THEN** 系统返回 400 Bad Request 并提示首条消息必须来自用户

### Requirement: 流式多轮生成
系统 SHALL 在流式模式下支持基于对话历史生成内容，并实时推送响应片段。

#### Scenario: 流式多轮对话
- **WHEN** 用户发送 POST 请求到 `/stream`，包含 `contents` 历史数组
- **THEN** 系统使用 Server-Sent Events (SSE) 流式返回生成内容
- **AND** 每个片段包含 `content.parts.text` 和 `responseId`
- **AND** 最后一个片段包含 `finishReason: "STOP"`

#### Scenario: 流式响应追加到历史
- **WHEN** 流式生成完成后
- **THEN** 系统自动将完整响应追加到会话历史，`role` 为 "model"

#### Scenario: 流式中断处理
- **WHEN** 流式生成因网络错误或超时中断
- **THEN** 系统标记会话状态为 "incomplete"
- **AND** 客户端可选择重新生成或继续当前会话

### Requirement: 上下文窗口管理
系统 SHALL 管理对话历史的长度，当超过模型的上下文窗口大小时采取截取或总结策略。

#### Scenario: 上下文超限自动截取
- **WHEN** 对话历史的 token 数量超过模型限制（如 128K tokens）
- **THEN** 系统自动保留最近的 N 条消息（如最近 20 轮）
- **AND** 删除最旧的消息以适应窗口大小

#### Scenario: 上下文总结选项
- **WHEN** 用户在请求中设置 `summarize: true`
- **THEN** 系统对旧消息进行总结，保留关键信息
- **AND** 在 `contents` 数组开头插入总结消息，`role` 为 "system"

### Requirement: 多模态历史支持
系统 SHALL 支持在对话历史中包含多模态内容（文本、图片、文件等）。

#### Scenario: 历史中包含图片
- **WHEN** `contents` 数组中的某条消息包含 `inline_data`（base64 编码的图片）
- **THEN** 系统能够正确解析图片内容并在生成时引用
- **AND** 回复能够准确描述图片内容

#### Scenario: 历史中包含文件引用
- **WHEN** 某条消息的 `parts` 包含 `file_data`（引用已上传的文件）
- **THEN** 系统通过 File API 获取文件内容并用于生成

### Requirement: 会话关联生成
系统 SHALL 支持通过 `sessionId` 关联会话，自动加载历史并生成回复。

#### Scenario: 使用 sessionId 生成
- **WHEN** 用户发送 POST 请求到 `/generate`，包含 `sessionId` 而非 `contents`
- **THEN** 系统自动从数据库加载该会话的完整历史
- **AND** 基于历史生成回复并自动追加到会话

#### Scenario: sessionId 不存在
- **WHEN** 用户提供的 `sessionId` 不存在
- **THEN** 系统返回 404 Not Found

### Requirement: 并发生成控制
系统 SHALL 对同一会话的并发生成请求进行排队或拒绝，防止历史混乱。

#### Scenario: 拒绝并发请求
- **WHEN** 同一会话已有生成请求正在处理，用户再次发送生成请求
- **THEN** 系统返回 409 Conflict 并提示会话忙碌
- **AND** 建议客户端等待当前请求完成

#### Scenario: 请求排队选项
- **WHEN** 客户端设置 `queue: true` 参数
- **THEN** 系统将并发请求加入队列，按顺序处理
