# CLAUDE.md

本文件为 Claude Code (claude.ai/code) 在此代码库中工作时提供指导。

## 项目概述

这是 AhaTutor 的**生产级前端**，采用 Gemini 风格设计的现代化 Vue 3 应用。相比 `frontend/` 的简单版本，这个版本提供完整的功能集，包括会话管理、流式渲染、KaTeX 数学公式支持、设计系统和主题切换。

**技术栈：**
- Vue 3（组合式 API）
- Vite（带路径别名 `@`）
- Pinia（状态管理 + localStorage 持久化）
- Axios（HTTP 客户端）
- markdown-it + KaTeX（Markdown 和数学公式渲染）
- 自研设计令牌系统（颜色、间距、排版、阴影）

## 开发命令

```bash
# 安装依赖
npm install

# 启动开发服务器（运行在 http://localhost:3000）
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
├── main.js                    # 应用入口，初始化主题和 Pinia
├── App.vue                    # 根组件
├── api/
│   └── chat.js                # API 客户端（流式 SSE + 降级处理）
├── components/
│   ├── base/                  # 基础组件
│   │   ├── Button.vue         # 按钮（4种变体，3种尺寸）
│   │   ├── Icon.vue           # SVG 图标系统
│   │   ├── Card.vue           # 卡片容器
│   │   └── LoadingIndicator.vue  # 加载指示器
│   └── features/              # 功能组件
│       ├── Header.vue         # 顶部导航栏
│       ├── Sidebar.vue        # 侧边栏（会话列表）
│       ├── MessageList.vue    # 消息列表容器
│       ├── MessageItem.vue    # 单条消息（AI 图标动画）
│       └── InputBox.vue       # 消息输入框
├── design/                    # 设计系统
│   ├── tokens/                # 设计令牌
│   │   ├── colors.js          # 颜色系统
│   │   ├── spacing.js         # 间距系统（4px 网格）
│   │   ├── typography.js      # 字体系统
│   │   └── shadows.js         # 阴影系统
│   ├── themes/
│   │   └── index.js           # 主题初始化和切换
│   └── styles/
│       └── global.css         # 全局样式和 CSS 变量
├── stores/
│   └── chat.js                # Pinia store（会话管理、流式渲染、打字机效果）
└── utils/
    ├── icons.js               # SVG 图标定义
    ├── markdown.js            # Markdown 渲染器（KaTeX 集成）
    └── streamingFormulaRenderer.js  # 流式公式渲染器
```

### 核心组件

**App.vue**
- 根布局容器
- 集成 Header、Sidebar、MessageList、InputBox
- 响应式布局

**Header.vue**
- 顶部导航栏
- 新建对话按钮
- 主题切换按钮
- 模式切换（quick/deep）

**Sidebar.vue**
- 会话列表
- 会话切换
- 会话删除
- 折叠/展开功能

**MessageItem.vue**
- 单条消息渲染
- AI 头像：科技感几何图标（六边形核心 + 旋转外环）
- 流式状态动画
- Markdown + KaTeX 渲染
- 智能检测已渲染内容，避免重复渲染

**MessageList.vue**
- 消息列表容器
- 自动滚动到底部
- 虚拟滚动支持（大量消息时）

**InputBox.vue**
- 多行文本输入
- Enter 发送，Shift+Enter 换行
- 发送按钮
- 停止生成按钮（流式时）

### API 集成

前端通过 Vite 代理与后端 `http://localhost:8000` 通信：

**使用的端点：**
- `POST /api/chat` - 非流式聊天（降级模式）
- `POST /api/chat/stream` - 流式聊天，使用 SSE
- `GET /api/health` - 健康检查

**流式协议（SSE）：**
```javascript
data: {"type": "chunk", "content": "文本片段"}
data: {"type": "done", "sources": [...]}
data: {"type": "error", "message": "错误描述"}
data: [DONE]  // 可选的结束标记
```

**降级策略：**
- 检测浏览器是否支持 `ReadableStream` 和 `fetch`
- 流式失败时自动降级到非流式模式
- 降级时模拟分块发送，保持 UI 一致性

### 状态管理

Pinia store（`stores/chat.js`）管理：

**状态：**
- `messages[]` - 当前对话的消息列表
- `conversations[]` - 所有会话（持久化到 localStorage）
- `currentConversationId` - 当前会话 ID
- `isStreaming` - 是否正在流式生成
- `streamingMessageId` - 正在流式生成的消息索引
- `chatMode` - 聊天模式（quick/deep）
- `typewriterQueue[]` - 打字机效果的渲染块队列
- `streamingBuffer` - 流式内容缓冲区

**核心操作：**
- `loadFromStorage()` - 从 localStorage 加载会话历史
- `saveToStorage()` - 保存会话到 localStorage
- `createNewConversation()` - 创建新会话
- `switchConversation(id)` - 切换会话
- `deleteConversation(id)` - 删除会话
- `startStreamingMessage(message)` - 发送流式消息
- `appendStreamingContent(content)` - 追加流式内容
- `processBufferSmartly()` - 智能分割内容（避免在公式中间分割）
- `startBlockTypewriter()` - 启动块级打字机效果
- `completeStreamingMessage(sources)` - 完成流式生成

### 设计系统

**颜色系统（`design/tokens/colors.js`）：**
- 主色：蓝紫色渐变 `#667eea` → `#764ba2`
- 支持亮色和暗色主题
- CSS 变量：`--color-primary`, `--color-surface`, `--color-text-primary` 等

**间距系统（`design/tokens/spacing.js`）：**
基于 4px 网格：
- `--spacing-xs`: 4px
- `--spacing-sm`: 8px
- `--spacing-md`: 16px
- `--spacing-lg`: 24px
- `--spacing-xl`: 32px

**字体系统（`design/tokens/typography.js`）：**
- 系统字体栈（中英文优化）
- 字号：`--text-xs` 到 `--text-2xl`
- 行高：`--leading-tight` 到 `--leading-loose`
- 字重：`--font-normal`, `--font-medium`, `--font-bold`

**阴影系统（`design/tokens/shadows.js`）：**
- `--shadow-sm`: 轻微阴影
- `--shadow-md`: 中等阴影
- `--shadow-lg`: 较大阴影

**主题切换：**
- 通过 `initTheme()` 初始化主题（读取 localStorage）
- 通过 `toggleTheme()` 切换主题
- 主题存储在 `<html>` 的 `data-theme` 属性

### 样式设计

- 全局样式在 `design/styles/global.css`
- 组件样式使用 scoped CSS
- 大量使用 CSS 变量，便于主题切换
- 渐变背景、圆角、阴影营造现代感
- 流畅的过渡动画（`transition`, `animation`）

## 重要实现细节

### 流式消息流程

1. 用户通过 `InputBox.vue` 发送消息
2. `chat.js` store 调用 `startStreamingMessage()`
3. 创建空的助手消息，设置 `isStreaming: true`
4. 调用 `chatAPI.streamingSendMessage()` 建立 SSE 连接
5. 接收到 chunk 时调用 `appendStreamingContent()`
6. 内容添加到 `streamingBuffer`，调用 `processBufferSmartly()` 智能分割
7. 分割后的块添加到 `typewriterQueue`
8. `startBlockTypewriter()` 启动打字机效果，逐块显示
9. 完成时调用 `completeStreamingMessage()`，保存到 localStorage

### 智能内容分割

`processBufferSmartly()` 实现了智能分割逻辑，避免在以下位置分割：
- **数学公式内部**：检测 `$...$` 和 `$$...$$`，在公式内部时不分割
- **Markdown 标题**：检测 `#` 开头的行，标题未结束时不分割
- **列表项**：检测 `1.`, `*`, `-`, `+` 开头的列表项，未结束时不分割
- **句子边界**：在中文标点（。！？）或英文标点（. ! ?）处分割
- **段落边界**：在双换行符（`\n\n`）处分割

分割后的每个块通过 `renderMarkdownStreaming()` 预渲染为 HTML，然后加入打字机队列。

### 打字机效果

块级打字机效果（`startBlockTypewriter()`）：
- 从 `typewriterQueue` 中取出预渲染的 HTML 块
- 每隔 `typewriterSpeed` ms（默认 50ms）显示一个块
- 块是完整的语义单元（句子、段落、公式），不会破坏格式
- 流式结束时，立即显示所有剩余块

### Markdown 渲染

**标准渲染（`renderMarkdown()`）：**
1. 检测内容是否已渲染（包含 KaTeX 类名），避免重复渲染
2. 解码 HTML 实体（`&lt;` → `<`）
3. 提取数学公式，用占位符替换
4. 使用 markdown-it 渲染 Markdown
5. 将占位符替换回 KaTeX 渲染的公式 HTML

**流式渲染（`renderMarkdownStreaming()`）：**
1. 检测未闭合的公式分隔符（`$` 或 `$$`），转义避免渲染错误
2. 检测未闭合的粗体/斜体标记（`**` 或 `*`），转义避免格式错误
3. 处理缩进代码块（4空格），避免列表项被误判为代码块
4. 调用标准渲染器

### 会话管理

**localStorage 结构：**
```javascript
// 会话列表
{
  "ahatutor_conversations": [
    {
      "id": "1234567890",
      "title": "什么是导数",
      "messages": [...],
      "mode": "quick",
      "createdAt": 1234567890,
      "updatedAt": 1234567890
    }
  ],
  "ahatutor_current_conversation": "1234567890"
}
```

**会话操作：**
- 新建会话：自动生成 ID，标题默认为"新对话"
- 自动标题：使用第一条用户消息作为标题（截取前30字符）
- 切换会话：加载对应的消息列表
- 删除会话：删除后自动切换到最新会话或创建新会话
- 自动保存：每次消息更新后保存到 localStorage

### AI 头像动画

MessageItem.vue 中的 AI 头像包含：
- **六边形核心**：白色半透明，脉冲动画（`pulse`）
- **外环 1**：实线圆环，顺时针旋转（`spin`，8秒）
- **外环 2**：虚线圆环，逆时针旋转（`spin-reverse`，12秒）
- **流式状态**：核心脉冲加速（`pulse-streaming`，1秒）

### KaTeX 公式渲染

- 行内公式：`$...$` → `katex.renderToString(..., {displayMode: false})`
- 块级公式：`$$...$$` → `katex.renderToString(..., {displayMode: true})`
- 占位符保护：渲染前用特殊标记替换公式，避免被 markdown-it 转义
- 错误处理：`throwOnError: false`，渲染失败时显示原始公式

## 与 frontend 的区别

此生产版前端相比开发版有以下增强：

**功能增强：**
- ✅ 会话管理（多对话、切换、删除）
- ✅ localStorage 持久化
- ✅ 完整的 KaTeX 数学公式支持
- ✅ 智能流式渲染（避免公式分割）
- ✅ 块级打字机效果
- ✅ 主题切换（亮色/暗色）
- ✅ 设计令牌系统
- ✅ SVG 图标系统（无 emoji）
- ✅ 响应式布局
- ✅ 降级处理（流式失败时自动降级）

**UI 增强：**
- ✅ Gemini 风格设计
- ✅ 科技感 AI 头像动画
- ✅ 流畅的过渡动画
- ✅ 侧边栏会话列表
- ✅ 更精致的样式和排版

## 常见开发任务

### 添加新的基础组件

1. 在 `src/components/base/` 创建组件文件
2. 使用设计令牌（CSS 变量）定义样式
3. 支持亮色和暗色主题
4. 添加必要的 props 和 emits
5. 在 README.md 中添加使用示例

### 修改设计令牌

编辑 `src/design/tokens/` 中的文件：
- `colors.js` - 修改颜色
- `spacing.js` - 修改间距
- `typography.js` - 修改字体
- `shadows.js` - 修改阴影

修改后需要在 `global.css` 中更新对应的 CSS 变量。

### 添加新的 SVG 图标

1. 在 `src/utils/icons.js` 中添加 SVG 路径
2. 在 `Icon.vue` 组件中使用：`<Icon name="your-icon" />`

### 修改流式渲染逻辑

编辑 `src/stores/chat.js`：
- `processBufferSmartly()` - 修改分割逻辑
- `startBlockTypewriter()` - 修改打字机速度
- `typewriterSpeed` - 调整显示速度（默认 50ms）

### 修改 Markdown 渲染

编辑 `src/utils/markdown.js`：
- `renderMarkdown()` - 修改标准渲染逻辑
- `renderMarkdownStreaming()` - 修改流式渲染逻辑
- `renderMath()` - 修改公式渲染逻辑

### 添加新的主题

1. 在 `src/design/tokens/colors.js` 中定义新主题颜色
2. 在 `src/design/themes/index.js` 中添加主题切换逻辑
3. 在 `global.css` 中添加对应的 CSS 变量

### 测试流式输出

1. 确保后端运行在 8000 端口
2. 打开浏览器 DevTools → Network 标签
3. 发送消息，查看 `/api/chat/stream` 请求
4. 验证响应头：`Content-Type: text/event-stream`
5. 查看 Console 中的 SSE 解析日志
6. 观察打字机效果和公式渲染

## 故障排查

### Vite 代理不工作
- 验证后端运行在 `http://localhost:8000`
- 检查 `vite.config.js` 中的 proxy 配置
- 重启 Vite 开发服务器

### 流式输出不显示
- 检查浏览器控制台中的 fetch 错误
- 验证 SSE 格式（应为 `data: {...}\n\n`）
- 检查 `isStreaming` 状态是否正确
- 查看 `typewriterQueue` 是否有内容

### 公式渲染错误
- 检查 KaTeX 是否正确加载
- 查看控制台中的 KaTeX 错误
- 验证公式语法是否正确
- 检查占位符是否被正确替换

### 会话无法保存
- 检查 localStorage 是否可用
- 查看控制台中的存储错误
- 验证 `saveToStorage()` 是否被调用
- 检查 localStorage 配额是否已满

### 主题切换不生效
- 检查 `<html>` 的 `data-theme` 属性
- 验证 CSS 变量是否正确定义
- 查看 `initTheme()` 是否在 main.js 中调用
- 检查 localStorage 中的主题设置

### 打字机效果卡顿
- 调整 `typewriterSpeed`（增大值以减慢速度）
- 检查 `processBufferSmartly()` 的分割逻辑
- 查看 `typewriterQueue` 的长度
- 优化渲染性能（减少 DOM 操作）

### 路径别名不工作
- 检查 `vite.config.js` 中的 `resolve.alias` 配置
- 确保使用 `@/` 前缀导入模块
- 重启 Vite 开发服务器

## 性能优化

- **代码分割**：Vite 自动分割 vue、pinia、markdown-it
- **懒加载**：组件按需加载
- **虚拟滚动**：大量消息时使用虚拟滚动
- **防抖节流**：输入框使用防抖
- **缓存渲染**：已渲染的 HTML 不重复渲染
- **CSS 变量**：减少样式计算
- **打字机优化**：块级显示，减少 DOM 更新频率

## 部署

### 构建生产版本

```bash
npm run build
```

构建产物输出到 `dist/` 目录。

### Nginx 配置示例

```nginx
server {
    listen 80;
    server_name your-domain.com;
    root /var/www/production-frontend/dist;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}
```

### 环境变量

如需配置 API 端点，修改 `vite.config.js` 中的 proxy 配置，或在生产环境中通过 Nginx 反向代理。
