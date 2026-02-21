// Markdown 渲染工具
import MarkdownIt from 'markdown-it'
import katex from 'katex'
import { streamingFormulaRenderer } from './streamingFormulaRenderer'

/**
 * 解码 HTML 实体（将 &lt; &gt; &amp; 等 转换回原始字符）
 * 用于处理流式传输后可能包含 HTML 实体的内容
 */
const decodeHTMLEntities = (text) => {
  const textarea = document.createElement('textarea')
  textarea.innerHTML = text
  return textarea.value
}

const md = new MarkdownIt({
  html: true,  // 启用 HTML 支持
  linkify: true,
  typographer: true,
  breaks: true
})

// 存储公式占位符的数组
const mathPlaceholders = []
let placeholderIndex = 0

/**
 * 渲染数学公式
 * 支持 $...$ (行内) 和 $$...$$ (块级)
 * 使用占位符保护机制，避免被 markdown-it 转义
 */
const renderMath = (content) => {
  // 重置占位符
  mathPlaceholders.length = 0
  placeholderIndex = 0

  // 渲染块级公式 $$...$$
  content = content.replace(/\$\$([\s\S]+?)\$\$/g, (match, formula) => {
    try {
      const rendered = katex.renderToString(formula.trim(), {
        displayMode: true,
        throwOnError: false,
        trust: true
      })
      // 使用特殊标记，避免被 Markdown 解释
      const placeholder = `MATHBLOCK${placeholderIndex}MATHBLOCK`
      mathPlaceholders[placeholderIndex++] = rendered
      return placeholder
    } catch (e) {
      console.error('KaTeX render error:', e)
      return match
    }
  })

  // 渲染行内公式 $...$
  content = content.replace(/\$([^\$\n]+?)\$/g, (match, formula) => {
    try {
      const rendered = katex.renderToString(formula.trim(), {
        displayMode: false,
        throwOnError: false,
        trust: true
      })
      // 使用特殊标记，避免被 Markdown 解释
      const placeholder = `MATHINLINE${placeholderIndex}MATHINLINE`
      mathPlaceholders[placeholderIndex++] = rendered
      return placeholder
    } catch (e) {
      console.error('KaTeX render error:', e)
      return match
    }
  })

  return { content, placeholders: mathPlaceholders }
}

export const renderMarkdown = (content) => {
  if (!content) return ''

  // 检查内容是否已经是渲染后的 HTML
  // 如果包含 KaTeX 类名或其他 HTML 特征，直接返回，不再处理
  const isAlreadyRendered = (
    content.includes('class="katex"') ||
    content.includes("class='katex'") ||
    content.includes('class="mord') ||
    content.includes("class='mord'") ||
    content.includes('<span class="') ||
    content.includes("<span class='")
  )

  if (isAlreadyRendered) {
    // 已经是渲染后的 HTML，直接返回，不做任何处理
    return content
  }

  // 解码 HTML 实体（处理流式传输后可能存在的 &lt; &gt; &amp; 等）
  content = decodeHTMLEntities(content)

  // 第一步：用占位符替换公式
  const { content: withPlaceholders, placeholders } = renderMath(content)

  // 第二步：渲染 Markdown（HTML 已启用，占位符会被保留）
  let rendered = md.render(withPlaceholders)

  // 第三步：将占位符替换回实际的公式 HTML
  placeholders.forEach((html, index) => {
    // 替换行内公式占位符
    rendered = rendered.replace(
      new RegExp(`MATHINLINE${index}MATHINLINE`, 'g'),
      html
    )
    // 替换块级公式占位符
    rendered = rendered.replace(
      new RegExp(`MATHBLOCK${index}MATHBLOCK`, 'g'),
      html
    )
  })

  return rendered
}

export const stripMarkdown = (content) => {
  if (!content) return ''

  return md.render(content).replace(/<[^>]*>/g, '')
}

/**
 * 流式渲染 Markdown（用于流式传输的消息）
 * @param {string} content - 内容
 * @returns {string} 渲染后的 HTML
 *
 * 处理不完整的语法：如果内容中有未闭合的 $ 或 $$，将其转义为纯文本显示
 * 同时处理未闭合的粗体/斜体标记，避免流式分割破坏 Markdown 格式
 * 还处理缩进代码块（4空格），避免误判为代码块
 */
export const renderMarkdownStreaming = (content) => {
  if (!content) return ''

  // 第一步：检测并处理未闭合的公式
  let mathState = 'NORMAL' // NORMAL, INLINE_MATH, BLOCK_MATH
  let incompleteMathStart = -1 // 未闭合公式的开始位置

  for (let i = 0; i < content.length; i++) {
    if (mathState === 'NORMAL') {
      // 检查是否是块级公式开始 $$
      if (content.substring(i, i + 2) === '$$') {
        mathState = 'BLOCK_MATH'
        incompleteMathStart = i
        i++ // 跳过下一个 $
      }
      // 检查是否是行内公式开始 $
      else if (content[i] === '$') {
        mathState = 'INLINE_MATH'
        incompleteMathStart = i
      }
    } else if (mathState === 'BLOCK_MATH') {
      // 检查是否是块级公式结束 $$
      if (content.substring(i, i + 2) === '$$') {
        mathState = 'NORMAL'
        incompleteMathStart = -1
        i++ // 跳过下一个 $
      }
    } else if (mathState === 'INLINE_MATH') {
      // 检查是否是行内公式结束 $
      if (content[i] === '$') {
        mathState = 'NORMAL'
        incompleteMathStart = -1
      }
    }
  }

  // 如果有未闭合的公式，转义开始分隔符
  if (incompleteMathStart >= 0) {
    const before = content.substring(0, incompleteMathStart)
    const after = content.substring(incompleteMathStart)
    // 转义未闭合的分隔符（$$ 或 $）
    const escapedAfter = after.replace(/^\$\$/, '\\$\\$').replace(/^\$/, '\\$')
    content = before + escapedAfter
  }

  // 第二步：检测并处理未闭合的粗体/斜体标记
  // 统计各种标记的数量，检查是否成对
  const boldMarkers = (content.match(/\*\*/g) || []).length
  const italicMarkers = (content.match(/\*/g) || []).length

  // 如果粗体标记不成对，转义未闭合的标记
  if (boldMarkers % 2 !== 0) {
    // 找到最后一个 ** 并转义
    const lastBoldIndex = content.lastIndexOf('**')
    if (lastBoldIndex >= 0) {
      content = content.substring(0, lastBoldIndex) + '\\*\\*' + content.substring(lastBoldIndex + 2)
    }
  }

  // 如果斜体标记不成对，转义未闭合的标记
  if (italicMarkers % 2 !== 0) {
    // 找到最后一个 * 并转义（跳过已转义的 **）
    let tempContent = content
    let searchStart = 0
    let lastSingleStarIndex = -1

    while (true) {
      const starIndex = tempContent.indexOf('*', searchStart)
      if (starIndex === -1) break

      // 检查是否是 ** 的一部分
      const isDoubleStar = tempContent.substring(starIndex, starIndex + 2) === '**'
      // 检查是否已转义
      const isEscaped = starIndex > 0 && tempContent[starIndex - 1] === '\\'

      if (!isDoubleStar && !isEscaped) {
        lastSingleStarIndex = starIndex
      }

      searchStart = starIndex + 1
    }

    if (lastSingleStarIndex >= 0) {
      content = content.substring(0, lastSingleStarIndex) + '\\*' + content.substring(lastSingleStarIndex + 1)
    }
  }

  // 第三步：处理缩进代码块（4个空格或1个tab）
  // 如果内容中有以4个空格开头的行，且不是真正的代码块，将空格替换为 &nbsp;
  // 这样可以避免 LLM 输出的缩进列表被误判为代码块
  const lines = content.split('\n')
  const processedLines = lines.map(line => {
    // 检查是否以4个空格或tab开头
    const leadingSpacesMatch = line.match(/^(\s+)/)
    if (leadingSpacesMatch) {
      const leadingWhitespace = leadingSpacesMatch[1]
      const leadingSpaceCount = leadingWhitespace.replace(/\t/g, '    ').length

      // 如果是4个或更多空格，但看起来像是列表项或普通文本，转义空格
      if (leadingSpaceCount >= 4) {
        // 检查缩进后的内容是否像列表项（- * + 或 数字.）
        const contentPart = line.substring(leadingWhitespace.length)
        const looksLikeListItem = /^[-*+]\s|^\d+\.\s/.test(contentPart)

        if (looksLikeListItem) {
          // 将前4个空格替换为 &nbsp; 避免被解析为代码块
          const spacesToReplace = leadingWhitespace.substring(0, 4)
          const escapedSpaces = spacesToReplace.replace(/ /g, '&nbsp;').replace(/\t/g, '&nbsp;&nbsp;&nbsp;&nbsp;')
          return escapedSpaces + leadingWhitespace.substring(4) + contentPart
        }
      }
    }
    return line
  })
  content = processedLines.join('\n')

  // 使用标准渲染器
  return renderMarkdown(content)
}

/**
 * 追加流式内容并渲染
 * @param {string} previousContent - 之前的内容
 * @param {string} newChunk - 新增的文本块
 * @param {boolean} isStreaming - 是否正在流式传输
 * @returns {Object} {html: string, hasNewFormulas: boolean}
 */
export const appendStreamingContent = (previousContent, newChunk, isStreaming = true) => {
  const fullContent = previousContent + newChunk

  if (isStreaming) {
    return streamingFormulaRenderer.processChunk(previousContent, newChunk)
  }

  // 非流式模式，直接渲染完整内容
  return {
    html: renderMarkdown(fullContent),
    hasNewFormulas: false
  }
}
