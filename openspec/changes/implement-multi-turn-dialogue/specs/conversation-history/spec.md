## ADDED Requirements

### Requirement: 创建对话会话
系统 SHALL 允许用户创建新的对话会话，并返回唯一的会话标识符。

#### Scenario: 成功创建会话
- **WHEN** 用户发送 POST 请求到 `/sessions`，包含可选的 `title` 和 `userId` 字段
- **THEN** 系统创建新会话并返回包含 `sessionId`、`title`、`createdAt` 的响应对象
- **AND** HTTP 状态码为 201 Created

#### Scenario: 创建会话时省略可选字段
- **WHEN** 用户发送 POST 请求到 `/sessions`，不包含任何字段
- **THEN** 系统创建新会话，使用默认标题（如"新对话"）和当前时间戳

### Requirement: 追加对话消息
系统 SHALL 允许向指定会话追加新的对话消息，自动维护 user 和 model 角色的交替顺序。

#### Scenario: 追加用户消息
- **WHEN** 用户发送 PUT 请求到 `/sessions/:sessionId/history`，包含 `role: "user"` 和 `parts` 数组
- **THEN** 系统将消息添加到会话历史并返回 200 OK
- **AND** 消息包含 `messageId`、`role`、`parts`、`timestamp` 字段

#### Scenario: 追加模型响应
- **WHEN** 系统生成模型响应后，自动调用 API 追加 `role: "model"` 的消息
- **THEN** 消息被正确添加到历史记录，保持 user/model 交替顺序

#### Scenario: 角色顺序验证
- **WHEN** 尝试追加与上一条消息相同 role 的消息（连续两条 user 消息）
- **THEN** 系统返回 400 Bad Request 并提示角色顺序错误

### Requirement: 获取会话历史
系统 SHALL 允许用户查询指定会话的完整对话历史，支持分页和限制返回数量。

#### Scenario: 获取完整历史
- **WHEN** 用户发送 GET 请求到 `/sessions/:sessionId/history`
- **THEN** 系统返回该会话的所有消息，按时间戳升序排列
- **AND** 每条消息包含 `role`、`parts`、`timestamp` 字段

#### Scenario: 分页获取历史
- **WHEN** 用户发送 GET 请求到 `/sessions/:sessionId/history?limit=10&offset=20`
- **THEN** 系统返回第 21-30 条消息，并包含总数 `total` 和分页信息

#### Scenario: 会话不存在
- **WHEN** 用户查询不存在的 `sessionId`
- **THEN** 系统返回 404 Not Found

### Requirement: 删除对话会话
系统 SHALL 允许用户删除指定的对话会话及其所有历史记录。

#### Scenario: 成功删除会话
- **WHEN** 用户发送 DELETE 请求到 `/sessions/:sessionId`
- **THEN** 系统删除该会话及所有关联消息
- **AND** 返回 204 No Content

#### Scenario: 删除不存在的会话
- **WHEN** 用户删除不存在的 `sessionId`
- **THEN** 系统返回 404 Not Found

### Requirement: 更新会话元数据
系统 SHALL 允许用户更新会话的标题、描述等元数据，不影响对话历史内容。

#### Scenario: 更新会话标题
- **WHEN** 用户发送 PATCH 请求到 `/sessions/:sessionId`，包含 `title` 字段
- **THEN** 系统更新会话标题并返回 200 OK

#### Scenario: 批量更新元数据
- **WHEN** 用户同时更新 `title`、`description` 和 `tags` 字段
- **THEN** 系统更新所有指定字段，对话历史保持不变

### Requirement: 会话列表查询
系统 SHALL 允许用户查询其所有的对话会话列表，支持按创建时间、更新时间排序。

#### Scenario: 获取用户的所有会话
- **WHEN** 用户发送 GET 请求到 `/sessions?userId=123`
- **THEN** 系统返回该用户的所有会话，按 `updatedAt` 降序排列

#### Scenario: 按标签筛选会话
- **WHEN** 用户发送 GET 请求到 `/sessions?userId=123&tag=math`
- **THEN** 系统返回仅包含 "math" 标签的会话

### Requirement: 对话历史持久化
系统 SHALL 将所有对话消息持久化存储到数据库，确保服务重启后历史不丢失。

#### Scenario: 消息持久化验证
- **WHEN** 用户追加新消息到会话
- **THEN** 消息被写入数据库的 `messages` 表
- **AND** 包含 `messageId`（主键）、`sessionId`（外键）、`role`、`parts`（JSON）、`createdAt` 字段

#### Scenario: 服务重启后恢复历史
- **WHEN** 服务重启后，用户查询已有会话的历史
- **THEN** 系统能够从数据库恢复完整的对话历史
