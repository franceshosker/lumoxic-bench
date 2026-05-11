"""Benchmark configuration."""

from dataclasses import dataclass, field


@dataclass
class BenchConfig:
    photon_counts: list[int] = field(default_factory=lambda: [100, 500, 1000, 5000])
    max_bounces: int = 16
    threshold: float = 45.0
    wavelengths: list[int] = field(default_factory=lambda: [380, 450, 550, 650, 750])
    seed: int = 42
    warmup_runs: int = 3
    iterations: int = 10
    profile: str = "standard"

    @classmethod
    def from_dict(cls, d: dict) -> "BenchConfig":
        return cls(**{k: v for k, v in d.items() if k in cls.__dataclass_fields__})

    def to_dict(self) -> dict:
        return {
            "photon_counts": self.photon_counts,
            "max_bounces": self.max_bounces,
            "threshold": self.threshold,
            "wavelengths": self.wavelengths,
            "seed": self.seed,
            "warmup_runs": self.warmup_runs,
            "iterations": self.iterations,
            "profile": self.profile,
        }
