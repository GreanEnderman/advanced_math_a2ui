"""
单元测试 - Token 计数
"""
import pytest
from app.services.rag_service import RAGService
from app.schemas.conversation import Content, Part


class TestTokenCounting:
    """Token 计数测试"""

    def test_estimate_tokens_text_only(self):
        """测试纯文本 Token 估算"""
        rag = RAGService()

        contents = [
            {"role": "user", "parts": [{"text": "Hello, how are you?"}]},
            {"role": "model", "parts": [{"text": "I'm doing well, thank you!"}]}
        ]

        tokens = rag.estimate_tokens(contents)

        # 应该大于 0
        assert tokens > 0
        # 英文大约 1 token ≈ 4 字符
        # 两个消息大约 50 字符，估算应该在 10-20 之间
        assert 5 <= tokens <= 30

    def test_estimate_tokens_empty(self):
        """测试空内容的 Token 估算"""
        rag = RAGService()

        contents = [
            {"role": "user", "parts": [{"text": ""}]}
        ]

        tokens = rag.estimate_tokens(contents)

        # 空文本应该接近 0
        assert tokens >= 0

    def test_estimate_tokens_chinese(self):
        """测试中文 Token 估算"""
        rag = RAGService()

        contents = [
            {"role": "user", "parts": [{"text": "你好，世界"}]}
        ]

        tokens = rag.estimate_tokens(contents)

        # 中文大约 1 token ≈ 1.5-2 字符
        # "你好，世界" 5 个字符，估算应该 2-4 tokens
        assert tokens > 0

    def test_estimate_tokens_multimodal(self):
        """测试多模态内容 Token 估算"""
        rag = RAGService()

        contents = [
            {
                "role": "user",
                "parts": [
                    {"text": "What is this?"},
                    {
                        "inline_data": {
                            "mime_type": "image/jpeg",
                            "data": "base64data..."
                        }
                    }
                ]
            }
        ]

        tokens = rag.estimate_tokens(contents)

        # 文本 + 图片
        # 图片按 256 tokens 计算
        assert tokens >= 256  # 至少包含图片的 tokens

    def test_trim_history_no_trimming_needed(self):
        """测试不需要截取的情况"""
        rag = RAGService()

        contents = [
            {"role": "user", "parts": [{"text": "Short"}]},
            {"role": "model", "parts": [{"text": "Response"}]}
        ]

        # 设置高限制
        trimmed = rag.trim_history(contents, max_tokens=10000)

        # 不应该截取
        assert len(trimmed) == len(contents)

    def test_trim_history_with_trimming(self):
        """测试需要截取的情况"""
        rag = RAGService()

        # 创建大量内容
        contents = []
        for i in range(100):
            contents.append({
                "role": "user",
                "parts": [{"text": f"Message {i} " * 10}]
            })

        # 设置低限制
        max_tokens = 100
        keep_rounds = 20

        trimmed = rag.trim_history(
            contents,
            max_tokens=max_tokens,
            keep_rounds=keep_rounds
        )

        # 应该截取
        assert len(trimmed) < len(contents)
        # 应该保留最近的 N 轮
        assert len(trimmed) <= keep_rounds * 2

    def test_trim_history_preserve_structure(self):
        """测试截取保持结构完整性"""
        rag = RAGService()

        contents = [
            {"role": "user", "parts": [{"text": "First"}]},
            {"role": "model", "parts": [{"text": "Second"}]},
            {"role": "user", "parts": [{"text": "Third"}]},
            {"role": "model", "parts": [{"text": "Fourth"}]},
        ]

        # 截取到最近 1 轮（2 条消息）
        # 设置 max_tokens=1 以确保触发截取（因为即使4个短词也可能超过1个token）
        trimmed = rag.trim_history(contents, max_tokens=1, keep_rounds=1)

        # 应该保留最后 2 条（Third, Fourth）
        assert len(trimmed) == 2
        assert trimmed[0]["role"] == "user"
        assert trimmed[1]["role"] == "model"
        assert trimmed[0]["parts"][0]["text"] == "Third"
        assert trimmed[1]["parts"][0]["text"] == "Fourth"


class TestTokenAccuracy:
    """Token 计数准确性测试"""

    def test_estimate_vs_actual_simple(self):
        """简单文本估算与实际对比"""
        rag = RAGService()

        # 简单英文文本
        text = "Hello, world!"
        contents = [
            {"role": "user", "parts": [{"text": text}]}
        ]

        estimated = rag.estimate_tokens(contents)

        # "Hello, world!" 大约 3-4 tokens
        assert 1 <= estimated <= 10

    def test_consistency(self):
        """测试估算的一致性"""
        rag = RAGService()

        contents = [
            {"role": "user", "parts": [{"text": "Test message"}]},
            {"role": "model", "parts": [{"text": "Response"}]}
        ]

        # 多次估算应该得到相同结果
        tokens1 = rag.estimate_tokens(contents)
        tokens2 = rag.estimate_tokens(contents)

        assert tokens1 == tokens2
