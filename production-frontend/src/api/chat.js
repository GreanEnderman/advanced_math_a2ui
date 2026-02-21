import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 30000
})

/**
 * 检测浏览器是否支持流式传输
 */
function supportsStreaming() {
  return typeof ReadableStream !== 'undefined' && typeof fetch !== 'undefined'
}

/**
 * 解析 SSE 事件流
 * @param {AsyncIterable<string>} lineIterator - SSE 行迭代器
 * @param {Function} onChunk - 接收文本块的回调
 * @param {Function} onDone - 完成时的回调
 * @param {Function} onError - 错误时的回调
 */
async function parseSSEStream(lineIterator, onChunk, onDone, onError) {
  let buffer = ''

  try {
    for await (const line of lineIterator) {
      buffer += line

      const lines = buffer.split('\n')
      buffer = lines.pop() || '' // 保留最后一个不完整的行

      for (const l of lines) {
        if (l.trim() === '' || !l.startsWith('data: ')) {
          continue
        }

        const data = l.slice(6).trim() // 去掉 "data: " 前缀

        // 检查 [DONE] 标记
        if (data === '[DONE]') {
          onDone()
          return
        }

        try {
          const event = JSON.parse(data)

          switch (event.type) {
            case 'chunk':
              if (event.content) {
                onChunk(event.content)
              }
              break
            case 'done':
              onDone(event)
              return
            case 'error':
              onError(new Error(event.message || 'Unknown error'))
              return
          }
        } catch (parseError) {
          console.error('Failed to parse SSE data:', data, parseError)
        }
      }
    }

    // 流结束但没有收到 done 事件
    onDone()
  } catch (error) {
    onError(error)
  }
}

export const chatAPI = {
  async sendMessage(message, useRag = true, useHybridSearch = true, mode = 'quick') {
    const response = await api.post('/chat', {
      message,
      use_rag: useRag,
      use_hybrid_search: useHybridSearch,
      mode
    }, {
      timeout: 120000 // 2分钟超时（LLM生成需要时间）
    })
    return response.data
  },

  /**
   * 流式发送消息
   * @param {string} message - 用户消息
   * @param {Object} options - 选项
   * @param {Function} options.onChunk - 接收文本块回调 (content: string) => void
   * @param {Function} options.onDone - 完成回调 (event?: {sources?: []}) => void
   * @param {Function} options.onError - 错误回调 (error: Error) => void
   * @param {boolean} options.useRag - 是否使用RAG
   * @param {boolean} options.useHybridSearch - 是否使用混合检索
   * @param {string} options.mode - 聊天模式
   * @returns {Promise<void>}
   */
  async streamingSendMessage(message, options = {}) {
    const {
      onChunk = () => {},
      onDone = () => {},
      onError = () => {},
      useRag = true,
      useHybridSearch = true,
      mode = 'quick'
    } = options

    // 检查浏览器支持
    if (!supportsStreaming()) {
      // 降级到非流式模式
      try {
        const response = await this.sendMessage(message, useRag, useHybridSearch, mode)
        // 模拟流式：分块发送
        const chunks = response.answer.match(/[\s\S]{1,10}/g) || []
        for (const chunk of chunks) {
          onChunk(chunk)
        }
        onDone({ sources: response.sources })
      } catch (error) {
        onError(error)
      }
      return
    }

    try {
      const response = await fetch('/api/chat/stream', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message,
          use_rag: useRag,
          use_hybrid_search: useHybridSearch,
          mode
        })
      })

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`)
      }

      // 获取 ReadableStream
      const reader = response.body.getReader()
      const decoder = new TextDecoder()

      // 创建行迭代器
      const lineIterator = (async function* () {
        let buffer = ''

        while (true) {
          const { done, value } = await reader.read()

          if (done) {
            if (buffer) {
              yield buffer
            }
            break
          }

          buffer += decoder.decode(value, { stream: true })

          const lines = buffer.split('\n')
          buffer = lines.pop() || ''

          for (const line of lines) {
            yield line + '\n'
          }
        }
      })()

      // 解析 SSE 流
      await parseSSEStream(lineIterator, onChunk, onDone, onError)

    } catch (error) {
      // 如果流式失败，降级到非流式模式
      console.warn('Streaming failed, falling back to non-streaming:', error)
      try {
        const response = await this.sendMessage(message, useRag, useHybridSearch, mode)
        const chunks = response.answer.match(/[\s\S]{1,10}/g) || []
        for (const chunk of chunks) {
          onChunk(chunk)
        }
        onDone({ sources: response.sources })
      } catch (fallbackError) {
        onError(fallbackError)
      }
    }
  },

  async healthCheck() {
    const response = await api.get('/health')
    return response.data
  }
}
