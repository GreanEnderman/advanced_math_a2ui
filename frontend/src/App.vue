<template>
  <div class="app">
    <header class="header">
      <h1>🎓 AhaTutor</h1>
      <p class="subtitle">智能高等数学辅导助手</p>

      <div class="header-actions">
        <label class="upload-button">
          <input type="file" @change="handleFileUpload" accept=".pdf,.md,.markdown" :disabled="isLoading" />
          <span>📤 上传教材</span>
        </label>
        <button @click="clearChat" class="clear-button">清空对话</button>

        <!-- 阶段2优化：混合检索开关 -->
        <button @click="toggleHybridSearch" class="mode-button" :class="{ active: useHybridSearch }">
          {{ useHybridSearch ? '🚀 混合检索' : '🔍 传统检索' }}
        </button>

        <!-- 阶段2优化：性能监控按钮 -->
        <button @click="toggleMetrics" class="metrics-button">
          📊 性能监控
        </button>
      </div>

      <!-- 阶段2优化：性能监控面板 -->
      <div v-if="showMetrics" class="metrics-panel">
        <div class="metrics-title">📊 性能统计</div>
        <div class="metrics-grid">
          <div class="metric-item">
            <div class="metric-label">总查询数</div>
            <div class="metric-value">{{ stats.totalQueries }}</div>
          </div>
          <div class="metric-item">
            <div class="metric-label">混合检索</div>
            <div class="metric-value">{{ stats.hybridSearchCount }}</div>
          </div>
          <div class="metric-item">
            <div class="metric-label">传统检索</div>
            <div class="metric-value">{{ stats.traditionalSearchCount }}</div>
          </div>
          <div class="metric-item">
            <div class="metric-label">混合检索占比</div>
            <div class="metric-value">{{ stats.hybridRatio }}</div>
          </div>
          <div class="metric-item">
            <div class="metric-label">平均响应时间</div>
            <div class="metric-value">{{ stats.avgResponseTimeFormatted }}</div>
          </div>
          <div class="metric-item">
            <button @click="resetMetrics" class="reset-button">重置统计</button>
          </div>
        </div>
      </div>

      <div v-if="textbooks.length > 0" class="textbook-info">
        已加载教材：{{ textbooks.length }} 本
      </div>
    </header>

    <main class="main">
      <MessageList />
    </main>

    <footer class="footer">
      <InputBox />
    </footer>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useChatStore } from './stores/chat'
import MessageList from './components/MessageList.vue'
import InputBox from './components/InputBox.vue'

const chatStore = useChatStore()
const textbooks = ref([])

const isLoading = ref(false)

// 阶段2优化：混合检索和性能监控
const useHybridSearch = computed(() => chatStore.useHybridSearch)
const showMetrics = computed(() => chatStore.showPerformanceMetrics)
const stats = computed(() => chatStore.getPerformanceStats())

onMounted(async () => {
  await chatStore.loadTextbooks()
  textbooks.value = chatStore.textbooks
})

const handleFileUpload = async (event) => {
  const file = event.target.files[0]
  if (!file) return

  try {
    isLoading.value = true
    await chatStore.uploadTextbook(file)
    textbooks.value = chatStore.textbooks
  } catch (error) {
    console.error('上传失败:', error)
  } finally {
    isLoading.value = false
    // 重置input
    event.target.value = ''
  }
}

const clearChat = () => {
  if (confirm('确定要清空对话吗？')) {
    chatStore.clearMessages()
  }
}

// 阶段2优化：切换混合检索
const toggleHybridSearch = () => {
  chatStore.toggleHybridSearch()
}

// 阶段2优化：切换性能监控显示
const toggleMetrics = () => {
  chatStore.togglePerformanceMetrics()
}

// 阶段2优化：重置性能指标
const resetMetrics = () => {
  if (confirm('确定要重置性能统计数据吗？')) {
    chatStore.resetPerformanceMetrics()
  }
}
</script>

<style scoped>
.app {
  display: flex;
  flex-direction: column;
  height: 100vh;
  background: #f5f5f5;
}

.header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 20px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.header h1 {
  margin: 0 0 8px 0;
  font-size: 32px;
  font-weight: 700;
}

.subtitle {
  margin: 0 0 16px 0;
  font-size: 16px;
  opacity: 0.9;
}

.header-actions {
  display: flex;
  gap: 12px;
  margin-bottom: 12px;
}

.upload-button {
  padding: 10px 20px;
  background: white;
  color: #667eea;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  display: inline-block;
  transition: transform 0.2s, box-shadow 0.2s;
}

.upload-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0,0,0,0.2);
}

.upload-button input[type="file"] {
  display: none;
}

.upload-button:has(input:disabled) {
  opacity: 0.5;
  cursor: not-allowed;
}

.clear-button {
  padding: 10px 20px;
  background: rgba(255,255,255,0.2);
  color: white;
  border: 2px solid white;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.3s;
}

.clear-button:hover {
  background: rgba(255,255,255,0.3);
}

.textbook-info {
  font-size: 14px;
  opacity: 0.9;
  background: rgba(255,255,255,0.2);
  display: inline-block;
  padding: 6px 12px;
  border-radius: 6px;
}

/* 阶段2优化：模式切换按钮 */
.mode-button {
  padding: 10px 20px;
  background: rgba(255,255,255,0.2);
  color: white;
  border: 2px solid rgba(255,255,255,0.3);
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s;
}

.mode-button:hover {
  background: rgba(255,255,255,0.25);
  border-color: rgba(255,255,255,0.5);
}

.mode-button.active {
  background: rgba(255,255,255,0.95);
  color: #667eea;
  border-color: white;
  box-shadow: 0 2px 8px rgba(0,0,0,0.2);
}

/* 阶段2优化：性能监控按钮 */
.metrics-button {
  padding: 10px 20px;
  background: rgba(255,255,255,0.2);
  color: white;
  border: 2px solid rgba(255,255,255,0.3);
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s;
}

.metrics-button:hover {
  background: rgba(255,255,255,0.25);
  border-color: rgba(255,255,255,0.5);
}

/* 阶段2优化：性能监控面板 */
.metrics-panel {
  margin-top: 16px;
  padding: 16px;
  background: rgba(255,255,255,0.15);
  border-radius: 12px;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255,255,255,0.2);
}

.metrics-title {
  font-size: 16px;
  font-weight: 700;
  margin-bottom: 12px;
  color: white;
}

.metrics-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 12px;
}

.metric-item {
  background: rgba(255,255,255,0.1);
  padding: 12px;
  border-radius: 8px;
  text-align: center;
}

.metric-label {
  font-size: 12px;
  color: rgba(255,255,255,0.8);
  margin-bottom: 6px;
}

.metric-value {
  font-size: 20px;
  font-weight: 700;
  color: white;
}

.reset-button {
  padding: 6px 12px;
  background: rgba(255,255,255,0.2);
  color: white;
  border: 1px solid rgba(255,255,255,0.3);
  border-radius: 6px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s;
  margin-top: 4px;
}

.reset-button:hover {
  background: rgba(255,255,255,0.3);
}

.main {
  flex: 1;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.footer {
  background: white;
}
</style>

<style>
/* 全局样式 */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB',
    'Microsoft YaHei', 'Helvetica Neue', Helvetica, Arial, sans-serif;
}

/* KaTeX样式（CDN方式引入，需要在index.html中添加） */
.katex-display {
  margin: 10px 0;
  overflow-x: auto;
  overflow-y: hidden;
}

/* Markdown样式 */
.message-text h1,
.message-text h2,
.message-text h3 {
  margin: 10px 0;
}

.message-text p {
  margin: 8px 0;
}

.message-text code {
  background: rgba(0,0,0,0.05);
  padding: 2px 6px;
  border-radius: 3px;
  font-family: 'Courier New', monospace;
}

.message-text pre {
  background: #f5f5f5;
  padding: 12px;
  border-radius: 6px;
  overflow-x: auto;
  margin: 10px 0;
}

.message-text pre code {
  background: transparent;
  padding: 0;
}
</style>
