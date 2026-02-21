# AhaTutor Production Frontend

生产级前端应用，采用 Gemini 风格设计，为 AhaTutor 智能高等数学辅导助手提供现代化的用户界面。

## 特性

- **现代化设计**: Gemini 风格的简洁、优雅界面
- **主题切换**: 支持亮色和暗色模式
- **响应式布局**: 完美适配桌面、平板和移动设备
- **无 Emoji**: 使用纯 SVG 图标，专业简洁
- **流畅动画**: 60fps 的平滑过渡效果
- **Markdown 支持**: 完整的 Markdown 渲染功能
- **实时对话**: 基于 Vue 3 和 Pinia 的响应式状态管理

## 技术栈

- **框架**: Vue 3 (Composition API)
- **构建工具**: Vite
- **状态管理**: Pinia
- **HTTP 客户端**: Axios
- **Markdown 渲染**: MarkdownIt
- **设计系统**: 自研 Gemini 风格设计令牌系统

## 快速开始

### 安装依赖

```bash
cd production-frontend
npm install
```

### 开发模式

```bash
npm run dev
```

应用将在 http://localhost:3000 启动。

### 生产构建

```bash
npm run build
```

构建产物将输出到 `dist/` 目录。

### 预览构建

```bash
npm run preview
```

## 项目结构

```
production-frontend/
├── src/
│   ├── api/              # API 层
│   │   └── chat.js       # 聊天 API
│   ├── components/       # 组件
│   │   ├── base/         # 基础组件
│   │   │   ├── Button.vue
│   │   │   ├── Icon.vue
│   │   │   ├── Card.vue
│   │   │   └── LoadingIndicator.vue
│   │   └── features/     # 功能组件
│   │       ├── Header.vue
│   │       ├── MessageList.vue
│   │       ├── MessageItem.vue
│   │       └── InputBox.vue
│   ├── design/           # 设计系统
│   │   ├── tokens/       # 设计令牌
│   │   │   ├── colors.js
│   │   │   ├── spacing.js
│   │   │   ├── typography.js
│   │   │   └── shadows.js
│   │   ├── themes/       # 主题配置
│   │   │   └── index.js
│   │   └── styles/       # 全局样式
│   │       └── global.css
│   ├── stores/           # Pinia stores
│   │   └── chat.js       # 聊天状态管理
│   ├── utils/            # 工具函数
│   │   ├── icons.js      # SVG 图标系统
│   │   └── markdown.js   # Markdown 渲染
│   ├── App.vue           # 根组件
│   └── main.js           # 应用入口
├── public/               # 静态资源
├── index.html            # HTML 模板
├── vite.config.js        # Vite 配置
└── package.json          # 项目配置
```

## 设计系统

### 颜色

应用使用柔和的蓝紫色调作为主色，符合 Gemini 设计语言：

- **主色**: #5C6BC0 (蓝紫色)
- **背景**: #FAFAFA (亮色) / #121212 (暗色)
- **表面**: #FFFFFF (亮色) / #1E1E1E (暗色)
- **文本**: #212121 (亮色) / #FFFFFF (暗色)

### 间距

基于 4px 网格的间距系统：

- xs: 4px
- sm: 8px
- md: 16px
- lg: 24px
- xl: 32px

### 字体

使用系统默认字体栈，确保最佳性能和可读性：

```
-apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC",
"Hiragino Sans GB", "Microsoft YaHei", "Helvetica Neue", Helvetica, Arial, sans-serif
```

## 组件使用

### Button

```vue
<Button variant="primary" :size="'md'" :icon="'send'" @click="handleClick">
  发送消息
</Button>
```

**变体**: primary, secondary, ghost, danger
**尺寸**: sm, md, lg

### Icon

```vue
<Icon name="robot" :size="'md'" />
```

**可用图标**: upload, delete, sun, moon, send, loading, warning, error, success, info, menu, close, robot

### Card

```vue
<Card variant="elevated" :padding="'md'" :hoverable="true">
  卡片内容
</Card>
```

**变体**: elevated, outlined, flat
**内边距**: none, sm, md, lg

## API 配置

应用默认代理 API 请求到 `http://localhost:5000`。如需修改，请编辑 `vite.config.js`：

```javascript
server: {
  proxy: {
    '/api': {
      target: 'http://your-backend-url',
      changeOrigin: true
    }
  }
}
```

## 主题定制

主题通过 CSS 变量实现。要自定义主题，编辑 `src/design/tokens/colors.js`。

## 浏览器支持

- Chrome (最新版)
- Firefox (最新版)
- Safari (最新版)
- Edge (最新版)

## 性能优化

- 代码分割（Vue、Pinia、MarkdownIt）
- 组件懒加载
- 生产构建优化
- 静态资源压缩

## 开发注意事项

1. **无 Emoji**: 严格禁止使用 emoji，所有图标必须使用 SVG
2. **主题兼容**: 新增组件需同时支持亮色和暗色模式
3. **响应式**: 所有组件必须适配移动端
4. **无障碍**: 添加适当的 ARIA 标签和键盘导航支持

## 部署

### 构建生产版本

```bash
npm run build
```

### 部署到服务器

将 `dist/` 目录的内容部署到静态文件服务器（Nginx、Apache 等）。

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
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## 许可证

MIT

## 贡献

欢迎提交 Issue 和 Pull Request！
