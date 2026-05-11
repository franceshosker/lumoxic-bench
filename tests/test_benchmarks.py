"""Tests for benchmark modules."""

from lumoxic_bench.config import BenchConfig
from lumoxic_bench.benchmarks.throughput import ThroughputBenchmark
from lumoxic_bench.benchmarks.latency import LatencyBenchmark
from lumoxic_bench.benchmarks.accuracy import AccuracyBenchmark
from lumoxic_bench.benchmarks.energy import EnergyBenchmark


def _small_config():
    return BenchConfig(photon_counts=[50], max_bounces=4, iterations=2, warmup_runs=1)


def test_throughput():
    m = ThroughputBenchmark(_small_config()).run()
    assert m["photons_per_second"] > 0
    assert m["total_photons"] == 50


def test_latency():
    m = LatencyBenchmark(_small_config()).run()
    assert m["mean_us"] > 0
    assert m["p95_us"] >= m["median_us"]


def test_accuracy():
    m = AccuracyBenchmark(_small_config()).run()
    assert 0 < m["entropy"] <= 1.0
    assert abs(m["frequency_0"] + m["frequency_1"] - 1.0) < 0.01


def test_energy():
    m = EnergyBenchmark(_small_config()).run()
    assert m["bits_per_ev"] > 0
    assert m["total_bits"] > 0
