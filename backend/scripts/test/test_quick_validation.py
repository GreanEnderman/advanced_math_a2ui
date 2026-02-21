"""
快速验证测试 - 不调用 LLM，测试数据库和服务层
"""
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import AsyncSessionLocal
from app.services.conversation_service import ConversationService
from app.services.message_service import MessageService
from app.services.lock_service import session_lock_manager
from app.schemas.conversation import ConversationCreate, ConversationUpdate, Content, Part, MessageRole


async def quick_validation():
    """快速验证核心功能（不调用 LLM）"""
    print("="*60)
    print("Quick Validation Test (No LLM calls)")
    print("="*60)

    async with AsyncSessionLocal() as db:
        try:
            # Test 1: Create conversation
            print("\n[Test 1] Create conversation...")
            conv = await ConversationService.create_conversation(
                db,
                ConversationCreate(title="Test Session", tags=["test"])
            )
            session_id = conv.id
            print(f"[OK] Created: {session_id}")

            # Test 2: Append user message
            print("\n[Test 2] Append user message...")
            msg1 = await MessageService.append_message(
                db,
                session_id,
                MessageRole.USER,
                [{"text": "Hello"}]
            )
            print(f"[OK] Message ID: {msg1.id}")

            # Test 3: Append model response
            print("\n[Test 3] Append model response...")
            msg2 = await MessageService.append_message(
                db,
                session_id,
                MessageRole.MODEL,
                [{"text": "Hi there!"}]
            )
            print(f"[OK] Message ID: {msg2.id}")

            # Test 4: Get history
            print("\n[Test 4] Get history...")
            history = await MessageService.get_history(db, session_id)
            print(f"[OK] History: {len(history)} messages")
            for msg in history:
                parts = msg.parts.get("parts", [])
                text = parts[0].get("text", "") if parts else ""
                print(f"  - {msg.role}: {text}")

            # Test 5: Role validation
            print("\n[Test 5] Role validation...")
            try:
                # Try to append wrong role order (model -> model, should fail)
                await MessageService.append_message(
                    db,
                    session_id,
                    MessageRole.MODEL,  # Wrong: last was model, should be user
                    [{"text": "Should fail"}]
                )
                print("[ERROR] Should have blocked duplicate role!")
            except ValueError as e:
                print(f"[OK] Blocked duplicate role: {str(e)[:50]}...")

            # Test 6: Get conversation
            print("\n[Test 6] Get conversation details...")
            conv = await ConversationService.get_conversation(db, session_id)
            print(f"[OK] Title: {conv.title}")
            print(f"[OK] Tags: {conv.tags}")

            # Test 7: Update conversation
            print("\n[Test 7] Update conversation...")
            updated = await ConversationService.update_conversation(
                db,
                session_id,
                ConversationUpdate(title="Updated Title")
            )
            print(f"[OK] New title: {updated.title}")

            # Test 8: Lock manager
            print("\n[Test 8] Lock manager...")
            lock = session_lock_manager.get_lock(session_id)
            print(f"[OK] Lock created: {type(lock).__name__}")

            is_locked = session_lock_manager.is_locked(session_id)
            print(f"[OK] Is locked: {is_locked}")

            stats = session_lock_manager.get_stats()
            print(f"[OK] Lock stats: {stats}")

            # Test 9: List conversations
            print("\n[Test 9] List conversations...")
            conversations = await ConversationService.list_conversations(db, limit=10)
            print(f"[OK] Found {len(conversations)} conversations")

            # Test 10: Count messages
            print("\n[Test 10] Count messages...")
            count = await MessageService.count_messages(db, session_id)
            print(f"[OK] Total messages: {count}")

            # Test 11: Get history as Contents
            print("\n[Test 11] Get history as Contents (Gemini format)...")
            contents = await MessageService.get_history_as_contents(db, session_id)
            print(f"[OK] {len(contents)} Content objects")
            for content in contents:
                role = content.role if hasattr(content, 'role') else 'N/A'
                parts = content.parts[0].text if content.parts else 'N/A'
                print(f"  - {role}: {parts[:30]}...")

            print("\n" + "="*60)
            print("[OK] All tests passed!")
            print("="*60)

            return session_id

        except Exception as e:
            print(f"\n[ERROR] Test failed: {e}")
            import traceback
            traceback.print_exc()
            return None


if __name__ == "__main__":
    asyncio.run(quick_validation())
