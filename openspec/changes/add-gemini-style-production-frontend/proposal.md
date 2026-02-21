## Why

现有的 `frontend/` 目录主要用于开发测试，需要创建一个面向正式用户的生产级前端。该前端将采用现代化、简洁的 Gemini 风格设计，提供更好的用户体验和视觉呈现。

## What Changes

- 创建新的前端目录 `production-frontend/`，与现有 `frontend/` 并列
- 采用与现有 frontend 相同的技术架构（Vue 3 + Vite + Pinia + axios）
- 实现 Gemini 风格的界面设计系统，包括：
  - 简洁的卡片式布局
  - 柔和的配色方案和渐变效果
  - 流畅的过渡动画
  - 现代化的输入和消息展示组件
- 严格遵循无表情符号（emoji）的设计规范
- 保持与后端 API 的完全兼容

## Capabilities

### New Capabilities
- `production-frontend`: 生产级前端应用，包含完整的用户界面、交互逻辑和状态管理
- `gemini-style-ui`: Gemini 风格的设计系统，定义视觉规范、组件样式和交互模式

### Modified Capabilities
- 无现有能力需要修改，这是全新添加的前端应用

## Impact

- 新增 `production-frontend/` 目录，包含完整的前端应用代码
- 与现有 `frontend/` 共享相同的后端 API 端点
- 不影响现有开发测试前端的功能
- 构建产物将独立部署，可用于生产环境
