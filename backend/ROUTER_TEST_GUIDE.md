# 智能对话路由测试指南

## 快速开始

### 1. 启动后端服务

```bash
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 2. 测试方法

#### 方法 A: 使用 Python 测试脚本（推荐）

```bash
cd backend
python test_router_api.py
```

这个脚本会：
- 测试简单问题（应该使用 direct 策略）
- 测试复杂问题（应该使用 rag 策略）
- 测试追问（应该使用 context_only 策略）
- 批量性能对比

#### 方法 B: 使用浏览器测试界面

1. 打开文件: `backend/router_test.html`
2. 在浏览器中对比"不使用路由"和"使用路由"的效果
3. 点击预设问题快速测试

#### 方法 C: 使用 cURL 命令

```bash
# 简单问题 - 应该使用 direct 策略
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "什么是导数？", "enable_router": true, "routing_debug": true}'

# 复杂问题 - 应该使用 rag 策略
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "请证明导数的四则运算法则", "enable_router": true, "routing_debug": true}'

# 追问 - 应该使用 context_only 策略
# 1. 先创建会话并问第一个问题
SESSION_ID=$(curl -X POST http://localhost:8000/api/sessions \
  -H "Content-Type: application/json" \
  -d '{"title": "测试"}' | jq -r '.id')

curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "什么是函数？", "session_id": "'$SESSION_ID'"}'

# 2. 再问追问
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "它有哪些性质？", "session_id": "'$SESSION_ID'", "enable_router": true, "routing_debug": true}'
```

## 预期结果

### 1. 简单问题（如 "什么是导数？"）

**不使用路由:**
- 响应时间: ~2000ms (包含向量检索)
- Sources: 有结果

**使用路由:**
- 路由策略: `direct`
- 响应时间: ~1500ms (跳过向量检索)
- Sources: 空数组 []
- 速度提升: ~20-30%

### 2. 复杂问题（如 "请证明导数的四则运算法则"）

**使用路由:**
- 路由策略: `rag`
- 复杂度: `complex`
- Sources: 有结果
- 理由: "复杂问题: 需要推导计算"

### 3. 追问（如 "它有哪些性质？" - 之前问过"什么是函数？"）

**使用路由:**
- 路由策略: `context_only`
- 是否追问: `true`
- Sources: 空数组 []
- 理由: "检测到追问: 包含指代词: 它"

## 如何判断路由是否生效

### 检查响应中的 `routing_decision` 字段

```json
{
  "answer": "导数是...",
  "sources": [],
  "routing_decision": {
    "strategy": "direct",
    "use_rag": false,
    "use_context": false,
    "reason": "简单问题: 简单事实查询",
    "confidence": 0.9,
    "latency_ms": 0.02,
    "analysis": {
      "is_followup": false,
      "complexity": "simple",
      "complexity_reasons": ["简单事实查询"],
      "followup_reasons": ["无追问特征"]
    }
  }
}
```

### 关键指标

| 指标 | 说明 |
|-----|------|
| `strategy` | 路由策略: `direct`, `context_only`, `rag` |
| `use_rag` | 是否使用 RAG 检索 |
| `use_context` | 是否使用对话历史 |
| `complexity` | 问题复杂度: `simple`, `medium`, `complex` |
| `is_followup` | 是否为追问 |
| `confidence` | 决策置信度 0-1 |
| `latency_ms` | 路由决策耗时（通常 < 1ms） |

## 性能对比

### 预期性能提升

| 场景 | 不使用路由 | 使用路由 | 提升 |
|-----|-----------|---------|-----|
| 简单问题 | 2000ms | 1500ms | 25% |
| 追问 | 2000ms | 1600ms | 20% |
| 复杂问题 | 2500ms | 2500ms | 0% (仍需RAG) |

### 路由决策性能

- 决策延迟: < 1ms
- 吞吐量: > 70,000 查询/秒
- 开销: 几乎为 0

## 常见问题

### Q1: 路由没有生效？

检查：
1. 确认 `enable_router: true`
2. 检查响应中是否有 `routing_decision` 字段
3. 查看后端日志中的路由决策

### Q2: 简单问题还是使用了 RAG？

可能原因：
1. 复杂度分析不够准确（查看 `complexity_reasons`）
2. 低置信度回退到 RAG（查看 `reason` 是否包含"回退"）
3. 路由未正确启用

### Q3: 追问没有被识别？

可能原因：
1. 问题中没有指代词（它、这个、那个等）
2. 对话历史为空
3. 追问模式匹配不够准确

### Q4: 如何调试？

启用 `routing_debug: true` 查看详细的路由决策信息：

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "测试", "enable_router": true, "routing_debug": true}' | jq .
```

## 全局启用路由

如果要全局启用路由，修改前端请求或 API 调用，默认设置 `enable_router: true`。

或者在代码中修改默认值：

```python
# backend/app/api/chat.py
class ChatRequest(BaseModel):
    enable_router: bool = True  # 改为默认启用
```

## 下一步

1. **收集数据**: 在生产环境中收集路由决策和性能数据
2. **调优阈值**: 根据实际数据调整复杂度和追问检测阈值
3. **A/B 测试**: 对比路由启用前后的用户体验
4. **监控指标**: 添加路由使用率、准确率等监控
