"""CLI for lumoxic-bench."""

import argparse
import sys

from lumoxic_bench.config import BenchConfig
from lumoxic_bench.runner import BenchmarkRunner
from lumoxic_bench.profiles.standard import standard_config
from lumoxic_bench.profiles.stress import stress_config


PROFILES = {
    "standard": standard_config,
    "stress": stress_config,
}


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Lumoxic Bench — photon computing benchmarks")
    parser.add_argument("--profile", choices=list(PROFILES.keys()), default="standard")
    parser.add_argument("--benchmarks", nargs="+", default=None,
                        choices=["throughput", "latency", "accuracy", "energy"])
    parser.add_argument("--iterations", type=int, default=None)
    parser.add_argument("--output", type=str, default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    config = PROFILES[args.profile]()
    if args.iterations:
        config.iterations = args.iterations

    runner = BenchmarkRunner(config)
    results = runner.run(args.benchmarks)

    if args.json:
        import json
        data = [{"name": r.name, "metrics": r.metrics, "duration_s": r.duration_s} for r in results]
        print(json.dumps(data, indent=2))
    else:
        print(runner.report(results))

    if args.output:
        runner.save(results, args.output)
        print(f"\nResults saved to {args.output}")


if __name__ == "__main__":
    main()
