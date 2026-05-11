"""Throughput benchmark — measures photons processed per second."""

import time
import numpy as np

from lumoxic_bench.config import BenchConfig


class ThroughputBenchmark:
    def __init__(self, config: BenchConfig):
        self.config = config
        self.rng = np.random.default_rng(config.seed)

    def run(self) -> dict:
        total_bits = 0
        total_photons = 0
        t0 = time.perf_counter()
        for count in self.config.photon_counts:
            angles = self.rng.uniform(5, 85, size=(count, self.config.max_bounces))
            bits = (angles >= self.config.threshold).astype(int)
            total_bits += bits.size
            total_photons += count
        elapsed = time.perf_counter() - t0
        return {
            "photons_per_second": total_photons / max(elapsed, 1e-9),
            "bits_per_second": total_bits / max(elapsed, 1e-9),
            "total_photons": total_photons,
            "total_bits": total_bits,
        }
