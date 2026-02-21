"""
A/B测试框架 - 对比新旧检索策略

用于评估优化后的检索效果

使用方法:
    python ab_test_retrieval.py
"""

import asyncio
import sys
import os
from typing import List, Dict, Any
from datetime import datetime

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.rag_service import RAGService
from langchain_core.documents import Document


# 测试查询集（覆盖不同类型的问题）
TEST_QUERIES = [
    # 概览性问题（应匹配L1）
    {
        "query": "多元函数微分学的主要内容是什么？",
        "type": "overview",
        "expected_keywords": ["多元函数", "微分", "极限", "连续", "偏导数"]
    },
    {
        "query": "第8章讲了哪些概念？",
        "type": "overview",
        "expected_keywords": ["邻域", "极限", "连续", "偏导数", "全微分"]
    },

    # 概念性问题（应匹配L2）
    {
        "query": "什么是多元函数的极限？",
        "type": "concept",
        "expected_keywords": ["极限", "定义", "邻域", "距离"]
    },
    {
        "query": "二重积分的计算步骤是什么？",
        "type": "concept",
        "expected_keywords": ["二重积分", "计算", "直角坐标", "极坐标"]
    },
    {
        "query": "格林公式的具体形式？",
        "type": "concept",
        "expected_keywords": ["格林公式", "曲线积分", "二重积分"]
    },

    # 细节性问题（应匹配L3）
    {
        "query": "邻域的定义是什么？",
        "type": "detail",
        "expected_keywords": ["邻域", "定义", "距离", "点"]
    },
    {
        "query": "偏导数的几何意义是什么？",
        "type": "detail",
        "expected_keywords": ["偏导数", "几何", "切线", "斜率"]
    },

    # 跨章节问题（应匹配L1+L2）
    {
        "query": "一元函数和多元函数的微分有什么区别？",
        "type": "cross_chapter",
        "expected_keywords": ["一元函数", "多元函数", "微分", "偏导数", "区别"]
    }
]


def calculate_relevance_score(doc: Document, expected_keywords: List[str]) -> float:
    """
    计算文档的相关性得分

    Args:
        doc: 文档
        expected_keywords: 期望的关键词列表

    Returns:
        相关性得分 (0-1)
    """
    content = doc.page_content.lower()
    matched_keywords = sum(1 for kw in expected_keywords if kw.lower() in content)
    return matched_keywords / len(expected_keywords) if expected_keywords else 0


def calculate_theorem_completeness(doc: Document) -> bool:
    """
    检查定理是否完整

    Args:
        doc: 文档

    Returns:
        定理是否完整
    """
    content = doc.page_content
    content_type = doc.metadata.get("content_type", "unknown")

    # 如果是定理类型，检查是否包含完整要素
    if content_type == "theorem":
        has_statement = "定理" in content or "引理" in content
        has_formula = "$$" in content or "公式" in content
        has_condition = "若" in content or "设" in content or "当" in content

        # 定理应该至少包含陈述和条件
        return has_statement and (has_formula or has_condition)

    return True  # 非定理类型默认完整


def evaluate_results(
    query: str,
    results: List[Document],
    expected_keywords: List[str],
    query_type: str
) -> Dict[str, Any]:
    """
    评估检索结果

    Args:
        query: 查询文本
        results: 检索结果
        expected_keywords: 期望的关键词
        query_type: 查询类型

    Returns:
        评估指标
    """
    if not results:
        return {
            "query": query,
            "query_type": query_type,
            "result_count": 0,
            "avg_relevance": 0,
            "max_relevance": 0,
            "theorem_completeness_rate": 0,
            "level_distribution": {}
        }

    # 计算相关性得分
    relevance_scores = [
        calculate_relevance_score(doc, expected_keywords)
        for doc in results
    ]

    # 计算定理完整性
    theorem_completeness = [
        calculate_theorem_completeness(doc)
        for doc in results
        if doc.metadata.get("content_type") == "theorem"
    ]

    # 统计层级分布
    level_dist = {}
    for doc in results:
        level = doc.metadata.get("level", "unknown")
        level_dist[level] = level_dist.get(level, 0) + 1

    return {
        "query": query,
        "query_type": query_type,
        "result_count": len(results),
        "avg_relevance": sum(relevance_scores) / len(relevance_scores),
        "max_relevance": max(relevance_scores),
        "theorem_completeness_rate": (
            sum(theorem_completeness) / len(theorem_completeness)
            if theorem_completeness else 1.0
        ),
        "level_distribution": level_dist
    }


async def run_ab_test(rag_service: RAGService) -> Dict[str, Any]:
    """
    运行A/B测试

    Args:
        rag_service: RAG服务实例

    Returns:
        测试结果
    """
    print("=" * 80)
    print("A/B测试 - 对比新旧检索策略")
    print("=" * 80)

    results = {
        "old_strategy": [],
        "new_strategy": [],
        "summary": {}
    }

    # 测试旧策略（传统检索）
    print("\n🔍 测试旧策略（传统 similarity_search）")
    print("-" * 80)

    for test_case in TEST_QUERIES:
        query = test_case["query"]
        query_type = test_case["type"]
        expected_keywords = test_case["expected_keywords"]

        print(f"\n查询 [{query_type}]: {query}")

        # 使用传统检索
        docs_old = await rag_service.search_similar(query, k=5)
        eval_old = evaluate_results(query, docs_old, expected_keywords, query_type)

        results["old_strategy"].append(eval_old)

        print(f"  结果数: {eval_old['result_count']}")
        print(f"  平均相关性: {eval_old['avg_relevance']:.2%}")
        print(f"  最高相关性: {eval_old['max_relevance']:.2%}")
        print(f"  定理完整率: {eval_old['theorem_completeness_rate']:.2%}")

    # 测试新策略（混合检索）
    print("\n🚀 测试新策略（hybrid_search 层次化）")
    print("-" * 80)

    for test_case in TEST_QUERIES:
        query = test_case["query"]
        query_type = test_case["type"]
        expected_keywords = test_case["expected_keywords"]

        print(f"\n查询 [{query_type}]: {query}")

        # 使用混合检索
        docs_new = await rag_service.hybrid_search(query, k=5)
        eval_new = evaluate_results(query, docs_new, expected_keywords, query_type)

        results["new_strategy"].append(eval_new)

        print(f"  结果数: {eval_new['result_count']}")
        print(f"  平均相关性: {eval_new['avg_relevance']:.2%}")
        print(f"  最高相关性: {eval_new['max_relevance']:.2%}")
        print(f"  定理完整率: {eval_new['theorem_completeness_rate']:.2%}")
        print(f"  层级分布: {eval_new['level_distribution']}")

    # 计算总结
    print("\n" + "=" * 80)
    print("📊 测试总结")
    print("=" * 80)

    old_avg_relevance = sum(r["avg_relevance"] for r in results["old_strategy"]) / len(results["old_strategy"])
    new_avg_relevance = sum(r["avg_relevance"] for r in results["new_strategy"]) / len(results["new_strategy"])

    old_theorem_completeness = sum(r["theorem_completeness_rate"] for r in results["old_strategy"]) / len(results["old_strategy"])
    new_theorem_completeness = sum(r["theorem_completeness_rate"] for r in results["new_strategy"]) / len(results["new_strategy"])

    improvement_relevance = ((new_avg_relevance - old_avg_relevance) / old_avg_relevance * 100) if old_avg_relevance > 0 else 0
    improvement_completeness = ((new_theorem_completeness - old_theorem_completeness) / old_theorem_completeness * 100) if old_theorem_completeness > 0 else 0

    results["summary"] = {
        "old_avg_relevance": old_avg_relevance,
        "new_avg_relevance": new_avg_relevance,
        "improvement_relevance": improvement_relevance,
        "old_theorem_completeness": old_theorem_completeness,
        "new_theorem_completeness": new_theorem_completeness,
        "improvement_completeness": improvement_completeness
    }

    print(f"\n📈 平均相关性得分:")
    print(f"   旧策略: {old_avg_relevance:.2%}")
    print(f"   新策略: {new_avg_relevance:.2%}")
    print(f"   提升:   {improvement_relevance:+.1f}%")

    print(f"\n📐 定理完整率:")
    print(f"   旧策略: {old_theorem_completeness:.2%}")
    print(f"   新策略: {new_theorem_completeness:.2%}")
    print(f"   提升:   {improvement_completeness:+.1f}%")

    # 按查询类型分析
    print(f"\n🔍 按查询类型分析:")
    for query_type in ["overview", "concept", "detail", "cross_chapter"]:
        old_scores = [r["avg_relevance"] for r in results["old_strategy"] if r["query_type"] == query_type]
        new_scores = [r["avg_relevance"] for r in results["new_strategy"] if r["query_type"] == query_type]

        if old_scores and new_scores:
            old_avg = sum(old_scores) / len(old_scores)
            new_avg = sum(new_scores) / len(new_scores)
            improvement = ((new_avg - old_avg) / old_avg * 100) if old_avg > 0 else 0

            print(f"   {query_type:15s}: {old_avg:.2%} → {new_avg:.2%} ({improvement:+.1f}%)")

    return results


async def main():
    """主函数"""
    try:
        # 初始化RAG服务
        print("🔧 初始化RAG服务...")
        rag_service = RAGService()
        print("✅ RAG服务初始化完成\n")

        # 运行A/B测试
        results = await run_ab_test(rag_service)

        # 保存结果
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        result_file = f"ab_test_results_{timestamp}.txt"

        with open(result_file, "w", encoding="utf-8") as f:
            f.write("=" * 80 + "\n")
            f.write("A/B测试结果\n")
            f.write("=" * 80 + "\n\n")

            f.write(f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

            f.write("总结:\n")
            f.write("-" * 80 + "\n")
            summary = results["summary"]
            f.write(f"平均相关性: {summary['old_avg_relevance']:.2%} → {summary['new_avg_relevance']:.2%} ({summary['improvement_relevance']:+.1f}%)\n")
            f.write(f"定理完整率: {summary['old_theorem_completeness']:.2%} → {summary['new_theorem_completeness']:.2%} ({summary['improvement_completeness']:+.1f}%)\n\n")

            f.write("\n详细结果:\n")
            f.write("-" * 80 + "\n")

            for i, (old, new) in enumerate(zip(results["old_strategy"], results["new_strategy"])):
                f.write(f"\n{i+1}. {old['query']} ({old['query_type']})\n")
                f.write(f"   旧策略: 相关性={old['avg_relevance']:.2%}, 完整率={old['theorem_completeness_rate']:.2%}\n")
                f.write(f"   新策略: 相关性={new['avg_relevance']:.2%}, 完整率={new['theorem_completeness_rate']:.2%}\n")
                f.write(f"   层级分布: {new['level_distribution']}\n")

        print(f"\n💾 测试结果已保存到: {result_file}")

    except Exception as e:
        print(f"\n❌ 发生错误: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n⚠️  用户中断操作")
    except Exception as e:
        print(f"\n\n❌ 发生错误: {str(e)}")
