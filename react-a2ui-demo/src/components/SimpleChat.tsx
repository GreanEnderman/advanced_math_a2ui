/**
 * SimpleChat - 简约对话界面
 * 参考 production-frontend 的设计风格
 */

import { useState, useCallback, useRef, useEffect } from 'react';
import {
  MantineProvider,
  Box,
  Text,
  TextInput,
  Button
} from '@mantine/core';
import { useChatStore } from '../stores/chatStore';

interface Message {
  role: 'user' | 'assistant' | 'system';
  content: string;
  timestamp?: number;
}

export function SimpleChat() {
  const { messages, addMessage, isStreaming, setStreaming, clearMessages } = useChatStore();
  const [input, setInput] = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  // 自动滚动到底部
  const scrollToBottom = useCallback(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, []);

  // 监听消息变化，自动滚动
  useEffect(() => {
    scrollToBottom();
  }, [messages, isStreaming, scrollToBottom]);

  // 发送消息
  const handleSend = useCallback(async () => {
    if (!input.trim() || isStreaming) {
      return;
    }

    const userMessage = input.trim();

    // 添加用户消息
    addMessage({
      role: 'user',
      content: userMessage,
      timestamp: Date.now(),
    });

    setInput('');

    // TODO: 调用后端 API
    // 这里暂时模拟流式响应
    setTimeout(() => {
      setStreaming(true);
      // 模拟流式文本
      addMessage({
        role: 'assistant',
        content: '这是助手的回复内容...',
        timestamp: Date.now(),
      });
      setStreaming(false);
    }, 500);
  }, [input, isStreaming, addMessage, setStreaming]);

  // 新对话
  const handleNewChat = useCallback(() => {
    clearMessages();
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
        {/* 顶部标题栏 - 固定不滚动 */}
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
          <Button
            variant="subtle"
            size="sm"
            onClick={handleNewChat}
          >
            新对话
          </Button>
        </div>

        {/* 消息列表区域 - 仅此区域可滚动 */}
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
              <MessageBubble key={index} message={msg} />
            ))}

            {/* 流式消息占位 */}
            {isStreaming && (
              <Box style={{ display: 'flex', gap: '12px', alignItems: 'flex-start' }}>
                <AIAvatar isStreaming />
                <Box style={{
                  backgroundColor: '#fff',
                  border: '1px solid #e5e7eb',
                  borderRadius: '12px',
                  padding: '6px 10px',
                  maxWidth: '70%',
                  boxShadow: '0 1px 2px rgba(0,0,0,0.05)',
                  marginTop: '10px',
                }}>
                  <Text size="sm" c="dimmed">正在思考...</Text>
                </Box>
              </Box>
            )}

            <div ref={messagesEndRef} />
          </div>
        </div>

        {/* 输入区域 - 条形输入栏 */}
        <div style={{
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
              disabled={isStreaming}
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
              disabled={!input.trim() || isStreaming}
              size="sm"
              radius="xl"
              variant="filled"
              styles={{
                root: {
                  background: isStreaming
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
              {isStreaming ? '■' : '→'}
            </Button>
          </div>
        </div>
      </div>
    </MantineProvider>
  );
}

/**
 * 消息气泡组件
 */
function MessageBubble({ message }: { message: Message }) {
  const isAI = message.role === 'assistant';
  const isUser = message.role === 'user';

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
          padding: '6px 10px',
          borderRadius: '12px',
          maxWidth: '70%',
          wordBreak: 'break-word',
          border: '1px solid #e5e7eb',
          boxShadow: '0 1px 2px rgba(0,0,0,0.05)',
          borderTopLeftRadius: '4px',
          marginTop: '10px',
        }}>
          <Text size="sm" style={{ lineHeight: 1.4, margin: 0 }}>
            {message.content}
          </Text>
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
