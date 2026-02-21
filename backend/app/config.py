import os
from dotenv import load_dotenv

load_dotenv()

# 设置 Hugging Face 镜像（解决国内网络问题）
if os.getenv("HF_ENDPOINT"):
    os.environ["HF_ENDPOINT"] = os.getenv("HF_ENDPOINT")

# 设置 Hugging Face 模型缓存目录（避免重复下载）
if os.getenv("HF_HOME"):
    os.environ["HF_HOME"] = os.getenv("HF_HOME")
    os.environ["TRANSFORMERS_CACHE"] = os.getenv("HF_HOME")
    os.environ["SENTENCE_TRANSFORMERS_HOME"] = os.getenv("HF_HOME")

class Settings:
    # API 提供商选择
    API_PROVIDER = os.getenv("API_PROVIDER", "relay")  # relay | official

    # 中转站配置（OpenAI 兼容格式）
    API_KEY = os.getenv("OPENAI_API_KEY", "")
    BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    LLM_MODEL = os.getenv("LLM_MODEL", "gpt-3.5-turbo")

    # 官方 Gemini API 配置
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

    # 嵌入模型
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "shibing624/text2vec-base-chinese")
    USE_OPENAI_EMBEDDINGS = os.getenv("USE_OPENAI_EMBEDDINGS", "false").lower() == "true"

    # 路径配置
    CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH", "./vector_db")
    TEXTBOOKS_PATH = os.getenv("TEXTBOOKS_PATH", "./data/textbooks")

    # 数据库配置
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./data/conversations.db")

    # 功能开关
    ENABLE_MULTI_TURN = os.getenv("ENABLE_MULTI_TURN", "true").lower() == "true"

    # ============ 缓存优化配置 ============

    # 缓存开关
    ENABLE_EMBEDDING_CACHE = os.getenv("ENABLE_EMBEDDING_CACHE", "true").lower() == "true"
    ENABLE_REWRITE_CACHE = os.getenv("ENABLE_REWRITE_CACHE", "true").lower() == "true"
    ENABLE_RETRIEVAL_CACHE = os.getenv("ENABLE_RETRIEVAL_CACHE", "true").lower() == "true"

    # 嵌入缓存配置
    EMBEDDING_CACHE_SIZE = int(os.getenv("EMBEDDING_CACHE_SIZE", "1000"))  # 最大缓存数量
    EMBEDDING_CACHE_TTL = int(os.getenv("EMBEDDING_CACHE_TTL", "86400"))  # 过期时间（秒），默认24小时

    # 查询重写缓存配置
    REWRITE_CACHE_SIZE = int(os.getenv("REWRITE_CACHE_SIZE", "500"))
    REWRITE_CACHE_TTL = int(os.getenv("REWRITE_CACHE_TTL", "3600"))  # 默认1小时

    # 检索结果缓存配置
    RETRIEVAL_CACHE_SIZE = int(os.getenv("RETRIEVAL_CACHE_SIZE", "200"))
    RETRIEVAL_CACHE_TTL = int(os.getenv("RETRIEVAL_CACHE_TTL", "43200"))  # 默认12小时

    # CORS (添加 null 以支持直接打开 HTML 文件测试)
    CORS_ORIGINS = ["http://localhost:5173", "http://localhost:3000", "null"]

settings = Settings()
