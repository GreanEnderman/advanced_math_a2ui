/**
 * A2UI 消息协议类型定义
 */

// 文本值类型
export interface LiteralString {
  literalString: string;
}

// 动作类型
export interface Action {
  name: string;
  [key: string]: any;
}

// 组件定义
export interface ComponentDef {
  Card?: {
    padding?: string;
    children?: string[];
    [key: string]: any;
  };
  Text?: {
    text?: LiteralString;
    usageHint?: string;
    [key: string]: any;
  };
  Group?: {
    mt?: string;
    children?: string[];
    [key: string]: any;
  };
  Button?: {
    child?: string;
    variant?: string;
    action?: Action;
    [key: string]: any;
  };
  [componentType: string]: any;
}

// 组件项
export interface ComponentItem {
  id: string;
  component: ComponentDef;
}

// Surface 更新消息
export interface SurfaceUpdate {
  surfaceId: string;
  components: ComponentItem[];
}

// 渲染开始消息
export interface BeginRendering {
  surfaceId: string;
  root: string;
}

// A2UI 消息类型
export type A2UIMessage =
  | { beginRendering: BeginRendering }
  | { surfaceUpdate: SurfaceUpdate };

// A2UI 处理器动作回调
export interface ActionCallback {
  (action: Action): void;
}
