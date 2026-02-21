"""
Pydantic 请求/响应模型 - 遵循 Gemini API 格式
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any, Literal
from datetime import datetime
from enum import Enum


class MessageRole(str, Enum):
    """消息角色"""
    USER = "user"
    MODEL = "model"
    SYSTEM = "system"  # 用于系统消息（如 RAG 上下文）


class Part(BaseModel):
    """
    Part 对象 - Gemini API 格式

    支持多模态内容：
    - 文本: {"text": "你好"}
    - 图片: {"inline_data": {"mime_type": "image/jpeg", "data": "base64..."}}
    - 文件: {"file_data": {"file_uri": "gs://..."}}
    """
    text: Optional[str] = None
    inline_data: Optional[Dict[str, Any]] = None  # {"mime_type": str, "data": str}
    file_data: Optional[Dict[str, Any]] = None  # {"file_uri": str, "mime_type": str}


class Content(BaseModel):
    """
    Content 对象 - Gemini API 格式

    代表对话中的一条消息（一个 turn）
    """
    role: Optional[MessageRole] = None  # 首条消息可省略 role，默认为 user
    parts: List[Part] = Field(default_factory=list)


# ========== Conversation 相关模型 ==========

class ConversationCreate(BaseModel):
    """创建会话请求"""
    title: Optional[str] = Field(default="新对话", description="会话标题")
    user_id: Optional[str] = Field(None, description="用户ID")
    tags: Optional[List[str]] = Field(default_factory=list, description="标签数组")


class ConversationUpdate(BaseModel):
    """更新会话元数据请求"""
    title: Optional[str] = Field(None, description="会话标题")
    tags: Optional[List[str]] = Field(None, description="标签数组")
    description: Optional[str] = Field(None, description="会话描述")


class ConversationResponse(BaseModel):
    """会话响应"""
    id: str
    title: str
    user_id: Optional[str] = None
    tags: Optional[List[str]] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ========== Message 相关模型 ==========

class MessageCreate(BaseModel):
    """创建消息请求"""
    conversation_id: str = Field(..., description="会话ID")
    role: MessageRole = Field(..., description="消息角色")
    parts: List[Part] = Field(..., description="消息内容")


class MessageResponse(BaseModel):
    """消息响应"""
    id: str
    conversation_id: str
    role: MessageRole
    parts: List[Part]
    created_at: datetime
    metadata: Optional[Dict[str, Any]] = None

    class Config:
        from_attributes = True


# ========== 聊天请求相关模型 ==========

class ChatRequest(BaseModel):
    """聊天请求 - 扩展现有 ChatRequest"""
    message: str = Field(..., description="用户消息（单轮模式）")
    session_id: Optional[str] = Field(None, description="会话ID（多轮模式）")
    contents: Optional[List[Content]] = Field(None, description="对话历史（多轮模式）")
    use_rag: bool = Field(default=True, description="是否使用 RAG 检索")
    use_hybrid_search: bool = Field(default=False, description="是否使用混合检索")
    mode: str = Field(default="quick", description="聊天模式（quick/deep）")
    include_exercises: bool = Field(default=False, description="是否包含习题")
    include_answers: bool = Field(default=False, description="是否包含答案")


class TokenCountRequest(BaseModel):
    """Token 计数请求"""
    contents: List[Content] = Field(..., description="对话内容")


class TokenCountResponse(BaseModel):
    """Token 计数响应"""
    total_tokens: int = Field(..., description="总 token 数量")
    estimated: bool = Field(default=True, description="是否为估算值")
