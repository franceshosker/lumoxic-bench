"""Metrics collector — aggregates benchmark results."""

from __future__ import annotations
from dataclasses import dataclass, field


@dataclass
class MetricsCollector:
    history: list = field(default_factory=list)

    def record(self, result) -> None:
        self.history.append({
            "name": result.name,
            "metrics": result.metrics,
            "duration_s": result.duration_s,
        })

    def get(self, name: str) -> list[dict]:
        return [h for h in self.history if h["name"] == name]

    def summary(self) -> dict:
        out = {}
        for entry in self.history:
            n = entry["name"]
            if n not in out:
                out[n] = {"runs": 0, "total_duration_s": 0.0}
            out[n]["runs"] += 1
            out[n]["total_duration_s"] += entry["duration_s"]
        return out

    def clear(self) -> None:
        self.history.clear()
