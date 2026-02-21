<template>
  <div class="input-box">
    <input
      v-model="inputMessage"
      @keyup.enter="sendMessage"
      type="text"
      placeholder="输入你的问题... (按Enter发送)"
      :disabled="isLoading"
      class="input-field"
    />
    <button @click="sendMessage" :disabled="isLoading || !inputMessage.trim()" class="send-button">
      {{ isLoading ? '发送中...' : '发送' }}
    </button>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useChatStore } from '../stores/chat'

const chatStore = useChatStore()
const inputMessage = ref('')

const isLoading = computed(() => chatStore.isLoading)

const sendMessage = () => {
  if (inputMessage.value.trim() && !chatStore.isLoading) {
    // 使用流式发送方法
    chatStore.sendMessageStream(inputMessage.value)
    inputMessage.value = ''
  }
}
</script>

<style scoped>
.input-box {
  display: flex;
  gap: 12px;
  padding: 20px;
  border-top: 1px solid #e0e0e0;
  background: white;
}

.input-field {
  flex: 1;
  padding: 12px 16px;
  border: 2px solid #e0e0e0;
  border-radius: 24px;
  font-size: 16px;
  outline: none;
  transition: border-color 0.3s;
}

.input-field:focus {
  border-color: #007AFF;
}

.input-field:disabled {
  background: #f5f5f5;
  cursor: not-allowed;
}

.send-button {
  padding: 12px 32px;
  background: #007AFF;
  color: white;
  border: none;
  border-radius: 24px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.3s;
}

.send-button:hover:not(:disabled) {
  background: #0051D5;
}

.send-button:disabled {
  background: #ccc;
  cursor: not-allowed;
}
</style>
