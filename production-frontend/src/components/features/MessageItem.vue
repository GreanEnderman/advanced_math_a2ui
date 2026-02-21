<template>
  <div :class="messageClasses">
    <div class="message-avatar" :class="isAI ? 'message-avatar-ai' : 'message-avatar-user'">
      <div v-if="isAI" class="ai-icon">
        <div class="ai-core" :class="{ 'ai-core-streaming': isStreaming }"></div>
        <div class="ai-ring ai-ring-1"></div>
        <div class="ai-ring ai-ring-2"></div>
      </div>
      <span v-else>用户</span>
    </div>

    <div class="message-body">
      <div class="message-header" v-if="isStreaming">
        <span class="streaming-indicator">正在输入...</span>
      </div>
      <div
        class="message-text markdown-content"
        :class="{ 'streaming-content': isStreaming }"
        v-html="renderedContent"
      />
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { renderMarkdown } from '../../utils/markdown.js'

const props = defineProps({
  message: {
    type: Object,
    required: true
  }
})

const isAI = computed(() => props.message.role === 'assistant')
const isStreaming = computed(() => props.message.isStreaming === true)

const messageClasses = computed(() => {
  return [
    'message-item',
    isAI.value ? 'message-item-ai' : 'message-item-user'
  ]
})

const renderedContent = computed(() => {
  const content = props.message.content || ''

  // 如果正在流式传输
  if (isStreaming.value) {
    if (!content) {
      // 空内容时显示占位符
      return '<div class="streaming-placeholder">正在思考...</div>'
    }
    // 直接显示预渲染的HTML块
    return content
  }

  // 非流式时检查内容是否已经是 HTML（避免重复渲染）
  // 检测多种 HTML 标签模式，包括 KaTeX 公式
  const isAlreadyHTML = (
    // 模式1：以 HTML 标签开头
    content.trim().startsWith('<') &&
    // 包含常见的 HTML 标签（包括 KaTeX 的 katex 类）
    (content.includes('<p>') ||
     content.includes('</p>') ||
     content.includes('<div') ||
     content.includes('</div>') ||
     content.includes('<span') ||
     content.includes('</span>') ||
     content.includes('class="katex"') ||
     content.includes("class='katex'") ||
     content.includes('class="mord') ||
     content.includes("class='mord'"))
  )

  if (isAlreadyHTML) {
    // 已经是渲染后的 HTML，直接返回
    return content
  }

  // 否则使用标准渲染
  return renderMarkdown(content)
})
</script>

<style scoped>
.message-item {
  display: flex;
  gap: var(--spacing-md);
  width: 100%;
  max-width: 80%;
  animation: fadeIn var(--duration-normal) var(--ease-out);
}

.message-item-ai {
  align-self: flex-start;
  flex-direction: row;
}

.message-item-user {
  align-self: flex-end;
  flex-direction: row-reverse;
}

.message-avatar {
  flex-shrink: 0;
  width: 36px;
  height: 36px;
  border-radius: var(--radius-full);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: var(--text-xs);
  font-weight: var(--font-medium);
}

.message-avatar-ai {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  position: relative;
}

/* AI 图标 - 科技感几何图形 */
.ai-icon {
  position: relative;
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* 核心 - 六边形 */
.ai-core {
  position: absolute;
  width: 14px;
  height: 14px;
  background: rgba(255, 255, 255, 0.9);
  clip-path: polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%);
  animation: pulse 2s ease-in-out infinite;
}

/* 外环 1 */
.ai-ring-1 {
  position: absolute;
  width: 22px;
  height: 22px;
  border: 2px solid rgba(255, 255, 255, 0.6);
  border-radius: 50%;
  animation: spin 8s linear infinite;
}

/* 外环 2 */
.ai-ring-2 {
  position: absolute;
  width: 28px;
  height: 28px;
  border: 1px dashed rgba(255, 255, 255, 0.4);
  border-radius: 50%;
  animation: spin-reverse 12s linear infinite;
}

@keyframes pulse {
  0%, 100% {
    transform: scale(1);
    opacity: 0.9;
  }
  50% {
    transform: scale(1.1);
    opacity: 1;
  }
}

.ai-core-streaming {
  animation: pulse-streaming 1s ease-in-out infinite !important;
}

@keyframes pulse-streaming {
  0%, 100% {
    transform: scale(1);
    opacity: 0.9;
  }
  50% {
    transform: scale(1.15);
    opacity: 1;
  }
}

/* 流式指示器 */
.message-header {
  margin-bottom: var(--spacing-xs);
}

.streaming-indicator {
  font-size: var(--text-xs);
  color: var(--color-text-secondary);
  animation: blink 1.5s ease-in-out infinite;
}

@keyframes blink {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.4; }
}

/* 流式内容样式 */
.streaming-content {
  animation: fadeIn 0.3s ease-in;
}

/* 流式纯文本模式样式 */
.streaming-plain-text {
  font-family: var(--font-family-mono);
  line-height: var(--leading-relaxed);
  color: var(--color-text-primary);
  white-space: pre-wrap;
  word-wrap: break-word;
  transition: opacity 0.2s ease-in-out;
}

/* 流式内容过渡效果 */
.message-text :deep(.streaming-plain-text),
.message-text :deep(.markdown-content) {
  transition: opacity 0.15s ease-in;
}

/* 流式占位符 */
.message-text :deep(.streaming-placeholder) {
  color: var(--color-text-secondary);
  font-style: italic;
  animation: pulse 1.5s ease-in-out infinite;
}

@keyframes spin {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}

@keyframes spin-reverse {
  from {
    transform: rotate(360deg);
  }
  to {
    transform: rotate(0deg);
  }
}

.message-avatar-user {
  background: #4a5568;
  color: white;
}

.message-body {
  flex: 1;
  display: flex;
  min-width: 0; /* 防止内容溢出 */
}

.message-item-ai .message-body {
  justify-content: flex-start;
}

.message-item-user .message-body {
  justify-content: flex-end;
}

.message-text {
  padding: var(--spacing-md) var(--spacing-lg);
  border-radius: var(--radius-lg);
  line-height: var(--leading-relaxed);
  display: inline-block;
  max-width: 100%;
}

.message-item-ai .message-text {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  box-shadow: var(--shadow-sm);
  color: var(--color-text-primary);
  border-top-left-radius: var(--radius-sm);
}

.message-item-user .message-text {
  background: var(--gradient-primary);
  color: white;
  box-shadow: var(--shadow-md);
  border-top-right-radius: var(--radius-sm);
}

/* Markdown 内容样式 */
.message-text :deep(p:last-child) {
  margin-bottom: 0;
}

.message-text :deep(code) {
  font-family: var(--font-family-mono);
  font-size: 0.9em;
  padding: 2px 6px;
  background: rgba(0, 0, 0, 0.05);
  border-radius: var(--radius-sm);
}

.message-item-user .message-text :deep(code) {
  background: rgba(255, 255, 255, 0.2);
}

/* KaTeX 数学公式样式 */
.message-text :deep(.katex) {
  font-size: 1.05em;
}

.message-text :deep(.katex-display) {
  margin: var(--spacing-md) 0;
  overflow-x: auto;
  overflow-y: hidden;
}

.message-text :deep(.katex-display > .katex) {
  white-space: normal;
}

.message-text :deep(pre) {
  font-family: var(--font-family-mono);
  padding: var(--spacing-md);
  background: var(--color-surface-variant);
  border-radius: var(--radius-md);
  overflow-x: auto;
  margin: var(--spacing-sm) 0;
}

.message-text :deep(pre code) {
  padding: 0;
  background: none;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 响应式设计 */
@media (max-width: 768px) {
  .message-content {
    max-width: 95%;
  }
}
</style>
