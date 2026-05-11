"""Tests for benchmark configuration."""

from lumoxic_bench.config import BenchConfig
from lumoxic_bench.profiles.standard import standard_config
from lumoxic_bench.profiles.stress import stress_config


def test_default_config():
    c = BenchConfig()
    assert c.threshold == 45.0
    assert c.seed == 42
    assert len(c.photon_counts) > 0


def test_from_dict():
    c = BenchConfig.from_dict({"iterations": 5, "seed": 99})
    assert c.iterations == 5
    assert c.seed == 99


def test_to_dict():
    c = BenchConfig()
    d = c.to_dict()
    assert d["threshold"] == 45.0
    assert "photon_counts" in d


def test_standard_profile():
    c = standard_config()
    assert c.profile == "standard"
    assert c.iterations == 10


def test_stress_profile():
    c = stress_config()
    assert c.profile == "stress"
    assert c.photon_counts[0] >= 10000
