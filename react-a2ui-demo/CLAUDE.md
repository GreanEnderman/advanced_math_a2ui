# CLAUDE.md

本文件为 Claude Code (claude.ai/code) 在此代码库中工作时提供指导。

## 项目概述

这是 AhaTutor 的 **React A2UI Demo**，一个用于演示和测试 A2UI（自适应代理 UI）协议的前端应用。A2UI 是一种允许 LLM 在聊天回复中生成交互式 UI 组件的协议，支持按钮、输入框、卡片等组件。

**技术栈：**
- React 19（UI 框架）
- TypeScript（类型安全）
- Mantine 7（UI 组件库）
- Zustand（状态管理 + localStorage 持久化）
- Vite（构建工具）
- markdown-it + KaTeX（Markdown 和数学公式渲染）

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
react-a2ui-demo/
├── src/
│   ├── main.tsx                    # 应用入口
│   ├── App.tsx                     # 根组件（渲染 MathAgentChat）
│   ├── components/
│   │   ├── MathA2UIChat.tsx        # 静态 Demo 组件（JSON 输入测试）
│   │   ├── MathAgentChat.tsx       # 智能聊天组件（集成后端）
│   │   └── SimpleChat.tsx          # 简单聊天组件（无 A2UI）
│   ├── api/
│   │   └── chatClient.ts           # 聊天 API 客户端（SSE 封装）
│   ├── stores/
│   │   └── chatStore.ts            # Zustand 状态管理（对话历史）
│   ├── hooks/
│   │   └── useA2UIInteraction.ts   # A2UI 交互 Hook（Action 反馈）
│   ├── types/
│   │   └── a2ui.types.ts           # A2UI 类型定义
│   └── utils/
│       ├── a2uiParser.ts           # A2UI 消息解析器（静态）
│       └── streamingA2UIParser.ts  # 流式 A2UI 解析器
├── public/                         # 静态资源
├── index.html                      # HTML 模板
├── vite.config.js                  # Vite 配置（代理到后端）
├── tsconfig.json                   # TypeScript 配置
├── package.json                    # 项目配置
├── README.md                       # 项目文档
└── FIX_GUIDE.md                    # 修复指南
```

### 核心组件

**MathAgentChat.tsx（智能聊天组件）**
- 完整的聊天界面
- 集成后端 RAG 系统（`/api/chat/stream`）
- 流式显示 LLM 输出（打字机效果）
- A2UI 动态渲染
- 双向交互（点击按钮自动反馈给 LLM）
- 会话管理和历史记录
- Markdown + KaTeX 渲染

**MathA2UIChat.tsx（静态 Demo 组件）**
- JSON 输入测试模式
- 手动输入 A2UI JSON 进行测试
- 支持所有 9 种 Mantine 组件渲染
- 适合快速验证组件效果
- 无需后端连接

**SimpleChat.tsx（简单聊天组件）**
- 基础聊天界面
- 无 A2UI 支持
- 仅显示纯文本消息

### 核心工具

**chatClient.ts（聊天 API 客户端）**
- SSE 客户端封装
- 支持单轮对话、流式对话、Action 反馈
- 自动重连和错误处理
- 接口：
  - `sendMessage()` - 发送单条消息（非流式）
  - `streamChat()` - 发起流式对话
  - `sendActionFeedback()` - 发送 Action 反馈
  - `createSession()` - 创建新会话
  - `closeSession()` - 关闭会话

**streamingA2UIParser.ts（流式解析器）**
- 处理跨标签的 A2UI 消息
- 自动去重（哈希前 50 字符）
- 增量解析，只解析完整标签
- 分离纯文本和 A2UI 消息
- 方法：
  - `processChunk()` - 处理流式数据块
  - `reset()` - 重置解析器状态
  - `getBuffer()` - 获取当前缓冲区

**a2uiParser.ts（静态解析器）**
- 从完整文本中提取 A2UI 消息
- 移除 A2UI 标签，获取纯文本
- 方法：
  - `extractA2UIMessages()` - 提取 A2UI 消息
  - `stripA2UITags()` - 移除 A2UI 标签

**chatStore.ts（状态管理）**
- Zustand 状态管理
- 对话历史持久化（localStorage）
- 会话 ID 管理
- Markdown + KaTeX 渲染
- 状态：
  - `messages` - 消息列表
  - `sessionId` - 当前会话 ID
  - `isLoading` - 加载状态
- 操作：
  - `addMessage()` - 添加消息
  - `updateLastMessage()` - 更新最后一条消息
  - `clearMessages()` - 清空消息
  - `setSessionId()` - 设置会话 ID

**useA2UIInteraction.ts（交互 Hook）**
- Action 反馈处理
- 自动将用户操作转换为消息发送给 LLM
- 实现对话回路
- 使用方式：
  ```typescript
  const handleAction = useA2UIInteraction(sessionId, onNewMessage);
  ```

### A2UI 协议

**消息格式：**
A2UI 消息包裹在 `<a2ui_surface>` 标签内，使用 JSON 数组格式：

```
自然语言解释...

<a2ui_surface>[{"beginRendering":{"surfaceId":"quiz1","root":"card"}},{"surfaceUpdate":{"surfaceId":"quiz1","components":[...]}}]</a2ui_surface>
```

**消息类型：**

1. **beginRendering** - 开始渲染新的 Surface
```json
{
  "beginRendering": {
    "surfaceId": "math-1",
    "root": "root"
  }
}
```

2. **surfaceUpdate** - 更新 Surface 中的组件
```json
{
  "surfaceUpdate": {
    "surfaceId": "math-1",
    "components": [
      {
        "id": "root",
        "component": {
          "Card": {
            "padding": "md",
            "children": ["txt", "btns"]
          }
        }
      }
    ]
  }
}
```

**支持的组件：**

1. **Card** - 卡片容器
   - Props: `padding` (sm/md/lg), `children` (组件 ID 数组)

2. **Text** - 文本显示
   - Props: `text` (literalString), `usageHint` (h1/h2/h3/h4/h5/h6/body)

3. **Group** - 布局组（横向/纵向）
   - Props: `mt` (间距), `justify` (对齐), `children` (组件 ID 数组)

4. **Button** - 交互按钮
   - Props: `label` (文本) 或 `child` (子组件 ID), `variant` (filled/outline/light), `action` (动作定义)

5. **Code** - 代码显示
   - Props: `block` (true/false), `text` (literalString) 或 `child` (子组件 ID)

6. **Badge** - 标签/徽章
   - Props: `color` (blue/red/green/gray), `text` (literalString) 或 `child` (子组件 ID)

7. **Box** - 容器盒子
   - Props: `style` (CSS 样式对象), `mt` (间距), `children` (组件 ID 数组)

8. **Paper** - 纸张容器
   - Props: `p` (padding), `withBorder` (布尔值), `shadow` (sm/md/lg), `children` (组件 ID 数组)

9. **NumberInput** - 数字输入
   - Props: `placeholder` (占位符), `value` (初始值), `onChange` (动作定义)

**Action 定义：**
```json
{
  "action": {
    "name": "check_answer",
    "context": [
      {
        "key": "user_val",
        "value": {
          "path": "input"
        }
      }
    ]
  }
}
```

## 重要实现细节

### 流式解析流程

1. 用户发送消息
2. 建立 SSE 连接到 `/api/chat/stream`
3. 接收流式数据块（chunk）
4. `StreamingA2UIParser` 处理每个 chunk：
   - 累积到缓冲区
   - 匹配完整的 `<a2ui_surface>` 标签
   - 解析 JSON，提取 A2UI 消息
   - 分离纯文本增量
5. 更新 UI：
   - 纯文本追加到消息内容
   - A2UI 消息渲染为交互组件
6. 完成时重置解析器

### 双向交互流程

1. 用户点击 A2UI 按钮
2. 触发 `onAction` 回调
3. `useA2UIInteraction` Hook 处理：
   - 构造反馈消息（如 "用户选择了：定义法"）
   - 调用 `chatClient.sendActionFeedback()`
   - 发送到 `/api/chat/stream`（带 session_id）
4. 后端接收反馈，生成新回复
5. 前端接收流式响应，更新 UI
6. 循环往复，实现对话回路

### Markdown 渲染

**标准渲染：**
1. 提取数学公式，用占位符替换
2. 使用 markdown-it 渲染 Markdown
3. 将占位符替换回 KaTeX 渲染的公式 HTML

**流式渲染：**
1. 检测未闭合的公式分隔符（`$` 或 `$$`），转义避免渲染错误
2. 检测未闭合的粗体/斜体标记（`**` 或 `*`），转义避免格式错误
3. 调用标准渲染器

### 会话管理

**localStorage 结构：**
```typescript
{
  "chat-messages": [
    {
      "role": "user" | "assistant",
      "content": "消息内容",
      "a2uiMessages": [...],  // 可选
      "timestamp": 1234567890
    }
  ],
  "chat-session-id": "session_123"
}
```

**会话操作：**
- 创建会话：调用 `/api/sessions`，获取 session_id
- 发送消息：携带 session_id 到 `/api/chat/stream`
- 加载历史：从 localStorage 读取
- 清空历史：清除 localStorage

### 组件渲染

**ComponentRenderer 递归渲染：**
1. 根据组件 ID 查找组件定义
2. 根据组件类型（Card/Text/Button 等）渲染对应的 Mantine 组件
3. 如果有 children，递归渲染子组件
4. 如果有 action，绑定 onClick 事件

**示例：**
```typescript
// Card 组件
if (component.Card) {
  return (
    <Card padding={component.Card.padding}>
      {component.Card.children?.map(childId => (
        <ComponentRenderer
          key={childId}
          componentId={childId}
          components={components}
          onAction={onAction}
        />
      ))}
    </Card>
  );
}
```

## 常见开发任务

### 添加新的 A2UI 组件

1. 在 `src/types/a2ui.types.ts` 中定义组件类型
2. 在 `src/components/MathA2UIChat.tsx` 或 `MathAgentChat.tsx` 的 `ComponentRenderer` 中添加渲染逻辑
3. 更新 README.md 中的组件列表

### 修改流式解析逻辑

编辑 `src/utils/streamingA2UIParser.ts`：
- `processChunk()` - 修改解析逻辑
- 调整正则表达式匹配规则
- 修改去重策略

### 修改 API 客户端

编辑 `src/api/chatClient.ts`：
- 添加新的 API 方法
- 修改请求参数
- 调整错误处理

### 修改状态管理

编辑 `src/stores/chatStore.ts`：
- 添加新的状态字段
- 添加新的操作方法
- 修改持久化逻辑

### 修改 Markdown 渲染

编辑 `src/stores/chatStore.ts`：
- `renderMath()` - 修改公式渲染逻辑
- `renderMarkdownStreaming()` - 修改流式渲染逻辑
- 调整 markdown-it 配置

### 测试 A2UI 组件

**使用静态 Demo 模式：**
1. 修改 `src/App.tsx`，渲染 `MathA2UIChat` 组件
2. 在文本框中输入 A2UI JSON
3. 点击"解析并渲染"按钮
4. 查看渲染效果

**使用智能聊天模式：**
1. 确保后端运行在 8000 端口
2. 启动前端（默认模式）
3. 发送消息，观察 A2UI 渲染
4. 点击按钮，观察反馈流程

### 调试流式解析

**查看解析日志：**
打开浏览器控制台，查看以下日志：
- `[A2UI] 成功解析 A2UI 消息，数量: X`
- `[A2UI] JSON 解析失败: ...`
- `[A2UI] 解析器已重置`

**查看缓冲区内容：**
```typescript
const parser = new StreamingA2UIParser();
console.log(parser.getBuffer());
```

**查看 SSE 数据：**
打开浏览器 DevTools → Network 标签 → 查看 `/api/chat/stream` 请求 → 查看 EventStream 数据。

## 故障排查

### 前端无法启动

**检查 Node.js 版本：**
```bash
node --version  # 需要 Node 16+
```

**删除依赖重新安装：**
```bash
rm -rf node_modules package-lock.json
npm install
```

**检查端口占用：**
```bash
# Unix/Mac
lsof -i :3000

# Windows
netstat -ano | findstr :3000
```

### A2UI 组件不渲染

**检查 JSON 格式：**
- 确保 JSON 是有效的
- 确保包裹在 `<a2ui_surface>` 标签内
- 确保是数组格式 `[{...}, {...}]`

**检查组件定义：**
- 确保所有组件都有唯一的 ID
- 确保 children 引用的组件 ID 存在
- 确保组件类型拼写正确（Card/Text/Button 等）

**查看控制台错误：**
打开浏览器控制台，查看是否有解析错误或渲染错误。

### 流式输出不显示

**检查后端连接：**
- 确保后端运行在 8000 端口
- 检查 `vite.config.js` 中的 proxy 配置
- 查看 Network 标签中的 `/api/chat/stream` 请求

**检查 SSE 格式：**
- 确保响应头是 `Content-Type: text/event-stream`
- 确保数据格式是 `data: {...}\n\n`

**检查解析器状态：**
- 确保每次新对话时调用 `parser.reset()`
- 查看解析器缓冲区是否正常累积

### Action 反馈不工作

**检查 session_id：**
- 确保会话已创建
- 确保 session_id 正确传递

**检查 Action 定义：**
- 确保 action.name 存在
- 确保 onAction 回调正确绑定

**查看网络请求：**
- 打开 Network 标签
- 查看 `/api/chat/stream` 请求
- 确认请求体包含 session_id 和 message

### Markdown 不渲染

**检查 markdown-it 配置：**
编辑 `src/stores/chatStore.ts`，确保 markdown-it 正确初始化。

**检查 KaTeX 加载：**
确保 KaTeX CSS 已加载（在 `index.html` 中）。

**查看控制台错误：**
查看是否有 KaTeX 渲染错误。

### 会话历史丢失

**检查 localStorage：**
```javascript
console.log(localStorage.getItem('chat-messages'));
console.log(localStorage.getItem('chat-session-id'));
```

**清空 localStorage：**
```javascript
localStorage.clear();
```

**检查持久化配置：**
编辑 `src/stores/chatStore.ts`，确保 Zustand persist 中间件正确配置。

## 性能优化

**减少重渲染：**
- 使用 `React.memo` 包裹组件
- 使用 `useMemo` 缓存计算结果
- 使用 `useCallback` 缓存回调函数

**优化流式解析：**
- 减少正则表达式匹配次数
- 使用哈希去重，避免重复解析
- 增量更新，只处理新增部分

**优化 Markdown 渲染：**
- 缓存渲染结果
- 避免重复渲染已渲染的内容
- 使用 Web Worker 进行渲染（可选）

**减少 localStorage 写入：**
- 使用防抖（debounce）延迟写入
- 只在必要时写入
- 压缩存储数据

## 后端集成

### 连接现有 RAG 后端

项目已配置对接 AhaTutor 后端：
- SSE 流式接口：`/api/chat/stream`
- 会话管理：`/api/sessions`
- 教材检索和智能路由

**Vite 代理配置（`vite.config.js`）：**
```javascript
export default defineConfig({
  server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true
      }
    }
  }
});
```

### Prompt 约束

建议在后端添加 A2UI 格式约束，确保 LLM 输出符合协议：

**系统提示词示例：**
```
你的回复必须由两部分组成：

1. 自然语言部分：使用 Markdown 编写，提供数学公式（LaTeX 格式 $$...$$）

2. 交互 UI 部分：必须包裹在 <a2ui_surface> 标签内，使用单行紧凑 JSON 格式

示例：
导数的定义是...

<a2ui_surface>[{"beginRendering":{"surfaceId":"quiz1","root":"card"}},{"surfaceUpdate":{"surfaceId":"quiz1","components":[...]}}]</a2ui_surface>
```

## 部署

### 构建生产版本

```bash
npm run build
```

构建产物输出到 `dist/` 目录。

### 部署到静态服务器

将 `dist/` 目录的内容部署到 Nginx、Apache 等静态文件服务器。

### Nginx 配置示例

```nginx
server {
    listen 80;
    server_name demo.your-domain.com;
    root /var/www/react-a2ui-demo/dist;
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

## 相关文档

- **README.md** - 项目文档和使用说明
- **FIX_GUIDE.md** - 修复指南
- **test-api.html** - API 测试页面
- **verify-fix.js** - 验证脚本

## 技术细节

### TypeScript 类型定义

**A2UIMessage 类型：**
```typescript
export type A2UIMessage =
  | { beginRendering: { surfaceId: string; root: string } }
  | { surfaceUpdate: { surfaceId: string; components: Component[] } };
```

**Component 类型：**
```typescript
export interface Component {
  id: string;
  component: {
    Card?: CardProps;
    Text?: TextProps;
    Button?: ButtonProps;
    // ... 其他组件
  };
}
```

**Action 类型：**
```typescript
export interface Action {
  name: string;
  context?: Array<{
    key: string;
    value: { path: string };
  }>;
}
```

### Zustand 持久化

使用 `zustand/middleware` 的 `persist` 中间件：
```typescript
export const useChatStore = create<ChatStore>()(
  persist(
    (set, get) => ({
      // state and actions
    }),
    {
      name: 'chat-storage',
      partialize: (state) => ({
        messages: state.messages,
        sessionId: state.sessionId
      })
    }
  )
);
```

### SSE 客户端实现

使用原生 `fetch` API 和 `ReadableStream`：
```typescript
const response = await fetch('/api/chat/stream', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ message, session_id })
});

const reader = response.body.getReader();
const decoder = new TextDecoder();

while (true) {
  const { done, value } = await reader.read();
  if (done) break;

  const chunk = decoder.decode(value);
  onChunk(chunk);
}
```

## 最佳实践

1. **每次新对话重置解析器**：避免旧数据污染
2. **使用 session_id 管理会话**：确保多轮对话正确关联
3. **处理解析错误**：优雅降级，显示原始文本
4. **缓存渲染结果**：避免重复渲染
5. **使用 TypeScript**：确保类型安全
6. **添加日志**：便于调试和排查问题
7. **测试边界情况**：不完整的 JSON、跨标签的消息等
