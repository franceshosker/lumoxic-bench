"""Reporter — formats benchmark results for display."""

from __future__ import annotations


class Reporter:
    def format(self, results: list) -> str:
        lines = ["=" * 60, "  LUMOXIC BENCH RESULTS", "=" * 60, ""]
        for r in results:
            lines.append(f"--- {r.name.upper()} ---")
            for k, v in r.metrics.items():
                if isinstance(v, float):
                    lines.append(f"  {k}: {v:.6f}")
                else:
                    lines.append(f"  {k}: {v}")
            lines.append(f"  duration: {r.duration_s:.4f}s")
            lines.append("")
        lines.append("=" * 60)
        return "\n".join(lines)

    def format_comparison(self, baseline: list, current: list) -> str:
        base_map = {r.name: r.metrics for r in baseline}
        lines = ["=" * 60, "  COMPARISON (baseline vs current)", "=" * 60, ""]
        for r in current:
            lines.append(f"--- {r.name.upper()} ---")
            base = base_map.get(r.name, {})
            for k, v in r.metrics.items():
                if isinstance(v, float) and k in base:
                    diff = v - base[k]
                    pct = (diff / base[k] * 100) if base[k] != 0 else 0
                    sign = "+" if diff >= 0 else ""
                    lines.append(f"  {k}: {v:.6f} ({sign}{pct:.1f}%)")
                else:
                    lines.append(f"  {k}: {v}")
            lines.append("")
        return "\n".join(lines)
