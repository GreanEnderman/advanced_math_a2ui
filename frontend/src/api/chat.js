import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 30000
})

export const chatAPI = {
  async sendMessage(message, useRag = true, useHybridSearch = true) {
    const response = await api.post('/chat', {
      message,
      use_rag: useRag,
      use_hybrid_search: useHybridSearch
    }, {
      timeout: 120000 // 2分钟超时（LLM生成需要时间）
    })
    return response.data
  },

  async uploadTextbook(file) {
    const formData = new FormData()
    formData.append('file', file)

    const response = await api.post('/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      },
      timeout: 300000 // 5分钟超时（首次下载模型需要时间）
    })
    return response.data
  },

  async getTextbooks() {
    const response = await api.get('/textbooks')
    return response.data
  },

  async healthCheck() {
    const response = await api.get('/health')
    return response.data
  },

  // 流式发送消息（SSE）
  async sendMessageStream(message, useRag = true, useHybridSearch = true, onChunk = null, onError = null, onDone = null) {
    const response = await fetch('/api/chat/stream', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        message,
        use_rag: useRag,
        use_hybrid_search: useHybridSearch
      })
    })

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`)
    }

    const reader = response.body.getReader()
    const decoder = new TextDecoder()
    let buffer = ''

    try {
      while (true) {
        const { done, value } = await reader.read()

        if (done) break

        // 解码数据块
        buffer += decoder.decode(value, { stream: true })

        // 处理 SSE 格式 (data: {...}\n\n)
        const lines = buffer.split('\n\n')
        buffer = lines.pop() // 保留最后一个不完整的块

        for (const line of lines) {
          if (!line.trim() || !line.startsWith('data: ')) continue

          try {
            const jsonStr = line.substring(6) // 去掉 "data: " 前缀
            const data = JSON.parse(jsonStr)

            if (data.type === 'chunk' && onChunk) {
              onChunk(data.content)
            } else if (data.type === 'done' && onDone) {
              onDone(data.sources || [])
            } else if (data.type === 'error' && onError) {
              onError(data.message)
            }
          } catch (e) {
            console.error('解析 SSE 数据失败:', e, line)
          }
        }
      }
    } catch (error) {
      if (onError) {
        onError(error.message)
      } else {
        throw error
      }
    }
  }
}
