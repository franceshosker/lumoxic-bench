"""Energy benchmark — models computational cost per wavelength."""

import numpy as np

from lumoxic_bench.config import BenchConfig

PLANCK = 6.626e-34
SPEED_OF_LIGHT = 3e8
EV_JOULE = 1.602e-19


class EnergyBenchmark:
    def __init__(self, config: BenchConfig):
        self.config = config
        self.rng = np.random.default_rng(config.seed)

    def run(self) -> dict:
        results = {}
        total_energy = 0.0
        total_bits = 0
        for wl in self.config.wavelengths:
            wl_m = wl * 1e-9
            photon_energy_ev = (PLANCK * SPEED_OF_LIGHT / wl_m) / EV_JOULE
            n = 1000
            angles = self.rng.uniform(5, 85, size=(n, self.config.max_bounces))
            bits = (angles >= self.config.threshold).astype(int)
            bit_count = bits.size
            energy_cost = photon_energy_ev * n
            results[f"wl_{wl}_ev"] = photon_energy_ev
            results[f"wl_{wl}_bits"] = bit_count
            results[f"wl_{wl}_efficiency"] = bit_count / energy_cost
            total_energy += energy_cost
            total_bits += bit_count
        results["total_energy_ev"] = total_energy
        results["total_bits"] = total_bits
        results["bits_per_ev"] = total_bits / max(total_energy, 1e-9)
        return results
