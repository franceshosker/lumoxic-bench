"""Comparator — compares benchmark results across runs."""

import json
from pathlib import Path

import numpy as np


class Comparator:
    @staticmethod
    def load(path: str | Path) -> list[dict]:
        return json.loads(Path(path).read_text())

    @staticmethod
    def compare(baseline: list[dict], current: list[dict]) -> dict:
        base_map = {r["name"]: r["metrics"] for r in baseline}
        diffs = {}
        for r in current:
            name = r["name"]
            if name not in base_map:
                continue
            d = {}
            for k, v in r["metrics"].items():
                bv = base_map[name].get(k)
                if isinstance(v, (int, float)) and isinstance(bv, (int, float)):
                    d[k] = {
                        "baseline": bv,
                        "current": v,
                        "diff": v - bv,
                        "pct_change": ((v - bv) / bv * 100) if bv != 0 else 0,
                    }
            diffs[name] = d
        return diffs

    @staticmethod
    def regression_check(diffs: dict, threshold_pct: float = 5.0) -> list[str]:
        regressions = []
        perf_keys = {"photons_per_second", "bits_per_second", "bits_per_ev"}
        for name, metrics in diffs.items():
            for k, v in metrics.items():
                if k in perf_keys and v["pct_change"] < -threshold_pct:
                    regressions.append(
                        f"{name}.{k}: {v['pct_change']:.1f}% regression"
                    )
        return regressions
