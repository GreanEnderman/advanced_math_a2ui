/**
 * 流式 A2UI 解析器
 * 处理大模型流式输出中的 <a2ui_surface> 标签
 */

import { A2UIMessage } from '../types/a2ui.types';

export class StreamingA2UIParser {
  private buffer: string = '';
  private processedHashes = new Set<string>();
  private lastTextLength: number = 0;

  /**
   * 处理流式数据块
   * @param chunk 新接收的文本块
   * @returns 解析结果 { textDelta: 本次新增的纯文本增量, a2uiMessages: A2UI 消息数组 }
   */
  processChunk(chunk: string): { textDelta: string; a2uiMessages: A2UIMessage[] } {
    this.buffer += chunk;

    const result: { textDelta: string; a2uiMessages: A2UIMessage[] } = {
      textDelta: '',
      a2uiMessages: []
    };

    // 匹配完整的 <a2ui_surface> 标签
    const regex = /<a2ui_surface>\s*([\s\S]*?)\s*<\/a2ui_surface>/g;
    let match;

    while ((match = regex.exec(this.buffer)) !== null) {
      const jsonStr = match[1].trim();
      const hash = jsonStr.slice(0, 50);

      if (!this.processedHashes.has(hash)) {
        try {
          const messages = JSON.parse(jsonStr);
          if (Array.isArray(messages)) {
            result.a2uiMessages = messages;
            this.processedHashes.add(hash);
            console.log('[A2UI] 成功解析 A2UI 消息，数量:', messages.length);
          } else {
            console.warn('[A2UI] 解析结果不是数组:', messages);
          }
        } catch (error) {
          console.error('[A2UI] JSON 解析失败:', {
            error,
            jsonStr: jsonStr.substring(0, 200),
            fullTag: match[0].substring(0, 300)
          });
          // 解析失败时，保留原始标签内容，避免消息完全丢失
        }
      }
    }

    // 纯文本 = <a2ui_surface> 之前的内容（或全部 buffer）
    const tagIndex = this.buffer.indexOf('<a2ui_surface>');
    const fullCleanText = tagIndex >= 0
      ? this.buffer.substring(0, tagIndex)
      : this.buffer;

    // 计算本次新增的增量
    result.textDelta = fullCleanText.substring(this.lastTextLength);
    this.lastTextLength = fullCleanText.length;

    return result;
  }

  /**
   * 重置解析器状态
   */
  reset(): void {
    this.buffer = '';
    this.processedHashes.clear();
    this.lastTextLength = 0;
    console.log('[A2UI] 解析器已重置');
  }

  /**
   * 获取当前缓冲区内容（用于调试）
   */
  getBuffer(): string {
    return this.buffer;
  }
}

/**
 * 从流式文本中提取 A2UI 消息（便捷函数）
 * @param text 流式文本
 * @returns A2UI 消息数组，如果没有则返回 null
 */
export function extractStreamingA2UI(
  text: string,
  parser: StreamingA2UIParser
): A2UIMessage[] {
  const result = parser.processChunk(text);
  return result.a2uiMessages;
}
