# Lumoxic Bench

Benchmarking suite for [Lumoxic AI](https://lumoxicai.me) photon computing models.

Measures throughput, latency, encoding accuracy, and energy efficiency of the Binary Bounce Engine pipeline.

## Installation

```bash
pip install -e .
```

For development:
```bash
pip install -e ".[dev]"
```

## Quick Start

### Python API

```python
from lumoxic_bench import BenchmarkRunner, BenchConfig

config = BenchConfig(photon_counts=[100, 1000], iterations=5)
runner = BenchmarkRunner(config)

results = runner.run()
print(runner.report(results))

# Run a single benchmark
result = runner.run_single("throughput")
print(result.metrics)

# Save results
runner.save(results, "results/run_001.json")
```

### CLI

```bash
# Run all benchmarks with standard profile
lumoxic-bench

# Stress test
lumoxic-bench --profile stress

# Specific benchmarks
lumoxic-bench --benchmarks throughput latency

# JSON output
lumoxic-bench --json --output results/latest.json
```

## Benchmarks

| Benchmark | What it measures |
|-----------|-----------------|
| **throughput** | Photons processed per second, bits generated per second |
| **latency** | Per-photon processing time (mean, median, p95, p99) |
| **accuracy** | Encoding entropy, bit frequency balance, autocorrelation |
| **energy** | Computational cost per wavelength, bits per electron-volt |

## Architecture

```
lumoxic_bench/
├── runner.py              # Benchmark orchestrator
├── config.py              # BenchConfig dataclass
├── cli.py                 # Command-line interface
├── benchmarks/
│   ├── throughput.py      # Photons/sec measurement
│   ├── latency.py         # Per-photon timing
│   ├── accuracy.py        # Encoding quality metrics
│   └── energy.py          # Energy efficiency analysis
├── metrics/
│   ├── collector.py       # Result aggregation
│   ├── reporter.py        # Human-readable formatting
│   └── comparator.py      # Cross-run comparison
└── profiles/
    ├── standard.py        # Balanced parameters
    └── stress.py          # High-volume stress test
```

## Tests

```bash
pytest tests/ -v
```

## License

MIT — Copyright 2026 Lumoxic AI
