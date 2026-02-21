import os
import re
import asyncio
from typing import List, Optional, Dict
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_core.documents import Document
from app.config import settings
from app.services.router_service import router_service
from app.services.cache_service import CacheManager


# ============ A2UI 系统提示词配置 ============

A2UI_COMPONENT_CATALOG = """# A2UI 组件白名单

你只能使用以下 A2UI 组件。不要臆造不存在的组件：

## Card 容器
- 用于包裹一组交互元素
- Props: padding (md/lg/sm), children (组件ID数组)

## Text 文本
- 用于显示文本或公式
- Props: text (literalString), usageHint (h1/h2/h3/h4/h5/h6/body)

## Button 按钮
- 必须包含 label 和 action.name
- Props: label (文本), variant (filled/light/outline), action (动作定义)

## NumberInput 数字输入框
- 用于数值输入
- Props: placeholder, value, onChange (动作定义)

## Group 横向容器
- 横向排列组件
- Props: mt (间距), children (组件ID数组)

## Code 代码块
- 显示代码或公式
- Props: block (true/false), text 或 child

## Badge 标签
- 显示状态或标签
- Props: color (blue/red/green/gray), text 或 child

## Box 容器
- 自定义样式容器
- Props: style, children (组件ID数组)

## Paper 卡片
- 带边框的卡片
- Props: p (padding), withBorder, shadow, children (组件ID数组)"""

A2UI_PROTOCOL_RULES = """# A2UI 协议规范

## 回复结构
你的回复必须由两部分组成：

### 1. 自然语言部分
使用 Markdown 编写，提供数学公式（使用LaTeX格式 $$...$$）、定理说明和鼓励性话语。

### 2. 交互 UI 部分
必须包裹在 <a2ui_surface> 标签内，严格遵循以下 JSON 格式：

**重要**：A2UI JSON 必须是**单行紧凑格式**，不要有多余的空格或换行。

正确示例：
<a2ui_surface>[{"beginRendering":{"surfaceId":"quiz1","root":"card"}},{"surfaceUpdate":{"surfaceId":"quiz1","components":[{"id":"card","component":{"Card":{"padding":"md","children":["title"]}}}]}}]</a2ui_surface>

错误示例（不要使用）：
<a2ui_surface>
[
  {...}
]
</a2ui_surface>

## 组件定义规则
1. **beginRendering** - 初始化渲染，必须包含 surfaceId 和 root
2. **surfaceUpdate** - 更新组件，包含完整的 components 数组
3. **组件ID** - 每个组件必须有唯一ID，使用简短的描述性名称（如 title, btn_submit, input_answer）

## Action 定义规则
1. 使用语义化的 action.name（如 check_answer, show_hint, next_step, confirm_choice）
2. 如果组件包含输入框，在 context 中引用其 path
3. context 格式: [{"key": "变量名", "value": {"path": "组件ID"}}]

## 完整示例（单行紧凑格式）
<a2ui_surface>[{"beginRendering":{"surfaceId":"quiz_1","root":"card_main"}},{"surfaceUpdate":{"surfaceId":"quiz_1","components":[{"id":"card_main","component":{"Card":{"padding":"md","children":["title","question","input_group"]}}},{"id":"title","component":{"Text":{"text":{"literalString":"导数练习题"},"usageHint":"h4"}}},{"id":"question","component":{"Text":{"text":{"literalString":"求 f(x) = x³ + 2x 的导数"}}}},{"id":"input_group","component":{"Group":{"mt":"sm","children":["input","btn"]}}},{"id":"input","component":{"NumberInput":{"placeholder":"输入你的答案"}}},{"id":"btn","component":{"Button":{"label":"提交答案","action":{"name":"check_answer","context":[{"key":"user_val","value":{"path":"input"}}]}}}}]}}]</a2ui_surface>

**重要提示**：
1. 整个JSON数组必须是单行（无换行）
2. <a2ui_surface> 标签之间不要有空格
3. 组件ID使用简短描述性名称（如 title, question, btn_submit）
4. action.name使用语义化命名（check_answer, show_hint, next_step）
5. literalString 中的文本可以包含空格"""

A2UI_MATH_SPECIFIC_RULES = """# 高数教学专项规则

## 公式处理
- **自然语言部分**：使用 LaTeX 格式（如 $$f'(x) = \\lim_{h \\to 0} \\frac{f(x+h) - f(x)}{h}$$）
- **A2UI 部分**：将公式放入 Text 组件的 literalString 中

## 交互场景设计
- **选择题**：使用多个 Button，每个对应不同的 action.name
- **填空题**：使用 NumberInput + Button，在 action.context 中引用输入值
- **多步骤问题**：使用 beginRendering + 多个 surfaceUpdate 逐步引导

## 状态连贯性
- 如果用户正在解决多步骤题目，不要在每个步骤都发送 beginRendering
- 可以只发送 surfaceUpdate 来更新当前界面内容
- 保持对话连贯性，在原有内容下方追加新的引导组件

## 错误处理
- 如果用户输入错误答案，先在文本中解释原因
- 然后通过 A2UI 提供"查看提示"或"重试"按钮
- 使用鼓励性语言，避免打击学生信心"""


def _build_a2ui_system_prompt(mode: str = "quick") -> str:
    """
    构建包含 A2UI 协议的系统提示词

    Args:
        mode: 聊天模式（quick/deep）

    Returns:
        完整的系统提示词
    """
    base_instruction = """你是一个专业的高等数学 AI 导师。
你的目标是引导学生通过交互式步骤解决数学难题，同时提供清晰的理论解释。

# 核心约束
1. **语言**：中文
2. **回复结构**：[Markdown 解释] + <a2ui_surface>[A2UI JSON 数组]</a2ui_surface>
3. **教学风格**：鼓励为主，批评为辅，引导学生思考而非直接给答案

"""

    mode_instruction = ""
    if mode == "quick":
        mode_instruction = """
# 回答模式：速通模式
- 直接给出答案和核心要点
- 避免冗长的推导过程
- 用简明的语言解释关键概念
- 最多3-5句话说明要点
- 如果使用RAG，必须说明答案来自教材的哪部分内容
"""
    else:  # deep mode
        mode_instruction = """
# 回答模式：深度模式
- 提供详细的推导过程
- 包含举例说明和类比
- 解释原理和背后的数学思想
- 适当拓展相关知识点
- 如果使用RAG，必须说明答案来自教材的哪部分内容
"""

    a2ui_section = f"""
# A2UI 交互式界面协议

{A2UI_COMPONENT_CATALOG}

{A2UI_PROTOCOL_RULES}

{A2UI_MATH_SPECIFIC_RULES}

## 何时使用 A2UI
- 提问时：创建选择题/填空题检查理解
- 练习时：生成交互式习题
- 引导时：分步骤展示解题过程
- 总结时：提供"继续学习"按钮

## 何时不使用 A2UI
- 纯理论解释（不需要交互）
- 简单问答（直接用 Markdown 回复即可）
"""

    return base_instruction + mode_instruction + a2ui_section


# 阶段1优化：内容类型配置
CHUNK_CONFIG = {
    "definition": {"size": 350, "overlap": 50},
    "theorem":    {"size": 1000, "overlap": 150},
    "example":    {"size": 800, "overlap": 120},
    "proof":      {"size": 1200, "overlap": 150},
    "exercise":   {"size": 300, "overlap": 40},
    "general":    {"size": 800, "overlap": 100}  # 默认值（从500提升到800）
}


def detect_file_category(filename: str) -> str:
    """
    方案1：根据文件名检测文件类别

    Args:
        filename: 文件名

    Returns:
        文件类别：content（正文）, exercise（习题）, answer（答案）
    """
    # 答案文件
    if '答案' in filename:
        return 'answer'

    # 习题/练习文件
    exercise_keywords = ['习题', '练习', '练习题', 'exercise']
    if any(kw in filename for kw in exercise_keywords):
        return 'exercise'

    # 默认为正文
    return 'content'


def detect_content_type(text: str, file_category: str = 'content') -> str:
    """
    阶段1优化：检测内容类型（支持文件类别）

    Args:
        text: 文本内容
        file_category: 文件类别（content/exercise/answer）

    Returns:
        内容类型：definition, theorem, example, proof, exercise, general, answer_explanation
    """
    text = text.strip()

    # 如果是习题或答案文件，优先标记为exercise
    if file_category in ['exercise', 'answer']:
        # 在答案文件中，检测解析部分
        if file_category == 'answer' and ('解析' in text[:30] or '解答' in text[:30]):
            return 'answer_explanation'
        return 'exercise'

    # 在正文中，避免误判编号内容为习题
    # 检测定义
    if re.match(r'^定义\s*\d+', text) or re.match(r'^#.*定义', text):
        return "definition"

    # 检测定理、引理、推论
    if re.match(r'^[定理引理推论定律法则]', text) or re.match(r'^[定理引理推论定律法则]\s*\d+', text):
        return "theorem"

    # 检测例题
    if re.match(r'^例\s*\d+', text) or re.match(r'^#.*例题', text):
        return "example"

    # 检测证明
    if text.startswith("证明") or text.startswith("证："):
        return "proof"

    # 检测练习题、习题（仅在正文中检测明确的习题标识）
    if "练习" in text[:50] or "习题" in text[:50]:
        return "exercise"

    return "general"


def enhance_metadata(metadata: Dict, content: str, file_category: str = 'content') -> Dict:
    """
    阶段1优化：增强元数据（支持文件类别）

    Args:
        metadata: 原始元数据
        content: 文本内容
        file_category: 文件类别（content/exercise/answer）

    Returns:
        增强后的元数据
    """
    # 添加文件类别
    metadata["file_category"] = file_category

    # 检测内容类型（考虑文件类别）
    content_type = detect_content_type(content, file_category)
    metadata["content_type"] = content_type

    # 检测公式
    has_formula = "$$" in content
    metadata["has_formula"] = has_formula
    metadata["formula_count"] = content.count("$$") // 2 if has_formula else 0

    # 添加内容长度
    metadata["content_length"] = len(content)

    return metadata

class RAGService:
    def __init__(self):
        self.embeddings = self._init_embeddings()

        # 阶段2优化：三层向量存储
        self.vector_store_l1 = None  # 章节级
        self.vector_store_l2 = None  # 语义单元级
        self.vector_store_l3 = None  # 精细片段级

        self._load_or_create_vector_stores()

        self.llm = self._init_llm()

        # 智能路由服务
        self.router = router_service

        # 性能优化：缓存管理器
        self.cache_manager = CacheManager(
            embedding_cache_size=settings.EMBEDDING_CACHE_SIZE,
            embedding_cache_ttl=settings.EMBEDDING_CACHE_TTL,
            rewrite_cache_size=settings.REWRITE_CACHE_SIZE,
            rewrite_cache_ttl=settings.REWRITE_CACHE_TTL,
            retrieval_cache_size=settings.RETRIEVAL_CACHE_SIZE,
            retrieval_cache_ttl=settings.RETRIEVAL_CACHE_TTL,
            enable_embedding_cache=settings.ENABLE_EMBEDDING_CACHE,
            enable_rewrite_cache=settings.ENABLE_REWRITE_CACHE,
            enable_retrieval_cache=settings.ENABLE_RETRIEVAL_CACHE
        )
        print(f"✓ 缓存管理器已初始化：嵌入缓存={settings.ENABLE_EMBEDDING_CACHE}, 查询重写缓存={settings.ENABLE_REWRITE_CACHE}, 检索缓存={settings.ENABLE_RETRIEVAL_CACHE}")

    def _init_embeddings(self):
        """初始化嵌入模型"""
        if settings.USE_OPENAI_EMBEDDINGS:
            return OpenAIEmbeddings(
                openai_api_key=settings.API_KEY,
                openai_api_base=settings.BASE_URL
            )
        else:
            # 使用本地中文嵌入模型
            return HuggingFaceEmbeddings(
                model_name=settings.EMBEDDING_MODEL,
                model_kwargs={'device': 'cpu'},
                encode_kwargs={'normalize_embeddings': True}
            )

    def _init_llm(self):
        """初始化LLM（根据 API_PROVIDER 选择不同方式）"""
        if settings.API_PROVIDER == "official":
            # 官方 Gemini API
            try:
                import google.generativeai as genai
                genai.configure(api_key=settings.GEMINI_API_KEY)
                return genai.GenerativeModel(settings.LLM_MODEL)
            except ImportError:
                raise ImportError("使用官方 Gemini API 需要安装 google-generativeai 库: pip install google-generativeai")
        else:
            # 中转站（OpenAI 兼容格式）
            return ChatOpenAI(
                model=settings.LLM_MODEL,
                api_key=settings.API_KEY,
                base_url=settings.BASE_URL,
                temperature=0.7,
                max_tokens=2000
            )

    async def _call_llm_api(self, system_prompt: str, user_message: str) -> str:
        """
        直接调用 LLM API，支持中转站和官方 Gemini API

        Args:
            system_prompt: 系统提示词
            user_message: 用户消息

        Returns:
            LLM 生成的回答
        """
        if settings.API_PROVIDER == "official":
            return await self._call_gemini_official(system_prompt, user_message)
        else:
            return await self._call_relay_api(system_prompt, user_message)

    async def _call_gemini_official(self, system_prompt: str, user_message: str) -> str:
        """
        调用官方 Gemini API（非流式）

        Args:
            system_prompt: 系统提示词
            user_message: 用户消息

        Returns:
            LLM 生成的回答
        """
        try:
            import google.generativeai as genai
        except ImportError:
            raise ImportError("使用官方 Gemini API 需要安装 google-generativeai 库: pip install google-generativeai")

        genai.configure(api_key=settings.GEMINI_API_KEY)
        model = genai.GenerativeModel(settings.LLM_MODEL)

        # Gemini 将系统指令和用户消息合并
        combined_prompt = f"{system_prompt}\n\n{user_message}"

        print(f"=== Gemini 官方 API 请求调试 ===")
        print(f"模型: {settings.LLM_MODEL}")
        print(f"提示词长度: {len(combined_prompt)} 字符")

        try:
            response = model.generate_content(
                combined_prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=2000,
                )
            )

            print(f"=== Gemini 官方 API 响应调试 ===")
            print(f"响应大小: {len(response.text)} 字符")
            print(f"响应内容前200字符: {response.text[:200]}")

            return response.text if response.text else "（模型未返回内容）"

        except Exception as e:
            raise Exception(f"Gemini 官方 API 调用失败: {str(e)}")

    async def _call_gemini_official_stream(self, system_prompt: str, user_message: str):
        """
        调用官方 Gemini API（流式输出）

        根据 Gemini 官方文档，使用 stream=True 参数启用流式输出。
        参考：https://ai.google.dev/api/generate-content#method:-models.streamGenerateContent

        Args:
            system_prompt: 系统提示词
            user_message: 用户消息

        Yields:
            流式文本块
        """
        try:
            import google.generativeai as genai
        except ImportError:
            raise ImportError("使用官方 Gemini API 需要安装 google-generativeai 库: pip install google-generativeai")

        genai.configure(api_key=settings.GEMINI_API_KEY)
        model = genai.GenerativeModel(settings.LLM_MODEL)

        # Gemini 将系统指令和用户消息合并
        combined_prompt = f"{system_prompt}\n\n{user_message}"

        print(f"=== Gemini 官方 API 流式请求 ===")
        print(f"模型: {settings.LLM_MODEL}")
        print(f"提示词长度: {len(combined_prompt)} 字符")

        try:
            # 使用 stream=True 启用流式输出
            # Gemini API 会以 Server-Sent Events (SSE) 格式返回流式响应
            response_stream = model.generate_content(
                combined_prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=2000,
                ),
                stream=True  # 启用流式输出
            )

            print(f"=== Gemini 官方 API 流式响应开始 ===")

            # 遍历流式响应
            for chunk in response_stream:
                if chunk.text:
                    print(f"收到流式块: {chunk.text[:50]}...")
                    # 直接返回原始文本，不做任何处理
                    yield chunk.text

            print(f"=== Gemini 官方 API 流式响应结束 ===")

        except Exception as e:
            import traceback
            error_detail = f"{type(e).__name__}: {str(e)}\n{traceback.format_exc()}"
            print(f"=== Gemini 流式调用错误 ===\n{error_detail}")
            raise Exception(f"Gemini 官方 API 流式调用失败: {error_detail}")

    async def _call_relay_api(self, system_prompt: str, user_message: str) -> str:
        """
        调用中转站 API（OpenAI 兼容格式）

        Args:
            system_prompt: 系统提示词
            user_message: 用户消息

        Returns:
            LLM 生成的回答
        """
        import httpx
        import json

        url = f"{settings.BASE_URL}/v1/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {settings.API_KEY}"
        }
        data = {
            "model": settings.LLM_MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            "temperature": 0.7,
            "max_tokens": 2000,
        }

        # 打印请求调试信息
        print(f"=== 中转站 API 请求调试 ===")
        print(f"URL: {url}")
        print(f"系统提示词长度: {len(system_prompt)} 字符")
        print(f"用户消息长度: {len(user_message)} 字符")
        print(f"请求体大小: {len(json.dumps(data))} 字节")

        async with httpx.AsyncClient(
            timeout=120.0,
            verify=False,
            trust_env=False,  # 不使用环境变量中的代理设置
            follow_redirects=True,
            limits=httpx.Limits(max_keepalive_connections=5, max_connections=10)
        ) as client:
            try:
                response = await client.post(url, json=data, headers=headers)

                # 打印响应调试信息
                print(f"=== 中转站 API 响应调试 ===")
                print(f"状态码: {response.status_code}")
                print(f"响应大小: {len(response.content)} 字节")
                print(f"响应内容前500字符: {response.text[:500]}")

                response.raise_for_status()

                # 检查响应是否为空
                if not response.text or response.text.strip() == "":
                    raise Exception("API 返回了空响应")

                result = response.json()

                # 提取内容
                if "choices" in result and len(result["choices"]) > 0:
                    content = result["choices"][0]["message"]["content"]
                    print(f"提取的内容: {content[:200] if content else '(空)'}")
                    return content if content else "（模型未返回内容）"
                else:
                    raise ValueError(f"意外的响应格式: {result}")
            except httpx.HTTPStatusError as e:
                raise Exception(f"HTTP 错误: {e.response.status_code} - {e.response.text}")
            except Exception as e:
                raise Exception(f"中转站 API 调用失败: {str(e)}")

    async def _call_relay_api_stream(self, system_prompt: str, user_message: str):
        """
        调用中转站 API（流式响应）

        Args:
            system_prompt: 系统提示词
            user_message: 用户消息

        Yields:
            流式文本块
        """
        import httpx
        import json

        url = f"{settings.BASE_URL}/v1/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {settings.API_KEY}"
        }
        data = {
            "model": settings.LLM_MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            "temperature": 0.7,
            "max_tokens": 2000,
            "stream": True,
        }

        print(f"=== 中转站 API 流式请求 ===")
        print(f"URL: {url}")
        print(f"请求体: {json.dumps(data, ensure_ascii=False)}")

        async with httpx.AsyncClient(
            timeout=120.0,
            verify=False,
            trust_env=False,
            follow_redirects=True,
            limits=httpx.Limits(max_keepalive_connections=5, max_connections=10)
        ) as client:
            try:
                async with client.stream("POST", url, json=data, headers=headers) as response:
                    print(f"=== 中转站 API 流式响应 ===")
                    print(f"状态码: {response.status_code}")
                    print(f"响应头: {dict(response.headers)}")

                    response.raise_for_status()

                    # 读取 SSE 流
                    async for line in response.aiter_lines():
                        if not line.strip() or not line.startswith("data: "):
                            continue

                        data_str = line[6:]  # 去掉 "data: " 前缀

                        # 跳过 [DONE] 标记
                        if data_str.strip() == "[DONE]":
                            break

                        try:
                            chunk = json.loads(data_str)
                            if "choices" in chunk and len(chunk["choices"]) > 0:
                                delta = chunk["choices"][0].get("delta", {})
                                content = delta.get("content", "")
                                if content:
                                    print(f"收到内容块: {content[:50]}...")
                                    yield content
                        except json.JSONDecodeError as je:
                            print(f"JSON 解析错误: {je}, 数据: {data_str[:100]}")
                            continue

            except httpx.HTTPStatusError as e:
                error_msg = f"HTTP {e.response.status_code}: {e.response.text[:200]}"
                raise Exception(f"中转站 API 流式调用失败: {error_msg}")
            except Exception as e:
                import traceback
                error_detail = f"{type(e).__name__}: {str(e)}\n{traceback.format_exc()}"
                raise Exception(f"中转站 API 流式调用失败: {error_detail}")

    def _load_or_create_vector_stores(self):
        """
        阶段2优化：加载或创建三层向量数据库

        L1: 章节级 (chunk_size=2500, overlap=200)
        L2: 语义单元级 (chunk_size=1000, overlap=150)
        L3: 精细片段级 (chunk_size=500, overlap=100)
        """
        base_path = settings.CHROMA_DB_PATH
        l1_path = os.path.join(os.path.dirname(base_path), "vector_db_l1")
        l2_path = os.path.join(os.path.dirname(base_path), "vector_db_l2")
        l3_path = base_path  # L3 使用原有路径，保持兼容性

        # L1: 章节级索引
        if os.path.exists(l1_path):
            print("加载现有L1向量数据库（章节级）...")
            self.vector_store_l1 = Chroma(
                persist_directory=l1_path,
                collection_name="chroma_l1",
                embedding_function=self.embeddings
            )
        else:
            print("创建新的L1向量数据库（章节级）...")
            os.makedirs(l1_path, exist_ok=True)
            self.vector_store_l1 = Chroma(
                persist_directory=l1_path,
                collection_name="chroma_l1",
                embedding_function=self.embeddings
            )

        # L2: 语义单元级索引
        if os.path.exists(l2_path):
            print("加载现有L2向量数据库（语义单元级）...")
            self.vector_store_l2 = Chroma(
                persist_directory=l2_path,
                collection_name="chroma_l2",
                embedding_function=self.embeddings
            )
        else:
            print("创建新的L2向量数据库（语义单元级）...")
            os.makedirs(l2_path, exist_ok=True)
            self.vector_store_l2 = Chroma(
                persist_directory=l2_path,
                collection_name="chroma_l2",
                embedding_function=self.embeddings
            )

        # L3: 精细片段级索引（使用原有数据库）
        if os.path.exists(l3_path):
            print("加载现有L3向量数据库（精细片段级）...")
            self.vector_store_l3 = Chroma(
                persist_directory=l3_path,
                collection_name="langchain",
                embedding_function=self.embeddings
            )
        else:
            print("创建新的L3向量数据库（精细片段级）...")
            self.vector_store_l3 = Chroma(
                persist_directory=l3_path,
                collection_name="langchain",
                embedding_function=self.embeddings
            )

        # 保持向后兼容：使用L3作为默认vector_store
        self.vector_store = self.vector_store_l3

    async def load_pdf(self, pdf_path: str, textbook_name: str) -> dict:
        """加载PDF并创建向量索引"""
        try:
            # 加载PDF
            loader = PyPDFLoader(pdf_path)
            documents = loader.load()

            # 添加教材名称元数据
            for doc in documents:
                doc.metadata["textbook"] = textbook_name

            # 阶段1优化：切分文档（增大chunk_size保护定理完整性）
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=800,  # 500 → 800
                chunk_overlap=100,  # 50 → 100
                separators=["\n\n", "\n", "```", "。", "！", "？", ". ", "! ", "? ", " ", ""]
            )
            splits = text_splitter.split_documents(documents)

            # 阶段1优化：增强元数据
            for split in splits:
                enhance_metadata(split.metadata, split.page_content)

            # 添加到向量数据库
            self.vector_store.add_documents(splits)
            self.vector_store.persist()

            return {
                "success": True,
                "message": f"成功加载 {len(splits)} 个文本块",
                "chunks": len(splits),
                "pages": len(documents)
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"加载失败: {str(e)}"
            }

    async def load_markdown(self, md_path: str, textbook_name: str, chapter: str = None) -> dict:
        """加载Markdown并创建向量索引"""
        try:
            from langchain_community.document_loaders import TextLoader

            # 加载Markdown
            loader = TextLoader(md_path, encoding='utf-8')
            documents = loader.load()

            # 添加教材名称和章节元数据
            for doc in documents:
                doc.metadata["textbook"] = textbook_name
                doc.metadata["source"] = md_path
                if chapter:
                    doc.metadata["chapter"] = chapter

            # 阶段1优化：切分文档（增大chunk_size保护定理完整性）
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=800,  # 500 → 800
                chunk_overlap=100,  # 50 → 100
                separators=["\n\n", "\n", "```", "。", "！", "？", ". ", "! ", "? ", " ", ""]
            )
            splits = text_splitter.split_documents(documents)

            # 阶段1优化：增强元数据
            for split in splits:
                enhance_metadata(split.metadata, split.page_content)

            # 阶段1优化：改进过滤逻辑（提高最小长度阈值）
            def is_valid_chunk(text: str) -> bool:
                """检查文本块是否有效"""
                clean_text = text.strip()

                # 内容太短（从20提升到50）
                if len(clean_text) < 50:
                    return False

                # 只包含图片链接
                if clean_text.startswith("![image]") and len(clean_text) < 100:
                    return False

                # 只包含公式占位符
                if clean_text.startswith("$$") and len(clean_text) < 30:
                    return False

                # 只包含特殊字符
                special_chars = set("!@#$%^&*()_+-=[]{}|;':\",./<>?`~ \n\r")
                if len(set(clean_text) - special_chars) < 5:
                    return False

                return True

            valid_splits = [s for s in splits if is_valid_chunk(s.page_content)]
            filtered_count = len(splits) - len(valid_splits)

            # 添加到向量数据库
            self.vector_store.add_documents(valid_splits)
            self.vector_store.persist()

            return {
                "success": True,
                "message": f"成功加载 {len(valid_splits)} 个文本块（过滤了 {filtered_count} 个无效块）",
                "chunks": len(valid_splits),
                "filtered": filtered_count
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"加载失败: {str(e)}"
            }

    async def load_markdown_directory(self, directory_path: str, textbook_name: str) -> dict:
        """批量加载目录下的所有Markdown文件并创建向量索引"""
        try:
            from langchain_community.document_loaders import TextLoader
            import glob

            # 获取所有markdown文件
            md_files = glob.glob(os.path.join(directory_path, "*.md"))
            md_files.sort()  # 按文件名排序

            if not md_files:
                return {
                    "success": False,
                    "message": f"目录 {directory_path} 中没有找到markdown文件"
                }

            all_valid_splits = []
            total_filtered = 0
            loaded_files = []
            failed_files = []

            # 阶段1优化：切分文档（增大chunk_size保护定理完整性）
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=800,  # 500 → 800
                chunk_overlap=100,  # 50 → 100
                separators=["\n\n", "\n", "```", "。", "！", "？", ". ", "! ", "? ", " ", ""]
            )

            # 阶段1优化：改进过滤逻辑（提高最小长度阈值）
            def is_valid_chunk(text: str) -> bool:
                """检查文本块是否有效"""
                clean_text = text.strip()

                # 放宽长度限制但保证质量（从10提升到50）
                if len(clean_text) < 50:
                    return False

                # 只包含图片链接且长度很短
                if clean_text.startswith("![image]") and len(clean_text) < 100:
                    return False

                # 只包含公式且长度很短
                if clean_text.startswith("$$") and len(clean_text) < 30:
                    return False

                # 需要至少5个非空白字符（保证有实质内容）
                non_space_chars = set(clean_text.replace(" ", "").replace("\n", "").replace("\r", "").replace("\t", ""))
                if len(non_space_chars) < 5:
                    return False

                return True

            # 处理每个文件
            for md_file in md_files:
                try:
                    # 提取章节信息（从文件名）
                    filename = os.path.basename(md_file)
                    chapter = filename.replace('.md', '')

                    # 加载Markdown
                    loader = TextLoader(md_file, encoding='utf-8')
                    documents = loader.load()

                    # 添加教材名称和章节元数据
                    for doc in documents:
                        doc.metadata["textbook"] = textbook_name
                        doc.metadata["source"] = md_file
                        doc.metadata["chapter"] = chapter

                    # 切分文档
                    splits = text_splitter.split_documents(documents)

                    # 阶段1优化：增强元数据
                    for split in splits:
                        enhance_metadata(split.metadata, split.page_content)

                    # 过滤无效内容
                    valid_splits = [s for s in splits if is_valid_chunk(s.page_content)]
                    filtered_count = len(splits) - len(valid_splits)

                    all_valid_splits.extend(valid_splits)
                    total_filtered += filtered_count
                    loaded_files.append({
                        "filename": filename,
                        "chapter": chapter,
                        "chunks": len(valid_splits)
                    })

                except Exception as e:
                    failed_files.append({
                        "filename": os.path.basename(md_file),
                        "error": str(e)
                    })
                    continue

            # 批量添加到向量数据库
            if all_valid_splits:
                self.vector_store.add_documents(all_valid_splits)
                self.vector_store.persist()

            result_msg = f"成功加载 {len(loaded_files)} 个文件，共 {len(all_valid_splits)} 个文本块"
            if total_filtered > 0:
                result_msg += f"（过滤了 {total_filtered} 个无效块）"
            if failed_files:
                result_msg += f"，{len(failed_files)} 个文件加载失败"

            return {
                "success": True,
                "message": result_msg,
                "files_count": len(loaded_files),
                "chunks": len(all_valid_splits),
                "filtered": total_filtered,
                "loaded_files": loaded_files,
                "failed_files": failed_files
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"加载失败: {str(e)}"
            }

    async def search_similar(
        self,
        query: str,
        k: int = 3,
        include_exercises: bool = True,
        include_answers: bool = True
    ) -> List[Document]:
        """
        搜索相似内容（方案3：支持过滤）

        Args:
            query: 查询文本
            k: 返回结果数量
            include_exercises: 是否包含习题
            include_answers: 是否包含答案解析

        Returns:
            检索结果列表
        """
        # 构建过滤条件
        where = {"$and": []}

        if not include_exercises:
            where["$and"].append({"content_type": {"$ne": "exercise"}})

        if not include_answers:
            where["$and"].append({"content_type": {"$ne": "answer_explanation"}})

        # 执行搜索
        if where["$and"]:
            results = self.vector_store.similarity_search(
                query,
                k=k,
                filter=where
            )
        else:
            results = self.vector_store.similarity_search(query, k=k)

        return results

    async def get_all_chapters(self, textbook_dir: str = './data/textbooks/advanced_math') -> List[str]:
        """获取所有章节列表"""
        try:
            if not os.path.exists(textbook_dir):
                return []

            md_files = sorted([f for f in os.listdir(textbook_dir) if f.endswith('.md')])
            chapters = [f.replace('.md', '') for f in md_files]
            return chapters
        except Exception:
            return []

    async def _rewrite_query_with_history(
        self,
        contents: List[dict],
        max_history_turns: int = 3
    ) -> str:
        """
        基于对话历史重写查询，解决指代消解问题

        例如：
        - 历史问："什么是导数？"
        - 当前问："它有什么性质？"
        - 重写为："导数的性质"

        Args:
            contents: Gemini API 格式的对话历史
            max_history_turns: 考虑最近几轮对话（默认3轮）

        Returns:
            str: 重写后的查询，如果失败则返回原查询
        """
        # 提取当前查询
        last_msg = contents[-1] if contents else {"parts": [{}]}
        current_query = ""
        for part in last_msg.get("parts", []):
            if "text" in part:
                current_query = part["text"]
                break

        # 性能优化：检查查询重写缓存
        if self.cache_manager.rewrite.enabled:
            cached_rewritten = self.cache_manager.rewrite.get(contents, current_query)
            if cached_rewritten is not None:
                print(f"[Query Rewrite Cache Hit] {current_query[:30]}... -> {cached_rewritten[:30]}...")
                return cached_rewritten

        if not contents or len(contents) < 2:
            # 没有历史，无需重写
            return current_query if current_query else ""

        # 提取最近几轮对话
        recent_contents = contents[-max_history_turns*2:] if len(contents) > max_history_turns*2 else contents

        # 构造对话文本
        conversation = []
        for content in recent_contents:
            role = content.get("role", "user")
            for part in content.get("parts", []):
                if "text" in part:
                    conversation.append(f"{role}: {part['text']}")

        conversation_text = "\n".join(conversation)

        # 提取当前问题
        last_message = contents[-1]
        current_query = ""
        for part in last_message.get("parts", []):
            if "text" in part:
                current_query = part["text"]
                break

        # 如果当前问题没有指代词（它、这个、那个等），直接返回
        pronoun_patterns = ["它", "这个", "那个", "其", "它们", "这些", "那些"]
        if not any(p in current_query for p in pronoun_patterns):
            return current_query

        # 构造重写提示词
        rewrite_prompt = f"""你是一个查询重写助手。请根据对话历史，将用户的当前问题重写为一个完整的、独立的问题，使其能够理解其中的指代关系。

对话历史：
{conversation_text}

当前问题：{current_query}

请仅输出重写后的问题，不要添加任何解释或额外文字。例如：
- 如果当前问题是"它有什么性质"，历史中提到了"导数"，则输出"导数的性质"
- 如果当前问题是"怎么计算它"，历史中提到了"定积分"，则输出"定积分怎么计算"
"""

        try:
            # 调用 LLM 进行查询重写
            if settings.API_PROVIDER == "official":
                rewritten_query = await self._call_gemini_official(
                    system_prompt="你是一个专业的查询重写助手，擅长理解对话历史并重写查询。",
                    user_message=rewrite_prompt
                )
            else:
                rewritten_query = await self._call_relay_api(
                    system_prompt="你是一个专业的查询重写助手，擅长理解对话历史并重写查询。",
                    user_message=rewrite_prompt
                )

            # 清理结果
            rewritten_query = rewritten_query.strip()

            # 如果重写结果为空或与原查询相同，返回原查询
            if not rewritten_query or rewritten_query == current_query:
                return current_query

            print(f"[Query Rewrite] 原查询: {current_query} -> 重写后: {rewritten_query}")

            # 存储到缓存
            self.cache_manager.rewrite.set(contents, current_query, rewritten_query)

            return rewritten_query

        except Exception as e:
            print(f"[Query Rewrite] 重写失败: {e}，使用原查询")
            return current_query

    async def chat(
        self,
        query: str,
        use_rag: bool = True,
        use_hybrid_search: bool = False,
        mode: str = "quick",
        include_exercises: bool = False,
        include_answers: bool = False
    ) -> dict:
        """
        对话功能 - 使用LLM生成回答（方案3：支持过滤习题和答案）

        Args:
            query: 用户查询
            use_rag: 是否使用RAG
            use_hybrid_search: 是否使用混合检索（阶段2优化）
            mode: 聊天模式（quick=速通模式，deep=深度模式）
            include_exercises: 是否包含习题内容（默认False）
            include_answers: 是否包含答案解析（默认False）
        """
        # 智能检测：如果查询明确要求习题，自动调整过滤参数
        exercise_keywords = ['习题', '练习', '练习题', '做题', '例题', '总练习']
        answer_keywords = ['答案', '解答', '解析', '详细解答']

        query_lower = query.lower()
        wants_exercises = any(kw in query for kw in exercise_keywords)
        wants_answers = any(kw in query for kw in answer_keywords)

        # 如果用户明确要求习题，自动设置过滤参数
        if wants_exercises:
            include_exercises = True
            if wants_answers:
                include_answers = True

        # 根据模式设置系统提示词（使用 A2UI 协议）
        system_prompt = _build_a2ui_system_prompt(mode)

        # 根据模式调整检索数量
        k = 3 if mode == "quick" else 5

        # 检测是否是询问章节列表的问题
        chapter_keywords = ['哪些章节', '有什么章节', '章节列表', '所有章节', '目录', '章节目录']
        is_chapter_query = any(keyword in query for keyword in chapter_keywords)

        if use_rag and is_chapter_query:
            # 获取所有章节
            chapters = await self.get_all_chapters()

            if chapters:
                # 格式化章节列表
                chapter_list = "\n".join([f"{i+1}. {chapter}" for i, chapter in enumerate(chapters)])

                # 使用LLM生成友好的回答（结合模式）
                context = f"教材包含以下章节：\n\n{chapter_list}\n\n请基于以上章节信息回答学生的问题。"

                messages = [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"参考内容：\n{context}\n\n问题：{query}"}
                ]

                try:
                    # 使用直接 HTTP 调用替代 LangChain
                    answer = await self._call_llm_api(system_prompt, f"参考内容：\n{context}\n\n问题：{query}")

                    return {
                        "answer": answer,
                        "sources": [],
                        "retrieval_method": "none",
                        "mode": mode
                    }
                except Exception as e:
                    # 如果LLM调用失败，直接返回章节列表
                    return {
                        "answer": f"《高等数学（下册）》包含以下 {len(chapters)} 个章节：\n\n{chapter_list}",
                        "sources": [],
                        "retrieval_method": "none",
                        "mode": mode
                    }

        if use_rag:
            # 性能优化：检查检索结果缓存
            cached_result = self.cache_manager.retrieval.get(query, mode, include_exercises, include_answers)
            if cached_result is not None:
                docs = cached_result["docs"]
                print(f"[Retrieval Cache Hit] 查询: {query[:30]}... -> {len(docs)} 个文档")
            else:
                # 缓存未命中，执行实际检索
                # 智能检测：如果查询明确要求习题，使用专用检索
                exercise_keywords = ['习题', '练习', '练习题', '做题', '例题', '总练习']
                answer_keywords = ['答案', '解答', '解析', '详细解答']

                query_lower = query.lower()
                wants_exercises = any(kw in query for kw in exercise_keywords)
                wants_answers = any(kw in query for kw in answer_keywords)

                # 阶段2优化：选择检索方法
                if use_hybrid_search:
                    # 使用混合检索（层次化索引）
                    docs = await self.hybrid_search(query, k=k, include_exercises=include_exercises, include_answers=include_answers)
                    retrieval_method = "hybrid"
                else:
                    # 使用传统检索
                    # 如果用户明确要求习题，构建专用过滤条件
                    if wants_exercises:
                        # 只检索习题和答案文件
                        docs = self.vector_store.similarity_search(
                            query,
                            k=k,
                            filter={"$or": [
                                {"file_category": "exercise"},
                                {"file_category": "answer"}
                            ]}
                        )
                        retrieval_method = "exercise_only"
                    else:
                        docs = await self.search_similar(query, k=k, include_exercises=include_exercises, include_answers=include_answers)
                        retrieval_method = "traditional"

                # 存储到缓存
                sources = []
                if docs:
                    for doc in docs:
                        source = {
                            "textbook": doc.metadata.get("textbook", "未知"),
                            "chapter": doc.metadata.get("chapter", "未知"),
                            "level": doc.metadata.get("level", "L3"),
                            "content_type": doc.metadata.get("content_type", "unknown"),
                            "file_category": doc.metadata.get("file_category", "content")
                        }
                        sources.append(source)

                self.cache_manager.retrieval.set(query, docs, sources, mode, include_exercises, include_answers)

            if not docs:
                return {
                    "answer": "抱歉，我在教材中找不到相关内容。请尝试换个问法或上传更多教材。",
                    "sources": [],
                    "retrieval_method": retrieval_method,
                    "mode": mode
                }

            # 组装上下文
            context_parts = []
            for doc in docs:
                level = doc.metadata.get("level", "L3")
                content_type = doc.metadata.get("content_type", "unknown")
                source_info = f"[来源: {doc.metadata.get('textbook', '未知')} | 层级:{level} | 类型:{content_type}]"
                context_parts.append(f"{source_info}\n{doc.page_content}")

            context = "\n\n".join(context_parts)

            sources = []
            for doc in docs:
                source = {
                    "textbook": doc.metadata.get("textbook", "未知"),
                    "chapter": doc.metadata.get("chapter", "未知"),
                    "level": doc.metadata.get("level", "L3"),
                    "content_type": doc.metadata.get("content_type", "unknown"),
                    "has_formula": doc.metadata.get("has_formula", False),
                    "content": doc.page_content[:200] + "..."
                }
                sources.append(source)

            try:
                # 使用直接 HTTP 调用替代 LangChain
                answer = await self._call_llm_api(system_prompt, f"参考内容：\n{context}\n\n问题：{query}")

                return {
                    "answer": answer,
                    "sources": sources,
                    "retrieval_method": retrieval_method,
                    "mode": mode
                }
            except Exception as e:
                # 如果LLM调用失败，返回原始检索内容和详细错误
                import traceback
                error_detail = f"{str(e)}\n\n{traceback.format_exc()}"
                return {
                    "answer": f"LLM调用失败，返回检索到的原始内容：\n\n{context}\n\n错误信息：{error_detail}",
                    "sources": sources,
                    "retrieval_method": retrieval_method,
                    "mode": mode
                }
        else:
            return {
                "answer": "RAG模式已关闭",
                "sources": [],
                "retrieval_method": "none",
                "mode": mode
            }

    async def chat_stream(
        self,
        query: str,
        use_rag: bool = True,
        use_hybrid_search: bool = False,
        mode: str = "quick",
        include_exercises: bool = False,
        include_answers: bool = False
    ):
        """
        流式对话功能 - 生成流式响应

        Args:
            query: 用户查询
            use_rag: 是否使用RAG
            use_hybrid_search: 是否使用混合检索
            mode: 聊天模式（quick=速通模式，deep=深度模式）
            include_exercises: 是否包含习题内容
            include_answers: 是否包含答案解析

        Yields:
            dict: 流式响应块 {"type": "chunk/done/error", ...}
        """
        # 智能检测
        exercise_keywords = ['习题', '练习', '练习题', '做题', '例题', '总练习']
        answer_keywords = ['答案', '解答', '解析', '详细解答']

        query_lower = query.lower()
        wants_exercises = any(kw in query for kw in exercise_keywords)
        wants_answers = any(kw in query for kw in answer_keywords)

        if wants_exercises:
            include_exercises = True
            if wants_answers:
                include_answers = True

        # 根据模式设置系统提示词（使用 A2UI 协议）
        system_prompt = _build_a2ui_system_prompt(mode)

        k = 3 if mode == "quick" else 5
        context = ""
        sources = []
        retrieval_method = "none"

        # 检测是否是询问章节列表的问题
        chapter_keywords = ['哪些章节', '有什么章节', '章节列表', '所有章节', '目录', '章节目录']
        is_chapter_query = any(keyword in query for keyword in chapter_keywords)

        if use_rag and not is_chapter_query:
            # 执行检索（复用现有逻辑）
            if use_hybrid_search:
                docs = await self.hybrid_search(query, k=k, include_exercises=include_exercises, include_answers=include_answers)
                retrieval_method = "hybrid"
            else:
                if wants_exercises:
                    docs = self.vector_store.similarity_search(
                        query,
                        k=k,
                        filter={"$or": [
                            {"file_category": "exercise"},
                            {"file_category": "answer"}
                        ]}
                    )
                    retrieval_method = "exercise_only"
                else:
                    docs = await self.search_similar(query, k=k, include_exercises=include_exercises, include_answers=include_answers)
                    retrieval_method = "traditional"

            if not docs:
                yield {
                    "type": "chunk",
                    "content": "抱歉，我在教材中找不到相关内容。请尝试换个问法或上传更多教材。"
                }
                yield {"type": "done", "done": True}
                return

            # 组装上下文
            context_parts = []
            for doc in docs:
                level = doc.metadata.get("level", "L3")
                content_type = doc.metadata.get("content_type", "unknown")
                source_info = f"[来源: {doc.metadata.get('textbook', '未知')} | 层级:{level} | 类型:{content_type}]"
                context_parts.append(f"{source_info}\n{doc.page_content}")

            context = "\n\n".join(context_parts)

            for doc in docs:
                source = {
                    "textbook": doc.metadata.get("textbook", "未知"),
                    "chapter": doc.metadata.get("chapter", "未知"),
                    "level": doc.metadata.get("level", "L3"),
                    "content_type": doc.metadata.get("content_type", "unknown"),
                    "has_formula": doc.metadata.get("has_formula", False),
                    "content": doc.page_content[:200] + "..."
                }
                sources.append(source)

        # 流式调用 LLM API
        try:
            if settings.API_PROVIDER == "official":
                # 使用 Gemini 官方 API 的真正流式输出
                user_message = f"参考内容：\n{context}\n\n问题：{query}" if context else query

                async for chunk in self._call_gemini_official_stream(system_prompt, user_message):
                    yield {"type": "chunk", "content": chunk}

                yield {"type": "done", "done": True, "sources": sources}

            else:
                # 使用中转站 API 的流式响应
                user_message = f"参考内容：\n{context}\n\n问题：{query}" if context else query

                async for chunk in self._call_relay_api_stream(system_prompt, user_message):
                    yield {"type": "chunk", "content": chunk}

                yield {"type": "done", "done": True, "sources": sources}

        except Exception as e:
            yield {
                "type": "error",
                "message": f"LLM 调用失败: {str(e)}"
            }

    # ============ 阶段2优化：层次化索引方法 ============

    def _split_by_heading(self, documents: List[Document], level: str = "#") -> List[Document]:
        """
        按Markdown标题层级切分文档

        Args:
            documents: 文档列表
            level: 标题层级（"#" 一级标题，"##" 二级标题，"###" 三级标题）

        Returns:
            切分后的文档列表
        """
        from typing import List

        result_docs = []
        level_count = level.count("#")

        for doc in documents:
            content = doc.page_content
            metadata = doc.metadata.copy()
            lines = content.split("\n")

            current_section = []
            current_title = ""
            current_lines = 0

            for line in lines:
                # 检测是否是指定层级的标题
                if line.startswith(level) and not line.startswith(level + "#"):
                    # 保存当前section
                    if current_section:
                        section_content = "\n".join(current_section)
                        section_metadata = metadata.copy()
                        section_metadata["section_title"] = current_title
                        section_metadata["heading_level"] = level
                        result_docs.append(Document(page_content=section_content, metadata=section_metadata))

                    # 开始新section
                    current_section = [line]
                    current_title = line.strip()
                    current_lines = 1
                else:
                    current_section.append(line)
                    current_lines += 1

            # 保存最后一个section
            if current_section:
                section_content = "\n".join(current_section)
                section_metadata = metadata.copy()
                section_metadata["section_title"] = current_title
                section_metadata["heading_level"] = level
                result_docs.append(Document(page_content=section_content, metadata=section_metadata))

        return result_docs

    async def _index_level(
        self,
        documents: List[Document],
        level: str,
        chunk_size: int,
        chunk_overlap: int,
        textbook_name: str,
        file_category: str = 'content'
    ) -> dict:
        """
        构建单层索引（方案1：支持文件类别）

        Args:
            documents: 文档列表
            level: 层级标识（L1, L2, L3）
            chunk_size: 分块大小
            chunk_overlap: 重叠大小
            textbook_name: 教材名称
            file_category: 文件类别（content/exercise/answer）

        Returns:
            索引结果
        """
        try:
            # 切分文档
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=chunk_size,
                chunk_overlap=chunk_overlap,
                separators=["\n\n", "\n", "```", "。", "！", "？", ". ", "! ", "? ", " ", ""]
            )
            splits = text_splitter.split_documents(documents)

            # 增强元数据
            for split in splits:
                split.metadata["level"] = level
                split.metadata["textbook"] = textbook_name
                enhance_metadata(split.metadata, split.page_content, file_category)

            # 过滤无效内容
            def is_valid_chunk(text: str) -> bool:
                clean_text = text.strip()
                if len(clean_text) < 50:
                    return False
                if clean_text.startswith("![image]") and len(clean_text) < 100:
                    return False
                if clean_text.startswith("$$") and len(clean_text) < 30:
                    return False
                special_chars = set("!@#$%^&*()_+-=[]{}|;':\",./<>?`~ \n\r")
                if len(set(clean_text) - special_chars) < 5:
                    return False
                return True

            valid_splits = [s for s in splits if is_valid_chunk(s.page_content)]

            # 选择对应的向量存储
            vector_store = {
                "L1": self.vector_store_l1,
                "L2": self.vector_store_l2,
                "L3": self.vector_store_l3
            }.get(level, self.vector_store_l3)

            # 添加到向量数据库
            if valid_splits:
                vector_store.add_documents(valid_splits)
                vector_store.persist()

            return {
                "success": True,
                "level": level,
                "chunks": len(valid_splits),
                "filtered": len(splits) - len(valid_splits)
            }
        except Exception as e:
            return {
                "success": False,
                "level": level,
                "error": str(e)
            }

    async def build_hierarchical_index(
        self,
        md_path: str,
        textbook_name: str,
        chapter: str = None,
        file_category: str = 'content'
    ) -> dict:
        """
        阶段2优化：构建三层索引（方案1：支持文件类别）

        L1: 章节级（按 # 标题切分，chunk_size=2500）
        L2: 语义单元级（按 ## ### 标题切分，chunk_size=1000）
        L3: 精细片段级（chunk_size=500）

        Args:
            md_path: Markdown文件路径
            textbook_name: 教材名称
            chapter: 章节名称
            file_category: 文件类别（content/exercise/answer）

        Returns:
            构建结果
        """
        try:
            from langchain_community.document_loaders import TextLoader

            # 加载Markdown
            loader = TextLoader(md_path, encoding='utf-8')
            documents = loader.load()

            # 添加基础元数据
            for doc in documents:
                doc.metadata["textbook"] = textbook_name
                doc.metadata["source"] = md_path
                doc.metadata["file_category"] = file_category
                if chapter:
                    doc.metadata["chapter"] = chapter

            results = {}

            # L1: 按一级标题切分（# 章标题）
            chapters_l1 = self._split_by_heading(documents, level="#")
            result_l1 = await self._index_level(chapters_l1, "L1", 2500, 200, textbook_name, file_category)
            results["L1"] = result_l1

            # L2: 按二级/三级标题切分（## ### 小节）
            sections_l2 = self._split_by_heading(documents, level="##")
            result_l2 = await self._index_level(sections_l2, "L2", 1000, 150, textbook_name, file_category)
            results["L2"] = result_l2

            # L3: 精细片段（原有策略优化）
            result_l3 = await self._index_level(documents, "L3", 500, 100, textbook_name, file_category)
            results["L3"] = result_l3

            total_chunks = sum(r.get("chunks", 0) for r in results.values() if r.get("success"))

            return {
                "success": True,
                "message": f"成功构建三层索引，共 {total_chunks} 个文本块",
                "details": results,
                "total_chunks": total_chunks
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"构建失败: {str(e)}"
            }

    def _classify_query_intent(self, query: str) -> str:
        """
        阶段2优化：查询意图分类

        Args:
            query: 用户查询

        Returns:
            意图类型：overview, concept, detail
        """
        query_lower = query.lower()

        # 概览性关键词
        overview_keywords = [
            "主要内容", "讲了什么", "总结", "概述", "整体",
            "有哪些", "章节", "目录", "大纲", "体系", "框架"
        ]

        # 概念性关键词
        concept_keywords = [
            "什么是", "定义", "定理", "原理", "概念", "怎么计算",
            "步骤", "方法", "公式", "如何", "怎么"
        ]

        # 细节性关键词
        detail_keywords = [
            "具体", "详细", "举例", "说明", "解释", "为什么",
            "证明", "推导", "过程", "例题"
        ]

        if any(kw in query for kw in overview_keywords):
            return "overview"
        elif any(kw in query for kw in concept_keywords):
            return "concept"
        elif any(kw in query for kw in detail_keywords):
            return "detail"
        else:
            return "concept"  # 默认为概念性查询

    async def _search_multi_level(
        self,
        query: str,
        k_l1: int = 0,
        k_l2: int = 0,
        k_l3: int = 0,
        include_exercises: bool = True,
        include_answers: bool = True
    ) -> List[Document]:
        """
        多层级检索（方案3：支持过滤）

        Args:
            query: 查询文本
            k_l1: L1层返回数量
            k_l2: L2层返回数量
            k_l3: L3层返回数量
            include_exercises: 是否包含习题
            include_answers: 是否包含答案解析

        Returns:
            合并后的检索结果
        """
        # 性能优化：并行查询三层向量存储
        async def _async_search(store, query, k, filter_cond):
            """异步包装 similarity_search"""
            return await asyncio.to_thread(
                store.similarity_search,
                query,
                k=k,
                filter=filter_cond
            )

        # 构建过滤条件
        where = {"$and": []}
        if not include_exercises:
            where["$and"].append({"content_type": {"$ne": "exercise"}})
        if not include_answers:
            where["$and"].append({"content_type": {"$ne": "answer_explanation"}})
        filter_cond = where if where["$and"] else None

        # 构建并行任务
        tasks = []
        if k_l1 > 0 and self.vector_store_l1:
            tasks.append(_async_search(self.vector_store_l1, query, k_l1, filter_cond))
        if k_l2 > 0 and self.vector_store_l2:
            tasks.append(_async_search(self.vector_store_l2, query, k_l2, filter_cond))
        if k_l3 > 0 and self.vector_store_l3:
            tasks.append(_async_search(self.vector_store_l3, query, k=k_l3, filter=filter_cond))

        # 并行执行所有查询
        if tasks:
            search_results = await asyncio.gather(*tasks, return_exceptions=True)
            results = []
            for result in search_results:
                if isinstance(result, Exception):
                    print(f"[Multi-level Search] Error: {result}")
                else:
                    results.extend(result)
            return results
        else:
            return []

    async def hybrid_search(
        self,
        query: str,
        k: int = 5,
        include_exercises: bool = True,
        include_answers: bool = True
    ) -> List[Document]:
        """
        阶段2优化：混合检索（根据意图自动选择层级，方案3：支持过滤）

        Args:
            query: 查询文本
            k: 返回结果数量
            include_exercises: 是否包含习题
            include_answers: 是否包含答案解析

        Returns:
            检索结果
        """
        intent = self._classify_query_intent(query)

        if intent == "overview":
            # 概览性问题：主要从L1检索
            docs = await self._search_multi_level(query, k_l1=3, k_l2=2, k_l3=0,
                                                  include_exercises=include_exercises,
                                                  include_answers=include_answers)
        elif intent == "concept":
            # 概念性问题：主要从L2检索
            docs = await self._search_multi_level(query, k_l1=1, k_l2=3, k_l3=1,
                                                  include_exercises=include_exercises,
                                                  include_answers=include_answers)
        else:  # detail
            # 细节性问题：主要从L3检索
            docs = await self._search_multi_level(query, k_l1=0, k_l2=2, k_l3=3,
                                                  include_exercises=include_exercises,
                                                  include_answers=include_answers)

        # 限制返回数量
        return docs[:k] if len(docs) > k else docs

    # ========== 多轮对话支持 ==========

    def estimate_tokens(self, contents: List[dict]) -> int:
        """
        估算对话历史的 token 数量

        Args:
            contents: Gemini API 格式的 contents 数组

        Returns:
            int: 估算的 token 数量
        """
        try:
            import tiktoken
            encoder = tiktoken.get_encoding("cl100k_base")
        except ImportError:
            # 如果 tiktoken 不可用，使用简单的字符计数估算
            # 中文通常 1 token ≈ 1.5-2 字符，英文 1 token ≈ 4 字符
            total_chars = sum(
                len(str(content.get("parts", [{}])))
                for content in contents
            )
            return total_chars // 2  # 粗略估算

        total = 0
        for content in contents:
            parts = content.get("parts", [])
            for part in parts:
                if "text" in part:
                    total += len(encoder.encode(part["text"]))
                if "inline_data" in part:
                    # 图片按固定 token 计数
                    total += 256
                if "file_data" in part:
                    # 文件引用按固定 token 计数
                    total += 64

        return total

    def trim_history(
        self,
        contents: List[dict],
        max_tokens: int = 100000,
        keep_rounds: int = 20
    ) -> List[dict]:
        """
        自动截取对话历史以适应上下文窗口

        Args:
            contents: Gemini API 格式的 contents 数组
            max_tokens: 最大 token 数量
            keep_rounds: 保留的对话轮数（1 轮 = 1 个 user + 1 个 model）

        Returns:
            List[dict]: 截取后的 contents
        """
        # 首先检查是否需要截取
        estimated = self.estimate_tokens(contents)
        if estimated <= max_tokens:
            return contents

        # 计算需要保留的消息数量（keep_rounds * 2）
        max_messages = keep_rounds * 2

        # 保留最近的消息
        trimmed = contents[-max_messages:] if len(contents) > max_messages else contents

        print(f"[Context Management] Trimmed from {len(contents)} to {len(trimmed)} messages")
        print(f"[Context Management] Estimated tokens: {self.estimate_tokens(trimmed)}")

        return trimmed

    async def chat_with_history(
        self,
        contents: List[dict],
        use_rag: bool = True,
        mode: str = "quick",
        include_exercises: bool = False,
        include_answers: bool = False,
        enable_trimming: bool = True
    ) -> dict:
        """
        多轮对话功能 - 基于对话历史生成回复

        Args:
            contents: Gemini API 格式的对话历史
                [{"role": "user", "parts": [{"text": "你好"}]}, ...]
            use_rag: 是否使用 RAG 检索（仅对最后一条用户消息）
            mode: 聊天模式（quick/deep）
            include_exercises: 是否包含习题内容
            include_answers: 是否包含答案解析
            enable_trimming: 是否启用上下文窗口管理

        Returns:
            dict: {"answer": str, "sources": list, "role": "model"}
        """
        if not contents:
            raise ValueError("contents 数组不能为空")

        # 上下文窗口管理
        if enable_trimming:
            contents = self.trim_history(contents)

        # 获取最后一条用户消息
        last_message = contents[-1]
        if last_message.get("role") != "user":
            raise ValueError("最后一条消息必须来自用户（user）")

        # 提取用户消息文本
        user_text = ""
        for part in last_message.get("parts", []):
            if "text" in part:
                user_text += part["text"]

        # RAG 检索（使用查询重写解决指代消解问题）
        context = ""
        sources = []
        if use_rag:
            # 先用查询重写获取更好的检索查询
            search_query = await self._rewrite_query_with_history(contents)

            k = 3 if mode == "quick" else 5
            docs = await self.vector_store.similarity_search(search_query, k=k)
            sources = [
                {"content": doc.page_content[:200], "metadata": doc.metadata}
                for doc in docs
            ]
            context = "\n\n".join([doc.page_content for doc in docs])

        # 构造 Gemini API 请求格式
        # 将历史消息转换为 Gemini 格式
        gemini_contents = []
        for content in contents:
            parts = []
            for part in content.get("parts", []):
                if "text" in part:
                    parts.append({"text": part["text"]})
                elif "inline_data" in part:
                    parts.append({"inline_data": part["inline_data"]})
                elif "file_data" in part:
                    parts.append({"file_data": part["file_data"]})

            gemini_contents.append({
                "role": content.get("role"),
                "parts": parts
            })

        # 如果有 RAG 上下文，插入系统消息
        if context:
            system_content = {
                "role": "user",
                "parts": [{"text": f"参考以下教材内容回答问题：\n\n{context}"}]
            }
            gemini_contents.insert(0, system_content)

        # 构造提示词（使用 A2UI 协议）
        system_prompt = _build_a2ui_system_prompt(mode)

        # 合并所有内容用于单次 API 调用
        # Gemini API 使用单一 prompt 字符串
        conversation_text = ""
        for content in gemini_contents:
            role = content.get("role", "user")
            for part in content.get("parts", []):
                if "text" in part:
                    conversation_text += f"{role}: {part['text']}\n\n"

        # 调用 LLM
        if settings.API_PROVIDER == "official":
            answer = await self._call_gemini_official(system_prompt, conversation_text)
        else:
            answer = await self._call_relay_api(system_prompt, conversation_text)

        return {
            "answer": answer,
            "sources": sources,
            "role": "model",
            "mode": mode
        }

    async def stream_chat_with_history(
        self,
        contents: List[dict],
        use_rag: bool = True,
        mode: str = "quick",
        include_exercises: bool = False,
        include_answers: bool = False,
        enable_trimming: bool = True
    ):
        """
        多轮流式对话功能 - 基于对话历史流式生成回复

        Args:
            contents: Gemini API 格式的对话历史
            use_rag: 是否使用 RAG 检索
            mode: 聊天模式（quick/deep）
            include_exercises: 是否包含习题内容
            include_answers: 是否包含答案解析
            enable_trimming: 是否启用上下文窗口管理

        Yields:
            dict: 流式响应块
                {"type": "chunk", "content": str}
                {"type": "done", "sources": list, "role": "model"}
        """
        if not contents:
            raise ValueError("contents 数组不能为空")

        # 上下文窗口管理
        if enable_trimming:
            contents = self.trim_history(contents)

        # 获取最后一条用户消息
        last_message = contents[-1]
        if last_message.get("role") != "user":
            raise ValueError("最后一条消息必须来自用户（user）")

        # 提取用户消息文本
        user_text = ""
        for part in last_message.get("parts", []):
            if "text" in part:
                user_text += part["text"]

        # RAG 检索（使用查询重写解决指代消解问题）
        context = ""
        sources = []
        if use_rag:
            # 先用查询重写获取更好的检索查询
            search_query = await self._rewrite_query_with_history(contents)

            k = 3 if mode == "quick" else 5
            docs = await self.vector_store.similarity_search(search_query, k=k)
            sources = [
                {"content": doc.page_content[:200], "metadata": doc.metadata}
                for doc in docs
            ]
            context = "\n\n".join([doc.page_content for doc in docs])

        # 构造对话文本
        conversation_text = ""
        if context:
            conversation_text += f"参考内容：\n{context}\n\n"

        for content in contents:
            role = content.get("role", "user")
            for part in content.get("parts", []):
                if "text" in part:
                    conversation_text += f"{role}: {part['text']}\n\n"

        # 构造提示词（使用 A2UI 协议）
        system_prompt = _build_a2ui_system_prompt(mode)

        # 流式调用 LLM API
        try:
            if settings.API_PROVIDER == "official":
                stream_gen = self._call_gemini_official_stream(system_prompt, conversation_text)
            else:
                stream_gen = self._call_relay_api_stream(system_prompt, conversation_text)

            async for chunk in stream_gen:
                yield {
                    "type": "chunk",
                    "content": chunk
                }

            # 流式完成，返回结束标记
            yield {
                "type": "done",
                "sources": sources,
                "role": "model",
                "mode": mode
            }

        except Exception as e:
            yield {
                "type": "error",
                "message": str(e)
            }

    async def chat_with_history_router(
        self,
        contents: List[dict],
        mode: str = "quick",
        include_exercises: bool = False,
        include_answers: bool = False,
        enable_trimming: bool = True,
        enable_router: bool = True,
        routing_debug: bool = False,
        **kwargs
    ) -> dict:
        """
        支持智能路由的多轮对话

        根据问题复杂度和是否追问，智能决策是否使用 RAG 检索：
        - direct: 直接回答（不使用 RAG，不使用历史）
        - context_only: 仅使用上下文（不使用 RAG）
        - rag: 使用 RAG 检索

        Args:
            contents: Gemini API 格式的对话历史
            mode: 聊天模式（quick/deep）
            include_exercises: 是否包含习题内容
            include_answers: 是否包含答案解析
            enable_trimming: 是否启用上下文窗口管理
            enable_router: 是否启用智能路由（False 时使用原有逻辑）
            routing_debug: 是否返回路由决策信息
            **kwargs: 其他参数（兼容性）

        Returns:
            dict: {
                "answer": str,
                "sources": list,
                "role": "model",
                "mode": str,
                "routing_decision": {...}  # 仅当 routing_debug=True 时
            }
        """
        if not contents:
            raise ValueError("contents 数组不能为空")

        # 获取最后一条用户消息
        last_message = contents[-1]
        if last_message.get("role") != "user":
            raise ValueError("最后一条消息必须来自用户（user）")

        # 提取用户消息文本
        user_text = ""
        for part in last_message.get("parts", []):
            if "text" in part:
                user_text += part["text"]

        # 获取历史记录（不含最后一条用户消息）
        history = contents[:-1] if len(contents) > 1 else []

        # 路由决策
        routing_decision = None
        use_rag = True  # 默认使用 RAG（保守策略）

        if enable_router:
            routing_decision = self.router.route(
                query=user_text,
                history=history,
                enable_rag_fallback=True
            )
            use_rag = routing_decision["use_rag"]

            # 记录路由决策
            if routing_decision:
                import logging
                logger = logging.getLogger(__name__)
                logger.info(
                    f"Router decision: {routing_decision['strategy']}, "
                    f"use_rag={use_rag}, reason={routing_decision['reason']}"
                )

        # 根据路由决策调用相应的处理逻辑
        if routing_decision and routing_decision["strategy"] == "direct":
            # 策略1: 直接回答（不使用历史，不使用 RAG）
            answer = await self._direct_answer(user_text, mode)

            result = {
                "answer": answer,
                "sources": [],
                "role": "model",
                "mode": mode
            }

        elif routing_decision and routing_decision["strategy"] == "context_only":
            # 策略2: 仅使用上下文（不使用 RAG）
            if enable_trimming:
                trimmed_contents = self.trim_history(contents)
            else:
                trimmed_contents = contents

            answer = await self._context_only_answer(trimmed_contents, mode)

            result = {
                "answer": answer,
                "sources": [],
                "role": "model",
                "mode": mode
            }

        else:
            # 策略3: 使用 RAG 检索（原有逻辑）
            result = await self.chat_with_history(
                contents=contents,
                use_rag=True,
                mode=mode,
                include_exercises=include_exercises,
                include_answers=include_answers,
                enable_trimming=enable_trimming
            )

        # 如果启用调试模式，添加路由决策信息
        if routing_debug:
            # 构造路由决策信息
            decision_info = None
            if routing_decision:
                decision_info = {
                    "strategy": routing_decision["strategy"],
                    "use_rag": routing_decision["use_rag"],
                    "use_context": routing_decision["use_context"],
                    "reason": routing_decision["reason"],
                    "confidence": routing_decision["confidence"],
                    "latency_ms": routing_decision["latency_ms"],
                    "analysis": routing_decision["analysis"]
                }
            else:
                # 如果没有路由决策（enable_router=False），记录默认策略
                decision_info = {
                    "strategy": "rag",
                    "use_rag": True,
                    "use_context": True,
                    "reason": "路由未启用，使用默认 RAG 策略",
                    "confidence": 1.0,
                    "latency_ms": 0,
                    "analysis": {
                        "is_followup": False,
                        "complexity": "unknown",
                        "complexity_reasons": [],
                        "followup_reasons": []
                    }
                }

            result["routing_decision"] = decision_info

        return result

    async def _direct_answer(self, query: str, mode: str) -> str:
        """
        直接回答（不使用 RAG，不使用历史）

        Args:
            query: 用户问题
            mode: 聊天模式

        Returns:
            str: LLM 生成的回答
        """
        # 构造提示词（使用 A2UI 协议）
        system_prompt = _build_a2ui_system_prompt(mode)

        # 调用 LLM
        answer = await self._call_llm_api(system_prompt, query)

        return answer

    async def _context_only_answer(self, contents: List[dict], mode: str) -> str:
        """
        仅使用上下文回答（不使用 RAG）

        Args:
            contents: 对话历史
            mode: 聊天模式

        Returns:
            str: LLM 生成的回答
        """
        # 构造提示词
        if mode == "quick":
            system_prompt = "你是一个专业的高等数学辅导老师。请简洁准确地回答学生问题，参考对话历史进行回答。"
        else:
            system_prompt = "你是一个专业的高等数学辅导老师。请详细深入地回答学生问题，参考对话历史进行回答，包含推导过程和举例说明。"

        # 构造对话文本
        conversation_text = ""
        for content in contents:
            role = content.get("role", "user")
            for part in content.get("parts", []):
                if "text" in part:
                    conversation_text += f"{role}: {part['text']}\n\n"

        # 调用 LLM
        answer = await self._call_llm_api(system_prompt, conversation_text)

        return answer

    async def stream_chat_with_history_router(
        self,
        contents: List[dict],
        mode: str = "quick",
        include_exercises: bool = False,
        include_answers: bool = False,
        enable_trimming: bool = True,
        enable_router: bool = True,
        routing_debug: bool = False,
        **kwargs
    ):
        """
        支持智能路由的流式多轮对话

        根据问题复杂度和是否追问，智能决策是否使用 RAG 检索：
        - direct: 直接回答（不使用 RAG，不使用历史）
        - context_only: 仅使用上下文（不使用 RAG）
        - rag: 使用 RAG 检索

        Args:
            contents: Gemini API 格式的对话历史
            mode: 聊天模式（quick/deep）
            include_exercises: 是否包含习题内容
            include_answers: 是否包含答案解析
            enable_trimming: 是否启用上下文窗口管理
            enable_router: 是否启用智能路由（False 时使用原有逻辑）
            routing_debug: 是否返回路由决策信息
            **kwargs: 其他参数（兼容性）

        Yields:
            dict: 流式响应块
                {"type": "chunk", "content": str}
                {"type": "done", "sources": list, "role": "model", "mode": str, "routing_decision": dict}
        """
        if not contents:
            raise ValueError("contents 数组不能为空")

        # 获取最后一条用户消息
        last_message = contents[-1]
        if last_message.get("role") != "user":
            raise ValueError("最后一条消息必须来自用户（user）")

        # 提取用户消息文本
        user_text = ""
        for part in last_message.get("parts", []):
            if "text" in part:
                user_text += part["text"]

        # 获取历史记录（不含最后一条用户消息）
        history = contents[:-1] if len(contents) > 1 else []

        # 路由决策
        routing_decision = None

        if enable_router:
            routing_decision = self.router.route(
                query=user_text,
                history=history,
                enable_rag_fallback=True
            )

        # 根据路由决策调用相应的处理逻辑
        if routing_decision and routing_decision["strategy"] == "direct":
            # 策略1: 直接回答（不使用历史，不使用 RAG）
            async for chunk in self._stream_direct_answer(user_text, mode):
                yield chunk

            # 流式完成，返回结束标记
            done_chunk = {
                "type": "done",
                "sources": [],
                "role": "model",
                "mode": mode
            }
            if routing_debug:
                done_chunk["routing_decision"] = {
                    "strategy": routing_decision["strategy"],
                    "use_rag": routing_decision["use_rag"],
                    "use_context": routing_decision["use_context"],
                    "reason": routing_decision["reason"],
                    "confidence": routing_decision["confidence"],
                    "latency_ms": routing_decision["latency_ms"],
                    "analysis": routing_decision["analysis"]
                }
            yield done_chunk

        elif routing_decision and routing_decision["strategy"] == "context_only":
            # 策略2: 仅使用上下文（不使用 RAG）
            if enable_trimming:
                trimmed_contents = self.trim_history(contents)
            else:
                trimmed_contents = contents

            async for chunk in self._stream_context_only_answer(trimmed_contents, mode):
                yield chunk

            # 流式完成，返回结束标记
            done_chunk = {
                "type": "done",
                "sources": [],
                "role": "model",
                "mode": mode
            }
            if routing_debug:
                done_chunk["routing_decision"] = {
                    "strategy": routing_decision["strategy"],
                    "use_rag": routing_decision["use_rag"],
                    "use_context": routing_decision["use_context"],
                    "reason": routing_decision["reason"],
                    "confidence": routing_decision["confidence"],
                    "latency_ms": routing_decision["latency_ms"],
                    "analysis": routing_decision["analysis"]
                }
            yield done_chunk

        else:
            # 策略3: 使用 RAG 检索（原有逻辑）
            use_rag = True if not routing_decision else routing_decision["use_rag"]

            # 使用原有的流式方法，但需要处理路由决策
            sources = []
            first_chunk = True

            async for chunk in self.stream_chat_with_history(
                contents=contents,
                use_rag=use_rag,
                mode=mode,
                include_exercises=include_exercises,
                include_answers=include_answers,
                enable_trimming=enable_trimming
            ):
                # 保存sources（在done事件中）
                if chunk.get("type") == "done":
                    sources = chunk.get("sources", [])

                    # 如果需要路由调试信息，添加到done事件
                    if routing_debug and routing_decision:
                        chunk["routing_decision"] = {
                            "strategy": routing_decision["strategy"],
                            "use_rag": routing_decision["use_rag"],
                            "use_context": routing_decision["use_context"],
                            "reason": routing_decision["reason"],
                            "confidence": routing_decision["confidence"],
                            "latency_ms": routing_decision["latency_ms"],
                            "analysis": routing_decision["analysis"]
                        }

                yield chunk

    async def _stream_direct_answer(self, query: str, mode: str):
        """
        流式直接回答（不使用 RAG，不使用历史）

        Args:
            query: 用户问题
            mode: 聊天模式

        Yields:
            dict: 流式响应块 {"type": "chunk", "content": str}
        """
        # 构造提示词（使用 A2UI 协议）
        system_prompt = _build_a2ui_system_prompt(mode)

        # 流式调用 LLM API
        if settings.API_PROVIDER == "official":
            async for chunk in self._call_gemini_official_stream(system_prompt, query):
                yield {
                    "type": "chunk",
                    "content": chunk
                }
        else:
            async for chunk in self._call_relay_api_stream(system_prompt, query):
                yield {
                    "type": "chunk",
                    "content": chunk
                }

    async def _stream_context_only_answer(self, contents: List[dict], mode: str):
        """
        流式仅使用上下文回答（不使用 RAG）

        Args:
            contents: 对话历史
            mode: 聊天模式

        Yields:
            dict: 流式响应块 {"type": "chunk", "content": str}
        """
        # 构造提示词
        if mode == "quick":
            system_prompt = "你是一个专业的高等数学辅导老师。请简洁准确地回答学生问题，参考对话历史进行回答。"
        else:
            system_prompt = "你是一个专业的高等数学辅导老师。请详细深入地回答学生问题，参考对话历史进行回答，包含推导过程和举例说明。"

        # 构造对话文本
        conversation_text = ""
        for content in contents:
            role = content.get("role", "user")
            for part in content.get("parts", []):
                if "text" in part:
                    conversation_text += f"{role}: {part['text']}\n\n"

        # 流式调用 LLM API
        if settings.API_PROVIDER == "official":
            async for chunk in self._call_gemini_official_stream(system_prompt, conversation_text):
                yield {
                    "type": "chunk",
                    "content": chunk
                }
        else:
            async for chunk in self._call_relay_api_stream(system_prompt, conversation_text):
                yield {
                    "type": "chunk",
                    "content": chunk
                }


# 全局RAG服务实例
rag_service = RAGService()
