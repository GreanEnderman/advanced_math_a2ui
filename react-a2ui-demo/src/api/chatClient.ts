/**
 * 聊天 API 客户端
 * 封装与后端 RAG 系统的通信
 */

import { A2UIMessage, Action } from '../types/a2ui.types';

/**
 * 聊天选项
 */
export interface ChatOptions {
  use_rag?: boolean;
  use_hybrid_search?: boolean;
  mode?: 'quick' | 'deep';
  include_exercises?: boolean;
  include_answers?: boolean;
  enable_router?: boolean;
  routing_debug?: boolean;
  session_id?: string;
}

/**
 * 流式回调
 */
export type StreamCallback = (chunk: string) => void;

/**
 * 聊天客户端接口
 */
export interface ChatClient {
  /**
   * 发送单条消息（非流式）
   */
  sendMessage(message: string, options?: ChatOptions): Promise<Response>;

  /**
   * 发起流式对话
   */
  streamChat(
    prompt: string,
    onChunk: StreamCallback,
    options?: ChatOptions
  ): Promise<void>;

  /**
   * 发送 Action 反馈给后端
   *
   * ⚠️ 重要：接受可选的 onChunk 回调，用于处理流式响应
   * 如果不提供 onChunk，响应数据将被丢弃！
   */
  sendActionFeedback(
    action: Action,
    sessionId: string,
    onChunk?: StreamCallback
  ): Promise<void>;

  /**
   * 创建新会话
   */
  createSession(): Promise<string>;

  /**
   * 关闭会话
   */
  closeSession(sessionId: string): Promise<void>;
}

/**
 * 聊天客户端实现
 */
export class ChatClientImpl implements ChatClient {
  private baseUrl: string;

  constructor(baseUrl: string = '/api') {
    this.baseUrl = baseUrl;
  }

  /**
   * 发送单条消息
   */
  async sendMessage(message: string, options: ChatOptions = {}): Promise<Response> {
    const response = await fetch(`${this.baseUrl}/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        message,
        ...options,
      }),
    });

    if (!response.ok) {
      throw new Error(`Chat API error: ${response.status}`);
    }

    return response;
  }

  /**
   * 发起流式对话
   */
  async streamChat(
    prompt: string,
    onChunk: StreamCallback,
    options: ChatOptions = {}
  ): Promise<void> {
    // 构建请求体（匹配后端格式）
    const requestBody = {
      message: prompt,
      use_rag: true,
      enable_router: true,
      ...options,
    };

    // 创建 AbortController 用于超时取消
    const controller = new AbortController();
    const timeoutId = setTimeout(() => {
      console.warn('[ChatClient] 请求超时，中断连接');
      controller.abort();
    }, 60000); // 60 秒超时

    try {
      // 使用 fetch 发起请求
      const response = await fetch(`${this.baseUrl}/chat/stream`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(requestBody),
        signal: controller.signal,
      });

      clearTimeout(timeoutId);

      if (!response.ok) {
        throw new Error(`Stream chat API error: ${response.status}`);
      }

      // 处理流式响应
      const reader = response.body?.getReader();
      if (!reader) {
        throw new Error('Response body is null');
      }

      const decoder = new TextDecoder();
      let buffer = '';
      let streamComplete = false;
      let lastChunkTime = Date.now();
      let heartbeatCheck = setInterval(() => {
        // 如果超过 15 秒没有新数据，视为超时
        if (Date.now() - lastChunkTime > 15000) {
          console.error('[ChatClient] 接收数据超时（15秒无新数据）');
          clearInterval(heartbeatCheck);
          controller.abort();
        }
      }, 5000);

      try {
        console.log('[ChatClient] 开始读取流式响应...');
        while (true) {
          const { done, value } = await reader.read();

          console.log('[ChatClient] 读取数据:', { done, hasValue: !!value, valueLength: value?.length });

          // 更新最后接收时间
          if (value) {
            lastChunkTime = Date.now();
          }

          if (done) {
            console.log('[ChatClient] 流结束，buffer 剩余:', buffer.length, '字符');
            // 流结束，处理剩余的 buffer
            if (buffer.trim()) {
              console.log('[ChatClient] 处理剩余 buffer:', buffer.substring(0, 200));
              const lines = buffer.split('\n\n').filter(l => l.trim());
              for (const line of lines) {
                if (line.startsWith('data: ')) {
                  const data = line.slice(5);
                  try {
                    const parsed = JSON.parse(data);
                    console.log('[ChatClient] 解析剩余数据:', parsed);
                    if (parsed.content) {
                      console.log('[ChatClient] 调用 onChunk，内容长度:', parsed.content.length);
                      onChunk(parsed.content);
                    }
                  } catch (e) {
                    console.error('[ChatClient] 解析剩余 SSE 数据失败:', e);
                  }
                }
              }
            }
            break;
          }

          if (value) {
            const chunk = decoder.decode(value, { stream: true });
            console.log('[ChatClient] 解码 chunk，长度:', chunk.length, '内容预览:', chunk.substring(0, 100));
            buffer += chunk;

            // SSE 格式：data: {...}\n\n
            const lines = buffer.split('\n\n');
            buffer = lines.pop() || '';

            console.log('[ChatClient] 分割后得到', lines.length, '行，buffer 剩余:', buffer.length);

            for (const line of lines) {
              if (line.startsWith('data: ')) {
                const data = line.slice(5);
                console.log('[ChatClient] 处理 SSE 行，数据长度:', data.length);
                try {
                  const parsed = JSON.parse(data);
                  console.log('[ChatClient] 解析成功:', { type: parsed.type, hasContent: !!parsed.content, contentLength: parsed.content?.length });

                  // 处理错误类型
                  if (parsed.type === 'error') {
                    console.error('[ChatClient] 收到错误消息:', parsed.message);
                    throw new Error(parsed.message || '服务器返回错误');
                  }

                  // 调用回调处理数据块
                  if (parsed.content) {
                    console.log('[ChatClient] 调用 onChunk，内容:', parsed.content.substring(0, 50));
                    onChunk(parsed.content);
                  }

                  // 标记流完成，但继续处理当前批次的所有数据
                  if (parsed.done === true) {
                    console.log('[ChatClient] 收到完成标记，继续处理剩余数据');
                    streamComplete = true;
                  }
                } catch (e) {
                  console.error('[ChatClient] 解析 SSE 数据失败:', e, '数据:', data.substring(0, 200));
                  throw e;
                }
              }
            }
          }
        }

        console.log('[ChatClient] 流式响应完成，streamComplete=', streamComplete);
        clearInterval(heartbeatCheck);
      } catch (readError) {
        clearInterval(heartbeatCheck);
        // 如果是主动 abort，不抛出错误
        if (controller.signal.aborted) {
          console.warn('[ChatClient] 流被中断');
        } else {
          throw readError;
        }
      }
    } catch (error) {
      if (error instanceof Error && error.name === 'AbortError') {
        console.error('[ChatClient] 请求被中断（超时或手动取消）');
        throw new Error('请求超时，请稍后再试');
      }
      throw error;
    }
  }

  /**
   * 发送 Action 反馈给后端
   *
   * ⚠️ 重要：接受可选的 onChunk 回调，用于处理流式响应
   * 如果不提供 onChunk，响应数据将被丢弃！
   */
  async sendActionFeedback(
    action: Action,
    sessionId: string,
    onChunk?: StreamCallback,
    mode?: 'quick' | 'deep'
  ): Promise<void> {
    // 构建反馈消息
    let feedbackMsg: string;
    if (action.context && Object.keys(action.context).length > 0) {
      const contextData = Object.entries(action.context)
        .map(([key, value]) => `${key}: ${JSON.stringify(value)}`)
        .join(', ');
      feedbackMsg = `用户选择了: ${action.name} (${contextData})`;
    } else {
      feedbackMsg = `用户选择了: ${action.name}`;
    }

    console.log('[ChatClient] 发送 Action 反馈:', feedbackMsg);

    // 发送反馈消息，触发新的流式响应（必须携带 session_id 以保持对话上下文）
    await this.streamChat(
      feedbackMsg,
      onChunk || (() => {
        console.warn('[ChatClient] sendActionFeedback 未提供 onChunk 回调，响应数据将被丢弃');
      }),
      {
        use_rag: false,  // 反馈不需要检索
        enable_router: false,  // 保持对话连续性
        mode,  // 传递模式参数
        session_id: sessionId,  // 携带会话ID，让后端加载完整对话历史
      }
    );
  }

  /**
   * 创建新会话
   */
  async createSession(): Promise<string> {
    const response = await fetch(`${this.baseUrl}/sessions`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({}),
    });

    if (!response.ok) {
      throw new Error(`Create session API error: ${response.status}`);
    }

    const data = await response.json();
    return data.id;
  }

  /**
   * 关闭会话
   */
  async closeSession(sessionId: string): Promise<void> {
    const response = await fetch(`${this.baseUrl}/sessions/${sessionId}`, {
      method: 'DELETE',
    });

    if (!response.ok) {
      throw new Error(`Close session API error: ${response.status}`);
    }
  }
}

/**
 * 创建默认客户端实例
 */
export function createChatClient(baseUrl?: string): ChatClient {
  return new ChatClientImpl(baseUrl);
}
