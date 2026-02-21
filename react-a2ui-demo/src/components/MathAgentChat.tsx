/**
 * MathAgentChat - 智能高数导师聊天组件
 * 集成流式解析、SSE 通信、A2UI 双向交互
 */

import React, { useState, useCallback, useRef, useEffect } from 'react';
import {
  MantineProvider,
  Paper,
  Text,
  Button,
  Group,
  Card,
  Box,
  TextInput,
  Badge
} from '@mantine/core';
import { A2UIMessage, Action as A2UIAction } from '../types/a2ui.types';
import { StreamingA2UIParser } from '../utils/streamingA2UIParser';
import { createChatClient } from '../api/chatClient';
import { useA2UIInteraction } from '../hooks/useA2UIInteraction';
import { useChatStore } from '../stores/chatStore';

/**
 * MathAgentChat 组件
 */
export function MathAgentChat() {
  // 初始化核心模块
  const parser = useRef(new StreamingA2UIParser());
  const chatClient = useRef(createChatClient('/api'));
  const {
    addMessage,
    messages,
    isStreaming,
    setStreaming,
    clearMessages,
    cleanMessages,
    chatMode,
    setChatMode,
    // 新的流式渲染方法
    startStreamingMessage,
    appendStreamingContent,
    completeStreamingMessage,
    handleStreamingError,
    currentSession,
    createSession,
  } = useChatStore();

  // 本地状态
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const inputRef = useRef<HTMLInputElement>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const a2uiMessagesRef = useRef<A2UIMessage[]>([]); // 追踪 A2UI 消息，避免闭包问题
  const lastProcessedTextLengthRef = useRef(0); // 追踪已处理的文本长度

  // 自动滚动到底部
  const scrollToBottom = useCallback(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, []);

  /**
   * 处理流式数据块
   */
  const handleStreamChunk = useCallback((chunk: string) => {
    console.log('[handleStreamChunk] === 开始处理新的 chunk ===');
    console.log('[handleStreamChunk] 接收到原始 chunk:', chunk.substring(0, 100));
    console.log('[handleStreamChunk] chunk 长度:', chunk.length);

    // 1. 解析 A2UI 消息
    const result = parser.current.processChunk(chunk);

    console.log('[handleStreamChunk] 解析结果:', {
      textDelta: result.textDelta,
      textDeltaLength: result.textDelta?.length,
      textDeltaPreview: result.textDelta?.substring(0, 100),
      a2uiCount: result.a2uiMessages.length,
      bufferContent: parser.current.getBuffer().substring(0, 100)
    });

    // 2. 更新 A2UI 消息（如果有）
    if (result.a2uiMessages.length > 0) {
      console.log('[handleStreamChunk] 更新 A2UI 消息，消息数:', result.a2uiMessages.length);
      a2uiMessagesRef.current = result.a2uiMessages; // 同步更新 ref
    }

    // 3. 追加增量文本
    if (result.textDelta && result.textDelta.length > 0) {
      console.log('[handleStreamChunk] 追加增量文本:', {
        deltaLength: result.textDelta.length,
        deltaContent: result.textDelta.substring(0, 50)
      });

      // 使用 store 的 appendStreamingContent 方法
      appendStreamingContent(result.textDelta);
    }

    // 4. 检测结束标记（但不立即处理，等待流真正结束）
    const isDone = chunk.includes('"done":true') || chunk.includes('"done": true') || chunk.includes('[DONE]');

    if (isDone) {
      console.log('[handleStreamChunk] 检测到完成标记，等待流结束');
    }
  }, [appendStreamingContent]); // 依赖 appendStreamingContent

  // 在 A2UI 操作前重置状态（清空上一轮的数据）
  const handleBeforeA2UIStream = useCallback(() => {
    console.log('[MathAgentChat] A2UI 操作前重置状态');
    a2uiMessagesRef.current = [];
    lastProcessedTextLengthRef.current = 0;
    parser.current.reset();
  }, []); // 空依赖数组，这些 ref 和 setter 都是稳定的

  // A2UI 流式响应完成后，保存消息到历史并清理状态
  const handleA2UIStreamComplete = useCallback(() => {
    console.log('[MathAgentChat] A2UI 流式完成，准备保存');

    // 1. 从 store 中获取已渲染的内容和消息ID
    const state = useChatStore.getState();
    const messageId = state.streamingMessageId; // 保存消息ID，因为 completeStreamingMessage 会清空它
    const streamingMessage = messageId !== null
      ? state.messages[messageId]
      : null;

    // 2. 获取已渲染的 HTML 内容并清理 A2UI 标签
    const renderedContent = streamingMessage?.content || '';
    const cleanedText = cleanMessageContent(renderedContent);
    const finalA2uiMessages = a2uiMessagesRef.current;

    console.log('[MathAgentChat] A2UI 流式完成，数据检查', {
      messageId,
      hasStreamingMessage: !!streamingMessage,
      renderedContentLength: renderedContent.length,
      cleanedTextLength: cleanedText?.length || 0,
      a2uiCount: finalA2uiMessages.length,
      hasText: !!cleanedText,
      hasA2UI: finalA2uiMessages.length > 0,
      finalA2uiMessages: finalA2uiMessages, // 实际输出数组内容
    });

    // 3. 完成流式消息（移除 isStreaming 标记，会清空 streamingMessageId）
    completeStreamingMessage();

    // 4. 附加 A2UI 数据到消息（使用之前保存的 messageId）
    if (finalA2uiMessages.length > 0 && messageId !== null) {
      useChatStore.setState((prevState) => ({
        messages: prevState.messages.map((msg, idx) =>
          idx === messageId
            ? { ...msg, a2uiMessages: finalA2uiMessages }
            : msg
        ),
      }));
      console.log('[MathAgentChat] 已将 A2UI 数据附加到消息，messageId:', messageId);
    }

    // 5. 清空流式显示状态
    a2uiMessagesRef.current = [];
    setStreaming(false);
    setIsLoading(false);

    console.log('[MathAgentChat] A2UI: 流式状态已清理');
  }, [completeStreamingMessage, setStreaming]); // 依赖 completeStreamingMessage 和 setStreaming

  // 初始化 A2UI 交互处理（传入流式处理回调、重置回调和完成回调）
  const { handleAction: handleA2UIAction } = useA2UIInteraction(
    chatClient.current,
    handleStreamChunk,
    handleBeforeA2UIStream,
    handleA2UIStreamComplete
  );

  // 组件挂载时清理历史消息中的 a2ui_surface 标签
  useEffect(() => {
    const hasDirtyData = messages.some(msg =>
      msg.role === 'assistant' && msg.content.includes('<a2ui_surface>')
    );

    if (hasDirtyData) {
      cleanMessages();
      console.log('[MathAgentChat] 已清理历史消息中的 a2ui_surface 标签');
    }
  }, []); // 只在组件挂载时执行一次

  // 监听消息变化，自动滚动
  useEffect(() => {
    scrollToBottom();
  }, [messages, isStreaming, scrollToBottom]);

  /**
   * 发送消息
   */
  const handleSend = useCallback(async () => {
    if (!input.trim() || isLoading) {
      return;
    }

    const userMessage = input.trim();

    // 1. 添加用户消息
    addMessage({
      role: 'user',
      content: userMessage,
      timestamp: Date.now(),
    });

    // 2. 清空输入和重置状态
    setInput('');
    a2uiMessagesRef.current = []; // 重置 ref
    lastProcessedTextLengthRef.current = 0; // 重置长度追踪
    setIsLoading(true);

    // 3. 重置解析器
    parser.current.reset();

    // 4. 开始流式消息（创建空消息）
    startStreamingMessage();

    // 5. 确保有会话（用于多轮对话）
    let sessionId = currentSession?.sessionId;
    if (!sessionId) {
      console.log('[MathAgentChat] 没有会话，创建新会话...');
      await createSession();
      sessionId = useChatStore.getState().currentSession?.sessionId;
      console.log('[MathAgentChat] 新会话创建完成，sessionId:', sessionId);
    } else {
      console.log('[MathAgentChat] 使用现有会话，sessionId:', sessionId);
    }

    try {
      console.log('[MathAgentChat] 开始流式请求，用户消息:', userMessage);
      console.log('[MathAgentChat] 请求参数:', {
        use_rag: true,
        enable_router: true,
        mode: chatMode,
        session_id: sessionId
      });

      // 6. 发起流式请求
      await chatClient.current.streamChat(
        userMessage,
        handleStreamChunk,
        {
          use_rag: true,
          enable_router: true,
          mode: chatMode, // 传递模式参数
          session_id: sessionId, // 传递会话 ID，启用多轮对话
        }
      );

      console.log('[MathAgentChat] 流式请求完成');

      // 6. 保存 streamingMessageId（在 completeStreamingMessage 清空它之前）
      const state = useChatStore.getState();
      const messageId = state.streamingMessageId;

      // 7. 完成流式消息（这会清空 streamingMessageId）
      completeStreamingMessage();

      // 8. 处理 A2UI 消息（如果有）- 使用之前保存的 messageId
      const finalA2uiMessages = a2uiMessagesRef.current;
      if (finalA2uiMessages.length > 0 && messageId !== null) {
        useChatStore.setState((prevState) => ({
          messages: prevState.messages.map((msg, idx) =>
            idx === messageId
              ? { ...msg, a2uiMessages: finalA2uiMessages }
              : msg
          ),
        }));
        console.log('[MathAgentChat] 已将 A2UI 数据附加到消息，messageId:', messageId);
      }

      setIsLoading(false);

      // 9. 清理临时 A2UI 状态
      a2uiMessagesRef.current = [];

    } catch (error) {
      console.error('[MathAgentChat] 发送消息失败:', error);

      // 使用新的错误处理方法
      handleStreamingError(error instanceof Error ? error : new Error(String(error)));

      // 检查是否是会话不存在的错误
      if (error instanceof Error && error.message.includes('会话不存在')) {
        console.warn('[MathAgentChat] 会话不存在，清除旧会话并创建新会话');
        // 清除旧会话
        useChatStore.setState({ currentSession: null });
        // 显示提示信息
        addMessage({
          role: 'assistant',
          content: '会话已过期，已自动创建新会话。请重新发送消息。',
          timestamp: Date.now(),
        });
        setIsLoading(false);
        a2uiMessagesRef.current = [];
        lastProcessedTextLengthRef.current = 0;
        return;
      }

      // 获取错误信息
      let errorMessage = '抱歉，我遇到了一些问题，请稍后再试。';

      if (error instanceof Error) {
        if (error.message.includes('Failed to fetch') || error.message.includes('NetworkError')) {
          errorMessage = '网络连接失败，请检查网络设置。';
        } else if (error.message.includes('timeout')) {
          errorMessage = '请求超时，请稍后再试。';
        } else if (error.message.includes('404')) {
          errorMessage = '服务接口未找到，请联系管理员。';
        } else if (error.message.includes('429')) {
          errorMessage = '请求过于频繁，请稍后再试。';
        } else if (error.message.includes('500') || error.message.includes('502') || error.message.includes('503')) {
          errorMessage = '服务暂时不可用，请稍后再试。';
        }
      }

      // 将错误作为 AI 消息显示
      addMessage({
        role: 'assistant',
        content: errorMessage,
        timestamp: Date.now(),
      });

      setIsLoading(false);
      a2uiMessagesRef.current = []; // 重置 ref
      lastProcessedTextLengthRef.current = 0; // 重置长度追踪
    }
  }, [input, isLoading, addMessage, startStreamingMessage, completeStreamingMessage, handleStreamingError, handleStreamChunk, chatMode, currentSession, createSession]);

  /**
   * 处理 A2UI Action
   */
  const handleAction = useCallback(
    async (action: A2UIAction) => {
      await handleA2UIAction(action);
    },
    [handleA2UIAction]
  );

  /**
   * 创建新会话
   */
  const handleNewChat = useCallback(async () => {
    try {
      // 清空当前对话历史
      clearMessages();

      // 清空 A2UI 界面
      a2uiMessagesRef.current = [];

      // 可选：调用后端创建新会话
      // const sessionId = await chatClient.current.createSession();
      console.log('[MathAgentChat] 对话已清理');
    } catch (error) {
      console.error('[MathAgentChat] 清理对话失败:', error);
    }
  }, [clearMessages]);

  return (
    <MantineProvider>
      <div style={{
        height: '100vh',
        width: '100vw',
        display: 'flex',
        flexDirection: 'column',
        backgroundColor: '#f8fafc',
        overflow: 'hidden',
        position: 'fixed',
        top: 0,
        left: 0,
        right: 0,
        bottom: 0,
      }}>
        {/* 极简标题栏 */}
        <div style={{
          padding: '16px 24px',
          backgroundColor: '#fff',
          borderBottom: '1px solid #e5e7eb',
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          flexShrink: 0,
        }}>
          <Text size="lg" fw={500}>高数导师</Text>

          <Group gap="sm">
            {/* 模式切换开关 */}
            <div style={{
              display: 'flex',
              alignItems: 'center',
              gap: '4px',
              background: '#f1f3f5',
              borderRadius: '8px',
              padding: '4px',
            }}>
              <Button
                variant={chatMode === 'quick' ? 'filled' : 'subtle'}
                size="xs"
                onClick={() => setChatMode('quick')}
                styles={() => ({
                  root: {
                    fontWeight: 500,
                  },
                })}
              >
                速通
              </Button>
              <Button
                variant={chatMode === 'deep' ? 'filled' : 'subtle'}
                size="xs"
                onClick={() => setChatMode('deep')}
                styles={() => ({
                  root: {
                    fontWeight: 500,
                  },
                })}
              >
                深度
              </Button>
            </div>

            <Button
              variant="subtle"
              size="sm"
              onClick={handleNewChat}
            >
              新对话
            </Button>
          </Group>
        </div>

        {/* 对话区域 - 仅此区域可滚动 */}
        <div style={{
          flex: 1,
          overflow: 'hidden',
          minHeight: 0,
          position: 'relative',
        }}>
          <div style={{
            position: 'absolute',
            top: 0,
            left: 0,
            right: 0,
            bottom: 0,
            overflowY: 'auto',
            overflowX: 'hidden',
            padding: '16px',
            display: 'flex',
            flexDirection: 'column',
            gap: '16px'
          }}>
            {messages.length === 0 && (
              <Text c="dimmed" ta="center" mt="xl" size="sm">
                开始提问吧
              </Text>
            )}

            {messages.map((msg, index) => (
              <MessageBubble key={`${msg.role}-${msg.timestamp}-${index}`} message={msg} onAction={handleAction} />
            ))}

            <div ref={messagesEndRef} />
          </div>
        </div>

        {/* 极简输入区 - 条形输入栏 */}
        <Box style={{
          padding: '12px 20px 20px',
          backgroundColor: '#fff',
          flexShrink: 0,
        }}>
          <div
            style={{
              display: 'flex',
              alignItems: 'center',
              gap: '8px',
              padding: '8px 12px',
              backgroundColor: '#f5f5f5',
              borderRadius: '24px',
              border: '1px solid #e0e0e0',
              cursor: 'text',
            }}
            onClick={(e) => {
              if (e.currentTarget === e.target) {
                inputRef.current?.focus();
              }
            }}
          >
            <TextInput
              placeholder=""
              value={input}
              onChange={(e) => setInput(e.currentTarget.value)}
              onKeyDown={(e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                  e.preventDefault();
                  handleSend();
                }
              }}
              disabled={isLoading}
              ref={inputRef as any}
              styles={{
                input: {
                  border: 'none',
                  backgroundColor: 'transparent',
                  fontSize: '15px',
                  padding: '8px 0',
                  cursor: 'text',
                  outline: 'none',
                  boxShadow: 'none',
                  WebkitAppearance: 'none',
                  width: '100%',
                  display: 'block',
                  '&:focus': {
                    border: 'none',
                    backgroundColor: 'transparent',
                    outline: 'none',
                    boxShadow: 'none',
                  },
                  '&::placeholder': {
                    color: '#9ca3af',
                  },
                },
                root: {
                  border: 'none',
                  backgroundColor: 'transparent',
                  cursor: 'text',
                  flex: 1,
                  minWidth: 0,
                  display: 'block',
                },
                wrapper: {
                  width: '100%',
                  display: 'block',
                },
              }}
            />
            <Button
              onClick={handleSend}
              disabled={!input.trim() || isLoading}
              size="sm"
              radius="xl"
              variant="filled"
              styles={{
                root: {
                  background: isLoading
                    ? '#ef4444'
                    : 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
                  color: '#fff',
                  minWidth: '36px',
                  width: '36px',
                  height: '36px',
                  padding: 0,
                  flexShrink: 0,
                  borderRadius: '18px',
                  '&:hover:not(:disabled)': {
                    opacity: 0.9,
                    transform: 'scale(1.05)',
                  },
                  '&:disabled': {
                    opacity: 0.4,
                    cursor: 'not-allowed',
                    background: '#d1d5db',
                  },
                },
              }}
            >
              {isLoading ? '■' : '→'}
            </Button>
          </div>
        </Box>
      </div>
    </MantineProvider>
  );
}

/**
 * 清理消息内容，移除 <a2ui_surface> 标签及其内部内容
 */
function cleanMessageContent(content: string): string {
  if (!content) return '';

  // 找到第一个 <a2ui_surface> 标签的位置，移除它及之后的所有内容
  const tagIndex = content.indexOf('<a2ui_surface>');
  const cleaned = tagIndex >= 0 ? content.substring(0, tagIndex).trim() : content.trim();

  // 如果清理后有变化，打印调试信息
  if (cleaned !== content) {
    console.log('[cleanMessageContent] 清理前长度:', content.length, '清理后长度:', cleaned.length);
  }

  return cleaned;
}

/**
 * 消息气泡组件 - 带 AI 和用户头像
 */
interface MessageProps {
  message: {
    role: 'user' | 'assistant' | 'system';
    content: string;
    timestamp?: number;
    a2uiMessages?: A2UIMessage[];
    isStreaming?: boolean;
  };
  onAction?: (action: A2UIAction) => void;
}

function MessageBubble({ message, onAction }: MessageProps) {
  const isAI = message.role === 'assistant';
  const isUser = message.role === 'user';
  const isStreaming = message.isStreaming === true;

  if (message.role === 'system') {
    return (
      <Box style={{
        display: 'flex',
        justifyContent: 'center',
        padding: '4px 0',
      }}>
        <Text size="xs" c="orange">
          {message.content}
        </Text>
      </Box>
    );
  }

  // AI 消息：左侧布局
  if (isAI) {
    const cleanContent = isStreaming ? message.content : cleanMessageContent(message.content);
    const hasA2UI = message.a2uiMessages && message.a2uiMessages.length > 0;

    console.log('[MessageBubble] ===== AI 消息渲染开始 =====');
    console.log('[MessageBubble] 原始 content:', message.content);
    console.log('[MessageBubble] isStreaming:', isStreaming);
    console.log('[MessageBubble] content 类型:', typeof message.content);
    console.log('[MessageBubble] content 长度:', message.content?.length);
    console.log('[MessageBubble] 清理后的 content:', cleanContent);
    console.log('[MessageBubble] cleanContent 长度:', cleanContent?.length);
    console.log('[MessageBubble] cleanContent 是否为空字符串:', cleanContent === '');
    console.log('[MessageBubble] cleanContent truthy:', !!cleanContent);
    console.log('[MessageBubble] hasA2UI:', hasA2UI);
    console.log('[MessageBubble] a2uiMessages:', message.a2uiMessages);

    // 流式消息：显示占位符或内容
    if (isStreaming) {
      console.log('[MessageBubble] 流式消息渲染');
      return (
        <div style={{
          display: 'flex',
          gap: '12px',
          alignItems: 'flex-start',
          justifyContent: 'flex-start',
          width: '100%',
        }}>
          <AIAvatar isStreaming />
          <div style={{
            backgroundColor: '#fff',
            color: '#1f2937',
            padding: '12px',
            borderRadius: '12px',
            maxWidth: '70%',
            wordBreak: 'break-word',
            border: '1px solid #e5e7eb',
            boxShadow: '0 1px 2px rgba(0,0,0,0.05)',
            borderTopLeftRadius: '4px',
            marginTop: '10px',
          }}>
            {/* 流式内容（已经是预渲染的 HTML） */}
            {cleanContent ? (
              <div
                dangerouslySetInnerHTML={{ __html: cleanContent }}
                style={{
                  lineHeight: 1.4,
                  marginBottom: hasA2UI ? '12px' : '0',
                }}
              />
            ) : (
              <Text size="sm" c="dimmed" style={{ fontStyle: 'italic' }}>
                正在思考...
              </Text>
            )}
            {/* 流式光标 */}
            {isStreaming && (
              <span style={{ animation: 'blink 1s infinite', marginLeft: '2px' }}>▊</span>
            )}
            {/* A2UI 组件 */}
            {hasA2UI && onAction && (
              <A2UISurface messages={message.a2uiMessages!} onAction={onAction} />
            )}
          </div>
        </div>
      );
    }

    // 非流式消息：显示完整内容
    // 如果既没有文字也没有 A2UI，显示降级提示
    const hasTextContent = cleanContent && cleanContent.trim().length > 0;
    if (!hasTextContent && !hasA2UI) {
      console.warn('[MessageBubble] 消息无内容，显示降级提示', {
        originalContent: message.content,
        cleanContent,
        hasA2UI,
        a2uiMessages: message.a2uiMessages
      });

      // 显示降级提示而不是返回 null
      return (
        <div style={{
          display: 'flex',
          gap: '12px',
          alignItems: 'flex-start',
          justifyContent: 'flex-start',
          width: '100%',
        }}>
          <Paper
            p="md"
            radius="md"
            style={{
              backgroundColor: '#f8f9fa',
              maxWidth: '70%',
              border: '1px dashed #dee2e6',
            }}
          >
            <Text size="sm" c="dimmed" style={{ fontStyle: 'italic' }}>
              [消息内容为空]
            </Text>
          </Paper>
        </div>
      );
    }

    console.log('[MessageBubble] 消息有内容，开始渲染');
    console.log('[MessageBubble] cleanContent 详情:', {
      length: cleanContent.length,
      preview: cleanContent.substring(0, 200),
      hasTextContent,
      hasA2UI
    });

    // 检测内容是否是预渲染的 HTML
    const isRenderedHTML = (
      cleanContent.includes('<p>') ||
      cleanContent.includes('<span') ||
      cleanContent.includes('<div') ||
      cleanContent.includes('class="katex"') ||
      cleanContent.includes("class='katex'") ||
      cleanContent.includes('class="mord"') ||
      cleanContent.includes("class='mord'") ||
      cleanContent.includes('<ol>') ||
      cleanContent.includes('<ul>') ||
      cleanContent.includes('<li>') ||
      cleanContent.includes('<strong>') ||
      cleanContent.includes('<em>') ||
      cleanContent.includes('<h1>') ||
      cleanContent.includes('<h2>') ||
      cleanContent.includes('<h3>') ||
      cleanContent.includes('<code>') ||
      cleanContent.includes('<pre>') ||
      cleanContent.includes('<blockquote>') ||
      cleanContent.includes('<br>') ||
      cleanContent.includes('<hr')
    );

    console.log('[MessageBubble] isRenderedHTML:', isRenderedHTML);

    return (
      <div style={{
        display: 'flex',
        gap: '12px',
        alignItems: 'flex-start',
        justifyContent: 'flex-start',
        width: '100%',
      }}>
        <AIAvatar />
        <div style={{
          backgroundColor: '#fff',
          color: '#1f2937',
          padding: '12px',
          borderRadius: '12px',
          maxWidth: '70%',
          wordBreak: 'break-word',
          border: '1px solid #e5e7eb',
          boxShadow: '0 1px 2px rgba(0,0,0,0.05)',
          borderTopLeftRadius: '4px',
          marginTop: '10px',
        }}>
          {/* 文字内容 */}
          {hasTextContent && (
            isRenderedHTML ? (
              // 预渲染的 HTML（流式输出保存的结果）
              <div
                dangerouslySetInnerHTML={{ __html: cleanContent }}
                style={{
                  lineHeight: 1.4,
                  marginBottom: hasA2UI ? '12px' : '0',
                }}
              />
            ) : (
              // 普通纯文本
              <Text size="sm" style={{ lineHeight: 1.4, marginBottom: hasA2UI ? '12px' : '0' }}>
                {cleanContent}
              </Text>
            )
          )}
          {/* A2UI 组件 */}
          {hasA2UI && onAction && (
            <A2UISurface messages={message.a2uiMessages!} onAction={onAction} />
          )}
        </div>
      </div>
    );
  }

  // 用户消息：右侧布局，头像在最右边
  if (isUser) {
    return (
      <div style={{
        display: 'flex',
        gap: '12px',
        alignItems: 'flex-start',
        justifyContent: 'flex-end',
        width: '100%',
        alignSelf: 'flex-end',
      }}>
        <div style={{
          width: '36px',
          height: '36px',
          borderRadius: '50%',
          backgroundColor: '#4a5568',
          color: '#fff',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          fontSize: '12px',
          fontWeight: 500,
          flexShrink: 0,
          order: 2,
        }}>
          用户
        </div>

        <div style={{
          backgroundColor: '#667eea',
          color: '#fff',
          padding: '6px 10px',
          borderRadius: '12px',
          maxWidth: '70%',
          wordBreak: 'break-word',
          boxShadow: '0 1px 2px rgba(0,0,0,0.05)',
          borderTopRightRadius: '4px',
          order: 1,
          marginTop: '10px',
        }}>
          <Text size="sm" style={{ lineHeight: 1.4, margin: 0 }}>
            {message.content}
          </Text>
        </div>
      </div>
    );
  }

  return null;
}

/**
 * AI 头像组件 - 科技感设计
 */
function AIAvatar({ isStreaming }: { isStreaming?: boolean }) {
  return (
    <Box style={{
      position: 'relative',
      width: '36px',
      height: '36px',
      borderRadius: '50%',
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'center',
      flexShrink: 0,
    }}>
      {/* 核心 - 六边形 */}
      <Box style={{
        position: 'absolute',
        width: '14px',
        height: '14px',
        background: 'rgba(255, 255, 255, 0.9)',
        clipPath: 'polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%)',
        animation: isStreaming ? 'pulse-streaming 1s ease-in-out infinite' : 'pulse 2s ease-in-out infinite',
      }} />

      {/* 外环 1 */}
      <Box style={{
        position: 'absolute',
        width: '22px',
        height: '22px',
        border: '2px solid rgba(255, 255, 255, 0.6)',
        borderRadius: '50%',
        animation: 'spin 8s linear infinite',
      }} />

      {/* 外环 2 */}
      <Box style={{
        position: 'absolute',
        width: '28px',
        height: '28px',
        border: '1px dashed rgba(255, 255, 255, 0.4)',
        borderRadius: '50%',
        animation: 'spin-reverse 12s linear infinite',
      }} />

      <style>{`
        @keyframes pulse {
          0%, 100% { transform: scale(1); opacity: 0.9; }
          50% { transform: scale(1.1); opacity: 1; }
        }
        @keyframes pulse-streaming {
          0%, 100% { transform: scale(1); opacity: 0.9; }
          50% { transform: scale(1.15); opacity: 1; }
        }
        @keyframes blink {
          0%, 50% { opacity: 1; }
          51%, 100% { opacity: 0; }
        }
        @keyframes spin {
          from { transform: rotate(0deg); }
          to { transform: rotate(360deg); }
        }
        @keyframes spin-reverse {
          from { transform: rotate(360deg); }
          to { transform: rotate(0deg); }
        }
      `}</style>
    </Box>
  );
}

/**
 * A2UI Surface 渲染组件（从 MathA2UIChat 提取）
 * 这是从之前的组件中提取的，用于渲染 A2UI 消息
 */

/**
 * 组件渲染器 - 将 A2UI 组件定义转换为 React 元素
 */
function ComponentRenderer({
  componentId,
  components,
  onAction
}: {
  componentId: string;
  components: Record<string, any>;
  onAction: (action: A2UIAction) => void;
}): React.ReactNode {
  const component = components[componentId];

  console.log('[ComponentRenderer] 渲染组件:', componentId, component);

  if (!component) {
    console.log('[ComponentRenderer] 未找到组件:', componentId);
    return <Text c="red">未找到组件: {componentId}</Text>;
  }

  const compDef = component.component;
  console.log('[ComponentRenderer] 组件定义:', compDef);

  // 渲染 Card 组件
  if (compDef.Card) {
    const { padding = 'md', children = [] } = compDef.Card;
    console.log('[ComponentRenderer] 渲染Card，children数量:', children.length);

    return (
      <Card
        padding={padding}
        withBorder={true}
        shadow="xs"
        bg="white"
        style={{ border: '1px solid #d1d5db' }}
      >
        {children.map((childId: string) => (
          <ComponentRenderer
            key={childId}
            componentId={childId}
            components={components}
            onAction={onAction}
          />
        ))}
      </Card>
    );
  }

  // 渲染 Text 组件
  if (compDef.Text) {
    const { text, usageHint } = compDef.Text;
    const content = text?.literalString || '';

    if (usageHint === 'h4') {
      return <Text size="lg" fw={500}>{content}</Text>;
    }
    return <Text>{content}</Text>;
  }

  // 渲染 Group 组件
  if (compDef.Group) {
    const { mt = 'sm', children = [] } = compDef.Group;
    return (
      <Group mt={mt}>
        {children.map((childId: string) => (
          <ComponentRenderer
            key={childId}
            componentId={childId}
            components={components}
            onAction={onAction}
          />
        ))}
      </Group>
    );
  }

  // 渲染 Button 组件
  if (compDef.Button) {
    const { label, child, variant = 'filled', action } = compDef.Button;
    console.log('[ComponentRenderer] 渲染Button，variant:', variant, 'label:', label);

    // 根据 variant 设置样式
    const buttonStyle = variant === 'light'
      ? { backgroundColor: '#e3f2fd', color: '#fff' }
      : {};

    return (
      <Button
        variant={variant}
        onClick={() => action && onAction(action)}
        styles={{ root: buttonStyle }}
      >
        {label || (child ? (
          <ComponentRenderer
            componentId={child}
            components={components}
            onAction={onAction}
          />
        ) : 'Button')}
      </Button>
    );
  }

  // 渲染 Code 组件
  if (compDef.Code) {
    const { child } = compDef.Code;
    if (child) {
      return (
        <Box component="code" bg="gray.0" p="xs" style={{ fontFamily: 'monospace' }}>
          <ComponentRenderer
            componentId={child}
            components={components}
            onAction={onAction}
          />
        </Box>
      );
    }
    if (compDef.Code.text?.literalString) {
      return <Box component="code" bg="gray.0" p="xs"><Text style={{ fontFamily: 'monospace' }}>{compDef.Code.text.literalString}</Text></Box>;
    }
    return <Box component="code" bg="gray.0" p="xs"> </Box>;
  }

  // 渲染 Badge 组件
  if (compDef.Badge) {
    const { color = 'blue', child } = compDef.Badge;
    if (child) {
      return (
        <Badge color={color}>
          <ComponentRenderer
            componentId={child}
            components={components}
            onAction={onAction}
          />
        </Badge>
      );
    }
    if (compDef.Badge.text?.literalString) {
      return <Badge color={color}>{compDef.Badge.text.literalString}</Badge>;
    }
    return <Badge color={color} />;
  }

  // 渲染 Box 组件
  if (compDef.Box) {
    const { children = [], style } = compDef.Box;
    return (
      <Box style={style}>
        {children.map((childId: string) => (
          <ComponentRenderer
            key={childId}
            componentId={childId}
            components={components}
            onAction={onAction}
          />
        ))}
      </Box>
    );
  }

  // 渲染 NumberInput 组件
  if (compDef.NumberInput) {
    const { placeholder, value, onChange } = compDef.NumberInput;
    return (
      <TextInput
        type="number"
        placeholder={placeholder}
        value={value}
        onChange={(e) => {
          if (onChange?.name) {
            onAction({ name: onChange.name, value: e.currentTarget.value });
          }
        }}
      />
    );
  }

  // 渲染 Paper 组件
  if (compDef.Paper) {
    const { p, children = [], withBorder = true, shadow } = compDef.Paper;
    return (
      <Paper p={p} withBorder={withBorder} shadow={shadow}>
        {children.map((childId: string) => (
          <ComponentRenderer
            key={childId}
            componentId={childId}
            components={components}
            onAction={onAction}
          />
        ))}
      </Paper>
    );
  }

  return <Text c="red">未知组件类型: {Object.keys(compDef)[0]}</Text>;
}

/**
 * A2UI Surface 组件 - 渲染交互界面
 */
function A2UISurface({
  messages,
  onAction
}: {
  messages: A2UIMessage[];
  onAction: (action: A2UIAction) => void;
}) {
  console.log('[A2UISurface] 开始渲染，消息数量:', messages.length, '消息内容:', messages);

  // 构建组件映射表
  const componentsMap: Record<string, any> = {};
  messages.forEach((msg) => {
    if ('surfaceUpdate' in msg) {
      msg.surfaceUpdate.components.forEach((comp) => {
        componentsMap[comp.id] = comp;
      });
    }
  });

  console.log('[A2UISurface] 组件映射:', componentsMap);
  console.log('[A2UISurface] 组件映射keys:', Object.keys(componentsMap));

  // 找到根组件
  const rootId = messages
    .filter((m) => 'beginRendering' in m)
    .map((m) => (m as any).beginRendering?.root)
    .pop() || 'root';

  console.log('[A2UISurface] 根组件 ID:', rootId);

  if (Object.keys(componentsMap).length === 0) {
    console.log('[A2UISurface] 没有找到组件');
    return null;
  }

  console.log('[A2UISurface] 准备渲染组件，rootId:', rootId);
  return (
    <div style={{
      position: 'relative',
      zIndex: 1,
      pointerEvents: 'auto',
    }}>
      <ComponentRenderer
        componentId={rootId}
        components={componentsMap}
        onAction={onAction}
      />
    </div>
  );
}

