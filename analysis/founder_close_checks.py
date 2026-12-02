"""Two checks on the long-run benchmarks, added after the main results (D-49, post hoc).

Design: written down before this script was run (D-49); the document and its hash are available from the author.

1. Cohorts: the Table 3 median gaps with the dismissals of 1999-2002 left out, and with those of 2007-2009 left out
   (their windows run through the 2000-2002 and 2008-2009 market falls), and the Holm adjustment over the 16
   all-founder tests (sp, ind, pr3, char by 12/24/36/60 months) for each cut.
2. Industry pool: the industry average and the industry's median firm recomputed on the founder_alpha.industry_pools
   pool restricted to firms whose first record in the dismissal database has a fiscal year no later than the year of
   day 0 (so no firm that joins the database after the dismissal), with the same entry day, delisting rule and
   minimum of three pool firms as founder_horizons.py.

Inputs : analysis/out/founder_horizons.parquet, datasource.*, analysis/out/fv_px_closeadj.parquet
Outputs: outputs/founder_close_checks_stats.json (keys lh.close.*)
"""

import json
import pathlib

import datasource
import founder_alpha as fa
import founder_value as fv
import numpy as np
import pandas as pd
from scipy import stats

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "outputs"
R: dict = {}
MIN_CELL = 10
MONTH = 21
HOR = {"m12": 12, "m24": 24, "m36": 36, "m60": 60}
HEAD = ("sp", "ind", "pr3", "char")  # the 16-test family of Table 1
CUTS = {"ex9902": (1999, 2002), "ex0709": (2007, 2009)}


def put(key, value, **kw):
    ok = value is not None and np.isfinite(value)
    R[key] = {"value": float(value) if ok else None, **{k: v for k, v in kw.items() if v is not None}}


def wilcoxon_p(x):
    x = x[x != 0]
    if len(x) < 5:
        return None
    return float(stats.wilcoxon(x).pvalue)


def median_gap(key, firm, bench):
    m = ~(np.isnan(firm) | np.isnan(bench))
    gap = (firm - bench)[m]
    n = int(len(gap))
    put(key + ".n", n, n=n)
    if n >= MIN_CELL:
        put(key + ".median", float(np.median(gap)), n=n, p=wilcoxon_p(gap))


def holm(keys, tag):
    ps = sorted((R[k]["p"], k) for k in keys if k in R and R[k].get("p") is not None)
    m, run = len(ps), 0.0
    for i, (p, k) in enumerate(ps):
        run = max(run, min(1.0, (m - i) * p))
        R[k][tag] = run
    return m


def groups(w):
    return {
        "all": w["event_id"].notna(),
        "stable": w["stable"] == 1,
        # as founder_horizons.py (D-48b): a firm without the fundamentals to judge is in no stability bucket
        "notstable": (w["stable"] != 1) & w["mv"].notna() & w["rev"].notna() & w["years_listed"].notna(),
    }


def restricted_benchmarks(w):
    """Per event and horizon: the industry average and median firm of the pool without later database entrants."""
    link = datasource.gvkey_cik()[["gvkey", "cik"]]
    gl = datasource.gentry().merge(link, on="gvkey")
    gl["fyear"] = pd.to_numeric(gl["fyear"], errors="coerce")
    first_fy = gl.dropna(subset=["cik", "fyear"]).groupby(gl["cik"].astype(int))["fyear"].min().to_dict()
    tk = datasource.securities("SF1").sort_values(["ticker", "permaticker"], kind="stable")
    cik_of = tk.drop_duplicates("ticker").set_index("ticker")["cik"].to_dict()

    d = w[["event_id", "ticker", "day0"]].copy()
    pools = fa.industry_pools(d)
    ff = datasource.factors()
    ff["date"] = pd.to_datetime(ff["date"])
    ff = ff.set_index("date").sort_index()
    cal = ff.index
    M = np.cumprod(1 + (ff["mkt_rf"].astype(float) + ff["rf"].astype(float)).values / 100.0)
    cached = set(json.loads((HERE / "out" / "fv_px_closeadj.tickers.json").read_text()))
    tickers = {t for ts in pools.values() for t in ts} | set(w["ticker"].dropna())
    px = fa.load_prices(tickers & cached, cal)
    act = datasource._sql("select ticker, date::date as date, action from sharadar.actions")
    act["date"] = pd.to_datetime(act["date"])
    act = act[act["ticker"].isin(px.columns)]
    book = fv.Book(px, M, fv.delist_table(act, px))

    rows, shares, sizes, check = [], [], [], []
    for e in w.itertuples():
        r = {"event_id": e.event_id}
        if e.event_id not in pools:
            rows.append(r)
            continue
        y0 = e.day0.year
        cols_all, cols_known = [], []
        for t in pools[e.event_id]:
            j = book.col.get(t)
            if j is None:
                continue
            cols_all.append(j)
            c = cik_of.get(t)
            if c is not None and not pd.isna(c) and first_fy.get(int(c), 9999) <= y0:
                cols_known.append(j)
        i0 = cal.get_loc(pd.Timestamp(e.entry))
        for h, months in HOR.items():
            if pd.isna(getattr(e, f"ind_{h}")):
                continue
            i1 = i0 + MONTH * months
            xa = book.ret(np.array(cols_all, dtype=int), i0, i1)
            xa = xa[~np.isnan(xa)]
            if h == "m60" and len(xa):
                check.append(abs(xa.mean() - getattr(e, f"ind_{h}")))
                sizes.append(len(xa))
            xk = book.ret(np.array(cols_known, dtype=int), i0, i1) if cols_known else np.array([])
            xk = xk[~np.isnan(xk)]
            if h == "m60" and len(xa):
                shares.append(1 - len(xk) / len(xa))
            r[f"indpit_{h}"] = xk.mean() if len(xk) >= 3 else np.nan
            r[f"indpitmed_{h}"] = float(np.median(xk)) if len(xk) >= 3 else np.nan
        rows.append(r)
    put("lh.close.pool.reproduce_maxabs_m60", float(max(check)) if check else np.nan, n=len(check))
    put("lh.close.pool.size.median_m60", float(np.median(sizes)) if sizes else np.nan, n=len(sizes))
    put("lh.close.pool.later_share.median_m60", float(np.median(shares)) if shares else np.nan, n=len(shares))
    return pd.DataFrame(rows)


def main():
    w = pd.read_parquet(HERE / "out" / "founder_horizons.parquet")
    w["day0"] = pd.to_datetime(w["day0"])
    yr = w["day0"].dt.year
    g = groups(w)

    # 1. cohorts
    for cut, (a, b) in CUTS.items():
        keep = ~yr.between(a, b)
        for k, m in g.items():
            put(f"lh.close.{cut}.{k}.dropped", int((m & ~keep).sum()), n=int(m.sum()))
            s = w[m & keep]
            for h in HOR:
                for bb in HEAD + ("indmed",):
                    median_gap(
                        f"lh.close.{cut}.{k}.{bb}.{h}", s[f"firm_{h}"].to_numpy(float), s[f"{bb}_{h}"].to_numpy(float)
                    )
        holm([f"lh.close.{cut}.all.{bb}.{h}.median" for bb in HEAD for h in HOR], "holm")
        # the dropped cohort alone, for the text
        for k, m in g.items():
            s = w[m & ~keep]
            for h in ("m36", "m60"):
                for bb in ("sp", "ind"):
                    median_gap(
                        f"lh.close.only{cut[2:]}.{k}.{bb}.{h}",
                        s[f"firm_{h}"].to_numpy(float),
                        s[f"{bb}_{h}"].to_numpy(float),
                    )

    # 2. industry pool without later entrants
    rb = restricted_benchmarks(w)
    v = w.merge(rb, on="event_id", how="left")
    for k, m in groups(v).items():
        s = v[m]
        for h in HOR:
            for bb in ("indpit", "indpitmed"):
                median_gap(f"lh.close.pit.{k}.{bb}.{h}", s[f"firm_{h}"].to_numpy(float), s[f"{bb}_{h}"].to_numpy(float))
    # the Holm family needs the other twelve all-founder tests beside the restricted industry average
    s = v[groups(v)["all"]]
    for h in HOR:
        for bb in ("sp", "pr3", "char"):
            median_gap(f"lh.close.pitfam.all.{bb}.{h}", s[f"firm_{h}"].to_numpy(float), s[f"{bb}_{h}"].to_numpy(float))
    holm(
        [f"lh.close.pit.all.indpit.{h}.median" for h in HOR]
        + [f"lh.close.pitfam.all.{bb}.{h}.median" for bb in ("sp", "pr3", "char") for h in HOR],
        "holm",
    )

    OUT.mkdir(exist_ok=True)
    (OUT / "founder_close_checks_stats.json").write_text(json.dumps(R, indent=1, sort_keys=True))
    print(len(R), "stats")


if __name__ == "__main__":
    main()
