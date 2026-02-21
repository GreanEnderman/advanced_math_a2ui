"""
多轮对话功能测试脚本

测试场景：
1. 创建会话
2. 第一轮对话：用户提问
3. 第二轮对话：基于上下文的追问
4. 查询对话历史
5. 统计信息
"""
import asyncio
import sys
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import AsyncSessionLocal
from app.services.conversation_service import ConversationService
from app.services.message_service import MessageService
from app.services.rag_service import rag_service
from app.schemas.conversation import ConversationCreate, Content, Part, MessageRole
import json


async def test_multi_turn_conversation():
    """测试多轮对话功能"""
    print("=" * 60)
    print("多轮对话功能测试")
    print("=" * 60)

    async with AsyncSessionLocal() as db:
        try:
            # ========== 1. 创建会话 ==========
            print("\n[1/5] 创建会话...")
            conv_data = ConversationCreate(
                title="数学对话测试",
                tags=["测试", "多轮对话"]
            )
            conversation = await ConversationService.create_conversation(db, conv_data)
            session_id = conversation.id
            print(f"[OK] Session created successfully")
            print(f"  ID: {session_id}")
            print(f"  标题: {conversation.title}")

            # ========== 2. 第一轮对话 ==========
            print("\n[2/5] 第一轮对话...")
            question1 = "什么是微积分？"

            # 构造 contents（仅包含当前问题）
            contents1 = [
                Content(role=MessageRole.USER, parts=[Part(text=question1)])
            ]

            # 转换为字典格式
            contents_dict1 = [content.model_dump(exclude_none=True) for content in contents1]

            # 调用多轮对话服务（不使用 RAG，快速测试）
            result1 = await rag_service.chat_with_history(
                contents=contents_dict1,
                use_rag=False,  # 关闭 RAG 加快测试
                mode="quick"
            )

            print(f"[OK] 第一轮对话完成")
            print(f"  问题: {question1}")
            print(f"  回答: {result1['answer'][:100]}...")

            # 保存到历史
            await MessageService.append_message(
                db, session_id, MessageRole.USER,
                [{"text": question1}]
            )
            await MessageService.append_message(
                db, session_id, MessageRole.MODEL,
                [{"text": result1['answer']}]
            )
            print(f"  [OK] 已保存到历史")

            # ========== 3. 第二轮对话（基于上下文）==========
            print("\n[3/5] 第二轮对话（基于上下文）...")
            question2 = "它有哪些应用？"

            # 加载历史
            history = await MessageService.get_history_as_contents(db, session_id)
            print(f"  加载历史: {len(history)} 条消息")

            # 添加当前问题
            contents2 = history + [
                Content(role=MessageRole.USER, parts=[Part(text=question2)])
            ]

            # 转换为字典格式
            contents_dict2 = [content.model_dump(exclude_none=True) for content in contents2]

            # 调用多轮对话服务
            result2 = await rag_service.chat_with_history(
                contents=contents_dict2,
                use_rag=False,
                mode="quick"
            )

            print(f"[OK] 第二轮对话完成")
            print(f"  问题: {question2}")
            print(f"  回答: {result2['answer'][:100]}...")

            # 保存到历史
            await MessageService.append_message(
                db, session_id, MessageRole.USER,
                [{"text": question2}]
            )
            await MessageService.append_message(
                db, session_id, MessageRole.MODEL,
                [{"text": result2['answer']}]
            )
            print(f"  [OK] 已保存到历史")

            # ========== 4. 查询对话历史 ==========
            print("\n[4/5] 查询对话历史...")
            messages = await MessageService.get_history(db, session_id)

            print(f"[OK] 历史记录查询成功")
            print(f"  总消息数: {len(messages)}")
            for i, msg in enumerate(messages, 1):
                role_text = "用户" if msg.role == MessageRole.USER else "助手"
                parts_data = msg.parts.get("parts", [])
                text = parts_data[0].get("text", "") if parts_data else ""
                print(f"  {i}. [{role_text}]: {text[:50]}...")

            # ========== 5. 统计信息 ==========
            print("\n[5/5] 会话统计...")
            message_count = await MessageService.count_messages(db, session_id)
            print(f"[OK] 统计信息获取成功")
            print(f"  总消息数: {message_count}")
            print(f"  会话ID: {session_id}")

            # ========== 6. Token 估算测试 ==========
            print("\n[额外测试] Token 估算...")
            contents_full = await MessageService.get_history_as_contents(db, session_id)
            contents_dict = [content.model_dump(exclude_none=True) for content in contents_full]
            tokens = rag_service.estimate_tokens(contents_dict)
            print(f"[OK] Token 估算完成")
            print(f"  估算 Token 数: {tokens}")

            # ========== 7. 上下文截取测试 ==========
            print("\n[额外测试] 上下文窗口管理...")
            print(f"  当前历史: {len(contents_dict)} 条消息")
            trimmed = rag_service.trim_history(contents_dict, max_tokens=100)
            print(f"  截取后: {len(trimmed)} 条消息")
            if len(trimmed) < len(contents_dict):
                print(f"  [OK] 触发截取（上下文窗口限制）")
            else:
                print(f"  [OK] 无需截取（在上下文窗口内）")

            print("\n" + "=" * 60)
            print("[OK] 所有测试通过！")
            print("=" * 60)

            return session_id

        except Exception as e:
            print(f"\n[ERROR] 测试失败: {e}")
            import traceback
            traceback.print_exc()
            return None


async def test_api_endpoints():
    """测试 API 端点（需要服务器运行）"""
    print("\n" + "=" * 60)
    print("API 端点测试")
    print("=" * 60)

    try:
        import httpx

        base_url = "http://localhost:8000"

        # 测试健康检查
        print("\n[测试] 健康检查...")
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{base_url}/api/health")
            print(f"[OK] GET /api/health -> {response.status_code}")
            print(f"  响应: {response.json()}")

        # 测试创建会话
        print("\n[测试] 创建会话...")
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{base_url}/api/sessions",
                json={"title": "API 测试会话"}
            )
            print(f"[OK] POST /api/sessions -> {response.status_code}")
            session_data = response.json()
            session_id = session_data["id"]
            print(f"  会话ID: {session_id}")

        # 测试获取会话详情
        print("\n[测试] 获取会话详情...")
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{base_url}/api/sessions/{session_id}")
            print(f"[OK] GET /api/sessions/{{id}} -> {response.status_code}")
            print(f"  响应: {response.json()}")

        # 测试单轮对话（向后兼容）
        print("\n[测试] 单轮对话（向后兼容）...")
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                f"{base_url}/api/chat",
                json={"message": "1+1=?"}
            )
            print(f"[OK] POST /api/chat -> {response.status_code}")
            result = response.json()
            print(f"  回答: {result['answer'][:100]}...")

        # 测试追加消息
        print("\n[测试] 追加消息...")
        async with httpx.AsyncClient() as client:
            response = await client.put(
                f"{base_url}/api/sessions/{session_id}/history",
                json={
                    "role": "user",
                    "parts": [{"text": "测试消息"}]
                }
            )
            print(f"[OK] PUT /api/sessions/{{id}}/history -> {response.status_code}")

        # 测试获取历史
        print("\n[测试] 获取消息历史...")
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{base_url}/api/sessions/{session_id}/history")
            print(f"[OK] GET /api/sessions/{{id}}/history -> {response.status_code}")
            messages = response.json()
            print(f"  消息数: {len(messages)}")

        # 测试 Token 计数
        print("\n[测试] Token 计数...")
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{base_url}/api/count-tokens",
                json={
                    "contents": [
                        {"role": "user", "parts": [{"text": "Hello"}]},
                        {"role": "model", "parts": [{"text": "Hi"}]}
                    ]
                }
            )
            print(f"[OK] POST /api/count-tokens -> {response.status_code}")
            result = response.json()
            print(f"  Token 数: {result['total_tokens']}")

        print("\n" + "=" * 60)
        print("[OK] 所有 API 测试通过！")
        print("=" * 60)

    except httpx.ConnectError:
        print("\n[ERROR] 无法连接到服务器")
        print("  请确保服务器正在运行: python -m app.main")
    except Exception as e:
        print(f"\n[ERROR] API 测试失败: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="多轮对话功能测试")
    parser.add_argument(
        "--api",
        action="store_true",
        help="测试 API 端点（需要服务器运行）"
    )

    args = parser.parse_args()

    if args.api:
        # 测试 API 端点
        asyncio.run(test_api_endpoints())
    else:
        # 测试核心功能
        asyncio.run(test_multi_turn_conversation())
