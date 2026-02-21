import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import { initTheme } from './design/themes/index.js'
import './design/styles/global.css'

// 初始化主题
initTheme()

const app = createApp(App)
const pinia = createPinia()

app.use(pinia)
app.mount('#app')
