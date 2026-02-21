## Why

当前系统采用传统的请求-响应模式，用户需要等待 LLM 生成完整回答后才能看到内容。对于长回答（如数学证明、习题讲解），用户可能需要等待 10-30 秒，导致体验不佳且焦虑。实现流式输出可以：
1. 提升用户体验，让用户实时看到 AI 的生成过程
2. 减少感知延迟，即使总时间相同，流式输出也感觉更快
3. 符合现代 AI 助手（如 ChatGPT、Claude）的标准交互模式

## What Changes

- **后端添加 SSE (Server-Sent Events) 流式响应支持**
  - 修改 `/api/chat` 端点，新增 `/api/chat/stream` 端点
  - 实现逐块（chunk）转发 LLM 响应
  - 保持向后兼容，原 `/api/chat` 端点继续工作

- **前端实现流式接收和渲染**
  - 使用 EventSource 或 fetch stream 接收 SSE 数据
  - 实现文字的逐字/逐词渲染效果
  - 添加打字机动画效果

- **实现公式的流式渲染**
  - 识别未完成的 LaTeX 公式（如 `$E = mc`）
  - 延迟渲染直到公式完整（检测到闭合的 `$` 或 `$$`）
  - 使用占位符或灰度文本显示未完成的公式
  - 公式完成后自动触发 KaTeX 渲染

- **优化用户体验**
  - 流式传输过程中显示"正在输入"指示器
  - 支持中断/停止生成功能
  - 流式传输失败时的降级处理

## Capabilities

### New Capabilities

- `streaming-response`: 后端流式响应能力，支持 SSE 逐块转发 LLM 输出
- `frontend-streaming`: 前端流式接收和文字渲染，包括打字机效果和状态管理
- `streaming-formula-rendering`: 流式公式渲染，处理未完成公式的智能识别和延迟渲染

### Modified Capabilities

(无 - 当前没有相关 spec 文件，这是全新功能)

## Impact

**后端代码：**
- `backend/app/api/chat.py` - 新增 `/api/chat/stream` 端点
- `backend/app/services/rag_service.py` - 修改 LLM 调用以支持流式响应
- 新增依赖：可能需要调整 LLM API 调用方式（取决于 API 提供商的流式支持）

**前端代码：**
- `production-frontend/src/api/chat.js` - 新增流式 API 调用方法
- `production-frontend/src/stores/chat.js` - 添加流式消息状态管理
- `production-frontend/src/components/features/MessageItem.vue` - 支持增量内容更新
- `production-frontend/src/utils/markdown.js` - 优化公式流式渲染逻辑

**依赖和兼容性：**
- 后端：需要确保 LLM API 提供商支持流式响应
- 前端：EventSource 是标准 API，无需额外依赖
- 向后兼容：保持原有 `/api/chat` 端点工作，可作为降级方案

**测试和验证：**
- 需要测试纯文本、纯公式、混合内容的流式渲染
- 需要测试网络中断、超时等异常场景
- 需要验证不同公式复杂度的渲染性能
