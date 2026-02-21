"""
调试路由 - 查看完整响应
"""
import requests
import json

API_URL = "http://localhost:8000/api/chat"

print("测试1: 简单问题")
print("=" * 60)
response = requests.post(API_URL, json={
    "message": "什么是导数？",
    "enable_router": True,
    "routing_debug": True
}, timeout=30)

print(f"状态码: {response.status_code}")
print(f"\n完整响应:")
print(json.dumps(response.json(), ensure_ascii=False, indent=2))
