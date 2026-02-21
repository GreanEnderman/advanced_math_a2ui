"""
性能监控工具 - 监控RAG系统的检索性能

实时监控：
- 检索延迟
- 吞吐量
- 不同层级索引的使用情况
- 检索质量指标

使用方法:
    python monitor_performance.py
"""

import asyncio
import time
import json
from datetime import datetime, timedelta
from typing import Dict, List, Any
import statistics

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.rag_service import rag_service


class PerformanceMonitor:
    """性能监控器"""

    def __init__(self):
        self.metrics = {
            "queries": [],
            "level_distribution": {"L1": 0, "L2": 0, "L3": 0},
            "content_type_distribution": {},
            "retrieval_method_distribution": {"hybrid": 0, "traditional": 0},
            "start_time": datetime.now()
        }

    async def monitor_search(
        self,
        query: str,
        method: str = "hybrid",
        k: int = 5
    ) -> Dict[str, Any]:
        """
        监控单次检索性能

        Args:
            query: 查询文本
            method: 检索方法（hybrid 或 traditional）
            k: 返回结果数量

        Returns:
            性能指标
        """
        start_time = time.time()

        # 执行检索
        if method == "hybrid":
            docs = await rag_service.hybrid_search(query, k=k)
        else:
            docs = await rag_service.search_similar(query, k=k)

        end_time = time.time()
        latency_ms = (end_time - start_time) * 1000

        # 统计层级分布
        level_dist = {}
        content_type_dist = {}

        for doc in docs:
            level = doc.metadata.get("level", "L3")
            content_type = doc.metadata.get("content_type", "unknown")

            level_dist[level] = level_dist.get(level, 0) + 1
            content_type_dist[content_type] = content_type_dist.get(content_type, 0) + 1

        # 记录指标
        metric = {
            "timestamp": datetime.now().isoformat(),
            "query": query[:50] + "..." if len(query) > 50 else query,
            "method": method,
            "latency_ms": round(latency_ms, 2),
            "result_count": len(docs),
            "level_distribution": level_dist,
            "content_type_distribution": content_type_dist
        }

        self.metrics["queries"].append(metric)

        # 更新全局统计
        self.metrics["retrieval_method_distribution"][method] += 1
        for level, count in level_dist.items():
            self.metrics["level_distribution"][level] += count
        for ctype, count in content_type_dist.items():
            self.metrics["content_type_distribution"][ctype] = \
                self.metrics["content_type_distribution"].get(ctype, 0) + count

        return metric

    def get_statistics(self, last_n: int = None) -> Dict[str, Any]:
        """
        获取统计信息

        Args:
            last_n: 只统计最近N次查询，None表示全部

        Returns:
            统计信息
        """
        queries = self.metrics["queries"][-last_n:] if last_n else self.metrics["queries"]

        if not queries:
            return {
                "total_queries": 0,
                "message": "暂无查询数据"
            }

        latencies = [q["latency_ms"] for q in queries]
        hybrid_queries = [q for q in queries if q["method"] == "hybrid"]
        traditional_queries = [q for q in queries if q["method"] == "traditional"]

        hybrid_latencies = [q["latency_ms"] for q in hybrid_queries]
        traditional_latencies = [q["latency_ms"] for q in traditional_queries]

        stats = {
            "total_queries": len(queries),
            "time_range": {
                "start": queries[0]["timestamp"],
                "end": queries[-1]["timestamp"]
            },
            "latency": {
                "min": round(min(latencies), 2),
                "max": round(max(latencies), 2),
                "avg": round(statistics.mean(latencies), 2),
                "median": round(statistics.median(latencies), 2),
                "stdev": round(statistics.stdev(latencies), 2) if len(latencies) > 1 else 0
            },
            "method_distribution": {
                "hybrid": len(hybrid_queries),
                "traditional": len(traditional_queries),
                "hybrid_ratio": f"{len(hybrid_queries) / len(queries) * 100:.1f}%"
            },
            "level_distribution": self.metrics["level_distribution"],
            "content_type_distribution": self.metrics["content_type_distribution"]
        }

        # 分方法统计
        if hybrid_latencies:
            stats["hybrid_latency"] = {
                "avg": round(statistics.mean(hybrid_latencies), 2),
                "min": round(min(hybrid_latencies), 2),
                "max": round(max(hybrid_latencies), 2)
            }

        if traditional_latencies:
            stats["traditional_latency"] = {
                "avg": round(statistics.mean(traditional_latencies), 2),
                "min": round(min(traditional_latencies), 2),
                "max": round(max(traditional_latencies), 2)
            }

        return stats

    def print_statistics(self, last_n: int = None):
        """打印统计信息"""
        stats = self.get_statistics(last_n)

        if stats.get("total_queries", 0) == 0:
            print("暂无查询数据")
            return

        print("\n" + "=" * 80)
        print("📊 性能统计报告")
        print("=" * 80)

        print(f"\n🕐 统计范围: {stats.get('total_queries', 0)} 次查询")
        if stats.get("total_queries", 0) > 0:
            time_range = stats.get("time_range", {})
            print(f"   起始时间: {time_range.get('start', 'N/A')}")
            print(f"   结束时间: {time_range.get('end', 'N/A')}")

        print(f"\n⏱️  延迟统计:")
        latency = stats.get("latency", {})
        print(f"   平均: {latency.get('avg', 0):.2f} ms")
        print(f"   中位数: {latency.get('median', 0):.2f} ms")
        print(f"   最小: {latency.get('min', 0):.2f} ms")
        print(f"   最大: {latency.get('max', 0):.2f} ms")
        print(f"   标准差: {latency.get('stdev', 0):.2f} ms")

        print(f"\n🔍 检索方法分布:")
        method_dist = stats.get("method_distribution", {})
        print(f"   混合检索: {method_dist.get('hybrid', 0)} 次")
        print(f"   传统检索: {method_dist.get('traditional', 0)} 次")
        print(f"   混合检索占比: {method_dist.get('hybrid_ratio', '0%')}")

        if "hybrid_latency" in stats:
            h_lat = stats["hybrid_latency"]
            print(f"   混合检索平均延迟: {h_lat.get('avg', 0):.2f} ms")

        if "traditional_latency" in stats:
            t_lat = stats["traditional_latency"]
            print(f"   传统检索平均延迟: {t_lat.get('avg', 0):.2f} ms")

        print(f"\n📊 索引层级使用情况:")
        level_dist = stats.get("level_distribution", {})
        total = sum(level_dist.values()) if level_dist else 0
        for level in ["L1", "L2", "L3"]:
            count = level_dist.get(level, 0)
            ratio = f"{count / total * 100:.1f}%" if total > 0 else "0%"
            print(f"   {level} (章节/语义/精细): {count} 次 ({ratio})")

        print(f"\n📝 内容类型分布:")
        content_dist = stats.get("content_type_distribution", {})
        sorted_types = sorted(content_dist.items(), key=lambda x: x[1], reverse=True)
        for ctype, count in sorted_types[:10]:  # 只显示前10个
            print(f"   {ctype}: {count} 次")

        print("\n" + "=" * 80)

    def export_metrics(self, filename: str = None):
        """
        导出指标到JSON文件

        Args:
            filename: 文件名，默认自动生成
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"performance_metrics_{timestamp}.json"

        data = {
            "metadata": {
                "export_time": datetime.now().isoformat(),
                "total_queries": len(self.metrics["queries"]),
                "monitoring_duration": str(datetime.now() - self.metrics["start_time"])
            },
            "statistics": self.get_statistics(),
            "raw_queries": self.metrics["queries"]
        }

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"✅ 指标已导出到: {filename}")

    def reset(self):
        """重置监控数据"""
        self.metrics = {
            "queries": [],
            "level_distribution": {"L1": 0, "L2": 0, "L3": 0},
            "content_type_distribution": {},
            "retrieval_method_distribution": {"hybrid": 0, "traditional": 0},
            "start_time": datetime.now()
        }
        print("✅ 监控数据已重置")


# 测试查询集
TEST_QUERIES = [
    ("多元函数微分学的主要内容是什么？", "hybrid"),
    ("什么是多元函数的极限？", "hybrid"),
    ("邻域的定义是什么？", "traditional"),
    ("格林公式的具体形式？", "hybrid"),
    ("二重积分的计算步骤是什么？", "hybrid"),
    ("偏导数的几何意义是什么？", "traditional"),
    ("第8章讲了哪些概念？", "hybrid"),
    ("一元函数和多元函数的微分有什么区别？", "hybrid"),
]


async def interactive_monitor():
    """交互式监控模式"""
    monitor = PerformanceMonitor()

    print("=" * 80)
    print("🔬 性能监控工具 - 交互式模式")
    print("=" * 80)
    print("\n可用命令:")
    print("  test    - 运行测试查询集")
    print("  stats   - 显示统计信息")
    print("  export  - 导出指标到JSON文件")
    print("  reset   - 重置监控数据")
    print("  query   - 手动输入查询测试")
    print("  quit    - 退出程序")
    print("\n输入命令开始...")

    while True:
        try:
            cmd = input("\n> ").strip().lower()

            if cmd == "quit" or cmd == "exit":
                print("👋 再见！")
                break

            elif cmd == "test":
                print("\n🧪 运行测试查询集...")
                for query, method in TEST_QUERIES:
                    print(f"  查询: {query[:40]}...", end=" ")
                    metric = await monitor.monitor_search(query, method)
                    print(f"✅ {metric['latency_ms']:.2f}ms ({method})")

                print(f"\n✅ 完成 {len(TEST_QUERIES)} 次测试查询")
                monitor.print_statistics()

            elif cmd == "stats":
                last_n = input("  显示最近多少次查询？(回车显示全部): ").strip()
                last_n = int(last_n) if last_n else None
                monitor.print_statistics(last_n)

            elif cmd == "export":
                filename = input("  导出文件名 (回车使用默认): ").strip()
                filename = filename if filename else None
                monitor.export_metrics(filename)

            elif cmd == "reset":
                confirm = input("  确认要重置所有监控数据吗？(yes/no): ").strip().lower()
                if confirm in ["yes", "y"]:
                    monitor.reset()

            elif cmd == "query":
                query = input("  输入查询: ").strip()
                if not query:
                    print("  ❌ 查询不能为空")
                    continue

                method = input("  检索方法 (hybrid/traditional, 默认hybrid): ").strip().lower()
                method = method if method in ["hybrid", "traditional"] else "hybrid"

                metric = await monitor.monitor_search(query, method)
                print(f"  ✅ 延迟: {metric['latency_ms']:.2f}ms, 结果: {metric['result_count']} 个")
                print(f"  层级分布: {metric['level_distribution']}")

            else:
                print("  ❌ 未知命令。可用命令: test, stats, export, reset, query, quit")

        except KeyboardInterrupt:
            print("\n\n👋 程序中断，再见！")
            break
        except Exception as e:
            print(f"  ❌ 错误: {str(e)}")


async def benchmark_mode(runs: int = 10):
    """基准测试模式"""
    monitor = PerformanceMonitor()

    print("\n" + "=" * 80)
    print("🏁 基准测试模式")
    print("=" * 80)
    print(f"\n将运行 {runs} 轮测试查询...")

    for i in range(runs):
        print(f"\n第 {i+1}/{runs} 轮:")
        for query, method in TEST_QUERIES:
            metric = await monitor.monitor_search(query, method)
            print(f"  {method:12s}: {metric['latency_ms']:6.2f}ms - {query[:40]}")

    print("\n" + "=" * 80)
    print("📊 基准测试结果")
    print("=" * 80)
    monitor.print_statistics()

    # 自动导出
    monitor.export_metrics(f"benchmark_{runs}runs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="RAG系统性能监控工具")
    parser.add_argument("--mode", choices=["interactive", "benchmark"], default="interactive",
                        help="运行模式：interactive（交互式）或 benchmark（基准测试）")
    parser.add_argument("--runs", type=int, default=10,
                        help="基准测试运行轮数（仅在benchmark模式下有效）")

    args = parser.parse_args()

    try:
        if args.mode == "benchmark":
            asyncio.run(benchmark_mode(args.runs))
        else:
            asyncio.run(interactive_monitor())
    except KeyboardInterrupt:
        print("\n\n⚠️  程序被中断")
