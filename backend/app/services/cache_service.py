"""
缓存服务 - 为 RAG 系统提供多层缓存优化

提供三种缓存类型：
1. EmbeddingCache - 嵌入向量缓存
2. RewriteCache - 查询重写结果缓存
3. RetrievalCache - 检索结果缓存
"""

import hashlib
import logging
from typing import List, Optional, Dict, Any
from cachetools import TTLCache

logger = logging.getLogger(__name__)


class EmbeddingCache:
    """
    嵌入向量缓存

    缓存查询文本的嵌入向量，避免重复计算
    预期内存占用: ~3-5MB/1000个查询
    """

    def __init__(self, max_size: int = 1000, ttl: int = 86400, enabled: bool = True):
        """
        初始化嵌入缓存

        Args:
            max_size: 最大缓存数量（默认1000）
            ttl: 缓存过期时间（秒，默认24小时）
            enabled: 是否启用缓存
        """
        self.enabled = enabled
        if enabled:
            self.cache = TTLCache(maxsize=max_size, ttl=ttl)
            logger.info(f"EmbeddingCache initialized: max_size={max_size}, ttl={ttl}s")
        else:
            self.cache = None
            logger.info("EmbeddingCache disabled")

    def get_key(self, text: str) -> str:
        """生成缓存键"""
        return hashlib.md5(text.encode('utf-8')).hexdigest()

    def get(self, text: str) -> Optional[List[float]]:
        """
        获取缓存的嵌入向量

        Args:
            text: 查询文本

        Returns:
            嵌入向量（768维数组）或 None
        """
        if not self.enabled:
            return None

        vector = self.cache.get(self.get_key(text))
        if vector is not None:
            logger.debug(f"Embedding cache hit for: {text[:30]}...")
        return vector

    def set(self, text: str, vector: List[float]) -> None:
        """
        存储嵌入向量到缓存

        Args:
            text: 查询文本
            vector: 嵌入向量
        """
        if not self.enabled:
            return

        self.cache[self.get_key(text)] = vector
        logger.debug(f"Embedding cache set for: {text[:30]}...")

    def clear(self) -> None:
        """清空缓存"""
        if self.cache:
            self.cache.clear()
            logger.info("EmbeddingCache cleared")

    def stats(self) -> Dict[str, Any]:
        """获取缓存统计信息"""
        if not self.enabled or not self.cache:
            return {"enabled": False}

        return {
            "enabled": True,
            "size": len(self.cache),
            "max_size": self.cache.maxsize,
            "usage_percent": round(len(self.cache) / self.cache.maxsize * 100, 2)
        }


class RewriteCache:
    """
    查询重写结果缓存

    缓存多轮对话中的查询重写结果，避免重复调用 LLM
    预期内存占用: ~1-2MB/500个重写
    """

    def __init__(self, max_size: int = 500, ttl: int = 3600, enabled: bool = True):
        """
        初始化查询重写缓存

        Args:
            max_size: 最大缓存数量（默认500）
            ttl: 缓存过期时间（秒，默认1小时）
            enabled: 是否启用缓存
        """
        self.enabled = enabled
        if enabled:
            self.cache = TTLCache(maxsize=max_size, ttl=ttl)
            logger.info(f"RewriteCache initialized: max_size={max_size}, ttl={ttl}s")
        else:
            self.cache = None
            logger.info("RewriteCache disabled")

    def get_key(self, history: List[Dict], query: str) -> str:
        """
        生成缓存键

        使用最近一条用户消息 + 当前查询生成键
        """
        if not history:
            last_msg = ""
        else:
            # 获取最后一条用户消息
            last_msg = ""
            for msg in reversed(history):
                if msg.get("role") == "user":
                    parts = msg.get("parts", [])
                    if parts and isinstance(parts[0], dict):
                        last_msg = parts[0].get("text", "")[:100]  # 限制长度
                    break

        content = f"{last_msg}:{query}"
        return hashlib.md5(content.encode('utf-8')).hexdigest()

    def get(self, history: List[Dict], query: str) -> Optional[str]:
        """
        获取缓存的重写查询

        Args:
            history: 对话历史
            query: 当前查询

        Returns:
            重写后的查询或 None
        """
        if not self.enabled:
            return None

        rewritten = self.cache.get(self.get_key(history, query))
        if rewritten is not None:
            logger.debug(f"Rewrite cache hit for: {query[:30]}...")
        return rewritten

    def set(self, history: List[Dict], query: str, rewritten: str) -> None:
        """
        存储重写结果到缓存

        Args:
            history: 对话历史
            query: 原始查询
            rewritten: 重写后的查询
        """
        if not self.enabled:
            return

        self.cache[self.get_key(history, query)] = rewritten
        logger.debug(f"Rewrite cache set: {query[:30]}... -> {rewritten[:30]}...")

    def clear(self) -> None:
        """清空缓存"""
        if self.cache:
            self.cache.clear()
            logger.info("RewriteCache cleared")

    def stats(self) -> Dict[str, Any]:
        """获取缓存统计信息"""
        if not self.enabled or not self.cache:
            return {"enabled": False}

        return {
            "enabled": True,
            "size": len(self.cache),
            "max_size": self.cache.maxsize,
            "usage_percent": round(len(self.cache) / self.cache.maxsize * 100, 2)
        }


class RetrievalCache:
    """
    检索结果缓存

    缓存完整的检索结果（文档 + sources），完全跳过检索过程
    预期内存占用: ~10-20MB/200个结果
    """

    def __init__(self, max_size: int = 200, ttl: int = 43200, enabled: bool = True):
        """
        初始化检索结果缓存

        Args:
            max_size: 最大缓存数量（默认200）
            ttl: 缓存过期时间（秒，默认12小时）
            enabled: 是否启用缓存
        """
        self.enabled = enabled
        if enabled:
            self.cache = TTLCache(maxsize=max_size, ttl=ttl)
            logger.info(f"RetrievalCache initialized: max_size={max_size}, ttl={ttl}s")
        else:
            self.cache = None
            logger.info("RetrievalCache disabled")

    def get_key(
        self,
        query: str,
        mode: str = "quick",
        include_exercises: bool = False,
        include_answers: bool = False
    ) -> str:
        """生成缓存键"""
        params = f"{query}:{mode}:{include_exercises}:{include_answers}"
        return hashlib.md5(params.encode('utf-8')).hexdigest()

    def get(
        self,
        query: str,
        mode: str = "quick",
        include_exercises: bool = False,
        include_answers: bool = False
    ) -> Optional[Dict[str, Any]]:
        """
        获取缓存的检索结果

        Args:
            query: 查询文本
            mode: 检索模式（quick/deep）
            include_exercises: 是否包含习题
            include_answers: 是否包含答案

        Returns:
            {
                "docs": List[Document],
                "sources": List[dict],
                "from_cache": True
            }
            或 None
        """
        if not self.enabled:
            return None

        result = self.cache.get(self.get_key(query, mode, include_exercises, include_answers))
        if result is not None:
            result["from_cache"] = True
            logger.debug(f"Retrieval cache hit for: {query[:30]}...")
        return result

    def set(
        self,
        query: str,
        docs: List,
        sources: List[dict],
        mode: str = "quick",
        include_exercises: bool = False,
        include_answers: bool = False
    ) -> None:
        """
        存储检索结果到缓存

        Args:
            query: 查询文本
            docs: 检索到的文档列表
            sources: 来源信息
            mode: 检索模式
            include_exercises: 是否包含习题
            include_answers: 是否包含答案
        """
        if not self.enabled:
            return

        self.cache[self.get_key(query, mode, include_exercises, include_answers)] = {
            "docs": docs,
            "sources": sources,
            "from_cache": False
        }
        logger.debug(f"Retrieval cache set for: {query[:30]}... ({len(docs)} docs)")

    def clear(self) -> None:
        """清空缓存"""
        if self.cache:
            self.cache.clear()
            logger.info("RetrievalCache cleared")

    def stats(self) -> Dict[str, Any]:
        """获取缓存统计信息"""
        if not self.enabled or not self.cache:
            return {"enabled": False}

        return {
            "enabled": True,
            "size": len(self.cache),
            "max_size": self.cache.maxsize,
            "usage_percent": round(len(self.cache) / self.cache.maxsize * 100, 2)
        }


class CacheManager:
    """
    缓存管理器 - 统一管理所有缓存

    提供统一的接口来管理和监控所有缓存
    """

    def __init__(
        self,
        embedding_cache_size: int = 1000,
        embedding_cache_ttl: int = 86400,
        rewrite_cache_size: int = 500,
        rewrite_cache_ttl: int = 3600,
        retrieval_cache_size: int = 200,
        retrieval_cache_ttl: int = 43200,
        enable_embedding_cache: bool = True,
        enable_rewrite_cache: bool = True,
        enable_retrieval_cache: bool = True
    ):
        """
        初始化缓存管理器

        Args:
            embedding_cache_size: 嵌入缓存大小
            embedding_cache_ttl: 嵌入缓存TTL
            rewrite_cache_size: 重写缓存大小
            rewrite_cache_ttl: 重写缓存TTL
            retrieval_cache_size: 检索缓存大小
            retrieval_cache_ttl: 检索缓存TTL
            enable_embedding_cache: 是否启用嵌入缓存
            enable_rewrite_cache: 是否启用重写缓存
            enable_retrieval_cache: 是否启用检索缓存
        """
        self.embedding = EmbeddingCache(embedding_cache_size, embedding_cache_ttl, enable_embedding_cache)
        self.rewrite = RewriteCache(rewrite_cache_size, rewrite_cache_ttl, enable_rewrite_cache)
        self.retrieval = RetrievalCache(retrieval_cache_size, retrieval_cache_ttl, enable_retrieval_cache)

        logger.info("CacheManager initialized with all caches")

    def clear_all(self) -> None:
        """清空所有缓存"""
        self.embedding.clear()
        self.rewrite.clear()
        self.retrieval.clear()
        logger.info("All caches cleared")

    def get_stats(self) -> Dict[str, Any]:
        """获取所有缓存的统计信息"""
        return {
            "embedding": self.embedding.stats(),
            "rewrite": self.rewrite.stats(),
            "retrieval": self.retrieval.stats()
        }

    def log_stats(self) -> None:
        """记录缓存统计信息到日志"""
        stats = self.get_stats()
        logger.info(f"Cache stats: {stats}")
