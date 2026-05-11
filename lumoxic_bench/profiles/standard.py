"""Standard benchmark profile — balanced parameters."""

from lumoxic_bench.config import BenchConfig


def standard_config() -> BenchConfig:
    return BenchConfig(
        photon_counts=[100, 500, 1000, 5000],
        max_bounces=16,
        threshold=45.0,
        wavelengths=[380, 450, 550, 650, 750],
        seed=42,
        warmup_runs=3,
        iterations=10,
        profile="standard",
    )
