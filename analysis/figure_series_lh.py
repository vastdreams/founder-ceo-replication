"""Add the D-48 long-run series to paper/figdata/figure_series.json (Figure 1, fig7_founder_long_run).

Reads outputs/founder_horizons_stats.json (aggregate statistics only: medians, p-values, counts) and writes the block
"founder_long_run": for stable and other founder firms, the median buy-and-hold gap to each benchmark at 12, 24, 36
and 60 months, with its Wilcoxon p and N. Run after founder_horizons.py; figures.py draws from the merged file.
"""

import json
import pathlib

HERE = pathlib.Path(__file__).parent
STATS = HERE.parent / "outputs" / "founder_horizons_stats.json"
SERIES = HERE.parent / "paper" / "figdata" / "figure_series.json"
MONTHS = (12, 24, 36, 60)
BENCH = ("sp", "ind", "pr3", "char")


def main():
    r = json.loads(STATS.read_text())
    block = {"months": list(MONTHS)}
    for b in ("stable", "notstable"):
        block[b] = {}
        for bb in BENCH:
            pts = []
            for m in MONTHS:
                x = r.get(f"lh.{b}.{bb}.m{m}.gap.median") or {}
                pts.append({"median": x.get("value"), "p": x.get("p"), "n": x.get("n")})
            block[b][bb] = pts
    s = json.loads(SERIES.read_text())
    s["founder_long_run"] = block
    SERIES.write_text(json.dumps(s, indent=1))
    print("founder_long_run added to", SERIES)


if __name__ == "__main__":
    main()
