"""Agreement of the first coding with three independent AI second codings (Table IA.46).

A random fifth of the codes the first review checked was coded again, from the written rules, by three separate AI
models that saw neither the first coding, nor the paper's results, nor one another's codes: 39 of the 198 founder
codes and 40 of the 192 cases whose reason the first review checked. This script measures agreement with Cohen's kappa and a bootstrap interval over
cases (5,000 resamples, percentile 95%).

Inputs : paper/second_coding/codes.csv  (one row per case: the first coding and the three second codings)
Outputs: outputs/second_coding_stats.json (keys sc.<view>.<coder>: value = agreement, kappa, ci_low, ci_high, n)
         paper/second_coding/agreement.csv (the same, one row per comparison)

Views: founder status (yes, no, unclear); the reason as one of 15 codes; and the reason as fraud or another legal
violation against any other reason, the split that defines the main sample (financial misconduct, a legal or
regulatory breach by the firm, or a criminal charge against the CEO). "majority" is the code that at least two of the
three second coders gave; a case with no such code is left out of that row.
"""

import json
import pathlib

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).parent
CODES = HERE.parent / "paper" / "second_coding" / "codes.csv"
OUT = HERE.parent / "outputs" / "second_coding_stats.json"
CSV = HERE.parent / "paper" / "second_coding" / "agreement.csv"
FRAUD = {"financial_misconduct", "legal_or_regulatory", "personal_crime"}
COLS = {"first": "first", "A": "coder_A", "B": "coder_B", "C": "coder_C"}
SEED = 20261201
DRAWS = 5000


def kappa(a, b):
    """Cohen's kappa of two label vectors; nan when one label is all that either coder used."""
    a, b = np.asarray(a), np.asarray(b)
    if len(set(a) | set(b)) < 2:
        return np.nan
    po = float((a == b).mean())
    pe = sum(float((a == c).mean()) * float((b == c).mean()) for c in set(a) | set(b))
    return (po - pe) / (1 - pe) if pe < 1 else np.nan


def boot(fn, d, rng):
    v = []
    for _ in range(DRAWS):
        s = d.iloc[rng.integers(0, len(d), len(d))]
        r = fn(s)
        if not np.isnan(r):
            v.append(r)
    return np.percentile(v, [2.5, 97.5])


def fleiss(M):
    cats = sorted(set(M.values.ravel()))
    n, k = M.shape
    cnt = np.array([[(row == c).sum() for c in cats] for row in M.values])
    p = cnt.sum(0) / (n * k)
    pi = ((cnt**2).sum(1) - k) / (k * (k - 1))
    pe = (p**2).sum()
    return (pi.mean() - pe) / (1 - pe) if pe < 1 else np.nan


def views(df):
    """(task, view) -> (frame with first/A/B/C columns, description), in the order the random stream is consumed."""
    out = {}
    for task, d0 in df.groupby("task"):
        d0 = d0.reset_index(drop=True)
        if task == "founder":
            out["founder"] = (d0, "Founder status (yes, no, unclear)")
            e = d0.copy()
            for c in COLS:
                e[c] = e[c].map(lambda z: "yes" if z == "yes" else "not_yes")
            out["founder_yes"] = (e, "Founder status, yes against not yes")
        else:
            out["reason"] = (d0, "Board's main reason (15 codes)")
            e = d0.copy()
            for c in COLS:
                e[c] = e[c].map(lambda z: "fraud_or_legal" if z in FRAUD else "other")
            out["split"] = (e, "Fraud or other legal violation against any other reason (the sample rule)")
    return out


def main():
    raw = pd.read_csv(CODES)
    df = pd.DataFrame({k: raw[v].astype(str).str.strip().str.lower() for k, v in COLS.items()})
    df["task"] = raw["task"]
    assert len(df) == 79
    rng = np.random.default_rng(SEED)  # one stream, consumed in a fixed order: every pair, then the Fleiss kappas
    rng_major = np.random.default_rng(SEED + 1)  # own stream: the per-coder intervals do not depend on it
    R, rows = {}, []
    for name, (d, label) in views(df).items():
        for a, b in (("first", "A"), ("first", "B"), ("first", "C"), ("A", "B"), ("A", "C"), ("B", "C")):
            ag = float((d[a] == d[b]).mean())
            k = kappa(d[a], d[b])
            lo, hi = boot(lambda s, a=a, b=b: kappa(s[a], s[b]), d, rng)
            tag = b if a == "first" else f"{a}{b}"
            R[f"sc.{name}.{tag}"] = {
                "value": ag,
                "kappa": float(k),
                "ci_low": float(lo),
                "ci_high": float(hi),
                "n": len(d),
            }
            rows.append((name, label, tag if a == "first" else f"{a} with {b}", len(d), ag, k, lo, hi))
        for tag, cols in (("fleiss3", ["A", "B", "C"]), ("fleiss4", ["first", "A", "B", "C"])):
            f = fleiss(d[cols])
            lo, hi = boot(lambda s, cols=cols: fleiss(s[cols]), d, rng)
            R[f"sc.{name}.{tag}"] = {
                "value": float(f),
                "kappa": float(f),
                "ci_low": float(lo),
                "ci_high": float(hi),
                "n": len(d),
            }
        cons = d[list("ABC")].apply(
            lambda r: r.value_counts().index[0] if r.value_counts().iloc[0] >= 2 else None, axis=1
        )
        ok = d.assign(maj=cons).dropna(subset=["maj"]).reset_index(drop=True)
        ag = float((ok["first"] == ok["maj"]).mean())
        k = kappa(ok["first"], ok["maj"])
        lo, hi = boot(lambda s: kappa(s["first"], s["maj"]), ok, rng_major)
        R[f"sc.{name}.majority"] = {
            "value": ag,
            "kappa": float(k),
            "ci_low": float(lo),
            "ci_high": float(hi),
            "n": len(ok),
            "differ": int((ok["first"] != ok["maj"]).sum()),
            "differ_to_yes": int(((ok["first"] != "yes") & (ok["maj"] == "yes")).sum()),  # founder view only
            "differ_to_not_yes": int(((ok["first"] == "yes") & (ok["maj"] != "yes")).sum()),
        }
        rows.append((name, label, "majority", len(ok), ag, k, lo, hi))
    paper = HERE.parent / "paper"
    founder_pop = len(pd.read_csv(paper / "founder_review.csv"))
    reason_pop = len(  # one case can sit in two of the review files: count cases, not rows
        set().union(
            *(
                set(pd.read_csv(paper / f"{f}.csv")["event_id"])
                for f in ("fraud_review", "personal_conduct_review", "conduct_review")
            )
        )
    )
    R["sc.draw"] = {
        "value": 79 / (founder_pop + reason_pop),
        "n": 79,
        "founder_n": int((df.task == "founder").sum()),
        "reason_n": int((df.task == "reason").sum()),
        "founder_pop": founder_pop,
        "reason_pop": reason_pop,
        "draws": DRAWS,
        "seed": SEED,
    }
    OUT.write_text(json.dumps(R, indent=1))
    pd.DataFrame(rows, columns="view label comparison n agreement kappa ci_low ci_high".split()).to_csv(
        CSV, index=False
    )
    for r in rows:
        print(f"{r[0]:12s} {r[2]:8s} n={r[3]:2d} agree {r[4]:.1%} kappa {r[5]:.2f} [{r[6]:.2f}, {r[7]:.2f}]")


if __name__ == "__main__":
    main()
