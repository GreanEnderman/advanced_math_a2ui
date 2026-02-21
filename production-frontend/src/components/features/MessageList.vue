<template>
  <div ref="messagesContainer" class="message-list">
    <TransitionGroup name="message">
      <MessageItem
        v-for="(message, index) in messages"
        :key="index"
        :message="message"
      />
    </TransitionGroup>

    <div v-if="isLoading" class="message-list-loading">
      <LoadingIndicator :size="'lg'" />
    </div>
  </div>
</template>

<script setup>
import { ref, watch, nextTick, computed, onMounted, onUnmounted } from 'vue'
import { useChatStore } from '../../stores/chat.js'
import MessageItem from './MessageItem.vue'
import LoadingIndicator from '../base/LoadingIndicator.vue'

const chatStore = useChatStore()
const messagesContainer = ref(null)

const messages = computed(() => chatStore.messages)
const isLoading = computed(() => chatStore.isLoading)
const streamingContent = computed(() => {
  const streamingId = chatStore.streamingMessageId
  if (streamingId !== null && messages.value[streamingId]) {
    return messages.value[streamingId].content
  }
  return ''
})

// 自动滚动状态：默认为 true，表示跟随流式输出
const shouldAutoScroll = ref(true)

// 滚动阈值：用户向上滚动超过 50px 时认为用户想要手动控制
const SCROLL_THRESHOLD = 50

// 检查是否在底部
const isAtBottom = () => {
  if (!messagesContainer.value) return true
  const container = messagesContainer.value
  const distanceToBottom = container.scrollHeight - container.scrollTop - container.clientHeight
  return distanceToBottom < SCROLL_THRESHOLD
}

// 自动滚动到底部
const scrollToBottom = (force = false) => {
  if (!shouldAutoScroll.value && !force) return
  nextTick(() => {
    if (messagesContainer.value) {
      messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
    }
  })
}

// 处理用户手动滚动
const handleUserScroll = () => {
  // 如果用户向上滚动（不在底部），则停止自动滚动
  shouldAutoScroll.value = isAtBottom()
}

// 监听消息变化，自动滚动
watch(() => messages.value.length, () => {
  scrollToBottom()
}, { immediate: true })

// 监听流式内容变化，仅在自动滚动模式下滚动
watch(() => streamingContent.value, () => {
  scrollToBottom()
})

// 监听加载状态，但不强制滚动
watch(() => isLoading.value, (newVal, oldVal) => {
  // 仅在开始加载时滚动，流式结束时保持当前位置
  if (newVal && !oldVal) {
    scrollToBottom()
  }
})

// 监听流式状态变化，用户发送新消息时重置自动滚动状态
watch(() => chatStore.isStreaming, (isStreaming) => {
  // 当开始流式生成时，恢复自动滚动
  if (isStreaming) {
    shouldAutoScroll.value = true
  }
})

onMounted(() => {
  if (messagesContainer.value) {
    messagesContainer.value.addEventListener('scroll', handleUserScroll, { passive: true })
  }
})

onUnmounted(() => {
  if (messagesContainer.value) {
    messagesContainer.value.removeEventListener('scroll', handleUserScroll)
  }
})
</script>

<style scoped>
.message-list {
  flex: 1;
  overflow-y: auto;
  overflow-x: hidden;
  padding: var(--spacing-lg);
  display: flex;
  flex-direction: column;
  gap: var(--spacing-md);
}

.message-list-loading {
  display: flex;
  justify-content: center;
  padding: var(--spacing-lg);
}

/* 消息动画 */
.message-enter-active {
  transition: all var(--duration-normal) var(--ease-out);
}

.message-enter-from {
  opacity: 0;
  transform: translateY(10px);
}

.message-enter-to {
  opacity: 1;
  transform: translateY(0);
}
</style>
