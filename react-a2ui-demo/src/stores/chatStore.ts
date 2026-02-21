/**
 * 聊天状态管理 Store
 * 使用 Zustand 管理对话历史和会话状态
 */

import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import { A2UIMessage } from '../types/a2ui.types';
import MarkdownIt from 'markdown-it';
import katex from 'katex';

// 初始化 markdown-it
const md = new MarkdownIt({
  html: true,
  linkify: true,
  typographer: true,
  breaks: true
});

/**
 * 渲染数学公式（使用占位符机制）
 */
const renderMath = (content: string) => {
  const placeholders: string[] = [];
  let placeholderIndex = 0;

  // 渲染块级公式 $$...$$
  content = content.replace(/\$\$([\s\S]+?)\$\$/g, (match, formula) => {
    try {
      const rendered = katex.renderToString(formula.trim(), {
        displayMode: true,
        throwOnError: false,
        trust: true
      });
      const placeholder = `MATHBLOCK${placeholderIndex}MATHBLOCK`;
      placeholders[placeholderIndex++] = rendered;
      return placeholder;
    } catch (e) {
      console.error('KaTeX render error:', e);
      return match;
    }
  });

  // 渲染行内公式 $...$
  content = content.replace(/\$([^\$\n]+?)\$/g, (match, formula) => {
    try {
      const rendered = katex.renderToString(formula.trim(), {
        displayMode: false,
        throwOnError: false,
        trust: true
      });
      const placeholder = `MATHINLINE${placeholderIndex}MATHINLINE`;
      placeholders[placeholderIndex++] = rendered;
      return placeholder;
    } catch (e) {
      console.error('KaTeX render error:', e);
      return match;
    }
  });

  return { content, placeholders };
};

/**
 * 渲染 Markdown 内容（流式专用）
 * 处理不完整的语法：未闭合的公式、粗体、斜体等
 */
function renderMarkdownStreaming(content: string, isPartial: boolean): string {
  if (!content) return '';

  // 检查内容是否已经是渲染后的 HTML
  const isAlreadyRendered = (
    content.includes('class="katex"') ||
    content.includes("class='katex'") ||
    content.includes('class="mord') ||
    content.includes("class='mord'")
  );

  if (isAlreadyRendered) {
    return content;
  }

  // 如果是流式传输（isPartial），需要处理不完整的语法
  if (isPartial) {
    // 第一步：检测并处理未闭合的公式
    let mathState = 'NORMAL'; // NORMAL, INLINE_MATH, BLOCK_MATH
    let incompleteMathStart = -1;

    for (let i = 0; i < content.length; i++) {
      if (mathState === 'NORMAL') {
        if (content.substring(i, i + 2) === '$$') {
          mathState = 'BLOCK_MATH';
          incompleteMathStart = i;
          i++;
        } else if (content[i] === '$') {
          mathState = 'INLINE_MATH';
          incompleteMathStart = i;
        }
      } else if (mathState === 'BLOCK_MATH') {
        if (content.substring(i, i + 2) === '$$') {
          mathState = 'NORMAL';
          incompleteMathStart = -1;
          i++;
        }
      } else if (mathState === 'INLINE_MATH') {
        if (content[i] === '$') {
          mathState = 'NORMAL';
          incompleteMathStart = -1;
        }
      }
    }

    // 如果有未闭合的公式，转义开始分隔符
    if (incompleteMathStart >= 0) {
      const before = content.substring(0, incompleteMathStart);
      const after = content.substring(incompleteMathStart);
      const escapedAfter = after.replace(/^\$\$/, '\\$\\$').replace(/^\$/, '\\$');
      content = before + escapedAfter;
    }

    // 第二步：检测并处理未闭合的粗体/斜体标记
    const boldMarkers = (content.match(/\*\*/g) || []).length;
    const italicMarkers = (content.match(/\*/g) || []).length;

    if (boldMarkers % 2 !== 0) {
      const lastBoldIndex = content.lastIndexOf('**');
      if (lastBoldIndex >= 0) {
        content = content.substring(0, lastBoldIndex) + '\\*\\*' + content.substring(lastBoldIndex + 2);
      }
    }

    if (italicMarkers % 2 !== 0) {
      let searchStart = 0;
      let lastSingleStarIndex = -1;

      while (true) {
        const starIndex = content.indexOf('*', searchStart);
        if (starIndex === -1) break;

        const isDoubleStar = content.substring(starIndex, starIndex + 2) === '**';
        const isEscaped = starIndex > 0 && content[starIndex - 1] === '\\';

        if (!isDoubleStar && !isEscaped) {
          lastSingleStarIndex = starIndex;
        }

        searchStart = starIndex + 1;
      }

      if (lastSingleStarIndex >= 0) {
        content = content.substring(0, lastSingleStarIndex) + '\\*' + content.substring(lastSingleStarIndex + 1);
      }
    }
  }

  // 第三步：渲染公式
  const { content: withPlaceholders, placeholders } = renderMath(content);

  // 第四步：渲染 Markdown
  let rendered = md.render(withPlaceholders);

  // 第五步：将占位符替换回实际的公式 HTML
  placeholders.forEach((html, index) => {
    rendered = rendered.replace(
      new RegExp(`MATHINLINE${index}MATHINLINE`, 'g'),
      html
    );
    rendered = rendered.replace(
      new RegExp(`MATHBLOCK${index}MATHBLOCK`, 'g'),
      html
    );
  });

  return rendered;
}

/**
 * 清理消息内容，移除 <a2ui_surface> 标签及其内部内容
 * 同时处理不完整的标签（如 <a2, <a2ui 等）
 */
function cleanMessageContent(content: string): string {
  if (!content) return '';

  // 1. 首先尝试查找完整的 <a2ui_surface> 标签
  const fullTagIndex = content.indexOf('<a2ui_surface>');
  if (fullTagIndex >= 0) {
    return content.substring(0, fullTagIndex).trim();
  }

  // 2. 处理不完整的标签（流式传输中断时的残留）
  // 检查末尾是否有不完整的 <a2 标签
  const incompleteTagMatch = content.match(/<a2[^>]*$/);
  if (incompleteTagMatch) {
    const matchIndex = incompleteTagMatch.index!;
    return content.substring(0, matchIndex).trim();
  }

  // 3. 没有需要清理的内容，返回原内容
  return content.trim();
}

/**
 * 消息类型
 */
export interface ChatMessage {
  role: 'user' | 'assistant' | 'system';
  content: string;
  timestamp: number;
  sources?: any[];  // RAG 检索来源
  a2uiMessages?: A2UIMessage[];  // A2UI 交互组件
  isStreaming?: boolean;  // 是否正在流式输出中
}

/**
 * 会话信息
 */
export interface Session {
  sessionId: string;
  createdAt: number;
}

/**
 * Store 状态
 */
interface ChatStore {
  // 对话历史
  messages: ChatMessage[];

  // 当前会话
  currentSession: Session | null;

  // 是否正在流式输出
  isStreaming: boolean;

  // 聊天模式：quick(速通) | deep(深度)
  chatMode: 'quick' | 'deep';

  // 流式渲染相关状态
  streamingMessageId: number | null;  // 当前正在流式生成的消息索引
  streamingBuffer: string;            // 流式内容缓冲区（用于收集完整的语义单元）
  typewriterQueue: string[];          // 待显示的渲染块队列（每个是HTML字符串）
  typewriterTimer: number | null;     // 打字机定时器
  typewriterSpeed: number;            // 块级显示速度（ms/块）

  // 操作
  addMessage: (message: ChatMessage) => void;
  clearMessages: () => void;
  cleanMessages: () => void;  // 新增：清理消息中的 a2ui_surface 标签

  // 会话管理
  createSession: () => Promise<void>;
  closeSession: () => void;

  // 流式状态
  setStreaming: (streaming: boolean) => void;

  // 模式切换
  setChatMode: (mode: 'quick' | 'deep') => void;

  // 流式渲染控制
  startStreamingMessage: () => void;
  appendStreamingContent: (rawContent: string) => void;
  processBufferSmartly: () => void;
  startBlockTypewriter: () => void;
  stopTypewriter: () => void;
  completeStreamingMessage: () => void;
  handleStreamingError: (error: Error) => void;
}

/**
 * 创建聊天 Store
 */
export const useChatStore = create<ChatStore>()(
  persist(
    (set, get) => ({
      // 初始状态
      messages: [],
      currentSession: null,
      isStreaming: false,
      chatMode: 'quick', // 默认速通模式

      // 流式渲染状态
      streamingMessageId: null,
      streamingBuffer: '',
      typewriterQueue: [],
      typewriterTimer: null,
      typewriterSpeed: 30, // 块级显示速度（ms/块）

      // 添加消息
      addMessage: (message) => {
        console.log('[ChatStore.addMessage] ===== 开始添加消息 =====');
        console.log('[ChatStore.addMessage] 接收到的消息:', message);

        // 只对包含 A2UI 标签的 assistant 消息进行清理
        // 避免清理普通的错误消息或系统消息
        const shouldClean = message.role === 'assistant' &&
                           message.content.includes('<a2ui_surface>');

        const processedMessage = {
          ...message,
          // 对 assistant 消息清理 a2ui_surface 标签
          // 注意：如果内容已经是预渲染的 HTML，cleanMessageContent 不会影响它
          content: shouldClean
            ? cleanMessageContent(message.content)
            : message.content,
          timestamp: Date.now(),
        };

        console.log('[ChatStore.addMessage] 处理后的消息:', processedMessage);
        console.log('[ChatStore.addMessage] 是否清理:', shouldClean);
        console.log('[ChatStore.addMessage] 清理前的内容:', message.content);
        console.log('[ChatStore.addMessage] 清理后的内容:', processedMessage.content);

        set((state) => {
          const newMessages = [...state.messages, processedMessage];
          console.log('[ChatStore.addMessage] 消息总数:', newMessages.length);
          console.log('[ChatStore.addMessage] 最后一条消息:', newMessages[newMessages.length - 1]);
          return { messages: newMessages };
        });

        console.log('[ChatStore.addMessage] ===== 消息添加完成 =====');
      },

      // 清空消息
      clearMessages: () => {
        set({ messages: [] });
      },

      // 清理消息中的 a2ui_surface 标签
      cleanMessages: () => {
        set((state) => ({
          messages: state.messages.map(msg => ({
            ...msg,
            content: msg.role === 'assistant' ? cleanMessageContent(msg.content) : msg.content,
          })),
        }));
      },

      // 创建新会话
      createSession: async () => {
        try {
          const response = await fetch('/api/sessions', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({}),
          });
          if (!response.ok) {
            throw new Error(`Create session API error: ${response.status}`);
          }
          const data = await response.json();
          const session: Session = {
            sessionId: data.id,
            createdAt: Date.now(),
          };
          set({ currentSession: session });
          console.log('[ChatStore] 创建会话:', data.id);
        } catch (error) {
          console.error('[ChatStore] 创建会话失败:', error);
          // 降级：使用本地生成
          const sessionId = `local_${Date.now()}`;
          set({ currentSession: { sessionId, createdAt: Date.now() } });
        }
      },

      // 关闭当前会话
      closeSession: () => {
        const { currentSession } = get();

        if (currentSession) {
          console.log('[ChatStore] 关闭会话:', currentSession.sessionId);
          set({ currentSession: null });
        }
      },

      // 设置流式状态
      setStreaming: (streaming) => {
        set({ isStreaming: streaming });
      },

      // 设置聊天模式
      setChatMode: (mode) => {
        console.log('[ChatStore] 切换聊天模式:', mode);
        set({ chatMode: mode });
      },

      // ========== 流式渲染控制方法 ==========

      // 开始流式消息（创建空消息）
      startStreamingMessage: () => {
        const assistantMessage: ChatMessage = {
          role: 'assistant',
          content: '',  // 初始为空
          timestamp: Date.now(),
          isStreaming: true,  // 标记为流式中
        };

        set((state) => ({
          messages: [...state.messages, assistantMessage],
          streamingMessageId: state.messages.length,
          isStreaming: true,
          streamingBuffer: '',
          typewriterQueue: [],
        }));

        console.log('[ChatStore] 开始流式消息，ID:', get().streamingMessageId);
      },

      // 追加流式内容（智能分割，避免在公式中间分割）
      appendStreamingContent: (rawContent: string) => {
        // 将原始内容添加到缓冲区
        set((state) => ({
          streamingBuffer: state.streamingBuffer + rawContent,
        }));

        // 智能分割：按句子边界，但避免在公式中间分割
        get().processBufferSmartly();
      },

      // 智能处理缓冲区（避免在公式中间分割）
      processBufferSmartly: () => {
        const state = get();
        const buffer = state.streamingBuffer;
        let processedLength = 0;
        let chunkStart = 0;

        // 状态标记
        let inInlineMath = false;  // 是否在 $...$ 中
        let inBlockMath = false;   // 是否在 $$...$$ 中

        for (let i = 0; i < buffer.length; i++) {
          const char = buffer[i];
          const nextChar = buffer[i + 1] || '';

          // 检测公式分隔符
          if (char === '$' && nextChar === '$' && !inInlineMath && !inBlockMath) {
            // 开始块级公式
            inBlockMath = true;
            i++; // 跳过下一个 $
            continue;
          } else if (char === '$' && nextChar === '$' && inBlockMath) {
            // 结束块级公式
            inBlockMath = false;
            i++; // 跳过下一个 $
            continue;
          } else if (char === '$' && !inBlockMath && !inInlineMath) {
            // 开始行内公式
            inInlineMath = true;
            continue;
          } else if (char === '$' && inInlineMath) {
            // 结束行内公式
            inInlineMath = false;
            continue;
          }

          // 只有在非公式状态下才检查句子结束符
          if (!inInlineMath && !inBlockMath) {
            // 中文标点直接作为句子结束符
            const isChineseEnd = /[。！？]/.test(char);

            // 英文标点 . ! ? 需要检查上下文
            const prevChar = buffer[i - 1] || '';
            const isEnglishPunctuation = char === '.' || char === '!' || char === '?';
            const prevCharIsDigit = /\d/.test(prevChar);
            const isValidSentenceEnd = isEnglishPunctuation && !prevCharIsDigit && (
              // 后面是空格、换行或结束
              nextChar === '' ||
              nextChar === ' ' ||
              nextChar === '\n' ||
              nextChar === '\t' ||
              /[。！？，,；:;"'"()”）\]】》】]/.test(nextChar)
            );

            const isSentenceEnd = isChineseEnd || isValidSentenceEnd;
            const isDoubleNewline = char === '\n' && nextChar === '\n';

            if (isSentenceEnd || isDoubleNewline) {
              // 找到一个完整的句子，可以分割
              const endIndex = isDoubleNewline ? i + 2 : i + 1;
              const chunk = buffer.slice(chunkStart, endIndex);

              // 预渲染这个块
              const renderedBlock = renderMarkdownStreaming(chunk, true);
              set((state) => ({
                typewriterQueue: [...state.typewriterQueue, renderedBlock],
              }));

              chunkStart = endIndex;
              processedLength = endIndex;
            }
          }
        }

        // 更新缓冲区，保留未处理的部分
        set((state) => ({
          streamingBuffer: state.streamingBuffer.slice(processedLength),
        }));

        // 如果有新块且打字机未运行，启动它
        const newState = get();
        if (newState.typewriterQueue.length > 0 && !newState.typewriterTimer) {
          get().startBlockTypewriter();
        }
      },

      // 启动块级打字机效果
      startBlockTypewriter: () => {
        const typeNextBlock = () => {
          const state = get();

          // 如果已停止流式或队列为空
          if (!state.isStreaming) {
            // 停止打字机，但继续处理剩余队列
            if (state.typewriterQueue.length > 0) {
              const block = state.typewriterQueue[0];
              set((prevState) => ({
                typewriterQueue: prevState.typewriterQueue.slice(1),
                messages: prevState.messages.map((msg, idx) =>
                  idx === prevState.streamingMessageId
                    ? { ...msg, content: msg.content + block }
                    : msg
                ),
                typewriterTimer: setTimeout(typeNextBlock, 10) as unknown as number,
              }));
            } else {
              set({ typewriterTimer: null });
            }
            return;
          }

          // 如果队列为空但还在流式中，等待
          if (state.typewriterQueue.length === 0) {
            set(() => ({
              typewriterTimer: setTimeout(typeNextBlock, 50) as unknown as number,
            }));
            return;
          }

          // 取出下一个渲染块
          const block = state.typewriterQueue[0];

          // 追加到消息内容
          set((prevState) => ({
            typewriterQueue: prevState.typewriterQueue.slice(1),
            messages: prevState.messages.map((msg, idx) =>
              idx === prevState.streamingMessageId
                ? { ...msg, content: msg.content + block }
                : msg
            ),
          }));

          // 继续下一个块
          set((prevState) => ({
            typewriterTimer: setTimeout(typeNextBlock, prevState.typewriterSpeed) as unknown as number,
          }));
        };

        // 启动块级打字机
        typeNextBlock();
      },

      // 停止打字机效果
      stopTypewriter: () => {
        const state = get();
        if (state.typewriterTimer) {
          clearTimeout(state.typewriterTimer);
          set({ typewriterTimer: null });
        }

        // 渲染并显示缓冲区中的剩余内容
        const newState = get();
        if (newState.streamingBuffer.length > 0 || newState.typewriterQueue.length > 0) {
          // 渲染缓冲区内容
          if (newState.streamingBuffer.length > 0) {
            const rendered = renderMarkdownStreaming(newState.streamingBuffer, false); // false = 完整渲染
            set((prevState) => ({
              messages: prevState.messages.map((msg, idx) =>
                idx === prevState.streamingMessageId
                  ? { ...msg, content: msg.content + rendered }
                  : msg
              ),
              streamingBuffer: '',
            }));
          }

          // 显示队列中的所有剩余块
          const currentState = get();
          if (currentState.typewriterQueue.length > 0) {
            const allBlocks = currentState.typewriterQueue.join('');
            set((prevState) => ({
              messages: prevState.messages.map((msg, idx) =>
                idx === prevState.streamingMessageId
                  ? { ...msg, content: msg.content + allBlocks }
                  : msg
              ),
              typewriterQueue: [],
            }));
          }
        }
      },

      // 完成流式生成
      completeStreamingMessage: () => {
        // 停止打字机效果
        get().stopTypewriter();

        const state = get();
        const streamingMsg = state.streamingMessageId !== null
          ? state.messages[state.streamingMessageId]
          : null;

        console.log('[ChatStore] 流式消息完成，当前消息内容:', {
          messageId: state.streamingMessageId,
          content: streamingMsg?.content,
          contentLength: streamingMsg?.content?.length,
          contentPreview: streamingMsg?.content?.substring(0, 200)
        });

        // 移除 isStreaming 标记
        set((prevState) => ({
          messages: prevState.messages.map((msg, idx) =>
            idx === prevState.streamingMessageId
              ? { ...msg, isStreaming: undefined }
              : msg
          ),
          isStreaming: false,
          streamingMessageId: null,
        }));

        console.log('[ChatStore] 流式消息完成');
      },

      // 处理流式错误
      handleStreamingError: (error: Error) => {
        console.error('[ChatStore] 流式错误:', error);

        // 停止打字机效果
        get().stopTypewriter();

        // 标记当前消息为错误状态
        const state = get();
        if (state.streamingMessageId !== null) {
          set((prevState) => ({
            messages: prevState.messages.map((msg, idx) =>
              idx === prevState.streamingMessageId
                ? { ...msg, isStreaming: undefined, content: msg.content + '\n\n[连接中断，请重新生成]' }
                : msg
            ),
            isStreaming: false,
            streamingMessageId: null,
          }));
        }
      },
    }),
    {
      name: 'aha-chat-storage', // localStorage key
      partialize: (state) =>
        // 只持久化必要的状态
        Object.fromEntries(
          Object.entries(state).filter(([key]) =>
            ['messages', 'currentSession'].includes(key)
          )
        ),
    }
  )
);

// 在 store 创建后立即清理历史消息
setTimeout(() => {
  const state = useChatStore.getState();
  if (state.messages.length > 0) {
    const hasDirtyData = state.messages.some(msg =>
      msg.role === 'assistant' && msg.content.includes('<a2ui_surface>')
    );

    if (hasDirtyData) {
      console.log('[ChatStore] 检测到历史消息包含 a2ui_surface 标签，开始清理');

      const cleanedMessages = state.messages.map(msg => {
        // 只清理包含 A2UI 标签的消息
        if (msg.role === 'assistant' && msg.content.includes('<a2ui_surface>')) {
          const cleanedContent = cleanMessageContent(msg.content);
          console.log('[ChatStore] 清理消息:', {
            originalLength: msg.content.length,
            cleanedLength: cleanedContent.length,
            hasA2UI: !!msg.a2uiMessages?.length
          });
          return {
            ...msg,
            content: cleanedContent
          };
        }
        return msg;
      });

      useChatStore.setState({ messages: cleanedMessages });
      console.log('[ChatStore] 已清理历史消息中的 a2ui_surface 标签');
    }
  }
}, 100);

/**
 * 便捷的选择器
 */
export const useMessages = () => useChatStore((state) => state.messages);
export const useCurrentSession = () => useChatStore((state) => state.currentSession);
export const useIsStreaming = () => useChatStore((state) => state.isStreaming);
export const useChatMode = () => useChatStore((state) => state.chatMode);
