<template>
  <div class="message-list">
    <div
      v-for="(msg, index) in messages"
      :key="index"
      :class="['message', msg.role]"
    >
      <div class="message-avatar">
        {{ msg.role === 'user' ? '👤' : '🤖' }}
      </div>
      <div class="message-content">
        <!-- 阶段2优化：显示性能指标和检索方法 -->
        <div v-if="msg.retrievalMethod" class="performance-badge">
          <span class="retrieval-method" :class="msg.retrievalMethod">
            {{ msg.retrievalMethod === 'hybrid' ? '🚀 混合检索' : '🔍 传统检索' }}
          </span>
          <span v-if="msg.responseTime" class="response-time">
            ⏱️ {{ msg.responseTime }}ms
          </span>
        </div>

        <div class="message-text">
          <!-- 无论是否流式，都进行 Markdown 渲染，保持格式正确 -->
          <div v-html="renderMessage(msg.content)"></div>
          <!-- 流式输出光标动画 -->
          <span v-if="msg.isStreaming" class="streaming-cursor">|</span>
        </div>

        <!-- 阶段2优化：增强来源显示 -->
        <div v-if="msg.sources && msg.sources.length > 0" class="sources">
          <div class="sources-title">📚 参考来源：</div>
          <div v-for="(source, idx) in msg.sources" :key="idx" class="source-item">
            <div class="source-header">
              <span class="source-level" :class="source.level">
                {{ source.level }}
              </span>
              <span class="source-type" :class="source.content_type">
                {{ formatContentType(source.content_type) }}
              </span>
              <span v-if="source.has_formula" class="formula-badge">📐</span>
            </div>
            <strong>{{ source.textbook }}</strong>
            <span v-if="source.chapter && source.chapter !== '未知'"> - {{ source.chapter }}</span>
            <div class="source-content">{{ source.content }}</div>
          </div>
        </div>
      </div>
    </div>
    <div v-if="isLoading" class="message assistant">
      <div class="message-avatar">🤖</div>
      <div class="message-content">
        <div class="typing-indicator">
          <span></span>
          <span></span>
          <span></span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, watch, nextTick } from 'vue'
import { useChatStore } from '../stores/chat'
import MarkdownIt from 'markdown-it'

const chatStore = useChatStore()

const messages = computed(() => chatStore.messages)
const isLoading = computed(() => chatStore.isLoading)

// 监听消息变化，自动滚动到底部
watch(messages, async () => {
  await nextTick()
  scrollToBottom()
}, { deep: true })

// 滚动到底部
const scrollToBottom = () => {
  const messageList = document.querySelector('.message-list')
  if (messageList) {
    messageList.scrollTop = messageList.scrollHeight
  }
}

// 配置markdown-it（移除不安全的katex插件）
const md = new MarkdownIt({
  html: false,        // 禁用HTML标签，防止XSS
  linkify: true,      // 自动转换URL为链接
  typographer: true,   // 智能标点符号
  breaks: false,      // 禁用单个换行符转换为 <br>，只在单个\n时保持为文本
})

const renderMessage = (content) => {
  try {
    // 直接渲染原始内容，不做任何预处理
    return md.render(content)
  } catch (e) {
    // 如果渲染失败，返回纯文本（转义 HTML 以防 XSS）
    return content
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/\n/g, '<br>')
  }
}

// 阶段2优化：格式化内容类型显示
const formatContentType = (type) => {
  const typeMap = {
    'definition': '定义',
    'theorem': '定理',
    'example': '例题',
    'proof': '证明',
    'exercise': '练习',
    'general': '一般',
    'unknown': '未知'
  }
  return typeMap[type] || type
}
</script>

<style scoped>
.message-list {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.message {
  display: flex;
  gap: 12px;
  max-width: 800px;
}

.message.user {
  align-self: flex-end;
  flex-direction: row-reverse;
}

.message-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  flex-shrink: 0;
  background: #f0f0f0;
}

.message-content {
  flex: 1;
}

.message-text {
  padding: 12px 16px;
  border-radius: 12px;
  line-height: 1.6;
  word-wrap: break-word;
}

.message.user .message-text {
  background: #007AFF;
  color: white;
}

.message.assistant .message-text {
  background: #f0f0f0;
  color: #333;
}

.sources {
  margin-top: 12px;
  padding: 12px;
  background: #fff3cd;
  border-radius: 8px;
  border-left: 3px solid #ffc107;
}

.sources-title {
  font-weight: bold;
  margin-bottom: 8px;
  color: #856404;
}

.source-item {
  margin-top: 8px;
  padding: 8px;
  background: white;
  border-radius: 4px;
  font-size: 14px;
}

.source-content {
  margin-top: 4px;
  color: #666;
  font-style: italic;
}

.typing-indicator {
  display: flex;
  gap: 4px;
  padding: 12px 16px;
  background: #f0f0f0;
  border-radius: 12px;
}

.typing-indicator span {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #999;
  animation: typing 1.4s infinite;
}

.typing-indicator span:nth-child(2) {
  animation-delay: 0.2s;
}

.typing-indicator span:nth-child(3) {
  animation-delay: 0.4s;
}

@keyframes typing {
  0%, 60%, 100% {
    transform: translateY(0);
  }
  30% {
    transform: translateY(-10px);
  }
}

/* 阶段2优化：性能标记样式 */
.performance-badge {
  display: flex;
  gap: 8px;
  margin-bottom: 8px;
  font-size: 12px;
}

.retrieval-method {
  padding: 4px 8px;
  border-radius: 4px;
  font-weight: 600;
}

.retrieval-method.hybrid {
  background: #d4edda;
  color: #155724;
  border: 1px solid #c3e6cb;
}

.retrieval-method.traditional {
  background: #fff3cd;
  color: #856404;
  border: 1px solid #ffeaa7;
}

.response-time {
  padding: 4px 8px;
  background: #e2e3e5;
  color: #383d41;
  border-radius: 4px;
  font-weight: 500;
}

/* 阶段2优化：增强来源显示 */
.source-header {
  display: flex;
  gap: 6px;
  margin-bottom: 6px;
  align-items: center;
}

.source-level {
  padding: 2px 6px;
  border-radius: 3px;
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
}

.source-level.L1 {
  background: #ff6b6b;
  color: white;
}

.source-level.L2 {
  background: #4ecdc4;
  color: white;
}

.source-level.L3 {
  background: #95e1d3;
  color: #333;
}

.source-type {
  padding: 2px 6px;
  border-radius: 3px;
  font-size: 11px;
  font-weight: 600;
}

.source-type.definition {
  background: #e3f2fd;
  color: #1976d2;
}

.source-type.theorem {
  background: #fce4ec;
  color: #c2185b;
}

.source-type.example {
  background: #fff3e0;
  color: #e65100;
}

.source-type.proof {
  background: #f3e5f5;
  color: #7b1fa2;
}

.source-type.exercise {
  background: #e8f5e9;
  color: #388e3c;
}

.source-type.general,
.source-type.unknown {
  background: #f5f5f5;
  color: #616161;
}

.formula-badge {
  font-size: 14px;
}

/* 流式输出内容样式 */
.streaming-content {
  white-space: pre-wrap;  /* 保留换行和空格 */
  word-break: break-word; /* 长单词换行 */
}

/* 流式输出光标动画 */
.streaming-cursor {
  display: inline-block;
  width: 2px;
  height: 1em;
  background: #007AFF;
  margin-left: 2px;
  animation: blink 1s infinite;
  vertical-align: text-bottom;
}

@keyframes blink {
  0%, 50% {
    opacity: 1;
  }
  51%, 100% {
    opacity: 0;
  }
}
</style>
