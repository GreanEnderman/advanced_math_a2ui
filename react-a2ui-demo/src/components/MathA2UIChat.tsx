/**
 * MathA2UIChat - A2UI 聊天组件
 * 解析大模型输出并渲染 A2UI 交互界面
 */

import React, { useState, useCallback, useMemo } from 'react';
import {
  MantineProvider,
  Container,
  Paper,
  Stack,
  Title,
  Text,
  Button,
  Group,
  Card,
  Box,
  Textarea,
  Alert,
  Code,
  Badge,
  NumberInput
} from '@mantine/core';
import { A2UIMessage, Action as A2UIAction } from '../types/a2ui.types';

// 默认示例 JSON
const DEFAULT_JSON = `[
  {
    "beginRendering": { "surfaceId": "math-1", "root": "root" }
  },
  {
    "surfaceUpdate": {
      "surfaceId": "math-1",
      "components": [
        {
          "id": "root",
          "component": { "Card": { "padding": "md", "children": ["header", "content"] } }
        },
        {
          "id": "header",
          "component": {
            "Group": { "justify": "space-between", "children": ["txt", "badge"] }
          }
        },
        {
          "id": "txt",
          "component": { "Text": { "text": { "literalString": "你想查看哪个推导步骤？" }, "usageHint": "h4" } }
        },
        {
          "id": "badge",
          "component": { "Badge": { "color": "blue", "text": { "literalString": "新" } } }
        },
        {
          "id": "content",
          "component": { "Box": { "mt": "sm", "children": ["code", "numInput", "btns"] } }
        },
        {
          "id": "code",
          "component": { "Code": { "block": true, "text": { "literalString": "f'(x) = lim(h→0) [f(x+h) - f(x)] / h" } } }
        },
        {
          "id": "numInput",
          "component": { "NumberInput": { "placeholder": "输入 h 值", "value": 0, "onChange": { "name": "h_value_change" } } }
        },
        {
          "id": "btns",
          "component": { "Group": { "mt": "sm", "children": ["b1", "b2"] } }
        },
        {
          "id": "b1",
          "component": { "Button": { "child": "l1", "action": { "name": "step_1" } } }
        },
        {
          "id": "b2",
          "component": { "Button": { "child": "l2", "variant": "outline", "action": { "name": "step_2" } } }
        },
        { "id": "l1", "component": { "Text": { "text": { "literalString": "定义法" } } } },
        { "id": "l2", "component": { "Text": { "text": { "literalString": "几何法" } } } }
      ]
    }
  }
]`;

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

  if (!component) {
    return <Text c="red">未找到组件: {componentId}</Text>;
  }

  const compDef = component.component;

  // 渲染 Card 组件
  if (compDef.Card) {
    const { padding = 'md', children = [] } = compDef.Card;
    return (
      <Card padding={padding} withBorder>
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
    const { child, variant = 'filled', action } = compDef.Button;
    return (
      <Button
        variant={variant}
        onClick={() => action && onAction(action)}
      >
        <ComponentRenderer
          componentId={child}
          components={components}
          onAction={onAction}
        />
      </Button>
    );
  }

  // 渲染 Code 组件
  if (compDef.Code) {
    const { block = false, child } = compDef.Code;
    if (child) {
      return (
        <Code block={block}>
          <ComponentRenderer
            componentId={child}
            components={components}
            onAction={onAction}
          />
        </Code>
      );
    }
    // 如果有 text 直接显示
    if (compDef.Code.text?.literalString) {
      return <Code block={block}>{compDef.Code.text.literalString}</Code>;
    }
    return <Code block={block} />;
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
      <NumberInput
        placeholder={placeholder}
        value={value}
        onChange={(value) => {
          if (onChange?.name) {
            onAction({ name: onChange.name, value });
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
  // 构建组件映射表
  const componentsMap = useMemo(() => {
    const map: Record<string, any> = {};
    messages.forEach((msg) => {
      if ('surfaceUpdate' in msg) {
        msg.surfaceUpdate.components.forEach((comp) => {
          map[comp.id] = comp;
        });
      }
    });
    return map;
  }, [messages]);

  // 找到根组件
  const rootId = useMemo(() => {
    const beginMsg = messages.find((msg) => 'beginRendering' in msg);
    return beginMsg?.beginRendering?.root || 'root';
  }, [messages]);

  if (Object.keys(componentsMap).length === 0) {
    return null;
  }

  return (
    <Box mt="md">
      <ComponentRenderer
        componentId={rootId}
        components={componentsMap}
        onAction={onAction}
      />
    </Box>
  );
}

/**
 * MathA2UIChat 主组件
 * @param onSwitchToAgent 切换到智能聊天模式的回调
 */
export function MathA2UIChat({ onSwitchToAgent }: { onSwitchToAgent: () => void }) {
  const [jsonInput, setJsonInput] = useState(DEFAULT_JSON);
  const [a2uiMessages, setA2uiMessages] = useState<A2UIMessage[]>([]);
  const [parseError, setParseError] = useState<string | null>(null);

  // 处理 A2UI 动作
  const handleAction = useCallback((action: A2UIAction) => {
    alert(`触发动作: ${action.name}`);
    console.log('A2UI Action:', action);
  }, []);

  // 解析 JSON
  const parseJson = useCallback(() => {
    setParseError(null);
    try {
      const parsed = JSON.parse(jsonInput);
      if (Array.isArray(parsed)) {
        setA2uiMessages(parsed);
      } else {
        setParseError('JSON 必须是数组格式');
      }
    } catch (error) {
      setParseError(`JSON 解析失败: ${error instanceof Error ? error.message : '未知错误'}`);
    }
  }, [jsonInput]);

  // 使用默认示例
  const useDefault = useCallback(() => {
    setJsonInput(DEFAULT_JSON);
    setParseError(null);
  }, []);

  // 清空输入
  const clearInput = useCallback(() => {
    setJsonInput('');
    setParseError(null);
  }, []);

  return (
    <MantineProvider>
      <Container size="lg" py="xl">
        <Paper withBorder p="md" radius="md" shadow="sm">
          <Stack>
            <Title order={2}>A2UI 渲染器</Title>
            <Text size="sm" c="dimmed">
              输入 A2UI 消息 JSON，实时渲染交互界面
            </Text>

            {/* JSON 输入区域 */}
            <Stack gap="xs">
              <Group justify="space-between">
                <Text fw={500}>JSON 输入</Text>
                <Group>
                  <Button size="xs" variant="light" onClick={useDefault}>
                    使用默认示例
                  </Button>
                  <Button size="xs" variant="light" color="blue" onClick={onSwitchToAgent}>
                    智能模式
                  </Button>
                  <Button size="xs" variant="light" color="red" onClick={clearInput}>
                    清空
                  </Button>
                </Group>
              </Group>
              <Textarea
                placeholder="在此输入 A2UI 消息 JSON 数组..."
                value={jsonInput}
                onChange={(e) => setJsonInput(e.currentTarget.value)}
                minRows={12}
                maxRows={20}
                autosize
                styles={{ input: { fontFamily: 'monospace' } }}
                size="sm"
              />
              <Button onClick={parseJson} fullWidth>
                解析并渲染
              </Button>
            </Stack>

            {/* 错误提示 */}
            {parseError && (
              <Alert color="red" title="解析错误">
                <Text size="sm">{parseError}</Text>
              </Alert>
            )}

            {/* A2UI 渲染区域 */}
            {a2uiMessages.length > 0 && !parseError && (
              <>
                <Box mt="md">
                  <Text fw={500} mb="xs">渲染结果</Text>
                  <Paper withBorder p="sm" style={{ backgroundColor: '#fafafa' }}>
                    <A2UISurface messages={a2uiMessages} onAction={handleAction} />
                  </Paper>
                </Box>

                {/* 显示解析后的 JSON */}
                <Box>
                  <Text fw={500} mb="xs">解析后的消息</Text>
                  <Paper withBorder p="sm" style={{ backgroundColor: '#f8f9fa' }}>
                    <Code block>
                      {JSON.stringify(a2uiMessages, null, 2)}
                    </Code>
                  </Paper>
                </Box>
              </>
            )}
          </Stack>
        </Paper>

        {/* 使用说明 */}
        <Paper withBorder p="md" radius="md" mt="xl" shadow="sm">
          <Title order={4}>A2UI 消息协议说明</Title>

          <Text size="sm" fw={500} mt="md">1. beginRendering - 开始渲染新的 Surface</Text>
          <Paper withBorder p="xs" mt="xs" bg="gray.0">
            <Code block>{`{
  "beginRendering": {
    "surfaceId": "math-1",
    "root": "root"
  }
}`}</Code>
          </Paper>

          <Text size="sm" fw={500} mt="md">2. surfaceUpdate - 更新 Surface 中的组件</Text>
          <Paper withBorder p="xs" mt="xs" bg="gray.0">
            <Code block>{`{
  "surfaceUpdate": {
    "surfaceId": "math-1",
    "components": [
      {
        "id": "root",
        "component": { "Card": { "padding": "md", "children": ["txt"] } }
      }
    ]
  }
}`}</Code>
          </Paper>

          <Text size="sm" fw={500} mt="md">支持的组件类型</Text>
          <Text size="sm" mt="xs">• <Code>Card</Code> - 卡片容器</Text>
          <Text size="sm">• <Code>Text</Code> - 文本显示 (支持 usageHint: "h4")</Text>
          <Text size="sm">• <Code>Group</Code> - 水平/垂直布局组</Text>
          <Text size="sm">• <Code>Button</Code> - 交互按钮 (支持 action)</Text>
          <Text size="sm">• <Code>Code</Code> - 代码显示 (支持 block)</Text>
          <Text size="sm">• <Code>Badge</Code> - 标签/徽章 (支持 color)</Text>
          <Text size="sm">• <Code>Box</Code> - 容器盒子 (支持 style)</Text>
          <Text size="sm">• <Code>Paper</Code> - 纸张容器 (支持 p, withBorder, shadow)</Text>
          <Text size="sm">• <Code>NumberInput</Code> - 数字输入 (支持 onChange action)</Text>
        </Paper>
      </Container>
    </MantineProvider>
  );
}
