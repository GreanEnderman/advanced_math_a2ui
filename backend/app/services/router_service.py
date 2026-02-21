"""
智能对话路由服务

根据问题复杂度和对话历史智能决策：
- 简单问题 → 直接回答（不使用 RAG）
- 复杂问题 → RAG 检索
- 追问 → 优先使用对话上下文
"""
import re
import time
import hashlib
import logging
from typing import Dict, List, Optional, Tuple
from functools import lru_cache
from cachetools import TTLCache

logger = logging.getLogger(__name__)


class ComplexityAnalyzer:
    """
    问题复杂度分析器

    基于规则快速判断问题复杂度（< 5ms）
    """

    # 简单问题模式（定义类、概念类问题）
    SIMPLE_PATTERNS = [
        (r'^(什么|如何|怎么).*(定义|概念|意思|是指)', "定义类问题"),
        (r'^(什么是|Who is|What is|Who are|What are)', "简单事实查询"),
        (r'^(是|是不是|是不是)$', "确认类问题"),
        (r'^(对|否|yes|no)$', "肯定/否定"),
        (r'^(你好|hi|hello|嗨)', "打招呼"),
    ]

    # 复杂问题特征（需要推理、证明、对比等）
    COMPLEX_FEATURES = [
        (r'(证明|推导|计算|求解|解答)', "需要推导计算"),  # 放宽条件
        (r'.*(过程|步骤|方法|思路).*(证明|推导|计算|解)', "需要过程说明"),
        (r'.*(为什么|原理|机制|原因|成因)', "需要因果解释"),
        (r'.*(比较|对比|区别|差异|异同)', "需要对比分析"),
        (r'.*(例题|练习|习题|题目|测试)', "需要例题或练习"),
        (r'.*(应用|如何用|怎么用|用法)', "需要应用说明"),
        (r'.*(详细|具体|深入|展开|说说|讲讲).*(解释|说明|介绍)', "需要详细说明"),
        (r'(举例|举例说明|比如|例如)', "需要举例"),
    ]

    # 中等复杂度特征（介于简单和复杂之间）
    MEDIUM_FEATURES = [
        (r'.*(特点|性质|特征|属性)', "需要列举特征"),
        (r'.*(分类|类型|种类)', "需要分类说明"),
        (r'.*(关系|联系|区别)', "需要说明关系"),
    ]

    @staticmethod
    def analyze(query: str) -> Dict[str, any]:
        """
        分析问题复杂度

        Args:
            query: 用户问题

        Returns:
            {
                "complexity": "simple" | "medium" | "complex",
                "confidence": 0.0-1.0,
                "reasons": ["匹配的特征1", "特征2"],
                "score": int  # 匹配的特征得分
            }
        """
        query = query.strip()
        if not query:
            return {
                "complexity": "simple",
                "confidence": 1.0,
                "reasons": ["空问题"],
                "score": 0
            }

        reasons = []
        simple_score = 0
        medium_score = 0
        complex_score = 0

        # 检查简单问题模式
        for pattern, desc in ComplexityAnalyzer.SIMPLE_PATTERNS:
            if re.search(pattern, query, re.IGNORECASE):
                simple_score += 3  # 高权重
                reasons.append(desc)

        # 检查复杂问题特征
        for pattern, desc in ComplexityAnalyzer.COMPLEX_FEATURES:
            if re.search(pattern, query, re.IGNORECASE):
                complex_score += 2  # 中高权重
                reasons.append(desc)

        # 检查中等复杂度特征
        for pattern, desc in ComplexityAnalyzer.MEDIUM_FEATURES:
            if re.search(pattern, query, re.IGNORECASE):
                medium_score += 1  # 低权重
                reasons.append(desc)

        # 长度因子（问题越长，越可能是复杂的）
        length_score = 0
        query_len = len(query)
        if query_len > 50:
            length_score = 1
        if query_len > 100:
            length_score = 2
        if query_len > 200:
            length_score = 3
        if query_len > 500:
            length_score = 5  # 超长问题给予高权重

        # 综合评分
        total_score = simple_score + medium_score + complex_score + length_score

        # 决策逻辑
        if complex_score >= 2:
            # 明确是复杂问题
            complexity = "complex"
            confidence = min(0.95, 0.7 + complex_score * 0.1)
        elif simple_score >= 3 and complex_score == 0 and length_score < 3:
            # 明确是简单问题（但超长问题除外）
            complexity = "simple"
            confidence = min(0.9, 0.6 + simple_score * 0.1)
        elif length_score >= 3 or medium_score >= 1:
            # 中等复杂度（超长问题或有中等特征）
            complexity = "medium"
            confidence = 0.6
        else:
            # 默认为简单问题（保守策略）
            complexity = "simple"
            confidence = 0.5
            reasons.append("默认归类为简单问题")

        # 记录日志
        logger.debug(
            f"Complexity analysis: '{query[:30]}...' -> {complexity} "
            f"(confidence: {confidence:.2f}, scores: S={simple_score}, M={medium_score}, C={complex_score})"
        )

        return {
            "complexity": complexity,
            "confidence": confidence,
            "reasons": reasons if reasons else ["无明显特征"],
            "score": total_score
        }


class FollowupDetector:
    """
    追问检测器

    结合规则和语义分析检测追问
    """

    # 指代词（中文和英文）
    REFERENCE_WORDS = [
        "它", "它们", "这个", "那个", "这些", "那些",
        "他", "她", "这里", "那里", "前者", "后者",
        "this", "that", "these", "those", "it", "they",
        "here", "there", "former", "latter"
    ]

    # 追问模式
    FOLLOWUP_PATTERNS = [
        (r'^(那|那么|然后|接着|后来|还有|另外)', "承接词开头"),
        (r'(具体|详细|展开|深入).*(说说|讲讲|解释|说明)', "要求展开"),
        (r'(还有|其他|另外|别的).*(呢|吗|呢\?)', "追问其他"),
        (r'(再|又).*(说一遍|讲一遍|解释一遍)', "要求重复"),
    ]

    # 问题长度阈值（太短且包含指代词，更可能是追问）
    SHORT_QUERY_THRESHOLD = 20

    @staticmethod
    def detect(query: str, history: List[dict]) -> Dict[str, any]:
        """
        检测是否为追问

        Args:
            query: 当前问题
            history: 对话历史（Gemini API 格式）

        Returns:
            {
                "is_followup": bool,
                "confidence": 0.0-1.0,
                "method": "rule_based" | "no_history",
                "related_topic": str | None,
                "reasons": ["判定依据1", "依据2"]
            }
        """
        query = query.strip()
        reasons = []
        followup_score = 0

        # 没有历史记录，不可能是追问
        if not history or len(history) == 0:
            return {
                "is_followup": False,
                "confidence": 1.0,
                "method": "no_history",
                "related_topic": None,
                "reasons": ["无对话历史"]
            }

        # 1. 检查指代词
        has_reference = False
        for word in FollowupDetector.REFERENCE_WORDS:
            if word in query.lower():
                has_reference = True
                followup_score += 2
                reasons.append(f"包含指代词: {word}")
                break

        # 2. 检查追问模式
        for pattern, desc in FollowupDetector.FOLLOWUP_PATTERNS:
            if re.search(pattern, query, re.IGNORECASE):
                followup_score += 2
                reasons.append(desc)

        # 3. 问题长度因子
        is_short_query = len(query) < FollowupDetector.SHORT_QUERY_THRESHOLD
        if is_short_query and has_reference:
            followup_score += 1
            reasons.append("短问题且包含指代词")

        # 4. 提取上一轮的话题
        last_user_message = None
        last_model_message = None

        for msg in reversed(history):
            if msg.get("role") == "user" and last_user_message is None:
                last_user_message = msg
            elif msg.get("role") == "model" and last_model_message is None:
                last_model_message = msg

        # 尝试提取相关话题
        related_topic = None
        if last_user_message:
            text_parts = last_user_message.get("parts", [])
            if text_parts:
                topic = text_parts[0].get("text", "")[:50]
                related_topic = topic if topic else None

        # 决策：分数 >= 2 认为是追问
        is_followup = followup_score >= 2
        confidence = min(0.95, 0.5 + followup_score * 0.15)

        if not reasons:
            reasons.append("无追问特征")

        # 记录日志
        logger.debug(
            f"Followup detection: '{query[:30]}...' -> {is_followup} "
            f"(confidence: {confidence:.2f}, score: {followup_score})"
        )

        return {
            "is_followup": is_followup,
            "confidence": confidence,
            "method": "rule_based",
            "related_topic": related_topic,
            "reasons": reasons
        }


class RouterService:
    """
    智能对话路由服务

    根据问题复杂度和是否追问，决策使用哪种回答策略：
    - direct: 直接回答（不使用 RAG，不使用历史）
    - context_only: 仅使用上下文（不使用 RAG）
    - rag: 使用 RAG 检索
    """

    # 路由策略定义
    STRATEGY_DIRECT = "direct"
    STRATEGY_CONTEXT_ONLY = "context_only"
    STRATEGY_RAG = "rag"

    def __init__(self, enable_cache: bool = True, cache_size: int = 500, cache_ttl: int = 3600):
        """
        初始化路由服务

        Args:
            enable_cache: 是否启用决策缓存
            cache_size: 缓存大小（默认500）
            cache_ttl: 缓存过期时间（秒，默认1小时）
        """
        self.complexity_analyzer = ComplexityAnalyzer()
        self.followup_detector = FollowupDetector()
        self.enable_cache = enable_cache

        # 性能优化：路由决策缓存
        if enable_cache:
            self.route_cache = TTLCache(maxsize=cache_size, ttl=cache_ttl)
        else:
            self.route_cache = None

        # 统计信息
        self.stats = {
            "total_routes": 0,
            "direct_count": 0,
            "context_only_count": 0,
            "rag_count": 0,
            "cache_hits": 0
        }

    def route(
        self,
        query: str,
        history: List[dict],
        enable_rag_fallback: bool = True
    ) -> Dict[str, any]:
        """
        路由决策

        决策树：
        1. 如果是追问 → context_only（优先上下文）
        2. 如果是简单问题 → direct（直接回答）
        3. 如果是复杂问题 → rag（使用 RAG）
        4. 默认 → rag（保守策略）

        Args:
            query: 用户问题
            history: 对话历史（Gemini API 格式）
            enable_rag_fallback: 是否启用 RAG 回退（低置信度时使用 RAG）

        Returns:
            {
                "strategy": "direct" | "context_only" | "rag",
                "use_rag": bool,
                "use_context": bool,
                "reason": str,
                "confidence": float,
                "analysis": {
                    "is_followup": bool,
                    "complexity": str,
                    "complexity_reasons": list,
                    "followup_reasons": list
                }
            }
        """
        start_time = time.time()

        # 性能优化：检查路由决策缓存
        if self.enable_cache and self.route_cache is not None:
            # 使用查询文本的前100字符生成缓存键
            cache_key = hashlib.md5(query[:100].encode('utf-8')).hexdigest()
            cached_result = self.route_cache.get(cache_key)
            if cached_result is not None:
                self.stats["cache_hits"] += 1
                logger.info(f"Routing cache hit for: {query[:30]}...")
                return cached_result

        # 1. 检测是否为追问
        followup_result = self.followup_detector.detect(query, history)

        # 2. 分析问题复杂度
        complexity_result = self.complexity_analyzer.analyze(query)

        # 3. 路由决策
        strategy = None
        use_rag = False
        use_context = len(history) > 0
        reason = ""
        confidence = 0.0

        # 决策树
        if followup_result["is_followup"]:
            # 追问 → 优先使用上下文
            strategy = RouterService.STRATEGY_CONTEXT_ONLY
            use_rag = False
            use_context = True
            confidence = followup_result["confidence"]
            reason = f"检测到追问: {', '.join(followup_result['reasons'])}"

        elif complexity_result["complexity"] == "simple":
            # 简单问题 → 直接回答
            strategy = RouterService.STRATEGY_DIRECT
            use_rag = False
            use_context = False
            confidence = complexity_result["confidence"]
            reason = f"简单问题: {', '.join(complexity_result['reasons'])}"

        else:
            # 复杂或中等复杂度 → 使用 RAG
            strategy = RouterService.STRATEGY_RAG
            use_rag = True
            use_context = True
            confidence = complexity_result["confidence"]
            reason = f"复杂问题: {', '.join(complexity_result['reasons'])}"

        # 低置信度回退策略
        if enable_rag_fallback and confidence < 0.6 and strategy != RouterService.STRATEGY_RAG:
            logger.info(f"Low confidence ({confidence:.2f}), falling back to RAG")
            strategy = RouterService.STRATEGY_RAG
            use_rag = True
            use_context = True
            reason += " [低置信度回退到 RAG]"

        # 更新统计
        self.stats["total_routes"] += 1
        if strategy == RouterService.STRATEGY_DIRECT:
            self.stats["direct_count"] += 1
        elif strategy == RouterService.STRATEGY_CONTEXT_ONLY:
            self.stats["context_only_count"] += 1
        else:
            self.stats["rag_count"] += 1

        latency_ms = (time.time() - start_time) * 1000

        # 记录日志
        logger.info(
            f"Routing decision: {strategy} (use_rag={use_rag}, use_context={use_context}), "
            f"confidence={confidence:.2f}, latency={latency_ms:.2f}ms"
        )

        result = {
            "strategy": strategy,
            "use_rag": use_rag,
            "use_context": use_context,
            "reason": reason,
            "confidence": confidence,
            "latency_ms": round(latency_ms, 2),
            "analysis": {
                "is_followup": followup_result["is_followup"],
                "complexity": complexity_result["complexity"],
                "complexity_reasons": complexity_result["reasons"],
                "followup_reasons": followup_result["reasons"]
            }
        }

        # 存储到缓存
        if self.enable_cache and self.route_cache is not None:
            cache_key = hashlib.md5(query[:100].encode('utf-8')).hexdigest()
            self.route_cache[cache_key] = result

        return result

    def get_stats(self) -> Dict[str, any]:
        """获取路由统计信息"""
        total = self.stats["total_routes"]
        if total == 0:
            return self.stats

        return {
            **self.stats,
            "direct_rate": round(self.stats["direct_count"] / total * 100, 2),
            "context_only_rate": round(self.stats["context_only_count"] / total * 100, 2),
            "rag_rate": round(self.stats["rag_count"] / total * 100, 2)
        }

    def reset_stats(self):
        """重置统计信息"""
        self.stats = {
            "total_routes": 0,
            "direct_count": 0,
            "context_only_count": 0,
            "rag_count": 0
        }


# 全局路由服务实例
router_service = RouterService()
