"""Accuracy benchmark — measures encoding quality and entropy."""

import math
import numpy as np

from lumoxic_bench.config import BenchConfig


class AccuracyBenchmark:
    def __init__(self, config: BenchConfig):
        self.config = config
        self.rng = np.random.default_rng(config.seed)

    def run(self) -> dict:
        n = 5000
        angles = self.rng.uniform(5, 85, size=n)
        bits = (angles >= self.config.threshold).astype(int)
        ones = int(np.sum(bits))
        zeros = n - ones
        freq_1 = ones / n
        freq_0 = zeros / n
        entropy = 0.0
        for p in [freq_0, freq_1]:
            if p > 0:
                entropy -= p * math.log2(p)
        runs = []
        current = bits[0]
        length = 1
        for b in bits[1:]:
            if b == current:
                length += 1
            else:
                runs.append(length)
                current = b
                length = 1
        runs.append(length)
        autocorr = float(np.corrcoef(bits[:-1], bits[1:])[0, 1])
        if math.isnan(autocorr):
            autocorr = 0.0
        return {
            "entropy": entropy,
            "frequency_0": freq_0,
            "frequency_1": freq_1,
            "mean_run_length": float(np.mean(runs)),
            "autocorrelation": autocorr,
            "bit_count": n,
        }
