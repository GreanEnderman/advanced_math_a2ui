# CLAUDE.md

本文件为 Claude Code (claude.ai/code) 在此代码库中工作时提供指导。

## 项目概述

这是 AhaTutor 的**后端服务**，基于 FastAPI 构建的 RAG（检索增强生成）系统，为高等数学辅导提供智能问答能力。系统结合了向量检索、LLM 生成、多轮对话管理和智能路由等功能。

**技术栈：**
- FastAPI（异步 Web 框架）
- LangChain（RAG 框架）
- ChromaDB（向量数据库）
- SQLAlchemy（异步 ORM）
- SQLite（会话存储）
- HuggingFace Transformers（中文嵌入模型）
- OpenAI API / Google Gemini API（LLM）

## 开发命令

```bash
# 进入后端目录
cd backend

# 创建虚拟环境（仅首次）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate.bat
# Unix/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件，填入 API 密钥

# 运行开发服务器（带热重载）
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 或直接运行
python app/main.py

# 访问 API 文档
# http://localhost:8000/docs (Swagger UI)
# http://localhost:8000/redoc (ReDoc)
```

## 架构设计

### 项目结构

```
backend/
├── app/
│   ├── main.py                    # FastAPI 应用入口
│   ├── config.py                  # 配置管理（环境变量）
│   ├── api/                       # API 路由
│   │   ├── chat.py                # 聊天端点（单轮、多轮、流式）
│   │   └── sessions.py            # 会话管理端点
│   ├── services/                  # 业务逻辑层
│   │   ├── rag_service.py         # RAG 核心服务（92KB，最复杂）
│   │   ├── router_service.py      # 智能路由服务
│   │   ├── cache_service.py       # 三层缓存服务
│   │   ├── conversation_service.py # 会话管理
│   │   ├── message_service.py     # 消息持久化
│   │   └── lock_service.py        # 会话锁（并发控制）
│   ├── models/                    # SQLAlchemy 模型
│   │   ├── conversation.py        # 会话模型
│   │   └── message.py             # 消息模型
│   ├── schemas/                   # Pydantic 模式
│   │   └── conversation.py        # 请求/响应模式
│   └── db/                        # 数据库配置
│       ├── database.py            # 异步引擎和 Session
│       └── init.py                # 数据库初始化
├── data/                          # 数据目录
│   ├── textbooks/                 # 教材存储
│   └── conversations.db           # SQLite 数据库
├── vector_db/                     # ChromaDB L3（精细片段）
├── vector_db_l1/                  # ChromaDB L1（章节级）
├── vector_db_l2/                  # ChromaDB L2（语义单元级）
├── models_cache/                  # HuggingFace 模型缓存
├── scripts/                       # 工具脚本
├── tests/                         # 测试文件
├── requirements.txt               # Python 依赖
├── .env.example                   # 环境变量模板
└── pytest.ini                     # pytest 配置
```

### 核心服务

**rag_service.py（92KB）**
- RAG 核心逻辑，最复杂的服务
- 层次化向量检索（L1/L2/L3）
- 混合检索（BM25 + 向量相似度）
- 查询重写（解决指代消解）
- 流式生成（SSE）
- A2UI 协议支持（生成交互式 UI）
- 多轮对话支持
- 智能路由集成

**router_service.py（16KB）**
- 智能路由决策
- 问题复杂度分析（简单/中等/复杂）
- 对话上下文分析（追问检测）
- 路由策略：direct（直接回答）、context_only（仅用上下文）、rag（检索）
- 基于规则的快速判断（< 5ms）

**cache_service.py（11KB）**
- 三层缓存系统
- EmbeddingCache：嵌入向量缓存（1000条，24小时）
- RewriteCache：查询重写缓存（500条，1小时）
- RetrievalCache：检索结果缓存（200条，12小时）
- 使用 TTLCache（带过期时间）

**conversation_service.py（5KB）**
- 会话 CRUD 操作
- 创建、获取、列表、删除会话
- 更新会话时间戳

**message_service.py（6KB）**
- 消息持久化
- 追加消息到会话
- 加载对话历史
- 转换为 LangChain Content 格式

**lock_service.py（4KB）**
- 会话级并发控制
- 使用 asyncio.Lock 防止同一会话的并发请求
- 自动超时释放（60秒）

### API 端点

**聊天端点（`/api/chat`）：**
- `POST /api/chat` - 单轮/多轮对话（非流式）
- `POST /api/chat/stream` - 流式对话（SSE）
- 支持参数：
  - `message` - 用户消息
  - `session_id` - 会话 ID（多轮模式）
  - `contents` - 对话历史（多轮模式）
  - `use_rag` - 是否使用 RAG
  - `use_hybrid_search` - 是否使用混合检索
  - `mode` - 聊天模式（quick/deep）
  - `enable_router` - 是否启用智能路由
  - `routing_debug` - 是否返回路由决策信息

**会话端点（`/api/sessions`）：**
- `POST /api/sessions` - 创建新会话
- `GET /api/sessions` - 列出所有会话
- `GET /api/sessions/{session_id}` - 获取会话详情
- `DELETE /api/sessions/{session_id}` - 删除会话
- `GET /api/sessions/{session_id}/messages` - 获取会话消息

**其他端点：**
- `POST /api/upload` - 上传教材（PDF/Markdown）
- `GET /api/textbooks` - 列出已上传教材
- `GET /api/health` - 健康检查
- `POST /api/count-tokens` - Token 计数

### 数据库结构

**SQLite 数据库（`data/conversations.db`）：**

**conversations 表：**
- `id` (TEXT, PK) - 会话 ID
- `title` (TEXT) - 会话标题
- `created_at` (DATETIME) - 创建时间
- `updated_at` (DATETIME) - 更新时间

**messages 表：**
- `id` (INTEGER, PK) - 消息 ID
- `conversation_id` (TEXT, FK) - 会话 ID
- `role` (TEXT) - 角色（user/model）
- `parts` (TEXT, JSON) - 消息内容（JSON 数组）
- `timestamp` (DATETIME) - 时间戳

### 向量数据库

**ChromaDB 三层索引：**

**L1（章节级）- `vector_db_l1/`：**
- 块大小：2500 字符
- 重叠：200 字符
- 用途：粗粒度检索，快速定位章节

**L2（语义单元级）- `vector_db_l2/`：**
- 块大小：1000 字符
- 重叠：150 字符
- 用途：中等粒度检索，定位语义单元

**L3（精细片段级）- `vector_db/`：**
- 块大小：500 字符
- 重叠：100 字符
- 用途：精细检索，获取具体内容

**元数据字段：**
- `textbook` - 教材名称
- `chapter` - 章节名称
- `source` - 来源文件
- `content_type` - 内容类型（definition/theorem/example/proof/exercise/general）
- `file_category` - 文件类别（content/exercise/answer）
- `has_formula` - 是否包含公式（布尔值）
- `level` - 层级（L1/L2/L3）

## 配置说明

### 环境变量（.env）

**LLM API 配置：**
```bash
# 方式1: OpenAI 兼容 API（中转站）
API_PROVIDER=relay
OPENAI_API_KEY=your_api_key
OPENAI_BASE_URL=https://api.openai.com/v1
LLM_MODEL=gpt-3.5-turbo

# 方式2: Google Gemini 官方 API
API_PROVIDER=official
GEMINI_API_KEY=your_gemini_api_key
```

**嵌入模型配置：**
```bash
# 使用本地 HuggingFace 模型（推荐）
EMBEDDING_MODEL=shibing624/text2vec-base-chinese

# 或使用 OpenAI 嵌入模型
USE_OPENAI_EMBEDDINGS=true
```

**路径配置：**
```bash
CHROMA_DB_PATH=./vector_db
TEXTBOOKS_PATH=./data/textbooks
DATABASE_URL=sqlite+aiosqlite:///./data/conversations.db
```

**功能开关：**
```bash
ENABLE_MULTI_TURN=true  # 启用多轮对话
```

**缓存配置：**
```bash
# 缓存开关
ENABLE_EMBEDDING_CACHE=true
ENABLE_REWRITE_CACHE=true
ENABLE_RETRIEVAL_CACHE=true

# 缓存大小
EMBEDDING_CACHE_SIZE=1000
REWRITE_CACHE_SIZE=500
RETRIEVAL_CACHE_SIZE=200

# 缓存过期时间（秒）
EMBEDDING_CACHE_TTL=86400    # 24小时
REWRITE_CACHE_TTL=3600       # 1小时
RETRIEVAL_CACHE_TTL=43200    # 12小时
```

**HuggingFace 配置（可选）：**
```bash
# 使用镜像站（解决国内网络问题）
HF_ENDPOINT=https://hf-mirror.com

# 模型缓存目录
HF_HOME=./models_cache
```

## 重要实现细节

### RAG 工作流程

**单轮对话：**
1. 接收用户消息
2. 生成嵌入向量（优先使用缓存）
3. 向量检索（L1/L2/L3 层次化检索）
4. 可选：混合检索（BM25 + 向量）
5. 构建提示词（包含检索结果）
6. 调用 LLM 生成回答
7. 返回回答和来源

**多轮对话：**
1. 加载对话历史（从数据库或请求）
2. 查询重写（解决指代消解，如 "它" → "导数"）
3. 可选：智能路由决策
4. 根据路由决策执行：
   - direct：直接调用 LLM，不检索
   - context_only：仅使用对话历史
   - rag：执行 RAG 检索
5. 生成回答
6. 保存消息到数据库

**流式对话：**
1. 建立 SSE 连接
2. 执行 RAG 流程（同上）
3. LLM 生成时逐块推送：
   - `{"type": "chunk", "content": "文本片段"}`
4. 完成时推送：
   - `{"type": "done", "sources": [...]}`
5. 错误时推送：
   - `{"type": "error", "message": "错误描述"}`

### 智能路由决策

**ComplexityAnalyzer（问题复杂度分析）：**
- 简单问题：定义类、概念类、打招呼
- 中等问题：特点、分类、关系
- 复杂问题：证明、推导、计算、对比、举例

**ContextAnalyzer（对话上下文分析）：**
- 检测追问模式（"那么"、"接着"、"继续"）
- 检测指代词（"它"、"这个"、"那个"）
- 判断是否需要上下文

**路由策略：**
- **direct**：简单问题 + 无需上下文 → 直接回答
- **context_only**：追问 + 有上下文 → 仅用历史
- **rag**：复杂问题 + 需要知识 → RAG 检索

### 查询重写

**目的：**
解决多轮对话中的指代消解问题。

**示例：**
```
用户1: 什么是导数？
AI: 导数是...
用户2: 它有什么性质？  ← 需要重写
重写后: 导数有什么性质？
```

**实现：**
- 使用 LLM 重写查询
- 提供对话历史作为上下文
- 缓存重写结果（1小时）

### 层次化检索

**检索策略：**
1. 先检索 L1（章节级），快速定位相关章节
2. 再检索 L2（语义单元级），定位具体段落
3. 最后检索 L3（精细片段级），获取详细内容
4. 合并去重，按相似度排序

**混合检索：**
- 向量检索：基于语义相似度
- BM25 检索：基于关键词匹配
- 融合：RRF（Reciprocal Rank Fusion）算法

### A2UI 协议

**目的：**
在聊天回复中生成交互式 UI 组件（按钮、输入框、卡片等）。

**格式：**
```
自然语言解释...

<a2ui_surface>[{"beginRendering":{"surfaceId":"quiz1","root":"card"}},{"surfaceUpdate":{"surfaceId":"quiz1","components":[...]}}]</a2ui_surface>
```

**可用组件：**
- Card、Paper、Box（容器）
- Text、Code、Badge（显示）
- Button、NumberInput（交互）
- Group（布局）

**注意事项：**
- JSON 必须是单行紧凑格式
- 组件 ID 使用简短描述性名称
- action.name 使用语义化命名

### 缓存机制

**三层缓存：**

1. **EmbeddingCache（嵌入缓存）：**
   - 缓存查询文本的嵌入向量
   - 避免重复调用嵌入模型
   - 内存占用：~3-5MB/1000条

2. **RewriteCache（重写缓存）：**
   - 缓存查询重写结果
   - 避免重复调用 LLM 重写
   - 内存占用：~1-2MB/500条

3. **RetrievalCache（检索缓存）：**
   - 缓存检索结果
   - 避免重复向量检索
   - 内存占用：~5-10MB/200条

**缓存键生成：**
使用 MD5 哈希生成缓存键，确保唯一性。

### 并发控制

**会话锁（SessionLockManager）：**
- 每个会话一个 asyncio.Lock
- 防止同一会话的并发请求
- 自动超时释放（60秒）
- 返回 409 状态码（会话忙碌）

**使用场景：**
- 多轮对话时，防止消息顺序错乱
- 流式生成时，防止重复生成

### 文档加载

**PDF 加载：**
- 使用 PyPDFLoader
- 自动提取文本和元数据
- 分块存储到三层索引

**Markdown 加载：**
- 使用 TextLoader
- 支持批量目录加载
- 自动识别章节结构

**元数据增强：**
- 自动检测内容类型（定义、定理、例题等）
- 自动检测公式（LaTeX 语法）
- 自动分类文件类别（正文、习题、答案）

## 常见开发任务

### 添加新的 API 端点

1. 在 `app/api/chat.py` 或创建新文件中定义路由
2. 使用 `@router.post()` 或 `@router.get()` 装饰器
3. 定义 Pydantic 模型用于请求/响应验证
4. 在 `app/main.py` 中注册路由：`app.include_router(your_router)`

### 修改 RAG 行为

**检索逻辑：**
编辑 `app/services/rag_service.py`：
- `search_similar()` - 单层检索
- `hierarchical_search()` - 层次化检索
- `hybrid_search()` - 混合检索

**提示词工程：**
编辑 `app/services/rag_service.py`：
- `_build_a2ui_system_prompt()` - A2UI 系统提示词
- `A2UI_COMPONENT_CATALOG` - 组件白名单
- `A2UI_PROTOCOL_RULES` - 协议规范

**分块策略：**
编辑 `app/services/rag_service.py`：
- `CHUNK_CONFIG` 字典 - 三层分块配置
- `RecursiveCharacterTextSplitter` 参数

### 修改智能路由

编辑 `app/services/router_service.py`：
- `ComplexityAnalyzer.SIMPLE_PATTERNS` - 简单问题模式
- `ComplexityAnalyzer.COMPLEX_FEATURES` - 复杂问题特征
- `ContextAnalyzer.FOLLOW_UP_PATTERNS` - 追问模式
- `RouterService.route()` - 路由决策逻辑

### 添加新的缓存类型

1. 在 `app/services/cache_service.py` 中定义新类
2. 继承 TTLCache 或自定义实现
3. 在 `CacheManager` 中注册
4. 在 `rag_service.py` 中使用

### 修改数据库模型

1. 编辑 `app/models/` 中的模型
2. 如果修改了表结构，需要迁移：
   - 删除 `data/conversations.db`
   - 重启服务，自动重建表
3. 或使用 Alembic 进行迁移（推荐生产环境）

### 测试 API

**使用 Swagger UI：**
访问 `http://localhost:8000/docs`，交互式测试 API。

**使用 curl：**
```bash
# 单轮对话
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"什么是导数","use_rag":true,"mode":"quick"}'

# 流式对话
curl -N -X POST http://localhost:8000/api/chat/stream \
  -H "Content-Type: application/json" \
  -d '{"message":"什么是导数","use_rag":true}'
```

**使用 pytest：**
```bash
# 运行所有测试
pytest

# 运行特定测试
pytest tests/test_router.py

# 显示详细输出
pytest -v -s
```

## 故障排查

### 服务无法启动

**检查虚拟环境：**
```bash
# 确认虚拟环境已激活
which python  # Unix/Mac
where python  # Windows
```

**检查依赖：**
```bash
pip install -r requirements.txt
```

**检查环境变量：**
```bash
# 确认 .env 文件存在
ls -la .env

# 检查 API 密钥
cat .env | grep API_KEY
```

**检查端口占用：**
```bash
# Unix/Mac
lsof -i :8000

# Windows
netstat -ano | findstr :8000
```

### 嵌入模型下载失败

**使用 HuggingFace 镜像：**
```bash
# 在 .env 中添加
HF_ENDPOINT=https://hf-mirror.com
```

**手动下载模型：**
```bash
# 下载到 models_cache 目录
huggingface-cli download shibing624/text2vec-base-chinese --local-dir ./models_cache
```

### 向量数据库为空

**检查教材是否上传：**
```bash
ls -la data/textbooks/
```

**重新上传教材：**
使用 `/api/upload` 端点上传 PDF 或 Markdown 文件。

**检查 ChromaDB：**
```bash
ls -la vector_db/
ls -la vector_db_l1/
ls -la vector_db_l2/
```

### 流式输出不工作

**检查 CORS 配置：**
编辑 `app/main.py`，确保允许前端域名。

**检查 SSE 格式：**
流式响应必须是 `data: {...}\n\n` 格式。

**检查客户端：**
确保客户端正确处理 `text/event-stream`。

### 会话冲突（409 错误）

**原因：**
同一会话有并发请求，被会话锁阻止。

**解决：**
- 等待前一个请求完成
- 或在客户端实现重试逻辑

**调整超时：**
编辑 `app/services/lock_service.py`，修改 `LOCK_TIMEOUT`。

### 查询重写失败

**检查 LLM API：**
确认 API 密钥有效，配额充足。

**禁用查询重写：**
在 `rag_service.py` 中注释掉重写逻辑。

**检查缓存：**
清空重写缓存，重新生成。

### 内存占用过高

**减少缓存大小：**
在 .env 中调整缓存配置：
```bash
EMBEDDING_CACHE_SIZE=500
REWRITE_CACHE_SIZE=200
RETRIEVAL_CACHE_SIZE=100
```

**禁用缓存：**
```bash
ENABLE_EMBEDDING_CACHE=false
ENABLE_REWRITE_CACHE=false
ENABLE_RETRIEVAL_CACHE=false
```

**使用更小的嵌入模型：**
```bash
EMBEDDING_MODEL=sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
```

## 性能优化

**缓存优化：**
- 启用三层缓存，减少重复计算
- 调整缓存大小和过期时间

**检索优化：**
- 使用层次化检索，减少检索范围
- 使用混合检索，提高准确率

**并发优化：**
- 使用异步 I/O（FastAPI + SQLAlchemy async）
- 使用会话锁，避免并发冲突

**模型优化：**
- 使用本地嵌入模型，减少 API 调用
- 使用更快的 LLM（如 Gemini Flash）

**数据库优化：**
- 使用索引（conversation_id）
- 定期清理旧会话

## 部署

### 生产环境配置

**使用 Gunicorn + Uvicorn：**
```bash
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

**使用 Docker：**
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**环境变量：**
- 禁用 `--reload`
- 设置 `echo=False`（SQLAlchemy）
- 配置日志级别

### Nginx 反向代理

```nginx
server {
    listen 80;
    server_name api.your-domain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;

        # SSE 支持
        proxy_http_version 1.1;
        proxy_set_header Connection "";
        proxy_buffering off;
        proxy_cache off;
    }
}
```

### 数据备份

**备份向量数据库：**
```bash
tar -czf vector_db_backup.tar.gz vector_db/ vector_db_l1/ vector_db_l2/
```

**备份 SQLite 数据库：**
```bash
cp data/conversations.db data/conversations_backup.db
```

**定期清理：**
```bash
# 删除 30 天前的会话
sqlite3 data/conversations.db "DELETE FROM conversations WHERE updated_at < datetime('now', '-30 days');"
```
