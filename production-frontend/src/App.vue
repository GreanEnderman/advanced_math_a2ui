<template>
  <div class="app" :data-theme="currentTheme">
    <Sidebar />
    <div class="main-wrapper">
      <Header />
      <main class="main-content">
        <MessageList />
      </main>
      <footer class="footer-content">
        <InputBox />
      </footer>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useChatStore } from './stores/chat'
import Sidebar from './components/features/Sidebar.vue'
import Header from './components/features/Header.vue'
import MessageList from './components/features/MessageList.vue'
import InputBox from './components/features/InputBox.vue'

const chatStore = useChatStore()
const currentTheme = ref('light')

onMounted(() => {
  // 加载对话历史
  chatStore.loadFromStorage()

  // 从 localStorage 读取主题偏好
  const savedTheme = localStorage.getItem('theme')
  if (savedTheme) {
    currentTheme.value = savedTheme
  } else {
    // 检测系统主题
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches
    currentTheme.value = prefersDark ? 'dark' : 'light'
  }
})

// 暴露主题切换方法供子组件调用
window.setTheme = (theme) => {
  currentTheme.value = theme
  localStorage.setItem('theme', theme)
}
</script>

<style scoped>
.app {
  display: flex;
  height: 100vh;
  background: var(--color-background);
  transition: background 0.3s ease;
}

.main-wrapper {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-width: 0;
}

.main-content {
  flex: 1;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.footer-content {
  background: var(--color-surface);
  border-top: 1px solid var(--color-border);
}
</style>
