<template>
  <div class="input-box">
    <div class="input-container">
      <textarea
        ref="textareaRef"
        v-model="inputText"
        class="input-textarea"
        placeholder="输入你的问题..."
        rows="1"
        :disabled="isDisabled"
        @input="handleInput"
        @keydown="handleKeydown"
      />
      <Button
        v-if="!isStreaming"
        variant="primary"
        :size="'lg'"
        :icon="'send'"
        :disabled="!canSend"
        :loading="isLoading"
        @click="handleSend"
        class="input-send-button"
      />
      <Button
        v-else
        variant="secondary"
        :size="'lg'"
        :icon="'stop'"
        @click="handleStop"
        class="input-stop-button"
      >
        停止
      </Button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, nextTick } from 'vue'
import { useChatStore } from '../../stores/chat.js'
import Button from '../base/Button.vue'

const chatStore = useChatStore()
const textareaRef = ref(null)
const inputText = ref('')

const isLoading = computed(() => chatStore.isLoading)
const isStreaming = computed(() => chatStore.isStreaming)
const isDisabled = computed(() => isLoading.value || isStreaming.value)
const canSend = computed(() => inputText.value.trim().length > 0 && !isDisabled.value)

const handleInput = () => {
  // 自动调整高度
  if (textareaRef.value) {
    textareaRef.value.style.height = 'auto'
    const newHeight = Math.min(textareaRef.value.scrollHeight, 150)
    textareaRef.value.style.height = newHeight + 'px'
  }
}

const handleKeydown = (event) => {
  // Enter 发送，Shift+Enter 换行
  if (event.key === 'Enter' && !event.shiftKey) {
    event.preventDefault()
    handleSend()
  }
}

const handleSend = async () => {
  if (!canSend.value) return

  const message = inputText.value.trim()
  if (!message) return

  // 清空输入框
  inputText.value = ''
  if (textareaRef.value) {
    textareaRef.value.style.height = 'auto'
  }

  // 使用流式发送消息
  try {
    await chatStore.startStreamingMessage(message)
  } catch (error) {
    console.error('发送消息失败:', error)
  }
}

const handleStop = () => {
  chatStore.stopStreaming()
}
</script>

<style scoped>
.input-box {
  padding: var(--spacing-lg);
  background: var(--color-surface);
}

.input-container {
  display: flex;
  gap: var(--spacing-md);
  align-items: flex-end;
  background: var(--color-surface-variant);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-xl);
  padding: var(--spacing-sm);
  box-shadow: var(--shadow-sm);
  transition: all var(--duration-fast) var(--ease-in-out);
}

.input-container:focus-within {
  border-color: var(--color-primary);
  box-shadow: 0 0 0 3px rgba(92, 107, 192, 0.1);
}

.input-textarea {
  flex: 1;
  min-height: 44px;
  max-height: 150px;
  padding: var(--spacing-sm) var(--spacing-md);
  background: transparent;
  border: none;
  outline: none;
  resize: none;
  font-family: var(--font-family-base);
  font-size: var(--text-base);
  line-height: var(--leading-normal);
  color: var(--color-text-primary);
}

.input-textarea::placeholder {
  color: var(--color-text-disabled);
}

.input-textarea:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.input-send-button,
.input-stop-button {
  flex-shrink: 0;
  border-radius: var(--radius-lg);
}

.input-stop-button {
  background: var(--color-error) !important;
  color: white !important;
}

.input-stop-button:hover {
  opacity: 0.9;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .input-box {
    padding: var(--spacing-md);
  }

  .input-textarea {
    font-size: var(--text-sm);
  }
}
</style>
