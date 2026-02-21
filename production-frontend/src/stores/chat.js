import { defineStore } from 'pinia'
import { chatAPI } from '../api/chat'
import { renderMarkdownStreaming } from '../utils/markdown.js'

const STORAGE_KEY = 'ahatutor_conversations'
const CURRENT_CONV_KEY = 'ahatutor_current_conversation'

export const useChatStore = defineStore('chat', {
  state: () => ({
    messages: [],
    isLoading: false,
    error: null,
    chatMode: 'quick', // quick | deep
    conversations: [],
    currentConversationId: null,
    // 流式状态
    isStreaming: false,
    streamingMessageId: null, // 当前正在流式生成的消息ID
    useStreaming: true, // 是否启用流式模式（功能开关）
    // 块级打字机效果
    typewriterQueue: [], // 待显示的渲染块队列（每个是HTML字符串）
    typewriterTimer: null, // 打字机定时器
    typewriterSpeed: 50, // 块级显示速度（ms/块）
    streamingBuffer: '', // 流式内容缓冲区（用于收集完整的语义单元）
    lastChunkTime: 0 // 上次接收chunk的时间
  }),

  getters: {
    currentConversation(state) {
      return state.conversations.find(c => c.id === state.currentConversationId)
    }
  },

  actions: {
    // 初始化：从 localStorage 加载对话历史
    loadFromStorage() {
      try {
        const saved = localStorage.getItem(STORAGE_KEY)
        if (saved) {
          this.conversations = JSON.parse(saved)
        }

        const currentId = localStorage.getItem(CURRENT_CONV_KEY)
        if (currentId && this.conversations.find(c => c.id === currentId)) {
          this.currentConversationId = currentId
          this.messages = this.currentConversation?.messages || []
        } else if (this.conversations.length > 0) {
          // 如果没有当前对话但有历史对话，加载最新的
          this.currentConversationId = this.conversations[0].id
          this.messages = this.conversations[0].messages
        } else {
          // 创建第一个对话
          this.createNewConversation()
        }
      } catch (error) {
        console.error('Failed to load conversations:', error)
        this.createNewConversation()
      }
    },

    // 保存到 localStorage
    saveToStorage() {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(this.conversations))
        if (this.currentConversationId) {
          localStorage.setItem(CURRENT_CONV_KEY, this.currentConversationId)
        }
      } catch (error) {
        console.error('Failed to save conversations:', error)
      }
    },

    // 新建对话
    createNewConversation() {
      const newConv = {
        id: Date.now().toString(),
        title: '新对话',
        messages: [
          {
            role: 'assistant',
            content: '你好！我是AhaTutor，你的高等数学辅导助手。请问有什么数学问题需要我帮你解答？'
          }
        ],
        mode: this.chatMode,
        createdAt: Date.now(),
        updatedAt: Date.now()
      }

      this.conversations.unshift(newConv)
      this.currentConversationId = newConv.id
      this.messages = newConv.messages
      this.saveToStorage()
    },

    // 切换对话
    switchConversation(id) {
      const conv = this.conversations.find(c => c.id === id)
      if (conv) {
        this.currentConversationId = id
        this.messages = conv.messages
        this.chatMode = conv.mode
        this.saveToStorage()
      }
    },

    // 删除对话
    deleteConversation(id) {
      const index = this.conversations.findIndex(c => c.id === id)
      if (index !== -1) {
        this.conversations.splice(index, 1)

        // 如果删除的是当前对话
        if (id === this.currentConversationId) {
          if (this.conversations.length > 0) {
            this.switchConversation(this.conversations[0].id)
          } else {
            this.createNewConversation()
          }
        } else {
          this.saveToStorage()
        }
      }
    },

    // 更新当前对话的标题
    updateConversationTitle(title) {
      const conv = this.currentConversation
      if (conv && title) {
        conv.title = title
        conv.updatedAt = Date.now()
        this.saveToStorage()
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

      // 更新对话标题（使用第一条用户消息作为标题）
      const conv = this.currentConversation
      if (conv && conv.messages.length === 1) {
        conv.title = message.length > 30 ? message.substring(0, 30) + '...' : message
      }

      try {
        const response = await chatAPI.sendMessage(message, true, true, this.chatMode)

        // 添加助手回复
        this.messages.push({
          role: 'assistant',
          content: response.answer,
          sources: response.sources || []
        })

        // 更新当前对话的消息和时间戳
        if (conv) {
          conv.messages = this.messages
          conv.mode = this.chatMode
          conv.updatedAt = Date.now()
        }

        this.saveToStorage()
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

    // 流式发送消息
    async startStreamingMessage(message) {
      // 如果未启用流式模式，使用普通方法
      if (!this.useStreaming) {
        return this.sendMessage(message)
      }

      this.isStreaming = true
      this.error = null

      // 添加用户消息
      this.messages.push({
        role: 'user',
        content: message
      })

      // 更新对话标题
      const conv = this.currentConversation
      if (conv && conv.messages.length === 1) {
        conv.title = message.length > 30 ? message.substring(0, 30) + '...' : message
      }

      // 创建空的助手消息用于流式更新
      const assistantMessage = {
        role: 'assistant',
        content: '',  // 初始为空， MessageItem 会显示占位符
        sources: [],
        isStreaming: true // 标记为流式中
      }
      this.messages.push(assistantMessage)
      this.streamingMessageId = this.messages.length - 1

      try {
        await chatAPI.streamingSendMessage(message, {
          onChunk: (content) => {
            this.appendStreamingContent(content)
          },
          onDone: (event = {}) => {
            this.completeStreamingMessage(event.sources || [])
          },
          onError: (error) => {
            this.handleStreamingError(error)
          },
          useRag: true,
          useHybridSearch: true,
          mode: this.chatMode
        })
      } catch (error) {
        this.handleStreamingError(error)
      }
    },

    // 追加流式内容（智能分割，避免在公式中间分割）
    appendStreamingContent(rawContent) {
      // 将原始内容添加到缓冲区
      this.streamingBuffer += rawContent

      // 智能分割：按句子边界，但避免在公式中间分割
      this.processBufferSmartly()
    },

    // 智能处理缓冲区（避免在公式中间分割）
    processBufferSmartly() {
      const buffer = this.streamingBuffer
      let processedLength = 0
      let chunkStart = 0
      let inInlineMath = false  // 是否在 $...$ 中
      let inBlockMath = false   // 是否在 $$...$$ 中
      let inHeading = false     // 是否在 Markdown 标题中（# ...）
      let inListItem = false    // 是否在 Markdown 列表项中（1. ...）
      let inUnorderedList = false  // 是否在无序列表项中（* - + ...）

      for (let i = 0; i < buffer.length; i++) {
        const char = buffer[i]
        const nextChar = buffer[i + 1] || ''
        const prevChar = buffer[i - 1] || ''

        // 检测公式分隔符
        if (char === '$' && nextChar === '$' && !inInlineMath && !inBlockMath) {
          // 开始块级公式
          inBlockMath = true
          i++ // 跳过下一个 $
          continue
        } else if (char === '$' && nextChar === '$' && inBlockMath) {
          // 结束块级公式
          inBlockMath = false
          i++ // 跳过下一个 $
          continue
        } else if (char === '$' && !inBlockMath && !inInlineMath) {
          // 开始行内公式
          inInlineMath = true
          continue
        } else if (char === '$' && inInlineMath) {
          // 结束行内公式
          inInlineMath = false
          continue
        }

        // 检测 Markdown 标题（# ## ### 等）
        if (char === '#' && !inInlineMath && !inBlockMath) {
          // 检查是否是标题开始（行首的 #）
          const isAtLineStart = i === 0 || buffer[i - 1] === '\n'
          if (isAtLineStart) {
            inHeading = true
          }
          continue
        }

        // 检测无序列表项开始（* - +）
        if ((char === '*' || char === '-' || char === '+') && !inInlineMath && !inBlockMath && !inHeading && !inUnorderedList) {
          const isAtLineStart = i === 0 || /[\n\s]/.test(prevChar)
          // 检查是否是列表标记（后面跟空格）
          if (isAtLineStart && (nextChar === ' ' || nextChar === '\t')) {
            inUnorderedList = true
          }
          continue
        }

        // 检测有序列表项开始（1. 2. 3. 等）
        if (/\d/.test(char) && !inInlineMath && !inBlockMath && !inHeading && !inListItem && !inUnorderedList) {
          const nextTwoChars = buffer.substring(i, i + 2)
          // 检查是否是 "数字." 格式，并且在行首或前面只有空白字符
          const isAtLineStart = i === 0 || /[\n\s]/.test(prevChar)
          if (isAtLineStart && /^\d\./.test(nextTwoChars)) {
            inListItem = true
          }
          continue
        }

        // 标题在换行符处结束
        if (inHeading && char === '\n') {
          inHeading = false
        }

        // 有序列表项在换行符处结束
        if (inListItem && char === '\n') {
          inListItem = false
        }

        // 无序列表项在换行符处结束
        if (inUnorderedList && char === '\n') {
          inUnorderedList = false
        }

        // 只有在非公式、非标题、非列表项状态下才检查句子结束符
        if (!inInlineMath && !inBlockMath && !inHeading && !inListItem && !inUnorderedList) {
          // 中文标点直接作为句子结束符
          const isChineseEnd = /[。！？]/.test(char)

          // 英文标点 . ! ? 需要检查上下文，避免误判：
          // - 数字之间的点（如 4.3.1）
          // - 网址中的点（如 www.example.com）
          // - 缩写中的点（如 etc.）
          const isEnglishPunctuation = char === '.' || char === '!' || char === '?'
          const prevCharIsDigit = /\d/.test(prevChar)
          const isValidSentenceEnd = isEnglishPunctuation && !prevCharIsDigit && (
            // 后面是空格、换行或标点符号
            nextChar === '' ||
            nextChar === ' ' ||
            nextChar === '\n' ||
            nextChar === '\t' ||
            /[。！？，,；:;"'"()”）\]】》】]/.test(nextChar)
          )

          const isSentenceEnd = isChineseEnd || isValidSentenceEnd
          const isDoubleNewline = char === '\n' && nextChar === '\n'

          if (isSentenceEnd || isDoubleNewline) {
            // 找到一个完整的句子，可以分割
            const endIndex = isDoubleNewline ? i + 2 : i + 1
            const chunk = buffer.slice(chunkStart, endIndex)

            // 预渲染这个块（使用标准渲染器，不再使用流式公式渲染器）
            const renderedBlock = renderMarkdownStreaming(chunk, true)
            this.typewriterQueue.push(renderedBlock)

            chunkStart = endIndex
            processedLength = endIndex
          }
        }
      }

      // 更新缓冲区，保留未处理的部分
      this.streamingBuffer = this.streamingBuffer.slice(processedLength)

      // 如果有新块且打字机未运行，启动它
      if (this.typewriterQueue.length > 0 && !this.typewriterTimer) {
        this.startBlockTypewriter()
      }
    },

    // 启动块级打字机效果
    startBlockTypewriter() {
      const typeNextBlock = () => {
        // 如果已停止流式或队列为空
        if (!this.isStreaming) {
          // 停止打字机，但继续处理剩余队列
          if (this.typewriterQueue.length > 0) {
            const block = this.typewriterQueue.shift()
            if (this.streamingMessageId !== null && this.messages[this.streamingMessageId]) {
              this.messages[this.streamingMessageId].content += block
            }
            this.typewriterTimer = setTimeout(typeNextBlock, 10)
          } else {
            this.typewriterTimer = null
          }
          return
        }

        // 如果队列为空但还在流式中，等待
        if (this.typewriterQueue.length === 0) {
          this.typewriterTimer = setTimeout(typeNextBlock, 50)
          return
        }

        // 取出下一个渲染块
        const block = this.typewriterQueue.shift()

        // 追加到消息内容
        if (this.streamingMessageId !== null && this.messages[this.streamingMessageId]) {
          this.messages[this.streamingMessageId].content += block
        }

        // 继续下一个块
        this.typewriterTimer = setTimeout(typeNextBlock, this.typewriterSpeed)
      }

      // 启动块级打字机
      typeNextBlock()
    },

    // 停止打字机效果
    stopTypewriter() {
      if (this.typewriterTimer) {
        clearTimeout(this.typewriterTimer)
        this.typewriterTimer = null
      }

      // 渲染并显示缓冲区中的剩余内容
      if (this.streamingBuffer.length > 0 || this.typewriterQueue.length > 0) {
        // 渲染缓冲区内容（使用标准 markdown 渲染器）
        if (this.streamingBuffer.length > 0) {
          const rendered = renderMarkdownStreaming(this.streamingBuffer, false) // false = 完整渲染
          if (this.streamingMessageId !== null && this.messages[this.streamingMessageId]) {
            this.messages[this.streamingMessageId].content += rendered
          }
          this.streamingBuffer = ''
        }

        // 显示队列中的所有剩余块
        while (this.typewriterQueue.length > 0) {
          const block = this.typewriterQueue.shift()
          if (this.streamingMessageId !== null && this.messages[this.streamingMessageId]) {
            this.messages[this.streamingMessageId].content += block
          }
        }
      }
    },

    // 完成流式生成
    completeStreamingMessage(sources = []) {
      // 停止打字机效果
      this.stopTypewriter()

      if (this.streamingMessageId !== null && this.messages[this.streamingMessageId]) {
        this.messages[this.streamingMessageId].isStreaming = false
        this.messages[this.streamingMessageId].sources = sources
      }

      this.isStreaming = false
      this.streamingMessageId = null

      // 更新当前对话
      const conv = this.currentConversation
      if (conv) {
        conv.messages = this.messages
        conv.mode = this.chatMode
        conv.updatedAt = Date.now()
      }

      this.saveToStorage()
    },

    // 停止流式生成
    stopStreaming() {
      this.isStreaming = false

      // 停止打字机效果
      this.stopTypewriter()

      if (this.streamingMessageId !== null && this.messages[this.streamingMessageId]) {
        this.messages[this.streamingMessageId].isStreaming = false
        // 标记消息为已停止
        if (!this.messages[this.streamingMessageId].content) {
          this.messages[this.streamingMessageId].content = '\n\n[生成已停止]'
        }
      }

      this.streamingMessageId = null
    },

    // 处理流式错误
    handleStreamingError(error) {
      console.error('Streaming error:', error)
      this.error = error.message

      // 停止打字机效果
      this.stopTypewriter()

      // 如果有正在流式生成的消息，标记为错误
      if (this.streamingMessageId !== null && this.messages[this.streamingMessageId]) {
        this.messages[this.streamingMessageId].isStreaming = false
        this.messages[this.streamingMessageId].content += '\n\n[连接中断，请重新生成]'
      }

      this.isStreaming = false
      this.streamingMessageId = null
    },

    clearMessages() {
      this.messages = [
        {
          role: 'assistant',
          content: '对话已清空。请问有什么数学问题需要我帮你解答？'
        }
      ]

      // 更新当前对话
      const conv = this.currentConversation
      if (conv) {
        conv.messages = this.messages
        conv.updatedAt = Date.now()
        this.saveToStorage()
      }
    },

    setChatMode(mode) {
      this.chatMode = mode

      // 更新当前对话的模式
      const conv = this.currentConversation
      if (conv) {
        conv.mode = mode
        conv.updatedAt = Date.now()
        this.saveToStorage()
      }
    }
  }
})
