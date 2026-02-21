"""
会话管理 API 路由
"""
from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List
from app.services.conversation_service import ConversationService
from app.services.message_service import MessageService
from app.schemas.conversation import (
    ConversationCreate,
    ConversationUpdate,
    ConversationResponse,
    MessageCreate,
    MessageResponse,
    Content,
    Part,
    MessageRole
)
from app.db.database import get_db

router = APIRouter(prefix="/api/sessions", tags=["sessions"])


@router.post("", response_model=ConversationResponse, status_code=201)
async def create_conversation(
    data: ConversationCreate,
    db: AsyncSession = Depends(get_db)
):
    """
    创建新会话

    Body:
    ```json
    {
        "title": "高等数学辅导",
        "user_id": "user123",
        "tags": ["数学", "微积分"]
    }
    ```
    """
    try:
        conversation = await ConversationService.create_conversation(db, data)
        return ConversationResponse.model_validate(conversation)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"创建会话失败: {str(e)}")


@router.get("", response_model=List[ConversationResponse])
async def list_conversations(
    user_id: Optional[str] = Query(None, description="用户 ID 过滤"),
    tag: Optional[str] = Query(None, description="标签过滤"),
    sort_by: str = Query("updated_at", description="排序字段（created_at/updated_at）"),
    limit: int = Query(100, ge=1, le=1000, description="返回数量限制"),
    offset: int = Query(0, ge=0, description="偏移量"),
    db: AsyncSession = Depends(get_db)
):
    """
    获取会话列表

    支持过滤和排序：
    - ?userId=user123
    - ?tag=数学
    - ?sortBy=created_at
    - ?limit=10&offset=20
    """
    try:
        conversations = await ConversationService.list_conversations(
            db,
            user_id=user_id,
            tag=tag,
            sort_by=sort_by,
            limit=limit,
            offset=offset
        )
        return [ConversationResponse.model_validate(conv) for conv in conversations]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{session_id}", response_model=ConversationResponse)
async def get_conversation(
    session_id: str,
    db: AsyncSession = Depends(get_db)
):
    """获取会话详情"""
    conversation = await ConversationService.get_conversation(db, session_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="会话不存在")
    return ConversationResponse.model_validate(conversation)


@router.patch("/{session_id}", response_model=ConversationResponse)
async def update_conversation(
    session_id: str,
    data: ConversationUpdate,
    db: AsyncSession = Depends(get_db)
):
    """
    更新会话元数据

    Body:
    ```json
    {
        "title": "新标题",
        "tags": ["数学", "微积分", "导数"]
    }
    ```
    """
    conversation = await ConversationService.update_conversation(db, session_id, data)
    if not conversation:
        raise HTTPException(status_code=404, detail="会话不存在")
    return ConversationResponse.model_validate(conversation)


@router.delete("/{session_id}", status_code=204)
async def delete_conversation(
    session_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    删除会话及其所有消息

    注意：此操作不可逆，会级联删除所有关联消息
    """
    success = await ConversationService.delete_conversation(db, session_id)
    if not success:
        raise HTTPException(status_code=404, detail="会话不存在")
    return None


# ========== 会话历史接口 ==========

@router.get("/{session_id}/history", response_model=List[MessageResponse])
async def get_conversation_history(
    session_id: str,
    limit: int = Query(100, ge=1, le=1000, description="返回数量限制"),
    offset: int = Query(0, ge=0, description="偏移量"),
    db: AsyncSession = Depends(get_db)
):
    """
    获取会话消息历史

    返回按时间升序排列的消息列表
    """
    # 验证会话存在
    conversation = await ConversationService.get_conversation(db, session_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="会话不存在")

    # 获取消息历史
    messages = await MessageService.get_history(db, session_id, limit, offset)

    # 转换为响应格式
    from app.models.message import Message as MessageModel
    response_messages = []
    for msg in messages:
        # 转换 parts 从字典到 Part 对象
        parts_data = msg.parts.get("parts", [])
        parts = [Part(**part) for part in parts_data]

        response_messages.append(MessageResponse(
            id=msg.id,
            conversation_id=msg.conversation_id,
            role=MessageRole(msg.role.value),
            parts=parts,
            created_at=msg.created_at,
            metadata=msg.extra_meta
        ))

    return response_messages


@router.put("/{session_id}/history", response_model=MessageResponse, status_code=201)
async def append_message(
    session_id: str,
    data: MessageCreate,
    db: AsyncSession = Depends(get_db)
):
    """
    追加消息到会话历史

    Body:
    ```json
    {
        "role": "user",
        "parts": [{"text": "你好"}]
    }
    ```

    自动验证角色交替顺序（user/model 交替）
    """
    # 验证会话存在
    conversation = await ConversationService.get_conversation(db, session_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="会话不存在")

    # 验证 role
    try:
        role_enum = MessageRole(data.role.value)
    except ValueError:
        raise HTTPException(status_code=400, detail="无效的角色，必须是 user 或 model")

    # 转换 parts 为字典格式
    parts_dict = [part.model_dump(exclude_none=True) for part in data.parts]

    try:
        # 追加消息（会自动验证角色顺序）
        message = await MessageService.append_message(
            db,
            session_id,
            role_enum,
            parts_dict
        )

        # 更新会话时间戳
        await ConversationService.touch_conversation(db, session_id)

        # 转换为响应格式
        parts_response = [Part(**part) for part in parts_dict]

        return MessageResponse(
            id=message.id,
            conversation_id=message.conversation_id,
            role=MessageRole(message.role.value),
            parts=parts_response,
            created_at=message.created_at,
            metadata=message.extra_meta
        )

    except ValueError as e:
        # 角色顺序错误
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"追加消息失败: {str(e)}")


@router.get("/{session_id}/stats")
async def get_conversation_stats(
    session_id: str,
    db: AsyncSession = Depends(get_db)
):
    """获取会话统计信息"""
    # 验证会话存在
    conversation = await ConversationService.get_conversation(db, session_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="会话不存在")

    # 统计消息数量
    message_count = await MessageService.count_messages(db, session_id)

    return {
        "session_id": session_id,
        "message_count": message_count,
        "created_at": conversation.created_at,
        "updated_at": conversation.updated_at
    }
