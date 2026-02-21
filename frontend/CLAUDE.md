# CLAUDE.md

本文件为 Claude Code (claude.ai/code) 在此代码库中工作时提供指导。

## 项目概述

这是 AhaTutor 的**开发/测试版前端**，一个提供简单聊天界面的 Vue 3 应用，用于 AI 驱动的数学辅导系统。这是相比 `production-frontend/` 更简单的版本，后者具有完整的 Gemini 风格 UI 和 A2UI 支持。

**技术栈：**
- Vue 3（组合式 API）
- Vite
- Pinia（状态管理）
- Axios（HTTP 客户端）
- markdown-it（Markdown 渲染）

## 开发命令

```bash
# 安装依赖
npm install

# 启动开发服务器（运行在 http://localhost:5173）
npm run dev

# 构建生产版本
npm run build

# 预览生产构建
npm run preview

# 快速启动（Windows）
start.bat
```

## 架构设计

### 项目结构

```
src/
├── main.js              # 应用入口，Pinia 设置
├── App.vue              # 根组件，包含头部、上传、性能指标
├── api/
│   └── chat.js          # API 客户端（聊天、上传、流式）
├── components/
│   ├── MessageList.vue  # 消息显示，支持流式输出
│   └── InputBox.vue     # 消息输入框
└── stores/
    └── chat.js          # Pinia store，聊天状态和操作
```

### 核心组件

**App.vue**
- 头部包含上传按钮、清空对话、混合检索切换
- 性能指标面板（可选显示）
- 管理教材上传和全局 UI 状态

**MessageList.vue**
- 显示聊天消息，基于角色的样式
- 使用 markdown-it 渲染 Markdown 内容
- 显示来源引用及元数据（层级、内容类型、公式）
- 流式输出的光标动画
- 性能标记（检索方法、响应时间）

**InputBox.vue**
- 简单的文本输入，支持 Enter 键发送
- 加载时禁用状态
- 触发流式消息发送

**stores/chat.js**
- 消息历史管理
- 流式和非流式消息发送
- 教材上传处理
- 性能指标跟踪（混合检索 vs 传统检索）
- 混合检索切换

### API 集成

前端通过 Vite 代理与后端 `http://localhost:8000` 通信：

**使用的端点：**
- `POST /api/chat` - 非流式聊天（旧版）
- `POST /api/chat/stream` - 流式聊天，使用 SSE
- `POST /api/upload` - 上传 PDF/Markdown 教材
- `GET /api/textbooks` - 列出已上传的教材
- `GET /api/health` - 健康检查

**流式协议：**
SSE 事件解析为 JSON：
```javascript
data: {"type": "chunk", "content": "文本"}
data: {"type": "done", "sources": [...]}
data: {"type": "error", "message": "错误"}
```

### 状态管理

Pinia store（`stores/chat.js`）管理：
- `messages[]` - 聊天历史，包含角色、内容、来源、元数据
- `isLoading` - 加载状态
- `textbooks[]` - 已上传教材列表
- `useHybridSearch` - 混合检索 vs 传统检索切换
- `performanceMetrics` - 查询统计（总数、混合检索次数、平均响应时间）

### 样式设计

- 全局样式在 `App.vue` 中（scoped 和非 scoped）
- 渐变头部（紫色主题）
- 消息气泡（用户：蓝色，助手：灰色）
- 来源引用带有按类型和层级的彩色标记
- 使用 flexbox 的响应式布局

## 重要实现细节

### 流式消息流程

1. 用户通过 `InputBox.vue` 发送消息
2. `chat.js` store 调用 `sendMessageStream()`
3. 创建空的助手消息，设置 `isStreaming: true`
4. 使用原生 `fetch` API 从 `/api/chat/stream` 获取
5. 逐块读取 SSE 流
6. 实时更新消息内容
7. 完成时添加来源和性能指标

### 消息渲染

- 使用 `markdown-it` 进行 Markdown 解析
- 禁用 HTML 标签以防止 XSS
- 启用 linkify 自动转换 URL 为链接
- 无 KaTeX 插件（出于安全考虑已移除）
- 渲染错误时回退到转义的纯文本

### 性能跟踪

store 跟踪：
- 总查询数
- 混合检索次数 vs 传统检索次数
- 平均响应时间
- 指标显示在头部的可折叠面板中

### 混合检索切换

用户可以在以下模式间切换：
- **混合检索**（🚀）- BM25 + 向量相似度
- **传统检索**（🔍）- 仅向量相似度

切换状态保存在 store 中，影响所有后续查询。

## 与 production-frontend 的区别

此前端有意设计得更简单：
- 无 A2UI 组件渲染
- 无会话管理（单一对话）
- 无高级 UI 功能（仅打字指示器）
- 基础 Markdown 渲染，不含 KaTeX
- 更简单的样式和布局

如需完整功能的 UI 和 A2UI 支持，请使用 `production-frontend/`。

## 常见开发任务

### 添加新的消息类型

1. 在 `stores/chat.js` state 中更新消息结构
2. 在 `MessageList.vue` template 中添加渲染逻辑
3. 在 `MessageList.vue` scoped CSS 中添加对应样式

### 修改 API 调用

编辑 `src/api/chat.js` 以：
- 添加新端点
- 更改请求/响应格式
- 调整超时或请求头

### 更改 UI 主题

修改 `App.vue` 中的 CSS：
- 头部渐变：`.header` background
- 消息颜色：`.message.user` 和 `.message.assistant`
- 强调色：`#007AFF`（用于按钮、边框）

### 测试流式输出

1. 确保后端运行在 8000 端口
2. 检查浏览器 DevTools Network 标签中的 SSE 连接
3. 验证响应头中的 `Content-Type: text/event-stream`
4. 检查控制台中的 SSE 解析错误

## 故障排查

### Vite 代理不工作
- 验证后端运行在 `http://localhost:8000`
- 检查 `vite.config.js` 代理配置
- 重启 Vite 开发服务器

### 流式输出不显示
- 检查浏览器控制台中的 fetch 错误
- 验证 Network 标签中的 SSE 格式（应为 `data: {...}\n\n`）
- 确保 store 中的 `isStreaming` 标志设置正确

### Markdown 不渲染
- 检查 `MessageList.vue` 中的 `markdown-it` 配置
- 验证消息内容是有效的 Markdown
- 检查浏览器控制台中的渲染错误

### 性能指标不更新
- 验证 store 中的 `performanceMetrics` 对象是否被正确修改
- 检查 `responseTime` 是否正确计算
- 确保 `getPerformanceStats()` 计算值正确
