## 1. 项目初始化

- [x] 1.1 创建 production-frontend/ 目录结构
- [x] 1.2 初始化 package.json，添加 Vue 3、Vite、Pinia、axios 依赖
- [x] 1.3 配置 Vite（vite.config.js）
- [x] 1.4 创建 index.html 入口文件
- [x] 1.5 创建 src/main.js 应用入口
- [x] 1.6 创建基础 App.vue 根组件
- [x] 1.7 从 frontend/ 复制 API 层（src/api/chat.js）
- [x] 1.8 从 frontend/ 复制 Store 逻辑（src/stores/chat.js），移除所有 emoji

## 2. 设计系统基础

- [x] 2.1 创建 src/design/ 目录结构
- [x] 2.2 实现颜色令牌（src/design/tokens/colors.js）- 亮色和暗色模式
- [x] 2.3 实现间距系统（src/design/tokens/spacing.js）
- [x] 2.4 实现字体系统（src/design/tokens/typography.js）
- [x] 2.5 实现阴影效果（src/design/tokens/shadows.js）
- [x] 2.6 创建主题配置（src/design/themes/index.js）
- [x] 2.7 实现 CSS 变量注入机制
- [x] 2.8 创建全局样式文件（src/design/styles/global.css）

## 3. 基础组件

- [x] 3.1 创建 src/components/base/ 目录
- [x] 3.2 实现按钮组件（src/components/base/Button.vue）- 支持主要/次要样式
- [x] 3.3 实现图标系统（src/utils/icons.js）- 定义所有 SVG 图标路径
- [x] 3.4 实现图标组件（src/components/base/Icon.vue）- 无 emoji，纯 SVG
- [x] 3.5 实现卡片组件（src/components/base/Card.vue）
- [x] 3.6 实现加载指示器组件（src/components/base/LoadingIndicator.vue）

## 4. 布局组件

- [x] 4.1 实现头部组件（src/components/features/Header.vue）
  - [x] 4.1.1 添加 logo 和标题
  - [x] 4.1.2 添加上传教材按钮（无 emoji）
  - [x] 4.1.3 添加清空对话按钮
  - [x] 4.1.4 添加主题切换按钮
  - [x] 4.1.5 应用 Gemini 风格渐变背景
- [x] 4.2 实现主容器布局（App.vue 布局调整）
- [x] 4.3 实现响应式断点系统（移动端适配）

## 5. 消息功能组件

- [x] 5.1 创建 src/components/features/MessageList.vue
  - [x] 5.1.1 实现消息列表容器
  - [x] 5.1.2 添加自动滚动到底部功能
  - [x] 5.1.3 实现平滑滚动效果
- [x] 5.2 创建 src/components/features/MessageItem.vue
  - [x] 5.2.1 区分用户消息和 AI 消息样式
  - [x] 5.2.2 实现消息气泡样式（柔和圆角、阴影）
  - [x] 5.2.3 添加消息出现动画（300ms）
- [x] 5.3 实现用户消息组件样式
- [x] 5.4 实现 AI 消息组件样式
- [x] 5.5 创建 Markdown 渲染工具（src/utils/markdown.js）
- [x] 5.6 在消息中集成 Markdown 渲染
- [x] 5.7 实现代码块高亮样式
- [ ] 5.8 实现数学公式渲染（KaTeX 集成）

## 6. 输入功能组件

- [x] 6.1 创建 src/components/features/InputBox.vue
  - [x] 6.1.1 实现多行文本输入框
  - [x] 6.1.2 实现自动高度调整
  - [x] 6.1.3 添加提交按钮（SVG 图标，无 emoji）
  - [x] 6.1.4 实现禁用状态（加载时）
  - [x] 6.1.5 添加 Enter 发送、Shift+Enter 换行功能
  - [x] 6.1.6 应用 Gemini 风格输入框设计（柔和边框、阴影）
- [x] 6.2 实现输入验证（空消息处理）
- [x] 6.3 集成 Store 的 sendMessage 方法

## 7. 状态管理和集成

- [x] 7.1 调整 chat.js Store，移除所有 emoji 字符
  - [x] 7.1.1 移除欢迎消息中的 emoji
  - [x] 7.1.2 移除成功消息中的 emoji
  - [x] 7.1.3 移除错误消息中的 emoji
  - [x] 7.1.4 移除性能监控面板相关代码
- [x] 7.2 实现 localStorage 持久化（主题偏好）
- [x] 7.3 实现错误处理逻辑
- [x] 7.4 实现加载状态管理
- [x] 7.5 集成所有组件到 App.vue

## 8. 暗黑模式实现

- [ ] 8.1 实现主题切换逻辑（src/composables/useTheme.js）
- [ ] 8.2 创建主题切换组件
- [ ] 8.3 实现系统主题检测
- [ ] 8.4 定义暗黑模式颜色变量
- [ ] 8.5 应用暗黑模式到所有组件
- [ ] 8.6 实现主题切换动画
- [ ] 8.7 测试颜色对比度（WCAG AA 标准）

## 9. 动画和交互

- [ ] 9.1 实现消息出现动画（fade-in + slide-up）
- [ ] 9.2 实现按钮 hover 和 active 状态过渡
- [ ] 9.3 实现输入框 focus 状态过渡
- [ ] 9.4 实现加载动画（柔和的脉冲或旋转）
- [ ] 9.5 优化动画性能（使用 transform 和 opacity）
- [ ] 9.6 确保所有动画保持 60fps

## 10. 响应式设计

- [ ] 10.1 实现移动端适配（< 600px）
- [ ] 10.2 实现平板适配（600px - 900px）
- [ ] 10.3 优化触摸目标大小（最小 44px）
- [ ] 10.4 调整头部在移动端的布局
- [ ] 10.5 调整输入框在移动端的表现
- [ ] 10.6 测试跨设备响应式效果

## 11. 无障碍功能

- [ ] 11.1 添加键盘导航支持（Tab 键顺序）
- [ ] 11.2 为所有交互元素添加 focus 状态
- [ ] 11.3 为图标添加 aria-label
- [ ] 11.4 为输入框添加 label
- [ ] 11.5 使用语义化 HTML 标签
- [ ] 11.6 测试屏幕阅读器兼容性

## 12. 性能优化

- [ ] 12.1 配置 Vite 代码分割
- [ ] 12.2 实现组件懒加载（按需）
- [ ] 12.3 优化打包体积（移除未使用代码）
- [ ] 12.4 配置生产构建优化
- [ ] 12.5 优化静态资源加载
- [ ] 12.6 使用 Lighthouse 进行性能测试

## 13. 内容和文案

- [ ] 13.1 审查所有文本，移除 emoji
- [ ] 13.2 使用 SVG 图标替换所有 emoji
  - [ ] 13.2.1 上传图标
  - [ ] 13.2.2 清空图标
  - [ ] 13.2.3 主题切换图标
  - [ ] 13.2.4 发送图标
  - [ ] 13.2.5 加载图标
- [ ] 13.3 优化用户提示文案
- [ ] 13.4 确保空状态设计友好

## 14. 测试

- [ ] 14.1 功能测试 - 消息发送和接收
- [ ] 14.2 功能测试 - 教材上传
- [ ] 14.3 功能测试 - 清空对话
- [ ] 14.4 UI 测试 - 所有组件样式检查
- [ ] 14.5 跨浏览器测试（Chrome、Firefox、Safari、Edge）
- [ ] 14.6 响应式测试（多种设备尺寸）
- [ ] 14.7 暗黑模式测试
- [ ] 14.8 无障碍测试（键盘导航、屏幕阅读器）
- [ ] 14.9 性能测试（Lighthouse 得分 > 90）

## 15. 构建和部署准备

- [ ] 15.1 配置生产环境变量
- [ ] 15.2 执行生产构建（npm run build）
- [ ] 15.3 验证构建产物
- [ ] 15.4 配置 Nginx/Apache 静态文件服务
- [ ] 15.5 编写部署文档
- [ ] 15.6 配置 API 代理（如果需要）

## 16. 文档和收尾

- [ ] 16.1 编写 README.md（项目介绍、安装、运行说明）
- [ ] 16.2 编写设计系统文档
- [ ] 16.3 记录组件使用示例
- [ ] 16.4 代码清理和格式化
- [ ] 16.5 最终验收测试
- [ ] 16.6 标记版本为 v1.0.0
