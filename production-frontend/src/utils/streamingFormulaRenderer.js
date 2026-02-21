/**
 * 流式公式渲染器
 *
 * 处理流式内容中的 LaTeX 公式，支持：
 * - 检测未完成的公式（缺少闭合分隔符）
 * - 延迟渲染直到公式完整
 * - 占位符显示未完成的公式
 * - 自动触发 KaTeX 渲染
 */

import katex from 'katex'

// 状态枚举
const State = {
  NORMAL: 'NORMAL',           // 普通文本模式
  INLINE_MATH: 'INLINE_MATH', // 行内公式模式 ($...$)
  BLOCK_MATH: 'BLOCK_MATH'    // 块级公式模式 ($$...$$)
}

/**
 * 流式公式渲染器类
 */
export class StreamingFormulaRenderer {
  constructor() {
    this.state = State.NORMAL
    this.buffer = ''  // 当前累积的内容
    this.formulaStart = 0  // 当前公式开始的索引
    this.formulaCache = new Map()  // 公式渲染缓存
    this.pendingFormulas = new Map()  // 未完成的公式 (position -> {state, content})
  }

  /**
   * 处理流式文本块
   * @param {string} previousContent - 之前的内容
   * @param {string} newChunk - 新增的文本块
   * @returns {Object} {html: string, hasNewFormulas: boolean}
   */
  processChunk(previousContent, newChunk) {
    const fullContent = previousContent + newChunk
    const result = this._parseWithStateMachine(fullContent)

    return {
      html: result.html,
      hasNewFormulas: result.newlyCompletedFormulas.length > 0,
      newlyCompletedFormulas: result.newlyCompletedFormulas
    }
  }

  /**
   * 使用状态机解析内容
   * @private
   */
  _parseWithStateMachine(content) {
    let html = ''
    let i = 0
    const newlyCompletedFormulas = []
    const pendingUpdates = []

    while (i < content.length) {
      const remaining = content.slice(i)

      // 检测转义的分隔符（\$ 或 \\$）
      if (remaining.startsWith('\\$')) {
        // 根据当前状态处理
        if (this.state === State.NORMAL) {
          html += '\\$'
          i += 2
        } else if (this.state === State.INLINE_MATH) {
          // 在行内公式中，转义的 $ 不作为闭合符
          this.buffer += '\\$'
          i += 2
        } else if (this.state === State.BLOCK_MATH) {
          this.buffer += '\\$'
          i += 2
        }
        continue
      }

      // 检测行内公式开始 ($)
      if (this.state === State.NORMAL && remaining.startsWith('$') && !remaining.startsWith('$$')) {
        this.state = State.INLINE_MATH
        this.formulaStart = i
        this.buffer = ''
        i += 1
        continue
      }

      // 检测块级公式开始 ($$)
      if (this.state === State.NORMAL && remaining.startsWith('$$')) {
        this.state = State.BLOCK_MATH
        this.formulaStart = i
        this.buffer = ''
        i += 2
        continue
      }

      // 检测行内公式结束 ($)
      if (this.state === State.INLINE_MATH && remaining.startsWith('$')) {
        // 公式完成
        const formulaHTML = this._renderFormula(this.buffer, false)
        html += formulaHTML.html
        newlyCompletedFormulas.push({
          position: this.formulaStart,
          latex: this.buffer,
          html: formulaHTML.html
        })

        this.state = State.NORMAL
        this.buffer = ''
        this.formulaStart = 0
        i += 1
        continue
      }

      // 检测块级公式结束 ($$)
      if (this.state === State.BLOCK_MATH && remaining.startsWith('$$')) {
        // 公式完成
        const formulaHTML = this._renderFormula(this.buffer, true)
        html += formulaHTML.html
        newlyCompletedFormulas.push({
          position: this.formulaStart,
          latex: this.buffer,
          html: formulaHTML.html
        })

        this.state = State.NORMAL
        this.buffer = ''
        this.formulaStart = 0
        i += 2
        continue
      }

      // 普通字符处理
      if (this.state === State.NORMAL) {
        html += content[i]
      } else {
        this.buffer += content[i]
      }
      i += 1
    }

    // 处理未完成的公式
    if (this.state !== State.NORMAL) {
      const placeholder = this._createPlaceholder(this.buffer, this.state)
      html += placeholder
    }

    return {
      html,
      newlyCompletedFormulas
    }
  }

  /**
   * 创建未完成公式的占位符
   * @private
   */
  _createPlaceholder(content, state) {
    if (state === State.INLINE_MATH) {
      return `<span class="incomplete-formula incomplete-inline" style="background: rgba(0,0,0,0.05); padding: 2px 6px; border-radius: 4px; font-family: 'Courier New', monospace; opacity: 0.7;">$${content}$</span>`
    } else if (state === State.BLOCK_MATH) {
      return `<div class="incomplete-formula incomplete-block" style="background: rgba(0,0,0,0.05); padding: 12px; border-radius: 8px; font-family: 'Courier New', monospace; margin: 8px 0; opacity: 0.7;"><pre style="margin: 0;">$$${content || '渲染中...'}$$</pre></div>`
    }
    return ''
  }

  /**
   * 渲染公式（使用 KaTeX）
   * @private
   */
  _renderFormula(latex, isDisplayMode) {
    // 检查缓存
    const cacheKey = `${latex}_${isDisplayMode}`
    if (this.formulaCache.has(cacheKey)) {
      return { html: this.formulaCache.get(cacheKey), fromCache: true }
    }

    try {
      const html = katex.renderToString(latex, {
        displayMode: isDisplayMode,
        throwOnError: false,
        trust: true
      })

      // 添加淡入动画
      const animatedHTML = `<span class="formula-fade-in" style="animation: fadeIn 0.3s ease-in;">${html}</span>`

      // 保存到缓存
      this.formulaCache.set(cacheKey, animatedHTML)

      return { html: animatedHTML, fromCache: false }
    } catch (error) {
      // 渲染失败，显示原始 LaTeX 并标记错误
      console.warn('KaTeX render error:', error)
      const errorHTML = isDisplayMode
        ? `<div class="formula-error" style="background: rgba(255,0,0,0.1); padding: 12px; border-left: 4px solid red; margin: 8px 0;"><pre style="margin: 0;">$$${latex}$$</pre></div>`
        : `<span class="formula-error" style="background: rgba(255,0,0,0.1); padding: 2px 6px; border-radius: 4px; border-left: 2px solid red;">$${latex}$</span>`

      return { html: errorHTML, fromCache: false }
    }
  }

  /**
   * 重置渲染器状态
   */
  reset() {
    this.state = State.NORMAL
    this.buffer = ''
    this.formulaStart = 0
  }

  /**
   * 清除缓存
   */
  clearCache() {
    this.formulaCache.clear()
  }
}

// 导出单例实例
export const streamingFormulaRenderer = new StreamingFormulaRenderer()

/**
 * 辅助函数：渲染流式消息（集成到现有的 renderMarkdown）
 * @param {string} content - 消息内容
 * @param {boolean} isStreaming - 是否正在流式传输
 * @returns {string} 渲染后的 HTML
 */
export function renderStreamingContent(content, isStreaming = false) {
  // 如果没有正在流式传输，使用原有的 renderMarkdown
  if (!isStreaming) {
    return content // 将由外部调用 renderMarkdown
  }

  // 使用流式公式渲染器
  const result = streamingFormulaRenderer.processChunk('', content)
  return result.html
}
