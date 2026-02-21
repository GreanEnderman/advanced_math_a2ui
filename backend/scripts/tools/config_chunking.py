"""
RAG系统配置文件

包含分块策略、检索参数、性能调优等所有可配置项

使用方法:
    from config_chunking import CHUNKING_CONFIG, RETRIEVAL_CONFIG

    # 获取特定场景的配置
    config = CHUNKING_CONFIG["math_textbook"]

    # 自定义配置
    custom_config = CHUNKING_CONFIG.copy()
    custom_config["math_textbook"]["chunk_size"] = 1000
"""

from typing import Dict, Any

# ============================================================================
# 分块策略配置
# ============================================================================

CHUNKING_CONFIG = {
    # 数学教材（默认优化）
    "math_textbook": {
        "description": "数学教材专用配置，已针对定理、公式优化",
        "L1": {
            "level": "章节级",
            "chunk_size": 2500,
            "chunk_overlap": 200,
            "description": "用于章节概览和跨章节关联查询"
        },
        "L2": {
            "level": "语义单元级",
            "chunk_size": 1000,
            "chunk_overlap": 150,
            "description": "用于完整定理、例题、证明的检索"
        },
        "L3": {
            "level": "精细片段级",
            "chunk_size": 500,
            "chunk_overlap": 100,
            "description": "用于具体定义、公式、细节查询"
        },
        "separators": ["\n\n", "\n", "```", "。", "！", "？", ". ", "! ", "? ", " ", ""],
        "min_chunk_length": 50,
        "content_type_detection": True
    },

    # 快速响应模式（牺牲质量换取速度）
    "fast_mode": {
        "description": "快速响应模式，适合实时查询场景",
        "L1": {
            "level": "章节级",
            "chunk_size": 2000,
            "chunk_overlap": 150,
        },
        "L2": {
            "level": "语义单元级",
            "chunk_size": 800,
            "chunk_overlap": 100,
        },
        "L3": {
            "level": "精细片段级",
            "chunk_size": 400,
            "chunk_overlap": 80,
        },
        "separators": ["\n\n", "\n", "。", "！", "？", " ", ""],
        "min_chunk_length": 30,
        "content_type_detection": False  # 关闭内容类型检测以提升速度
    },

    # 高质量模式（牺牲速度换取质量）
    "quality_mode": {
        "description": "高质量模式，适合复杂问题和深度分析",
        "L1": {
            "level": "章节级",
            "chunk_size": 3000,
            "chunk_overlap": 300,
        },
        "L2": {
            "level": "语义单元级",
            "chunk_size": 1200,
            "chunk_overlap": 200,
        },
        "L3": {
            "level": "精细片段级",
            "chunk_size": 600,
            "chunk_overlap": 120,
        },
        "separators": ["\n\n", "\n", "```", "。", "！", "？", ". ", "! ", "? ", " ", ""],
        "min_chunk_length": 80,
        "content_type_detection": True
    },

    # 单层索引模式（兼容旧版，节省存储）
    "single_layer": {
        "description": "单层索引模式，节省存储空间",
        "chunk_size": 800,
        "chunk_overlap": 100,
        "separators": ["\n\n", "\n", "```", "。", "！", "？", ". ", "! ", "? ", " ", ""],
        "min_chunk_length": 50,
        "content_type_detection": True
    }
}

# 内容类型特定配置
CONTENT_TYPE_CONFIG = {
    "definition": {
        "chunk_size": 350,
        "chunk_overlap": 50,
        "description": "定义通常简洁，不需要太大块"
    },
    "theorem": {
        "chunk_size": 1000,
        "chunk_overlap": 150,
        "description": "定理可能包含证明，需要较大块"
    },
    "example": {
        "chunk_size": 800,
        "chunk_overlap": 120,
        "description": "例题包含解答过程，需要中等大小块"
    },
    "proof": {
        "chunk_size": 1200,
        "chunk_overlap": 150,
        "description": "证明可能很长，需要最大块"
    },
    "exercise": {
        "chunk_size": 300,
        "chunk_overlap": 40,
        "description": "练习题通常简短，小块即可"
    },
    "general": {
        "chunk_size": 800,
        "chunk_overlap": 100,
        "description": "一般内容，使用默认大小"
    }
}

# ============================================================================
# 检索配置
# ============================================================================

RETRIEVAL_CONFIG = {
    # 混合检索层级分配
    "hybrid_search": {
        "overview": {
            "description": "概览性问题",
            "keywords": ["主要内容", "讲了什么", "总结", "概述", "整体", "有哪些", "章节", "目录", "大纲", "体系", "框架"],
            "level_allocation": {
                "L1": 3,  # 主要从L1检索
                "L2": 2,
                "L3": 0
            }
        },
        "concept": {
            "description": "概念性问题",
            "keywords": ["什么是", "定义", "定理", "原理", "概念", "怎么计算", "步骤", "方法", "公式", "如何", "怎么"],
            "level_allocation": {
                "L1": 1,
                "L2": 3,  # 主要从L2检索
                "L3": 1
            }
        },
        "detail": {
            "description": "细节性问题",
            "keywords": ["具体", "详细", "举例", "说明", "解释", "为什么", "证明", "推导", "过程", "例题"],
            "level_allocation": {
                "L1": 0,
                "L2": 2,
                "L3": 3  # 主要从L3检索
            }
        },
        "default": {
            "description": "默认配置",
            "level_allocation": {
                "L1": 1,
                "L2": 2,
                "L3": 2
            }
        }
    },

    # 默认检索参数
    "default_k": 5,
    "default_timeout_ms": 30000,  # 30秒超时

    # 结果重排序（可选）
    "rerank": {
        "enabled": False,  # 暂未启用
        "method": "score",  # score, diversity
        "diversity_threshold": 0.7
    }
}

# ============================================================================
# 性能优化配置
# ============================================================================

PERFORMANCE_CONFIG = {
    # 并发控制
    "max_concurrent_queries": 10,
    "query_queue_size": 100,

    # 缓存配置
    "cache": {
        "enabled": True,
        "max_size": 1000,  # 最大缓存条目数
        "ttl_seconds": 3600,  # 缓存过期时间（1小时）
        "strategy": "lru"  # lru, lfu, fifo
    },

    # 批处理
    "batch_processing": {
        "enabled": False,  # 暂未启用
        "batch_size": 10,
        "max_wait_time_ms": 100
    },

    # 向量数据库优化
    "vector_db": {
        "persist_on_every_write": True,  # 每次写入后持久化
        "index_type": "HNSW",  # HNSW, IVF, FLAT
        "search_params": {
            "HNSW": {
                "ef": 100  # HNSW搜索参数，越大越精确但越慢
            }
        }
    }
}

# ============================================================================
# 质量控制配置
# ============================================================================

QUALITY_CONFIG = {
    # 内容过滤
    "content_filter": {
        "min_length": 50,  # 最小长度阈值
        "max_length_ratio": 3.0,  # 最大长度与目标长度的比率
        "remove_images_only": True,  # 移除只有图片的块
        "remove_formulas_only": True,  # 移除只有公式的块
        "min_meaningful_chars": 5  # 最少有意义字符数
    },

    # 去重配置
    "deduplication": {
        "enabled": True,
        "method": "similarity",  # similarity, exact
        "threshold": 0.95  # 相似度阈值
    },

    # 质量评分
    "quality_scoring": {
        "enabled": False,  # 暂未启用
        "factors": {
            "formula_density": 0.2,
            "keyword_density": 0.3,
            "structure_completeness": 0.5
        }
    }
}

# ============================================================================
# 监控配置
# ============================================================================

MONITORING_CONFIG = {
    # 性能监控
    "performance": {
        "enabled": True,
        "track_latency": True,
        "track_throughput": True,
        "track_level_distribution": True,
        "track_content_type_distribution": True,
        "sampling_rate": 1.0  # 采样率，1.0表示记录所有查询
    },

    # 日志配置
    "logging": {
        "level": "INFO",  # DEBUG, INFO, WARNING, ERROR
        "log_queries": True,
        "log_errors": True,
        "log_performance": True
    },

    # 告警配置
    "alerts": {
        "enabled": False,  # 暂未启用
        "thresholds": {
            "high_latency_ms": 5000,  # 高延迟告警阈值
            "low_result_count": 1,  # 结果数过少告警阈值
            "high_error_rate": 0.1  # 高错误率告警阈值（10%）
        }
    }
}

# ============================================================================
# 预设配置场景
# ============================================================================

PRESET_SCENARIOS = {
    "production": {
        "description": "生产环境推荐配置（平衡性能和质量）",
        "chunking": CHUNKING_CONFIG["math_textbook"],
        "retrieval": RETRIEVAL_CONFIG,
        "performance": PERFORMANCE_CONFIG,
        "quality": QUALITY_CONFIG,
        "monitoring": MONITORING_CONFIG
    },

    "development": {
        "description": "开发环境配置（优先速度）",
        "chunking": CHUNKING_CONFIG["fast_mode"],
        "retrieval": RETRIEVAL_CONFIG,
        "performance": {
            **PERFORMANCE_CONFIG,
            "cache": {
                "enabled": False  # 开发时关闭缓存
            }
        },
        "quality": QUALITY_CONFIG,
        "monitoring": {
            **MONITORING_CONFIG,
            "logging": {
                "level": "DEBUG"  # 开发时使用详细日志
            }
        }
    },

    "testing": {
        "description": "测试环境配置",
        "chunking": CHUNKING_CONFIG["single_layer"],  # 使用单层索引节省空间
        "retrieval": RETRIEVAL_CONFIG,
        "performance": PERFORMANCE_CONFIG,
        "quality": QUALITY_CONFIG,
        "monitoring": {
            **MONITORING_CONFIG,
            "performance": {
                "enabled": True,
                "sampling_rate": 1.0  # 测试时记录所有查询
            }
        }
    }
}

# ============================================================================
# 配置辅助函数
# ============================================================================

def get_config(preset: str = "production") -> Dict[str, Any]:
    """
    获取预设配置

    Args:
        preset: 预设名称（production, development, testing）

    Returns:
        完整配置字典
    """
    return PRESET_SCENARIOS.get(preset, PRESET_SCENARIOS["production"])


def get_chunking_config(profile: str = "math_textbook") -> Dict[str, Any]:
    """
    获取分块配置

    Args:
        profile: 配置文件名

    Returns:
        分块配置
    """
    return CHUNKING_CONFIG.get(profile, CHUNKING_CONFIG["math_textbook"])


def get_retrieval_config() -> Dict[str, Any]:
    """获取检索配置"""
    return RETRIEVAL_CONFIG


def customize_config(
    base_config: Dict[str, Any],
    **overrides
) -> Dict[str, Any]:
    """
    自定义配置

    Args:
        base_config: 基础配置
        **overrides: 覆盖的参数

    Returns:
        自定义后的配置

    Example:
        config = customize_config(
            get_chunking_config(),
            L3__chunk_size=600,  # 修改 L3 的 chunk_size
            min_chunk_length=80   # 修改最小长度
        )
    """
    import copy
    config = copy.deepcopy(base_config)

    for key, value in overrides.items():
        # 支持嵌套键，如 "L3__chunk_size"
        if "__" in key:
            parts = key.split("__")
            current = config
            for part in parts[:-1]:
                if part not in current:
                    current[part] = {}
                current = current[part]
            current[parts[-1]] = value
        else:
            config[key] = value

    return config


# ============================================================================
# 导出配置
# ============================================================================

__all__ = [
    "CHUNKING_CONFIG",
    "CONTENT_TYPE_CONFIG",
    "RETRIEVAL_CONFIG",
    "PERFORMANCE_CONFIG",
    "QUALITY_CONFIG",
    "MONITORING_CONFIG",
    "PRESET_SCENARIOS",
    "get_config",
    "get_chunking_config",
    "get_retrieval_config",
    "customize_config"
]


if __name__ == "__main__":
    # 打印当前配置
    import json

    print("=" * 80)
    print("RAG系统配置")
    print("=" * 80)

    print("\n📦 可用分块配置:")
    for name, config in CHUNKING_CONFIG.items():
        print(f"  - {name}: {config.get('description', '无描述')}")

    print("\n🎯 可用预设场景:")
    for name, config in PRESET_SCENARIOS.items():
        print(f"  - {name}: {config.get('description', '无描述')}")

    print("\n📊 内容类型配置:")
    for name, config in CONTENT_TYPE_CONFIG.items():
        print(f"  - {name}: chunk_size={config['chunk_size']}, overlap={config['chunk_overlap']}")

    print("\n导出完整配置到 JSON...")
    with open("rag_config_export.json", "w", encoding="utf-8") as f:
        json.dump({
            "chunking": CHUNKING_CONFIG,
            "content_types": CONTENT_TYPE_CONFIG,
            "retrieval": RETRIEVAL_CONFIG,
            "performance": PERFORMANCE_CONFIG,
            "quality": QUALITY_CONFIG,
            "monitoring": MONITORING_CONFIG,
            "presets": PRESET_SCENARIOS
        }, f, ensure_ascii=False, indent=2)

    print("✅ 配置已导出到: rag_config_export.json")
