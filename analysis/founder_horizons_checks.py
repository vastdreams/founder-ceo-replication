"""
PATH: data/founder_ceo_exits/analysis/founder_horizons_checks.py
PURPOSE: Two checks on the D-48 long run added after the main results, from the event file that
         founder_horizons.py writes (out/founder_horizons.parquet), so no return is recomputed:
           1. the listing rule: a firm priced from the first day of the price file counts as listed since then
              (founder_horizons.py, "censored"), so some early dismissals pass the five-year rule only by that
              assumption. lh.strict.* repeats the stable firms' median gaps without them.
           2. stable minus other founder firms: the difference of the two groups' median gaps at each horizon and
              benchmark, with a two-sided Mann-Whitney U test (lh.diff.*).
           3. stable minus other founder firms on survival: the share delisted and the share bankrupt at each horizon,
              with a two-sided Fisher exact test (lh.diff.surv.*).
         A self-check first reproduces lh.stable.<benchmark>.<horizon>.gap.median from the event file and stops if
         any differs from founder_horizons_stats.json.
OUTPUT: outputs/founder_horizons_checks_stats.json
"""

from __future__ import annotations

import json
import pathlib

import numpy as np
import pandas as pd
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "outputs"
HEAD = ("sp", "ind", "pr3", "char")
HOR = ("m12", "m24", "m36", "m60")
MIN_CELL = 10
YEARS = 5.0
R: dict = {}


def put(key, value, **kw):
    ok = value is not None and np.isfinite(value)
    R[key] = {"value": float(value) if ok else None, **{k: v for k, v in kw.items() if v is not None}}


def gaps(s: pd.DataFrame, bb: str, h: str) -> np.ndarray:
    firm, other = s[f"firm_{h}"].to_numpy(float), s[f"{bb}_{h}"].to_numpy(float)
    m = ~(np.isnan(firm) | np.isnan(other))
    return firm[m] - other[m]


def wilcoxon_p(x):
    x = x[x != 0]
    return None if len(x) < 5 else float(stats.wilcoxon(x).pvalue)


def main():
    d = pd.read_parquet(HERE / "out" / "founder_horizons.parquet")
    base = json.loads((OUT / "founder_horizons_stats.json").read_text())
    stable = d[d["stable"] == 1]
    other = d[(d["stable"] != 1) & d["mv"].notna() & d["rev"].notna() & d["years_listed"].notna()]
    for bb in HEAD:  # self-check against the published statistics
        for h in HOR:
            g = gaps(stable, bb, h)
            ref = (base.get(f"lh.stable.{bb}.{h}.gap.median") or {}).get("value")
            if len(g) >= MIN_CELL and ref is not None and abs(float(np.median(g)) - ref) > 1e-9:
                raise SystemExit(f"self-check failed: lh.stable.{bb}.{h} {np.median(g)} != {ref}")
    by_assumption = stable[(stable["years_listed"] < YEARS) & (stable["censored"] == 1)]
    strict = stable.drop(by_assumption.index)
    put("lh.strict.by_assumption.n", len(by_assumption), n=len(stable))
    put("lh.bucket.strict.n", len(strict), n=len(strict))
    for bb in HEAD:
        for h in HOR:
            g = gaps(strict, bb, h)
            n = int(len(g))
            put(f"lh.strict.{bb}.{h}.gap.n", n, n=n)
            if n >= MIN_CELL:
                put(f"lh.strict.{bb}.{h}.gap.median", float(np.median(g)), n=n, p=wilcoxon_p(g))
            a, b = gaps(stable, bb, h), gaps(other, bb, h)
            if len(a) >= MIN_CELL and len(b) >= MIN_CELL:
                p = float(stats.mannwhitneyu(a, b, alternative="two-sided").pvalue)
                put(f"lh.diff.{bb}.{h}.gap.median", float(np.median(a) - np.median(b)), n=int(len(a) + len(b)), p=p)
    for h in HOR:
        a, b = stable[f"gone_{h}"].dropna(), other[f"gone_{h}"].dropna()
        if len(a) < MIN_CELL or len(b) < MIN_CELL:
            continue
        for what, xa, xb in (
            ("gone", a.astype(int), b.astype(int)),
            (
                "bankrupt",
                (stable.loc[a.index, f"kind_{h}"] == "bankrupt").astype(int),
                (other.loc[b.index, f"kind_{h}"] == "bankrupt").astype(int),
            ),
        ):
            tab = [[int(xa.sum()), int(len(xa) - xa.sum())], [int(xb.sum()), int(len(xb) - xb.sum())]]
            p = float(stats.fisher_exact(tab, alternative="two-sided")[1])
            put(f"lh.diff.surv.{h}.{what}", float(xa.mean() - xb.mean()), n=int(len(xa) + len(xb)), p=p)
    R["_by_assumption_cases"] = (
        by_assumption[["event_id", "coname", "day0", "years_listed"]].astype(str).to_dict("records")
    )
    (OUT / "founder_horizons_checks_stats.json").write_text(json.dumps(R, indent=1))
    for k, r in R.items():
        if not k.startswith("_"):
            print(k, r)


if __name__ == "__main__":
    main()
