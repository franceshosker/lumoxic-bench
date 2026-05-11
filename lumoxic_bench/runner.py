"""Benchmark runner — orchestrates benchmark execution."""

import time
import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from lumoxic_bench.config import BenchConfig
from lumoxic_bench.benchmarks.throughput import ThroughputBenchmark
from lumoxic_bench.benchmarks.latency import LatencyBenchmark
from lumoxic_bench.benchmarks.accuracy import AccuracyBenchmark
from lumoxic_bench.benchmarks.energy import EnergyBenchmark
from lumoxic_bench.metrics.collector import MetricsCollector
from lumoxic_bench.metrics.reporter import Reporter


@dataclass
class BenchmarkResult:
    name: str
    metrics: dict
    duration_s: float
    config: dict


class BenchmarkRunner:
    def __init__(self, config: BenchConfig | None = None):
        self.config = config or BenchConfig()
        self._benchmarks = {
            "throughput": ThroughputBenchmark(self.config),
            "latency": LatencyBenchmark(self.config),
            "accuracy": AccuracyBenchmark(self.config),
            "energy": EnergyBenchmark(self.config),
        }
        self.collector = MetricsCollector()
        self.reporter = Reporter()

    def run(self, names: list[str] | None = None) -> list[BenchmarkResult]:
        targets = names or list(self._benchmarks.keys())
        results = []
        for name in targets:
            bench = self._benchmarks[name]
            for _ in range(self.config.warmup_runs):
                bench.run()
            timings = []
            metrics_list = []
            for _ in range(self.config.iterations):
                t0 = time.perf_counter()
                m = bench.run()
                elapsed = time.perf_counter() - t0
                timings.append(elapsed)
                metrics_list.append(m)
            avg_metrics = self._average_metrics(metrics_list)
            avg_metrics["timing_mean_s"] = float(np.mean(timings))
            avg_metrics["timing_std_s"] = float(np.std(timings))
            result = BenchmarkResult(
                name=name,
                metrics=avg_metrics,
                duration_s=sum(timings),
                config=self.config.to_dict(),
            )
            self.collector.record(result)
            results.append(result)
        return results

    def run_single(self, name: str) -> BenchmarkResult:
        return self.run([name])[0]

    def report(self, results: list[BenchmarkResult]) -> str:
        return self.reporter.format(results)

    def save(self, results: list[BenchmarkResult], path: str | Path) -> None:
        path = Path(path)
        data = [
            {"name": r.name, "metrics": r.metrics, "duration_s": r.duration_s}
            for r in results
        ]
        path.write_text(json.dumps(data, indent=2))

    @staticmethod
    def _average_metrics(metrics_list: list[dict]) -> dict:
        if not metrics_list:
            return {}
        keys = metrics_list[0].keys()
        avg = {}
        for k in keys:
            vals = [m[k] for m in metrics_list if isinstance(m.get(k), (int, float))]
            if vals:
                avg[k] = float(np.mean(vals))
        return avg
