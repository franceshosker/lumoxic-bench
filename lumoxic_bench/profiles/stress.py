"""Stress benchmark profile — high volume parameters."""

from lumoxic_bench.config import BenchConfig


def stress_config() -> BenchConfig:
    return BenchConfig(
        photon_counts=[10000, 50000, 100000],
        max_bounces=32,
        threshold=45.0,
        wavelengths=[380, 420, 450, 500, 550, 600, 650, 700, 750, 780],
        seed=42,
        warmup_runs=2,
        iterations=5,
        profile="stress",
    )
