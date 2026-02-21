# 智能路由快速测试

## 方法1: 浏览器界面测试

打开文件：[router_test.html](router_test.html)

对比"不使用路由"和"使用路由"的效果，查看响应时间和 routing_decision 字段。

## 方法2: Python 脚本测试

```bash
cd backend
python check_response.py
```

## 方法3: 直接测试 API

```bash
# 测试1: 简单问题（预期使用 direct 策略，无 sources）
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "什么是导数？",
    "enable_router": true,
    "routing_debug": true
  }' | jq .

# 预期结果：
# - strategy: "direct"
# - use_rag: false
# - sources: []

# 测试2: 追问（需要先创建会话）
SESSION_ID=$(curl -X POST http://localhost:8000/api/sessions \
  -H "Content-Type: application/json" \
  -d '{"title": "测试"}' | jq -r '.id')

curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d "{
    \"message\": \"什么是函数？\",
    \"session_id\": \"$SESSION_ID\",
    \"enable_router\": true,
    \"routing_debug\": true
  }" | jq .

# 预期结果：
# - strategy: "context_only"
# - is_followup: true
```

## 检查路由是否生效

响应中应该包含 `routing_decision` 字段：

```json
{
  "routing_decision": {
    "strategy": "direct" | "context_only" | "rag",
    "use_rag": true | false,
    "reason": "简单问题: ..." | "检测到追问: ..." | "复杂问题: ...",
    "confidence": 0.90,
    "latency_ms": 0.02,
    "analysis": {
      "complexity": "simple" | "medium" | "complex",
      "is_followup": true | false
    }
  }
}
```

## 预期效果

| 场景 | 路由策略 | 说明 |
|-----|----------|------|
| 简单问题（如"什么是导数？"） | `direct` | 跳过 RAG 检索，直接回答 |
| 复杂问题（如"证明..."） | `rag` | 使用 RAG 检索，返回 sources |
| 追问（如"它有哪些性质？"） | `context_only` | 优先使用对话历史，不检索 |
