<template>
  <header class="header">
    <div class="header-container">
      <div class="header-left">
        <div class="header-logo-wrapper">
          <div class="header-logo-ai">
            <div class="ai-logo-core"></div>
            <div class="ai-logo-ring ai-logo-ring-1"></div>
            <div class="ai-logo-ring ai-logo-ring-2"></div>
          </div>
        </div>
        <div class="header-titles">
          <h1 class="header-title">AhaTutor</h1>
          <p class="header-subtitle">智能高等数学辅导助手</p>
        </div>
      </div>

      <div class="header-actions">
        <!-- 模式切换开关 -->
        <div class="mode-toggle">
          <button
            :class="['mode-button', { active: chatStore.chatMode === 'quick' }]"
            @click="setMode('quick')"
          >
            速通
          </button>
          <button
            :class="['mode-button', { active: chatStore.chatMode === 'deep' }]"
            @click="setMode('deep')"
          >
            深度
          </button>
        </div>

      </div>
    </div>

  </header>
</template>

<script setup>
import { useChatStore } from '../../stores/chat.js'

const chatStore = useChatStore()

const setMode = (mode) => {
  chatStore.setChatMode(mode)
}
</script>

<style scoped>
.header {
  background: var(--gradient-primary);
  color: white;
  padding: var(--spacing-sm) var(--spacing-lg);
  box-shadow: var(--shadow-md);
  transition: background var(--duration-normal) var(--ease-in-out);
}

.header-container {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--spacing-lg);
}

.header-left {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
}

.header-logo-wrapper {
  display: flex;
  align-items: center;
}

.header-logo-ai {
  width: 36px;
  height: 36px;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(255, 255, 255, 0.15);
  border-radius: var(--radius-md);
  backdrop-filter: blur(10px);
}

.ai-logo-core {
  width: 14px;
  height: 14px;
  background: rgba(255, 255, 255, 0.95);
  clip-path: polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%);
  animation: pulse 2s ease-in-out infinite;
}

.ai-logo-ring-1 {
  position: absolute;
  width: 22px;
  height: 22px;
  border: 2px solid rgba(255, 255, 255, 0.7);
  border-radius: 50%;
  animation: spin 8s linear infinite;
}

.ai-logo-ring-2 {
  position: absolute;
  width: 28px;
  height: 28px;
  border: 1px dashed rgba(255, 255, 255, 0.5);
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

.header-titles {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.header-title {
  margin: 0;
  font-size: var(--text-xl);
  font-weight: var(--font-bold);
  line-height: 1.2;
}

.header-subtitle {
  margin: 0;
  font-size: var(--text-xs);
  opacity: 0.9;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
}

.mode-toggle {
  display: flex;
  align-items: center;
  gap: 2px;
  background: rgba(255, 255, 255, 0.2);
  border-radius: var(--radius-md);
  padding: 4px;
  backdrop-filter: blur(10px);
}

.mode-button {
  padding: var(--spacing-xs) var(--spacing-md);
  border: none;
  background: transparent;
  color: rgba(255, 255, 255, 0.8);
  border-radius: var(--radius-sm);
  cursor: pointer;
  font-size: var(--text-sm);
  font-weight: var(--font-medium);
  transition: all var(--duration-fast) var(--ease-in-out);
}

.mode-button:hover:not(:disabled) {
  background: rgba(255, 255, 255, 0.2);
  color: white;
}

.mode-button.active {
  background: white;
  color: var(--color-primary);
}

.mode-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.textbook-info {
  margin-top: var(--spacing-md);
  padding: var(--spacing-sm) var(--spacing-md);
  background: rgba(255, 255, 255, 0.2);
  border-radius: var(--radius-md);
  display: inline-block;
  font-size: var(--text-sm);
  backdrop-filter: blur(10px);
}

/* 响应式设计 */
@media (max-width: 768px) {
  .header {
    padding: var(--spacing-md);
  }

  .header-container {
    flex-direction: column;
    align-items: flex-start;
  }

  .header-actions {
    width: 100%;
    flex-wrap: wrap;
  }

  .header-actions .button {
    flex: 1;
    min-width: 0;
  }
}
</style>
