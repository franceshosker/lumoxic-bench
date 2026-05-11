"""Latency benchmark — measures per-photon processing time."""

import time
import numpy as np

from lumoxic_bench.config import BenchConfig


class LatencyBenchmark:
    def __init__(self, config: BenchConfig):
        self.config = config
        self.rng = np.random.default_rng(config.seed)

    def run(self) -> dict:
        n = 1000
        latencies = []
        for _ in range(n):
            angle = self.rng.uniform(5, 85)
            bounces = self.rng.integers(1, self.config.max_bounces + 1)
            t0 = time.perf_counter()
            angles = self.rng.uniform(5, 85, size=bounces)
            _ = (angles >= self.config.threshold).astype(int)
            latencies.append(time.perf_counter() - t0)
        arr = np.array(latencies)
        return {
            "mean_us": float(np.mean(arr) * 1e6),
            "median_us": float(np.median(arr) * 1e6),
            "p95_us": float(np.percentile(arr, 95) * 1e6),
            "p99_us": float(np.percentile(arr, 99) * 1e6),
            "min_us": float(np.min(arr) * 1e6),
            "max_us": float(np.max(arr) * 1e6),
        }
