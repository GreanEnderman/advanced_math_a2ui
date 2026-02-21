from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from typing import Optional, AsyncGenerator, List
import os
import json
from app.services.rag_service import rag_service
from app.services.conversation_service import ConversationService
from app.services.message_service import MessageService
from app.services.lock_service import session_lock_manager
from app.db.database import get_db
from app.schemas.conversation import Content, Part, MessageRole
from app.config import settings

router = APIRouter(prefix="/api", tags=["chat"])


class ChatRequest(BaseModel):
    # 单轮对话参数（原有）
    message: Optional[str] = None  # 改为可选，支持多轮模式
    use_rag: bool = True
    use_hybrid_search: bool = False
    mode: Optional[str] = "quick"
    include_exercises: bool = False
    include_answers: bool = False

    # 多轮对话参数（新增）
    session_id: Optional[str] = None  # 会话 ID
    contents: Optional[List[Content]] = None  # 对话历史

    # 智能路由参数（新增）
    enable_router: bool = False  # 是否启用智能路由（默认禁用，保持向后兼容）
    routing_debug: bool = False  # 是否返回路由决策信息


class ChatResponse(BaseModel):
    answer: str
    sources: list
    retrieval_method: str = "traditional"
    mode: str = "quick"
    role: str = "model"  # 新增：标识消息角色
    session_id: Optional[str] = None  # 新增：返回会话 ID
    routing_decision: Optional[dict] = None  # 新增：路由决策信息（仅当routing_debug=True时）


# SSE 流式响应模型
class StreamChunk(BaseModel):
    type: str  # "chunk", "done", "error"
    content: Optional[str] = None
    done: Optional[bool] = None
    sources: Optional[list] = None
    message: Optional[str] = None
    role: Optional[str] = None  # 新增
    session_id: Optional[str] = None  # 新增
    routing_decision: Optional[dict] = None  # 新增：路由决策信息（在done事件中）


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, db: AsyncSession = Depends(get_db)):
    """
    对话接口（支持单轮和多轮对话）

    单轮模式（向后兼容）:
    - 只需提供 message 参数

    多轮模式:
    - 方式1: 提供 session_id，系统自动加载历史
    - 方式2: 提供 contents 数组，直接传入对话历史
    """
    # 判断是单轮还是多轮模式
    is_multi_turn = request.session_id is not None or request.contents is not None

    if is_multi_turn:
        # 检查功能开关
        if not settings.ENABLE_MULTI_TURN:
            raise HTTPException(
                status_code=503,
                detail="多轮对话功能已禁用。请设置 ENABLE_MULTI_TURN=true"
            )
        # 多轮对话模式
        return await _handle_multi_turn_chat(request, db)
    else:
        # 单轮对话模式（原有逻辑）
        return await _handle_single_turn_chat(request)


async def _handle_single_turn_chat(request: ChatRequest) -> ChatResponse:
    """处理单轮对话（原有逻辑）"""
    if not request.message:
        raise HTTPException(status_code=400, detail="消息不能为空")

    try:
        result = await rag_service.chat(
            request.message,
            request.use_rag,
            request.use_hybrid_search,
            request.mode,
            request.include_exercises,
            request.include_answers
        )
        return ChatResponse(
            answer=result["answer"],
            sources=result.get("sources", []),
            retrieval_method=result.get("retrieval_method", "traditional"),
            mode=result.get("mode", "quick"),
            role="model"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


async def _handle_multi_turn_chat(request: ChatRequest, db: AsyncSession) -> ChatResponse:
    """处理多轮对话"""
    contents = []

    # 方式1: 通过 session_id 加载历史
    if request.session_id:
        # 检查会话是否存在
        conversation = await ConversationService.get_conversation(db, request.session_id)
        if not conversation:
            raise HTTPException(status_code=404, detail="会话不存在")

        # 并发控制
        if session_lock_manager.is_locked(request.session_id):
            raise HTTPException(
                status_code=409,
                detail="会话正在处理中，请稍后重试"
            )

        # 获取会话锁
        lock = session_lock_manager.get_lock(request.session_id)
        if lock.locked():
            raise HTTPException(status_code=409, detail="会话忙碌")

        # 加载对话历史
        async with lock:
            contents = await MessageService.get_history_as_contents(db, request.session_id)

            # 添加当前用户消息
            if request.message:
                contents.append(Content(
                    role=MessageRole.USER,
                    parts=[Part(text=request.message)]
                ))
                # 保存用户消息到历史（必须在 AI 回复之前）
                try:
                    await MessageService.append_message(
                        db,
                        request.session_id,
                        MessageRole.USER,
                        [{"text": request.message}]
                    )
                except Exception as e:
                    print(f"[WARNING] Failed to save user message: {e}")

    # 方式2: 直接使用提供的 contents
    elif request.contents:
        contents = request.contents
        # 如果同时提供了 message，添加到 contents
        if request.message:
            contents.append(Content(
                role=MessageRole.USER,
                parts=[Part(text=request.message)]
            ))

    # 验证：至少需要一条消息
    if not contents:
        raise HTTPException(status_code=400, detail="对话历史不能为空")

    # 验证：最后一条消息必须来自用户
    if contents[-1].role != MessageRole.USER:
        raise HTTPException(status_code=400, detail="最后一条消息必须来自用户")

    try:
        # 转换为字典格式
        contents_dict = [content.model_dump(exclude_none=True) for content in contents]

        # 决定使用路由方法还是原有方法
        if request.enable_router:
            # 使用智能路由
            result = await rag_service.chat_with_history_router(
                contents=contents_dict,
                mode=request.mode,
                include_exercises=request.include_exercises,
                include_answers=request.include_answers,
                enable_trimming=True,
                enable_router=True,
                routing_debug=request.routing_debug
            )
        else:
            # 使用原有方法
            result = await rag_service.chat_with_history(
                contents=contents_dict,
                use_rag=request.use_rag,
                mode=request.mode,
                include_exercises=request.include_exercises,
                include_answers=request.include_answers
            )

        # 如果有 session_id，保存模型回复到历史
        if request.session_id:
            try:
                await MessageService.append_message(
                    db,
                    request.session_id,
                    MessageRole.MODEL,
                    [{"text": result["answer"]}]
                )
                # 更新会话时间戳
                await ConversationService.touch_conversation(db, request.session_id)
            except Exception as e:
                # 保存失败不影响响应返回
                print(f"[WARNING] Failed to save message: {e}")

        return ChatResponse(
            answer=result["answer"],
            sources=result.get("sources", []),
            retrieval_method="traditional",
            mode=result.get("mode", "quick"),
            role="model",
            session_id=request.session_id,
            routing_decision=result.get("routing_decision")  # 新增
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/upload")
async def upload_textbook(file: UploadFile = File(...)):
    """上传教材（支持PDF和Markdown）"""
    # 检查文件类型
    file_ext = os.path.splitext(file.filename)[1].lower()
    if file_ext not in ['.pdf', '.md']:
        raise HTTPException(status_code=400, detail="只支持PDF和Markdown格式")

    try:
        # 确保目录存在
        os.makedirs(settings.TEXTBOOKS_PATH, exist_ok=True)

        # 保存文件
        file_path = os.path.join(settings.TEXTBOOKS_PATH, file.filename)
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)

        # 根据文件类型加载
        textbook_name = os.path.splitext(file.filename)[0]

        if file_ext == '.pdf':
            result = await rag_service.load_pdf(file_path, textbook_name)
        else:  # .md
            result = await rag_service.load_markdown(file_path, textbook_name)

        if result["success"]:
            return {
                "message": result["message"],
                "filename": file.filename,
                "textbook_name": textbook_name,
                "type": "PDF" if file_ext == '.pdf' else "Markdown"
            }
        else:
            raise HTTPException(status_code=500, detail=result["message"])

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"上传失败: {str(e)}")


@router.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "ok", "message": "RAG服务运行正常"}


@router.get("/test-exercise")
async def test_exercise_search():
    """测试习题检索功能"""
    import traceback
    try:
        from app.services.rag_service import RAGService
        rag = RAGService()

        # 测试习题查询
        result = await rag.chat("给我几道习题", use_rag=True, mode="quick")

        return {
            "status": "ok",
            "test_query": "给我几道习题",
            "retrieval_method": result.get("retrieval_method"),
            "sources_count": len(result.get("sources", [])),
            "answer_preview": result.get("answer", "")[:100]
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "traceback": traceback.format_exc()
        }


@router.get("/textbooks")
async def list_textbooks():
    """列出已上传的教材"""
    try:
        textbooks = []

        # 检查教材根目录
        if not os.path.exists(settings.TEXTBOOKS_PATH):
            return {"textbooks": textbooks, "count": 0}

        # 遍历教材目录
        for item in os.listdir(settings.TEXTBOOKS_PATH):
            item_path = os.path.join(settings.TEXTBOOKS_PATH, item)

            # 如果是子目录（如 advanced_math）
            if os.path.isdir(item_path):
                md_files = [f for f in os.listdir(item_path) if f.endswith('.md')]
                md_files.sort()  # 按文件名排序

                if md_files:
                    textbooks.append({
                        "name": item,
                        "type": "directory",
                        "chapters": len(md_files),
                        "path": item
                    })

            # 如果是单个文件
            elif os.path.isfile(item_path) and item.endswith(('.pdf', '.md')):
                textbooks.append({
                    "name": item,
                    "type": "file" if item.endswith('.md') else "pdf",
                    "path": item
                })

        return {
            "textbooks": textbooks,
            "count": len(textbooks)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/textbooks/{textbook_name}/chapters")
async def get_textbook_chapters(textbook_name: str):
    """获取指定教材的章节列表"""
    try:
        textbook_path = os.path.join(settings.TEXTBOOKS_PATH, textbook_name)

        if not os.path.exists(textbook_path):
            raise HTTPException(status_code=404, detail="教材不存在")

        if not os.path.isdir(textbook_path):
            raise HTTPException(status_code=400, detail="该教材不是目录结构")

        # 获取所有章节文件
        chapters = []
        for filename in sorted(os.listdir(textbook_path)):
            if filename.endswith('.md'):
                file_path = os.path.join(textbook_path, filename)
                chapter_name = filename.replace('.md', '')

                # 获取文件大小
                file_size = os.path.getsize(file_path)

                chapters.append({
                    "filename": filename,
                    "name": chapter_name,
                    "size": file_size
                })

        return {
            "textbook": textbook_name,
            "chapters": chapters,
            "count": len(chapters)
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# SSE 流式端点（支持多轮对话）
@router.post("/chat/stream")
async def chat_stream(request: ChatRequest, db: AsyncSession = Depends(get_db)):
    """
    流式对话接口（SSE）

    支持单轮和多轮对话，实时推送 LLM 响应
    """
    # 判断是单轮还是多轮模式
    is_multi_turn = request.session_id is not None or request.contents is not None

    if is_multi_turn:
        # 检查功能开关
        if not settings.ENABLE_MULTI_TURN:
            raise HTTPException(
                status_code=503,
                detail="多轮对话功能已禁用。请设置 ENABLE_MULTI_TURN=true"
            )

    if is_multi_turn and request.session_id:
        # 并发控制
        if session_lock_manager.is_locked(request.session_id):
            raise HTTPException(
                status_code=409,
                detail="会话正在处理中，请稍后重试"
            )

    async def generate_stream() -> AsyncGenerator[str, None]:
        """生成 SSE 事件流"""
        try:
            full_response = ""

            if is_multi_turn:
                # 多轮流式对话
                contents = []

                # 加载历史或使用提供的 contents
                if request.session_id:
                    conversation = await ConversationService.get_conversation(db, request.session_id)
                    if not conversation:
                        yield _error_sse("会话不存在")
                        return

                    # 获取锁
                    lock = session_lock_manager.get_lock(request.session_id)

                    if lock.locked():
                        yield _error_sse("会话忙碌")
                        return

                    async with lock:
                        contents = await MessageService.get_history_as_contents(db, request.session_id)

                        # 添加当前消息
                        if request.message:
                            contents.append(Content(
                                role=MessageRole.USER,
                                parts=[Part(text=request.message)]
                            ))
                            # 保存用户消息到历史（必须在 AI 回复之前）
                            try:
                                await MessageService.append_message(
                                    db,
                                    request.session_id,
                                    MessageRole.USER,
                                    [{"text": request.message}]
                                )
                            except Exception as e:
                                print(f"[WARNING] Failed to save user message: {e}")

                        # 流式生成
                        async for chunk_data in _multi_turn_stream(contents, request):
                            sse_data = json.dumps(chunk_data, ensure_ascii=False)
                            yield f"data: {sse_data}\n\n"
                            if chunk_data.get("type") == "chunk":
                                content_piece = chunk_data.get("content", "")
                                # 保存历史时去除 <a2ui_surface> 标签及其内容
                                a2ui_idx = content_piece.find("<a2ui_surface>")
                                if a2ui_idx >= 0:
                                    content_piece = content_piece[:a2ui_idx]
                                full_response += content_piece

                        # 流式完成后保存到历史
                        if full_response:
                            try:
                                await MessageService.append_message(
                                    db,
                                    request.session_id,
                                    MessageRole.MODEL,
                                    [{"text": full_response}]
                                )
                                await ConversationService.touch_conversation(db, request.session_id)
                            except Exception as e:
                                print(f"[WARNING] Failed to save message: {e}")

                else:
                    # 使用提供的 contents
                    contents = request.contents or []
                    if request.message:
                        contents.append(Content(
                            role=MessageRole.USER,
                            parts=[Part(text=request.message)]
                        ))

                    async for chunk_data in _multi_turn_stream(contents, request):
                        sse_data = json.dumps(chunk_data, ensure_ascii=False)
                        yield f"data: {sse_data}\n\n"

            else:
                # 单轮流式对话（原有逻辑）
                if not request.message:
                    yield _error_sse("消息不能为空")
                    return

                async for chunk in rag_service.chat_stream(
                    request.message,
                    request.use_rag,
                    request.use_hybrid_search,
                    request.mode,
                    request.include_exercises,
                    request.include_answers
                ):
                    sse_data = json.dumps(chunk, ensure_ascii=False)
                    yield f"data: {sse_data}\n\n"

        except Exception as e:
            yield _error_sse(f"流式生成失败: {str(e)}")

    return StreamingResponse(
        generate_stream(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )


async def _multi_turn_stream(contents: List[Content], request: ChatRequest) -> AsyncGenerator[dict, None]:
    """多轮流式生成辅助函数"""
    # 转换为字典格式
    contents_dict = [content.model_dump(exclude_none=True) for content in contents]

    try:
        # 决定使用路由方法还是原有方法
        if request.enable_router:
            # 使用智能路由
            async for chunk in rag_service.stream_chat_with_history_router(
                contents=contents_dict,
                mode=request.mode,
                include_exercises=request.include_exercises,
                include_answers=request.include_answers,
                enable_trimming=True,
                enable_router=True,
                routing_debug=request.routing_debug
            ):
                yield chunk
        else:
            # 使用原有方法
            async for chunk in rag_service.stream_chat_with_history(
                contents=contents_dict,
                use_rag=request.use_rag,
                mode=request.mode,
                include_exercises=request.include_exercises,
                include_answers=request.include_answers
            ):
                yield chunk

    except ValueError as e:
        yield {"type": "error", "message": str(e)}
    except Exception as e:
        yield {"type": "error", "message": f"生成失败: {str(e)}"}


def _error_sse(message: str) -> str:
    """生成错误 SSE 事件"""
    error_chunk = {
        "type": "error",
        "message": message
    }
    sse_data = json.dumps(error_chunk, ensure_ascii=False)
    return f"data: {sse_data}\n\n"


# Token 计数端点
class TokenCountRequest(BaseModel):
    contents: List[Content]


class TokenCountResponse(BaseModel):
    total_tokens: int
    estimated: bool = True


@router.post("/count-tokens", response_model=TokenCountResponse)
async def count_tokens(request: TokenCountRequest):
    """
    Token 计数接口

    估算对话历史的 token 数量，用于前端预检
    """
    if not request.contents:
        raise HTTPException(status_code=400, detail="contents 不能为空")

    try:
        # 转换为字典格式
        contents_dict = [content.model_dump(exclude_none=True) for content in contents]

        # 估算 token 数量
        total_tokens = rag_service.estimate_tokens(contents_dict)

        return TokenCountResponse(
            total_tokens=total_tokens,
            estimated=True
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
