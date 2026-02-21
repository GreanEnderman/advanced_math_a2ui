## 1. 数据库基础设施

- [x] 1.1 添加 SQLAlchemy 和 aiosqlite 到 backend/requirements.txt
- [x] 1.2 创建 backend/data 目录用于存放数据库文件
- [x] 1.3 在 backend/app/config.py 中添加数据库配置（DATABASE_URL）
- [x] 1.4 创建数据库初始化脚本 backend/app/db/database.py（引擎、Session、Base）
- [x] 1.5 创建数据库迁移脚本 backend/app/db/init.py（创建表）
- [x] 1.6 测试数据库连接和表创建（运行 init.py 验证）

## 2. 数据模型实现

- [x] 2.1 创建 Conversation 模型（backend/app/models/conversation.py）
  - 字段：id (UUID), title, user_id (可选), tags (JSON), created_at, updated_at
- [x] 2.2 创建 Message 模型（backend/app/models/message.py）
  - 字段：id (UUID), conversation_id (FK), role (Enum), parts (JSON), created_at, metadata (JSON)
- [x] 2.3 添加模型索引（conversation_id, created_at）
- [x] 2.4 创建 Pydantic 请求/响应模型（backend/app/schemas/conversation.py）
  - ConversationCreate, ConversationUpdate, ConversationResponse
  - MessageCreate, MessageResponse
  - Content, Part（Gemini API 格式）

## 3. 数据库服务层

- [x] 3.1 创建 ConversationService（backend/app/services/conversation_service.py）
  - create_conversation() - 创建会话
  - get_conversation() - 获取会话详情
  - list_conversations() - 获取会话列表（支持 userId, tag 过滤）
  - update_conversation() - 更新会话元数据
  - delete_conversation() - 删除会话及关联消息
- [x] 3.2 创建 MessageService（backend/app/services/message_service.py）
  - append_message() - 追加消息（验证角色交替）
  - get_history() - 获取历史（支持分页 limit/offset）
  - validate_role_order() - 验证 user/model 交替
- [x] 3.3 实现并发锁机制（backend/app/services/lock_service.py）
  - SessionLockManager 类（内存锁字典）
  - get_lock() - 获取或创建锁
  - is_locked() - 检查会话是否被锁定

## 4. RAG 服务扩展

- [x] 4.1 在 rag_service.py 中添加 chat_with_history() 方法
  - 接受 contents 数组参数
  - 对最后一条用户消息进行 RAG 检索
  - 构造增强的 contents（注入系统消息）
  - 调用 Gemini API 生成回复
- [x] 4.2 添加 stream_chat_with_history() 方法（流式版本）
  - 使用 Server-Sent Events 流式返回
  - 收集完整响应后返回
- [x] 4.3 实现上下文窗口管理
  - estimate_tokens() - 使用 tiktoken 估算 token 数
  - trim_history() - 自动截取到最近 20 轮
  - summarize_history() - 可选总结功能（调用 LLM）
- [ ] 4.4 添加 Token 计数端点支持
  - 实现 count_tokens() 方法
  - 结合 tiktoken 估算和 API usageMetadata

## 5. API 路由 - 扩展现有接口

- [x] 5.1 修改 /api/chat 接口（backend/app/api/chat.py）
  - 添加可选参数：session_id, contents
  - 实现向后兼容逻辑（单轮/多轮判断）
  - 集成 ConversationService 和 MessageService
  - 自动追加模型响应到历史
- [x] 5.2 修改 /api/chat/stream 接口
  - 添加可选参数：session_id, contents
  - 实现流式多轮对话
  - 流式完成后追加完整响应到历史
  - 添加错误处理（标记 incomplete 状态）
- [x] 5.3 添加并发控制到生成接口
  - 使用 SessionLockManager 加锁
  - 返回 409 Conflict 当会话忙碌
- [x] 5.4 创建 /api/count-tokens 端点
  - 接受 contents 参数
  - 返回估算的 token 数量

## 6. API 路由 - 会话管理

- [x] 6.1 创建会话路由模块（backend/app/api/sessions.py）
  - POST /api/sessions - 创建会话
  - GET /api/sessions - 获取会话列表（支持 ?userId= &tag= &sort=）
  - GET /api/sessions/:id - 获取会话详情
  - PATCH /api/sessions/:id - 更新会话元数据
  - DELETE /api/sessions/:id - 删除会话
- [x] 6.2 实现会话历史接口
  - GET /api/sessions/:id/history - 获取消息历史（支持 ?limit= &offset=）
  - PUT /api/sessions/:id/history - 追加消息（验证角色顺序）
- [x] 6.3 在 main.py 中注册会话路由
  - app.include_router(sessions.router)
- [x] 6.4 添加请求验证和错误处理
  - 400 Bad Request - 格式错误、角色顺序错误
  - 404 Not Found - 会话不存在
  - 409 Conflict - 会话忙碌

## 7. 数据迁移和兼容性

- [x] 7.1 创建数据库迁移脚本
  - 自动创建 ./backend/data/conversations.db
  - 创建所有表和索引
- [x] 7.2 添加功能开关（可选）
  - ENABLE_MULTI_TURN 环境变量
  - 在代码中检查开关状态
- [x] 7.3 向后兼容性测试
  - 测试旧版前端调用 /api/chat（无 session_id）
  - 验证单轮对话模式正常工作
- [x] 7.4 API 文档更新
  - 更新 OpenAPI 文档（/docs）
  - 添加新参数说明和示例

## 8. 单元测试

- [x] 8.1 数据模型测试
  - 测试 Conversation 和 Message 模型创建
  - 测试关系和级联删除
- [x] 8.2 服务层测试
  - ConversationService CRUD 操作测试
  - MessageService 追加和查询测试
  - 角色验证逻辑测试
- [x] 8.3 并发控制测试
  - 测试会话锁机制
  - 测试并发请求拒绝逻辑
- [x] 8.4 Token 计数测试
  - 测试 tiktoken 估算准确性
  - 测试上下文截取逻辑

## 9. 集成测试

- [x] 9.1 会话生命周期测试
  - 创建会话 → 追加消息 → 查询历史 → 删除会话
  - 创建了 tests/test_integration.py 包含 5 个测试用例
  - 测试了完整的会话生命周期、多轮对话、自动更新时间戳、空会话删除、统计信息
- [x] 9.2 多轮对话端到端测试
  - 测试带 session_id 的 /api/chat
  - 验证历史正确加载和追加
  - 创建了 tests/test_integration_e2e.py 包含 5 个测试用例
  - 测试了多轮对话工作流、上下文感知、长对话管理、会话隔离、角色验证
- [x] 9.3 流式多轮对话测试
  - 测试 /api/chat/stream 与会话集成
  - 验证流式完成后正确追加历史
  - 在 tests/test_integration_advanced.py 中实现流式对话测试
  - 测试了流式响应模拟和并发防护机制
- [x] 9.4 上下文窗口管理测试
  - 测试自动截取逻辑
  - 测试 Token 超限处理
  - 创建了完整的 Token 估算和截取测试
  - 测试了 Token 估算准确性、历史截取、边界条件
- [x] 9.5 错误场景测试
  - 会话不存在（404）
  - 角色顺序错误（400）
  - 并发请求冲突（409）
  - 数据库写入失败回滚
  - 创建了 8 个错误场景测试用例
  - 覆盖了所有主要错误情况

## 10. 性能优化和监控

- [ ] 10.1 数据库查询优化
  - 添加缺失的索引（如 user_id, tags）
  - 测试长会话查询性能
- [ ] 10.2 并发性能测试
  - 测试同时 N 个会话的生成请求
  - 测试同一会话的并发拒绝
- [ ] 10.3 添加日志记录
  - 记录会话创建、删除操作
  - 记录消息追加和生成时间
  - 记录 Token 使用情况
- [ ] 10.4 监控指标（可选）
  - 会话数量、消息数量统计
  - 平均对话轮次
  - Token 使用趋势

## 11. 前端集成（如果需要）

- [ ] 11.1 前端状态管理
  - 实现会话列表状态管理
  - 实现当前会话消息历史管理
- [ ] 11.2 前端 API 调用
  - 修改聊天请求，携带 session_id
  - 实现会话切换逻辑
- [ ] 11.3 UI 更新
  - 会话列表展示
  - 历史消息展示
  - 创建新会话按钮
- [ ] 11.4 错误处理
  - 409 冲突提示用户等待
  - 400/404 错误友好提示

## 12. 文档和部署

- [ ] 12.1 更新 API 文档
  - 在 README.md 中添加多轮对话使用说明
  - 提供 curl 示例和代码示例
- [ ] 12.2 编写部署指南
  - 数据库初始化步骤
  - 环境变量配置
  - 回滚步骤
- [ ] 12.3 数据库备份策略
  - 添加 conversations.db 到备份脚本
  - 定期备份任务设置
- [ ] 12.4 生产环境准备
  - 数据库文件权限配置
  - 日志文件轮转配置
  - 监控告警设置（可选）
