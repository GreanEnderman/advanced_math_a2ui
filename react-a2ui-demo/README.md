# React A2UI Demo

A2UI 交互界面原型 - 使用 React 和 Mantine 构建的大模型输出解析与渲染演示。

## 项目结构

```
react-a2ui-demo/
├── src/
│   ├── components/
│   │   └── MathA2UIChat.tsx    # 核心渲染组件
│   ├── types/
│   │   └── a2ui.types.ts        # A2UI 类型定义
│   ├── utils/
│   │   └── a2uiParser.ts        # A2UI 消息解析工具
│   ├── App.tsx                   # 根组件
│   └── main.tsx                  # 应用入口
├── public/                       # 静态资源
├── index.html                    # HTML 模板
├── vite.config.js               # Vite 配置
├── tsconfig.json                # TypeScript 配置
└── package.json                 # 项目配置
```

## 快速开始

### 安装依赖

```bash
npm install
```

### 启动开发服务器

```bash
npm run dev
```

访问 http://localhost:3000（默认显示智能聊天模式）

### 路由说明

项目支持两种模式：

1. **静态 Demo** (`/static-demo`) - JSON 输入测试模式
2. **智能聊天** (`/agent-chat`) - 集成 RAG 后端的完整对话模式

默认启动智能聊天模式，可在页面内切换。

## 功能说明

### 模式对比

#### 静态 Demo 模式
- 手动输入 A2UI JSON 进行测试
- 支持所有 9 种 Mantine 组件渲染
- 适合快速验证组件效果
- 无需后端连接

#### 智能聊天模式
- 集成后端 RAG 系统（`/api/chat/stream`）
- 流式显示 LLM 输出（打字机效果）
- 支持 A2UI 双向交互（点击按钮自动反馈给 LLM）
- 会话管理和历史记录
- 支持教材检索和智能路由

### 核心功能

#### 1. 流式解析器
- [StreamingA2UIParser](react-a2ui-demo/src/utils/streamingA2UIParser.ts) - 处理跨标签的 A2UI 消息
- 自动去重（哈希前 50 字符）
- 增量解析，只解析完整标签

#### 2. 通信层
- [ChatClient](react-a2ui-demo/src/api/chatClient.ts) - SSE 客户端封装
- 支持单轮对话、流式对话、Action 反馈
- 自动重连和错误处理

#### 3. 状态管理
- [ChatStore](react-a2ui-demo/src/stores/chatStore.ts) - Zustand 状态管理
- 对话历史持久化（localStorage）
- 会话 ID 管理

#### 4. 双向交互
- [useA2UIInteraction](react-a2ui-demo/src/hooks/useA2UIInteraction.ts) - Action 反馈处理
- 自动将用户操作转换为消息发送给 LLM
- 实现对话回路

#### 5. 智能聊天组件
- [MathAgentChat](react-a2ui-demo/src/components/MathAgentChat.tsx) - 完整的聊天界面
- 流式文本显示
- A2UI 动态渲染
- 历史记录展示

## 后端集成

### 连接现有 RAG 后端

项目已包含完整的 FastAPI RAG 系统：
- SSE 流式接口：`/api/chat/stream`
- 会话管理：`/api/sessions`
- 教材检索和智能路由

前端 [ChatClient](react-a2ui-demo/src/api/chatClient.ts) 已配置对接这些接口。

### Prompt 约束（可选）

建议在后端添加 A2UI 格式约束，确保 LLM 输出符合协议。

详见计划文档：`C:\Users\Grean\.claude\plans\velvet-juggling-catmull.md`

## 核心功能

## 功能说明

### JSON 输入渲染器

提供一个交互式界面，你可以：

1. **输入 JSON** - 在文本框中输入 A2UI 消息 JSON 数组
2. **使用默认示例** - 点击按钮加载预置示例
3. **解析并渲染** - 点击按钮实时解析并渲染 UI
4. **查看解析结果** - 显示格式化后的 JSON

## A2UI 消息协议

A2UI 使用 JSON 格式的消息协议来描述 UI 组件：

### 消息类型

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

### 支持的组件类型

#### Card - 卡片容器
```json
{
  "id": "root",
  "component": {
    "Card": {
      "padding": "md",
      "children": ["txt"]
    }
  }
}
```

#### Text - 文本显示
```json
{
  "id": "txt",
  "component": {
    "Text": {
      "text": { "literalString": "你想查看哪个推导步骤？" },
      "usageHint": "h4"
    }
  }
}
```

#### Group - 布局组
```json
{
  "id": "btns",
  "component": {
    "Group": {
      "mt": "sm",
      "children": ["b1", "b2"]
    }
  }
}
```

#### Button - 交互按钮
```json
{
  "id": "b1",
  "component": {
    "Button": {
      "child": "l1",
      "variant": "filled",
      "action": { "name": "step_1" }
    }
  }
}
```

#### Code - 代码显示
```json
{
  "id": "code1",
  "component": {
    "Code": {
      "block": true,
      "text": { "literalString": "const x = 1;" }
    }
  }
}
```

#### Badge - 标签/徽章
```json
{
  "id": "badge1",
  "component": {
    "Badge": {
      "color": "green",
      "text": { "literalString": "已完成" }
    }
  }
}
```

#### Box - 容器盒子
```json
{
  "id": "box1",
  "component": {
    "Box": {
      "style": { "padding": "10px", "backgroundColor": "#f0f0f0" },
      "children": ["txt1"]
    }
  }
}
```

#### Paper - 纸张容器
```json
{
  "id": "paper1",
  "component": {
    "Paper": {
      "p": "md",
      "withBorder": true,
      "shadow": "sm",
      "children": ["content1"]
    }
  }
}
```

#### NumberInput - 数字输入
```json
{
  "id": "num1",
  "component": {
    "NumberInput": {
      "placeholder": "输入数值",
      "value": 0,
      "onChange": { "name": "number_change" }
    }
  }
}
```

### 完整示例

```json
[
  {
    "beginRendering": { "surfaceId": "math-1", "root": "root" }
  },
  {
    "surfaceUpdate": {
      "surfaceId": "math-1",
      "components": [
        {
          "id": "root",
          "component": { "Card": { "padding": "md", "children": ["txt", "btns"] } }
        },
        {
          "id": "txt",
          "component": { "Text": { "text": { "literalString": "你想查看哪个推导步骤？" }, "usageHint": "h4" } }
        },
        {
          "id": "btns",
          "component": { "Group": { "mt": "sm", "children": ["b1", "b2"] } }
        },
        {
          "id": "b1",
          "component": { "Button": { "child": "l1", "action": { "name": "step_1" } } }
        },
        {
          "id": "b2",
          "component": { "Button": { "child": "l2", "variant": "outline", "action": { "name": "step_2" } } }
        },
        { "id": "l1", "component": { "Text": { "text": { "literalString": "定义法" } } } },
        { "id": "l2", "component": { "Text": { "text": { "literalString": "几何法" } } } }
      ]
    }
  }
]
```

## 核心功能

### 1. JSON 解析器
直接解析 A2UI 消息 JSON 数组，无需额外的标签包装

### 2. 组件渲染
支持以下 Mantine 组件：
- **Card** - 卡片容器
- **Text** - 文本显示（支持 usageHint: "h4" 渲染为标题）
- **Group** - 水平/垂直布局
- **Button** - 交互按钮（支持 variant 和 action）
- **Code** - 代码显示（支持 block 模式）
- **Badge** - 标签/徽章（支持 color）
- **Box** - 容器盒子（支持 style）
- **Paper** - 纸张容器（支持 p, withBorder, shadow）
- **NumberInput** - 数字输入（支持 onChange action）

### 3. 动作处理
当用户点击按钮时，触发 `action` 回调：
```typescript
const handleAction = (action: Action) => {
  console.log('Action:', action.name);  // 输出: "step_1"
  // 发送动作到后端处理
};
```

### 4. 错误提示
JSON 格式错误时显示友好的错误提示

## 下一步：接入 RAG

### 后端集成

在你的 RAG 后端（如 LangChain 或 Python 脚本）中，按照上述 JSON 格式生成 A2UI 消息：

```python
def generate_a2ui_response():
    # 生成 A2UI JSON
    a2ui_messages = [
        {
            "beginRendering": {"surfaceId": "math-1", "root": "root"}
        },
        {
            "surfaceUpdate": {
                "surfaceId": "math-1",
                "components": [...]
            }
        }
    ]
    return json.dumps(a2ui_messages)
```

### 前端集成

将 JSON 解析逻辑挂载到聊天流（WebSocket/SSE）的 `onMessage` 回调中：

```typescript
const onMessage = (data: string) => {
  try {
    const messages = JSON.parse(data);
    if (Array.isArray(messages)) {
      setA2uiMessages(messages);
    }
  } catch (error) {
    console.error('解析失败:', error);
  }
};
```

## 技术栈

- **React 19** - UI 框架
- **TypeScript** - 类型安全
- **Mantine 7** - UI 组件库
- **Vite** - 构建工具
- **Emotion** - CSS-in-JS

## 许可证

MIT
