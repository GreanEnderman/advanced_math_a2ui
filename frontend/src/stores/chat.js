import { defineStore } from 'pinia'
import { chatAPI } from '../api/chat'

export const useChatStore = defineStore('chat', {
  state: () => ({
    messages: [
      {
        role: 'assistant',
        content: '你好！我是AhaTutor，你的高等数学辅导助手。请先上传教材PDF，然后就可以开始提问了！'
      }
    ],
    isLoading: false,
    textbooks: [],
    error: null,

    // 阶段2优化：混合检索配置
    useHybridSearch: true,  // 默认使用混合检索
    showPerformanceMetrics: false,  // 是否显示性能指标

    // 性能监控数据
    performanceMetrics: {
      totalQueries: 0,
      hybridSearchCount: 0,
      traditionalSearchCount: 0,
      avgResponseTime: 0,
      avgRetrievalTime: 0
    }
  }),

  actions: {
    // 流式发送消息（使用 SSE）
    async sendMessageStream(message) {
      this.isLoading = true
      this.error = null

      // 添加用户消息
      this.messages.push({
        role: 'user',
        content: message
      })

      // 创建一个空的助手消息，后续会更新内容
      const assistantMessageIndex = this.messages.length
      this.messages.push({
        role: 'assistant',
        content: '',
        sources: [],
        isStreaming: true, // 标记为流式消息
        retrievalMethod: this.useHybridSearch ? 'hybrid' : 'traditional',
        timestamp: new Date().toISOString()
      })

      const startTime = performance.now()

      try {
        let fullContent = ''

        await chatAPI.sendMessageStream(
          message,
          true,
          this.useHybridSearch,
          // onChunk: 接收到文本块
          (chunk) => {
            fullContent += chunk
            // 实时更新消息内容（前端流式时使用纯文本显示，不需要 Markdown 渲染）
            this.messages[assistantMessageIndex].content = fullContent
          },
          // onError: 发生错误
          (error) => {
            this.messages[assistantMessageIndex].content += '\n\n❌ 错误: ' + error
            this.messages[assistantMessageIndex].isStreaming = false
          },
          // onDone: 完成
          (resultSources) => {
            const endTime = performance.now()
            const responseTime = endTime - startTime

            // 更新性能指标
            this.performanceMetrics.totalQueries++
            if (this.useHybridSearch) {
              this.performanceMetrics.hybridSearchCount++
            } else {
              this.performanceMetrics.traditionalSearchCount++
            }

            // 更新平均响应时间
            const totalAvg = this.performanceMetrics.avgResponseTime * (this.performanceMetrics.totalQueries - 1)
            this.performanceMetrics.avgResponseTime = (totalAvg + responseTime) / this.performanceMetrics.totalQueries

            // 更新最终消息状态
            this.messages[assistantMessageIndex].sources = resultSources || []
            this.messages[assistantMessageIndex].responseTime = Math.round(responseTime)
            this.messages[assistantMessageIndex].isStreaming = false
          }
        )

        return fullContent
      } catch (error) {
        this.error = error.message
        this.messages[assistantMessageIndex].content = '抱歉，出现了错误：' + error.message
        this.messages[assistantMessageIndex].isStreaming = false
        throw error
      } finally {
        this.isLoading = false
      }
    },

    async sendMessage(message) {
      this.isLoading = true
      this.error = null

      // 添加用户消息
      this.messages.push({
        role: 'user',
        content: message
      })

      const startTime = performance.now()

      try {
        // 使用混合检索（如果启用）
        const response = await chatAPI.sendMessage(message, true, this.useHybridSearch)

        const endTime = performance.now()
        const responseTime = endTime - startTime

        // 更新性能指标
        this.performanceMetrics.totalQueries++
        if (response.retrieval_method === 'hybrid') {
          this.performanceMetrics.hybridSearchCount++
        } else {
          this.performanceMetrics.traditionalSearchCount++
        }

        // 更新平均响应时间
        const totalAvg = this.performanceMetrics.avgResponseTime * (this.performanceMetrics.totalQueries - 1)
        this.performanceMetrics.avgResponseTime = (totalAvg + responseTime) / this.performanceMetrics.totalQueries

        // 添加助手回复（包含检索方法和性能数据）
        this.messages.push({
          role: 'assistant',
          content: response.answer,
          sources: response.sources || [],
          retrievalMethod: response.retrieval_method || 'unknown',
          responseTime: Math.round(responseTime),
          timestamp: new Date().toISOString()
        })
      } catch (error) {
        this.error = error.message
        this.messages.push({
          role: 'assistant',
          content: '抱歉，出现了错误：' + error.message
        })
      } finally {
        this.isLoading = false
      }
    },

    async uploadTextbook(file) {
      try {
        this.isLoading = true
        const response = await chatAPI.uploadTextbook(file)

        this.messages.push({
          role: 'assistant',
          content: `✅ 教材上传成功！《${response.textbook_name}》已加载，共 ${response.message}。现在你可以开始提问了！`
        })

        await this.loadTextbooks()
        return response
      } catch (error) {
        this.messages.push({
          role: 'assistant',
          content: '❌ 上传失败：' + error.message
        })
        throw error
      } finally {
        this.isLoading = false
      }
    },

    async loadTextbooks() {
      try {
        const response = await chatAPI.getTextbooks()
        this.textbooks = response.textbooks
      } catch (error) {
        console.error('加载教材列表失败:', error)
      }
    },

    clearMessages() {
      this.messages = [
        {
          role: 'assistant',
          content: '对话已清空。请上传教材或开始提问！'
        }
      ]
    },

    // 阶段2优化：切换混合检索
    toggleHybridSearch() {
      this.useHybridSearch = !this.useHybridSearch
      const mode = this.useHybridSearch ? '混合检索' : '传统检索'
      this.messages.push({
        role: 'assistant',
        content: `✅ 已切换到${mode}模式`
      })
    },

    // 切换性能指标显示
    togglePerformanceMetrics() {
      this.showPerformanceMetrics = !this.showPerformanceMetrics
    },

    // 重置性能指标
    resetPerformanceMetrics() {
      this.performanceMetrics = {
        totalQueries: 0,
        hybridSearchCount: 0,
        traditionalSearchCount: 0,
        avgResponseTime: 0,
        avgRetrievalTime: 0
      }
    },

    // 获取性能统计
    getPerformanceStats() {
      const hybridRatio = this.performanceMetrics.totalQueries > 0
        ? (this.performanceMetrics.hybridSearchCount / this.performanceMetrics.totalQueries * 100).toFixed(1)
        : 0

      return {
        ...this.performanceMetrics,
        hybridRatio: `${hybridRatio}%`,
        avgResponseTimeFormatted: `${Math.round(this.performanceMetrics.avgResponseTime)}ms`
      }
    }
  }
})
