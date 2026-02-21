/**
 * A2UI 消息解析工具
 */

import { A2UIMessage } from '../types/a2ui.types';

/**
 * 从大模型输出中提取 A2UI 消息
 * @param text 大模型返回的完整文本
 * @returns 提取的 A2UI 消息数组，如果没有找到则返回 null
 */
export function extractA2UIMessages(text: string): A2UIMessage[] | null {
  const regex = /<a2ui_surface>([\s\S]*?)<\/a2ui_surface>/;
  const match = text.match(regex);

  if (!match || !match[1]) {
    return null;
  }

  try {
    const messages = JSON.parse(match[1].trim());
    return messages;
  } catch (error) {
    console.error('A2UI Parsing Error:', error);
    return null;
  }
}

/**
 * 移除文本中的 A2UI 标签，用于显示纯文本内容
 * @param text 原始文本
 * @returns 移除 A2UI 标签后的纯文本
 */
export function stripA2UITags(text: string): string {
  return text.replace(/<a2ui_surface>[\s\S]*?<\/a2ui_surface>/g, '').trim();
}

/**
 * 从流式文本中提取 A2UI 消息（使用流式解析器）
 * @param text 流式文本
 * @param parser 流式解析器实例
 * @returns 提取的 A2UI 消息数组
 */
export function extractStreamingA2UI(
  text: string,
  parser: import('./streamingA2UIParser').StreamingA2UIParser
): A2UIMessage[] {
  const result = parser.processChunk(text);
  return result.a2uiMessages;
}
