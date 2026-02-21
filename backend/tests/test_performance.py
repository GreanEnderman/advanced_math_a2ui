"""
RAG 系统性能基准测试

用于测试缓存优化前后的性能对比
"""
import asyncio
import time
import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.services.rag_service import rag_service
from app.services.router_service import router_service
from app.config import settings


class PerformanceBenchmark:
    """性能基准测试工具"""

    def __init__(self):
        self.results = []

    async def test_single_query(self, query: str, use_rag: bool = True, mode: str = "quick") -> float:
        """
        测试单个查询的响应时间

        Args:
            query: 查询文本
            use_rag: 是否使用RAG
            mode: 聊天模式

        Returns:
            响应时间（毫秒）
        """
        start = time.time()
        await rag_service.chat(
            query=query,
            use_rag=use_rag,
            mode=mode
        )
        elapsed = (time.time() - start) * 1000
        return elapsed

    async def test_query_batch(self, queries: list, test_name: str, repeat: int = 1):
        """
        测试一批查询的性能

        Args:
            queries: 查询列表
            test_name: 测试名称
            repeat: 重复次数
        """
        print(f"\n{'='*60}")
        print(f"测试场景: {test_name}")
        print(f"{'='*60}")

        all_times = []
        cache_warmup = True  # 第一次运行用于预热缓存

        for round_num in range(repeat):
            print(f"\n第 {round_num + 1} 轮测试:")
            round_times = []

            for i, query in enumerate(queries):
                start = time.time()
                try:
                    await rag_service.chat(query=query, use_rag=True, mode="quick")
                    elapsed = (time.time() - start) * 1000
                    round_times.append(elapsed)

                    cache_status = "(缓存预热)" if cache_warmup else ""
                    print(f"  [{i+1}] {query[:40]}... - {elapsed:.2f}ms {cache_status}")
                except Exception as e:
                    print(f"  [{i+1}] {query[:40]}... - 错误: {e}")
                    round_times.append(0)

            cache_warmup = False  # 预热完成后关闭标记

            if round_times:
                avg_time = sum(round_times) / len(round_times)
                min_time = min(round_times)
                max_time = max(round_times)
                print(f"\n本轮统计:")
                print(f"  平均响应时间: {avg_time:.2f}ms")
                print(f"  最快响应: {min_time:.2f}ms")
                print(f"  最慢响应: {max_time:.2f}ms")
                all_times.extend(round_times)

        # 计算总体统计
        if all_times:
            overall_avg = sum(all_times) / len(all_times)
            overall_min = min(all_times)
            overall_max = max(all_times)

            print(f"\n总体统计:")
            print(f"  总查询数: {len(all_times)}")
            print(f"  平均响应时间: {overall_avg:.2f}ms")
            print(f"  最快响应: {overall_min:.2f}ms")
            print(f"  最慢响应: {overall_max:.2f}ms")

            self.results.append({
                "test_name": test_name,
                "count": len(all_times),
                "avg_ms": round(overall_avg, 2),
                "min_ms": round(overall_min, 2),
                "max_ms": round(overall_max, 2)
            })

    async def test_cache_hit_rate(self):
        """测试缓存命中率"""
        print(f"\n{'='*60}")
        print(f"缓存命中率测试")
        print(f"{'='*60}")

        # 同一个查询重复10次
        query = "什么是导数？"
        times = []

        print(f"\n重复查询: {query}")
        for i in range(10):
            start = time.time()
            await rag_service.chat(query=query, use_rag=True, mode="quick")
            elapsed = (time.time() - start) * 1000
            times.append(elapsed)
            cache_indicator = "✓ 命中" if i > 0 else "  首次"
            print(f"  第 {i+1} 次: {elapsed:.2f}ms {cache_indicator}")

        # 计算性能提升
        if len(times) > 1:
            first_time = times[0]
            avg_cached_time = sum(times[1:]) / (len(times) - 1)
            improvement = ((first_time - avg_cached_time) / first_time) * 100

            print(f"\n缓存性能分析:")
            print(f"  首次查询: {first_time:.2f}ms")
            print(f"  缓存命中平均: {avg_cached_time:.2f}ms")
            print(f"  性能提升: {improvement:.1f}%")

    async def test_router_performance(self):
        """测试路由服务性能"""
        print(f"\n{'='*60}")
        print(f"路由服务性能测试")
        print(f"{'='*60}")

        test_queries = [
            "什么是导数？",  # 简单问题
            "证明拉格朗日中值定理",  # 复杂问题
            "它有什么应用？",  # 追问
            "你好",  # 问候
        ]

        for query in test_queries:
            start = time.time()
            result = router_service.route(query, [])
            elapsed = (time.time() - start) * 1000
            print(f"  查询: {query[:30]}")
            print(f"    策略: {result['strategy']}")
            print(f"    原因: {result['reason'][:50]}...")
            print(f"    响应时间: {elapsed:.2f}ms\n")

    def print_summary(self):
        """打印测试总结"""
        print(f"\n{'='*60}")
        print(f"性能测试总结")
        print(f"{'='*60}\n")

        for result in self.results:
            print(f"测试场景: {result['test_name']}")
            print(f"  查询数量: {result['count']}")
            print(f"  平均响应: {result['avg_ms']}ms")
            print(f"  响应范围: {result['min_ms']}ms - {result['max_ms']}ms")
            print()

    def print_cache_stats(self):
        """打印缓存统计信息"""
        print(f"\n{'='*60}")
        print(f"缓存统计信息")
        print(f"{'='*60}\n")

        stats = rag_service.cache_manager.get_stats()
        print("嵌入缓存:")
        print(f"  启用: {stats['embedding']['enabled']}")
        if stats['embedding']['enabled']:
            print(f"  大小: {stats['embedding']['size']}/{stats['embedding']['max_size']}")
            print(f"  使用率: {stats['embedding']['usage_percent']}%")

        print("\n查询重写缓存:")
        print(f"  启用: {stats['rewrite']['enabled']}")
        if stats['rewrite']['enabled']:
            print(f"  大小: {stats['rewrite']['size']}/{stats['rewrite']['max_size']}")
            print(f"  使用率: {stats['rewrite']['usage_percent']}%")

        print("\n检索结果缓存:")
        print(f"  启用: {stats['retrieval']['enabled']}")
        if stats['retrieval']['enabled']:
            print(f"  大小: {stats['retrieval']['size']}/{stats['retrieval']['max_size']}")
            print(f"  使用率: {stats['retrieval']['usage_percent']}%")


async def main():
    """主测试函数"""
    print("\n" + "="*60)
    print("RAG 系统性能基准测试")
    print("="*60)
    print(f"\n配置信息:")
    print(f"  嵌入缓存: {settings.ENABLE_EMBEDDING_CACHE}")
    print(f"  查询重写缓存: {settings.ENABLE_REWRITE_CACHE}")
    print(f"  检索结果缓存: {settings.ENABLE_RETRIEVAL_CACHE}")
    print(f"  嵌入缓存大小: {settings.EMBEDDING_CACHE_SIZE}")
    print(f"  检索缓存大小: {settings.RETRIEVAL_CACHE_SIZE}")

    benchmark = PerformanceBenchmark()

    # 测试1: 单轮查询
    single_turn_queries = [
        "什么是导数？",
        "请解释拉格朗日中值定理",
        "如何计算不定积分？",
        "导数的几何意义是什么？",
    ]

    await benchmark.test_query_batch(
        queries=single_turn_queries,
        test_name="单轮查询（首次）",
        repeat=1
    )

    # 测试2: 重复查询（测试缓存效果）
    await benchmark.test_cache_hit_rate()

    # 测试3: 路由服务性能
    await benchmark.test_router_performance()

    # 打印总结
    benchmark.print_summary()
    benchmark.print_cache_stats()

    print("\n" + "="*60)
    print("测试完成！")
    print("="*60 + "\n")


if __name__ == "__main__":
    asyncio.run(main())
