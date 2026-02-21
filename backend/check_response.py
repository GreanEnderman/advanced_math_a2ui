"""
检查路由响应 - 查看是否真的有 routing_decision
"""
import requests
import json

response = requests.post("http://localhost:8000/api/chat", json={
    "message": "什么是导数？",
    "enable_router": True,
    "routing_debug": True
}, timeout=30)

print(f"状态码: {response.status_code}")
print(f"\n响应头:")
for key, value in response.headers.items():
    print(f"  {key}: {value}")

print(f"\n响应 JSON:")
result = response.json()
print(json.dumps(result, ensure_ascii=False, indent=2))

print(f"\n\n是否有 routing_decision:")
print(f"  routing_decision 字段存在: {'routing_decision' in result}")
print(f"  routing_decision 值: {result.get('routing_decision')}")
print(f"  routing_decision 类型: {type(result.get('routing_decision'))}")
