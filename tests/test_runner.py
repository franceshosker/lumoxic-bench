"""Tests for the benchmark runner."""

from lumoxic_bench.config import BenchConfig
from lumoxic_bench.runner import BenchmarkRunner


def test_runner_single():
    config = BenchConfig(photon_counts=[50], max_bounces=4, iterations=2, warmup_runs=1)
    runner = BenchmarkRunner(config)
    result = runner.run_single("throughput")
    assert result.name == "throughput"
    assert result.duration_s > 0
    assert "photons_per_second" in result.metrics


def test_runner_all():
    config = BenchConfig(photon_counts=[50], max_bounces=4, iterations=2, warmup_runs=1)
    runner = BenchmarkRunner(config)
    results = runner.run()
    assert len(results) == 4
    names = {r.name for r in results}
    assert names == {"throughput", "latency", "accuracy", "energy"}


def test_runner_report():
    config = BenchConfig(photon_counts=[50], max_bounces=4, iterations=2, warmup_runs=1)
    runner = BenchmarkRunner(config)
    results = runner.run(["throughput"])
    report = runner.report(results)
    assert "THROUGHPUT" in report
    assert "LUMOXIC BENCH" in report
