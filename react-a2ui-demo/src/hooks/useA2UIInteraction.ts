/**
 * A2UI 交互处理 Hook
 * 拦截 A2UI 组件的 Action 事件，并反馈给大模型
 */

import { useCallback } from 'react';
import { Action } from '../types/a2ui.types';
import { ChatClient } from '../api/chatClient';
import { useChatStore, useChatMode } from '../stores/chatStore';

/**
 * A2UI 交互 Hook
 */
export function useA2UIInteraction(
  chatClient?: ChatClient,
  onStreamChunk?: (chunk: string) => void,
  onBeforeStream?: () => void,
  onStreamComplete?: () => void
) {
  const addMessage = useChatStore((state) => state.addMessage);
  const setStreaming = useChatStore((state) => state.setStreaming);
  const currentSession = useChatStore((state) => state.currentSession);
  const createSession = useChatStore((state) => state.createSession);
  const startStreamingMessage = useChatStore((state) => state.startStreamingMessage);
  const chatMode = useChatMode(); // 获取当前聊天模式

  // 调试日志
  console.log('[useA2UIInteraction] 初始化，chatClient:', chatClient, '有sendActionFeedback:', typeof chatClient?.sendActionFeedback);

  /**
   * 处理 A2UI Action 事件
   */
  const handleAction = useCallback(
    async (action: Action) => {
      console.log('[useA2UIInteraction] 收到 Action:', action);

      // 1. 构建反馈消息
      const actionLabel = action.name.replace(/_/g, ' ');
      const feedbackMsg = `用户选择了: ${actionLabel}`;

      // 2. 如果有上下文数据，添加到消息中
      let messageContent = feedbackMsg;
      if (action.context && Object.keys(action.context).length > 0) {
        const contextData = Object.entries(action.context)
          .map(([key, value]) => `${key}: ${JSON.stringify(value)}`)
          .join(', ');
        messageContent += ` (${contextData})`;
      }

      // 3. 添加用户消息到历史
      addMessage({
        role: 'user',
        content: messageContent,
        timestamp: Date.now(),
      });

      // 4. 如果没有 chatClient，显示提示
      if (!chatClient) {
        console.warn('[useA2UIInteraction] 没有提供 chatClient');
        addMessage({
          role: 'system',
          content: `操作已记录: ${action.name}`,
          timestamp: Date.now(),
        });
        return;
      }

      // 5. 确保有会话（如果没有则创建）
      let sessionId = currentSession?.sessionId;
      if (!sessionId) {
        await createSession();
        // 重新获取 session
        const newSession = useChatStore.getState().currentSession;
        sessionId = newSession?.sessionId;
      }

      // 6. 发送给后端，触发新的流式响应
      try {
        // 在发送请求前，重置状态（清空上一轮的数据）
        if (onBeforeStream) {
          onBeforeStream();
        }

        // 创建新的流式消息来接收响应
        startStreamingMessage();
        setStreaming(true);

        // 使用 chatClient 发送反馈（带会话ID）
        // ⚠️ 传递 onChunk 回调来处理流式响应
        if (chatClient.sendActionFeedback) {
          await chatClient.sendActionFeedback(
            action,
            sessionId!,
            // 传递处理流式响应的回调
            onStreamChunk || ((chunk: string) => {
              console.log('[useA2UIInteraction] 收到 Action 响应 chunk:', chunk.substring(0, 100));

              // 如果没有提供外部回调，至少记录数据
              if (!onStreamChunk) {
                console.warn('[useA2UIInteraction] 未提供 onStreamChunk 回调，响应数据将被丢弃');
              }
            }),
            chatMode // 传递聊天模式
          );
          console.log('[useA2UIInteraction] Action 已发送给后端');

          // 流式响应完成后，保存消息到历史并清理状态
          if (onStreamComplete) {
            onStreamComplete();
          }
        } else {
          // 降级：直接发送新消息
          console.warn('[useA2UIInteraction] chatClient 没有 sendActionFeedback 方法，使用降级模式');
          addMessage({
            role: 'assistant',
            content: `收到你的选择: ${actionLabel}`,
            timestamp: Date.now(),
          });
          setStreaming(false);
        }
      } catch (error) {
        console.error('[useA2UIInteraction] 发送 Action 失败:', error);

        addMessage({
          role: 'system',
          content: `操作已记录: ${action.name}`,
          timestamp: Date.now(),
        });

        setStreaming(false);
      }
    },
    [chatClient, currentSession, addMessage, setStreaming, createSession, startStreamingMessage, onBeforeStream, onStreamChunk, onStreamComplete, chatMode]
  );

  return {
    handleAction,
  };
}
