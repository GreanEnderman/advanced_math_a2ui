## Context

### Current State
项目现有的 `frontend/` 目录是一个功能完整的前端应用，使用 Vue 3 + Vite + Pinia + axios 技术栈。该前端主要用于开发测试，包含完整的对话功能、教材上传、性能监控等功能。界面采用渐变色设计，使用了大量 emoji。

### Stakeholders
- **开发团队**: 需要维护两个前端应用（开发测试版和生产版）
- **最终用户**: 需一个简洁、专业的生产级界面
- **后端服务**: API 保持不变，两个前端共享相同的后端

### Constraints
- 必须与现有 API 完全兼容，不能修改后端
- 必须使用相同的技术栈以降低维护成本
- 严格禁止使用 emoji
- 必须实现 Gemini 风格的现代化设计
- 需要支持响应式布局和暗黑模式

## Goals / Non-Goals

**Goals:**
- 创建独立的生产级前端应用（production-frontend/）
- 实现 Gemini 风格的设计系统（简洁、现代、柔和配色）
- 保持与现有 frontend 相同的功能和技术架构
- 提供更好的用户体验和视觉呈现
- 支持响应式设计和暗黑模式
- 完全移除 emoji，使用 SVG 图标替代

**Non-Goals:**
- 不修改后端 API
- 不改变现有 frontend 的功能
- 不引入新的第三方 UI 框架（保持轻量级）
- 不实现复杂的用户认证系统（保持简单）
- 不添加高级功能如多语言支持（仅中文）

## Decisions

### 1. 目录结构决策
**选择**: 创建独立的 production-frontend/ 目录，与 frontend/ 并列

**理由**:
- 清晰分离开发测试环境和生产环境
- 可以独立部署和版本控制
- 便于团队同时维护两个版本
- 避免代码混淆和配置冲突

**替代方案**:
- 在 frontend/ 内部使用环境变量控制样式: 被拒绝，因为代码复杂度高，容易出错
- 创建 monorepo 结构: 被拒绝，当前项目规模不需要这种复杂性

### 2. 设计系统架构
**选择**: 创建独立的 `@/design` 模块，包含设计令牌（Design Tokens）和基础组件

**理由**:
- 设计令牌可以集中管理颜色、间距、字体等变量
- 便于后续维护和主题切换
- 支持暗黑模式实现
- 符合现代设计系统最佳实践

**实现**:
```
production-frontend/src/design/
  ├── tokens/          # 设计令牌
  │   ├── colors.js    # 颜色定义（亮色/暗色）
  │   ├── spacing.js   # 间距系统
  │   ├── typography.js # 字体系统
  │   └── shadows.js   # 阴影效果
  ├── mixins/          # 样式混入
  └── themes/          # 主题配置
```

### 3. 组件复用策略
**选择**: 复制现有 frontend 的核心逻辑，但完全重写 UI 组件

**理由**:
- API 层（chat.js）可以完全复用
- Store 逻辑大部分可以复用，但需移除 emoji
- UI 组件需要完全重写以符合 Gemini 设计风格
- 平衡了开发效率和设计一致性

**复用组件**:
- API 模块: 100% 复用
- Store 逻辑: 90% 复用（移除 emoji 和性能监控面板）
- UI 组件: 0% 复用（完全重写）

### 4. 颜色系统决策
**选择**: 使用柔和的蓝紫色调作为主色，中性灰作为辅助色

**理由**:
- Gemini 风格的核心特征是柔和、不饱和的色彩
- 蓝紫色传达科技感和专业性
- 适合教育场景，不会过于活泼或严肃

**颜色定义**:
```javascript
// 亮色模式
const colors = {
  primary: {
    50: '#E8EAF6',
    100: '#C5C9E8',
    500: '#5C6BC0',  // 主色
    600: '#3949AB',
  },
  neutral: {
    50: '#FAFAFA',   // 背景色
    100: '#F5F5F5',
    800: '#424242',  // 正文
    900: '#212121',  // 标题
  }
}

// 暗色模式
const darkColors = {
  primary: {
    500: '#7986CB',
  },
  neutral: {
    50: '#121212',   // 背景色
    800: '#E0E0E0',  // 正文
    900: '#FFFFFF',  // 标题
  }
}
```

### 5. 图标系统决策
**选择**: 使用内联 SVG 图标，创建统一的图标组件

**理由**:
- SVG 图标清晰度高，可缩放
- 完全可控样式和颜色
- 不依赖外部图标库，减少依赖
- 符合"无 emoji"要求

**实现**:
```javascript
// components/base/Icon.vue
// 图标配置文件
// utils/icons.js 导出所有 SVG 路径
```

### 6. 动画系统决策
**选择**: 使用 CSS 过渡和 Vue 的 Transition 组件

**理由**:
- CSS 过渡性能好，不阻塞主线程
- Vue Transition 组件与框架深度集成
- 避免引入额外的动画库
- 可以实现流畅的 60fps 动画

**标准动画时长**:
- 快速反馈: 150ms (hover, focus)
- 常规过渡: 250ms (modal, sidebar)
- 消息动画: 300ms (message appear)

### 7. 暗黑模式实现
**选择**: 使用 CSS 变量 + data-theme 属性切换

**理由**:
- CSS 变量动态切换性能好
- 不需要重新渲染组件
- 代码简洁，易于维护
- 支持系统主题检测

**实现**:
```javascript
// 在根元素设置
document.documentElement.setAttribute('data-theme', 'dark')
// CSS 中使用
color: var(--color-text-primary)
```

### 8. 响应式布局决策
**选择**: 使用 CSS Grid + Flexbox，断点参考 Material Design

**理由**:
- 现代浏览器广泛支持
- Grid 适合整体布局，Flexbox 适合组件
- Material Design 断点是业界标准

**断点定义**:
```javascript
const breakpoints = {
  xs: '0px',
  sm: '600px',   // 手机横屏
  md: '900px',   // 平板
  lg: '1200px',  // 桌面
  xl: '1536px'   // 大屏
}
```

### 9. 性能优化策略
**选择**: 代码分割 + 懒加载 + 静态资源优化

**理由**:
- 首屏加载时间影响用户体验
- Vite 原生支持代码分割
- Markdown-it 可异步加载

**具体措施**:
- 路由懒加载（如果有路由）
- Markdown 渲染器按需加载
- 图片使用 WebP 格式
- 启用 Gzip/Brotli 压缩

## Risks / Trade-offs

### Risk 1: 维护两套前端代码增加工作量
**缓解措施**:
- 创建共享工具包，提取公共逻辑
- 使用脚本同步 API 层和核心逻辑
- 定期代码审查，保持两个版本的逻辑一致性
- 考虑未来使用 monorepo 工具

### Risk 2: 设计实现可能无法完全复刻 Gemini 风格
**缓解措施**:
- 创建详细的设计规范文档
- 先实现核心组件的设计原型
- 进行用户测试收集反馈
- 参考多个 Gemini 界面截图

### Risk 3: 暗黑模式可能存在颜色对比度问题
**缓解措施**:
- 使用自动化工具检测对比度（如 axe DevTools）
- 遵循 WCAG AA 标准
- 在开发过程中持续测试两种主题
- 收集色弱用户反馈

### Risk 4: 性能可能不如简化版 frontend
**缓解措施**:
- 使用 Lighthouse 持续监控性能
- 优化关键渲染路径
- 懒加载非关键组件
- 设置性能预算（bundle size < 500KB）

### Risk 5: SVG 图标管理复杂度增加
**缓解措施**:
- 创建统一的图标管理工具
- 使用图标生成脚本
- 建立图标命名规范
- 考虑使用 SVG sprite 技术

## Architecture

### 应用架构
```
production-frontend/
├── src/
│   ├── App.vue              # 根组件
│   ├── main.js              # 应用入口
│   ├── design/              # 设计系统
│   │   ├── tokens/          # 设计令牌
│   │   ├── mixins/          # 样式混入
│   │   └── themes/          # 主题配置
│   ├── components/          # 组件
│   │   ├── base/            # 基础组件（Button, Icon）
│   │   └── features/        # 功能组件（MessageList, InputBox）
│   ├── stores/              # Pinia stores
│   │   └── chat.js          # 聊天状态管理
│   ├── api/                 # API 层
│   │   └── chat.js          # 聊天 API
│   ├── utils/               # 工具函数
│   │   ├── markdown.js      # Markdown 渲染
│   │   └── icons.js         # SVG 图标定义
│   └── assets/              # 静态资源
├── public/                  # 公共文件
├── index.html               # HTML 模板
├── vite.config.js           # Vite 配置
└── package.json             # 依赖配置
```

### 数据流
```
User Input
    ↓
InputBox Component
    ↓
Pinia Store (chat.js)
    ↓
API Layer (chat.js)
    ↓
Backend Server
    ↓
API Response
    ↓
Pinia Store (update state)
    ↓
MessageList Component (reactive update)
```

### 组件层次
```
App (根组件)
├── Header (头部组件)
│   ├── Logo
│   ├── Title
│   └── Actions (上传、清空、主题切换)
├── MessageList (消息列表)
│   └── MessageItem (单条消息)
│       ├── UserMessage
│       └── AssistantMessage
│           ├── MarkdownRenderer
│           └── SourceReferences
└── InputBox (输入组件)
    ├── TextArea
    ├── SubmitButton
    └── LoadingIndicator
```

## Implementation Approach

### 阶段 1: 项目初始化和设计系统（1-2天）
1. 创建 production-frontend 目录结构
2. 配置 Vite、Vue 3、Pinia
3. 实现设计令牌系统（颜色、间距、字体）
4. 创建基础组件（Button, Icon, Card）
5. 实现主题切换机制

### 阶段 2: 核心功能组件（2-3天）
1. 实现消息列表组件（Gemini 风格）
2. 实现输入框组件（支持自动高度、禁用状态）
3. 复用并调整 Store 逻辑
4. 复用 API 层
5. 实现加载状态和错误处理

### 阶段 3: 高级功能和优化（1-2天）
1. 实现响应式布局
2. 优化动画性能
3. 添加暗黑模式
4. 实现无障碍功能（键盘导航、ARIA 标签）
5. 性能优化和测试

### 阶段 4: 测试和部署（1天）
1. 跨浏览器测试
2. 性能测试（Lighthouse）
3. 无障碍测试
4. 配置生产构建
5. 部署文档编写

## Migration Plan

### 部署步骤
1. 在生产服务器上创建新的前端目录
2. 配置 Nginx/Apache 路由规则
3. 构建生产前端（`npm run build`）
4. 将构建产物部署到服务器
5. 配置域名或子路径（如 `/app` 或新域名）
6. 测试生产前端 API 连接

### 回滚策略
- 保留旧版 frontend 作为备份
- 使用蓝绿部署策略，逐步切换流量
- 配置快速回滚脚本
- 监控错误日志和性能指标

### 切换策略
- **方案 A**: 同时运行两个前端，用户自由选择
- **方案 B**: 新前端作为默认，保留旧版链接
- **方案 C**: 完全替换，通过功能开关逐步启用

**推荐**: 方案 B，兼顾用户体验和风险控制。

## Open Questions

1. **问题**: 是否需要在生产前端保留性能监控面板？
   - **讨论**: 性能监控对开发调试有用，但普通用户不需要
   - **倾向**: 移除或设置为隐藏功能

2. **问题**: 暗黑模式是否应该跟随系统主题？
   - **讨论**: 自动切换更方便，但用户可能更喜欢手动控制
   - **决定**: 实现两者，默认跟随系统，提供手动切换选项

3. **问题**: 是否需要支持多语言（国际化）？
   - **讨论**: 当前项目仅中文，但未来可能扩展
   - **决定**: 不在第一阶段实现，预留 i18n 架构

4. **问题**: 消息列表是否需要虚拟滚动？
   - **讨论**: 如果对话很长，可能影响性能
   - **决定**: 先实现基础版本，根据实际性能表现决定

5. **问题**: 是否需要持久化用户设置（主题等）？
   - **讨论**: 使用 localStorage 可以保存用户偏好
   - **决定**: 是，实现简单的 localStorage 持久化
