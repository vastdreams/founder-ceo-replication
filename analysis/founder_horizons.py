"""The long run after a founder is fired, by size and stability, and what an investor earns after the news (D-48).

Design: written down before this script was run (D-48); the document and its hash are available from the author.

Sample   founder CEOs dismissed for any reason but fraud or another legal violation (the paper's main founder sample).
Buckets  all; stable (market value at t-1 >= $1bn and revenue at t-1 >= $250m, 2023 dollars, and >= 5 years listed);
         not stable; loose (>= $500m, >= $100m, >= 3 years); S&P 500 member on the announcement date and the rest;
         size tiers under $1bn and $1bn or more. A cell under MIN_CELL firms gets its count and its names only.
Entry    the close of trading day +1 after day 0; horizons 12, 24, 36, 60 months of 21 trading days.
Bench    sp (SPY total return), ind (equal-weighted other S&P 1500 firms in the Fama-French industry), pr3 (the three
         closest competitors of founder_value.py), char (Barber and Lyon 1997: size within 70-130% at t-1, nearest
         book-to-market), roa (the existing profitability match, reported as it is), indmed (the median buy-and-hold
         return of the same industry pool as ind, a check on the equal-weighted mean).
Measures buy-and-hold gaps (mean: skewness-adjusted t and bootstrap; median: Wilcoxon; share beating the benchmark:
         binomial), $100 in the firm against $100 in the benchmark; calendar-time alphas (CAPM, five factors plus
         momentum, Newey-West 6) for holds of 12/24/36/60 months, and the founder-minus-competitors spread; survival
         by kind against the competitors and the match; operating changes (return on assets, revenue growth) at fiscal
         years +1, +2, +3, +5 against fiscal year t-1, minus the competitors and minus the match.
Delisting founder_value.Book for every firm and benchmark firm: -100% bankruptcy or liquidation, 0 takeover, -30%
         otherwise, then the proceeds held in the market; no firm leaves the return sample when it is delisted.

Inputs : analysis/out/{founder_value,ops_matched}.parquet, out/sp500/SHARADAR_SP500_*.csv, datasource.*, cpi_u.csv
Outputs: outputs/founder_horizons_stats.json (keys lh.*), analysis/out/founder_horizons.parquet (one row per event)
"""

import glob
import json
import pathlib

import calendar_alpha as ca
import datasource
import founder_alpha as fa
import founder_value as fv
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "outputs"
R: dict = {}
MIN_CELL = 10
MONTH = 21
HOR = {"m12": 12, "m24": 24, "m36": 36, "m60": 60}
BENCH = (
    "sp",
    "ind",
    "pr3",
    "char",
    "roa",
    "indmed",
)  # indmed: the industry's median firm (check on the equal-weighted mean)
HEAD = ("sp", "ind", "pr3", "char")  # the investor family of D-48 section 7
RNG = np.random.default_rng(20261128)
RNG_INDMED = np.random.default_rng(20261130)
RNG_MED = np.random.default_rng(
    20261201
)  # own stream for the bootstrap interval of the median gap
BOOT = 10_000
STABLE = (1000.0, 250.0, 5.0)  # $m market value, $m revenue, years listed (2023 dollars)
LOOSE = (500.0, 100.0, 3.0)
PRICE_START = pd.Timestamp("1998-01-05")  # a first price on or before this is the start of the price file
CHAR_BAND = (0.7, 1.3)
FY = (1, 2, 3, 5)


def put(key, value, **kw):
    ok = value is not None and np.isfinite(value)
    R[key] = {"value": float(value) if ok else None, **{k: v for k, v in kw.items() if v is not None}}


def boot(x, rng=None):
    idx = (rng or RNG).integers(0, len(x), size=(BOOT, len(x)))
    means = x[idx].mean(axis=1)
    lo, hi = np.percentile(means, [2.5, 97.5])
    return lo, hi, float(np.mean(np.abs(means - x.mean()) >= abs(x.mean())))


def wilcoxon_p(x):
    x = x[x != 0]
    if len(x) < 5:
        return None
    return float(stats.wilcoxon(x).pvalue)


def describe(prefix, firm, other, names=None):
    m = ~(np.isnan(firm) | np.isnan(other))
    firm, other = firm[m], other[m]
    n = int(len(firm))
    put(prefix + ".n", n, n=n)
    if n < MIN_CELL:
        if names is not None:
            R[prefix + ".n"]["cases"] = list(np.asarray(names)[m])
        return
    gap = firm - other
    put(prefix + ".inv_firm.median", 100 * (1 + np.median(firm)), n=n)
    put(prefix + ".inv_bench.median", 100 * (1 + np.median(other)), n=n)
    put(prefix + ".inv_firm.mean", 100 * (1 + firm.mean()), n=n)
    put(prefix + ".inv_bench.mean", 100 * (1 + other.mean()), n=n)
    k = int((gap > 0).sum())
    put(prefix + ".beat_share", k / n, n=n, p=float(stats.binomtest(k, n).pvalue))
    t, p = fa.skew_t(gap)
    lo, hi, pb = boot(gap, RNG_INDMED if ".indmed." in prefix else None)
    put(prefix + ".gap.mean", gap.mean(), n=n, t=t, p=p, p_boot=pb, ci_low=lo, ci_high=hi)
    meds = np.median(gap[RNG_MED.integers(0, n, size=(BOOT, n))], axis=1)  # bootstrap 95% interval of the median gap
    mlo, mhi = np.percentile(meds, [2.5, 97.5])
    put(prefix + ".gap.median", float(np.median(gap)), n=n, p=wilcoxon_p(gap), ci_low=float(mlo), ci_high=float(mhi))


def holm(keys, tag):
    ps = sorted((R[k]["p"], k) for k in keys if k in R and R[k].get("p") is not None)
    m, run = len(ps), 0.0
    for i, (p, k) in enumerate(ps):
        run = max(run, min(1.0, (m - i) * p))
        R[k][tag] = run
    return m


def sp500_members():
    """date -> set of tickers in the S&P 500 (Sharadar SP500: snapshots marked 'historical', then adds and removals)."""
    f = sorted(glob.glob(str(HERE / "out" / "sp500" / "SHARADAR_SP500_*.csv")))[-1]
    s = pd.read_csv(f, usecols=["date", "action", "ticker"])
    s["date"] = pd.to_datetime(s["date"])
    snaps = {dt: set(g["ticker"]) for dt, g in s[s["action"] == "historical"].groupby("date")}
    chg = s[s["action"].isin(["added", "removed"])].sort_values("date")
    snap_dates = sorted(snaps)

    def on(day):
        prior = [x for x in snap_dates if x <= day]
        if prior:
            base, start = set(snaps[prior[-1]]), prior[-1]
        else:  # before the first snapshot: rebuild backwards from it
            base, start = set(snaps[snap_dates[0]]), snap_dates[0]
            back = chg[(chg["date"] > day) & (chg["date"] <= start)].sort_values("date", ascending=False)
            for r in back.itertuples():
                (base.discard if r.action == "added" else base.add)(r.ticker)
            return base
        for r in chg[(chg["date"] > start) & (chg["date"] <= day)].itertuples():
            (base.add if r.action == "added" else base.discard)(r.ticker)
        return base

    return on


def annual():
    sf = datasource.fundamentals()
    for c in ("assets", "ebitda", "marketcap", "revenue", "equity"):
        sf[c] = pd.to_numeric(sf[c], errors="coerce")
    sf["year"] = pd.to_datetime(sf["calendardate"]).dt.year
    sf = sf.sort_values(["ticker", "year", "calendardate", "datekey"], ascending=[True, True, False, True])
    sf = sf.drop_duplicates(["ticker", "year"], keep="first")
    sf["roa"] = sf["ebitda"] / sf["assets"].where(sf["assets"] > 0)
    tk = datasource.securities("SF1").sort_values(["ticker", "permaticker"], kind="stable")
    sf = sf.merge(tk[["ticker", "cik"]].drop_duplicates("ticker"), on="ticker", how="left")
    return sf


def main():
    d = fv.load_events()
    d = d[(d["forced"] == 1) & (d["who"] == "founder") & (d["why"] != "fraud")].copy()
    pre_cols = ["sp_slideann", "ind_slideann", "pr3_slideann", "prior12", "sp_prior12"]  # D-48a context
    v = pd.read_parquet(HERE / "out" / "founder_value.parquet")[["event_id", "mv31", "pr3_ticker"] + pre_cols]
    d = d.merge(v, on="event_id", how="left")
    d["day0"] = pd.to_datetime(d["day0"])
    d["first_px"] = pd.to_datetime(d["firstpricedate"], errors="coerce")
    ctrl = pd.read_parquet(HERE / "out" / "ops_matched.parquet").set_index("event_id")["ctrl_ticker"].to_dict()
    cpi = pd.read_csv(HERE / "cpi_u.csv", parse_dates=["date"]).set_index("date")["cpi"]
    cpi_y = cpi.groupby(cpi.index.year).mean()
    to23 = lambda y: cpi_y[2023] / cpi_y.get(y, np.nan)  # noqa: E731

    sf = annual()
    fy = sf.set_index(["ticker", "year"])
    gt = datasource.gentry()
    code = pd.to_numeric(gt["departure_code"], errors="coerce")
    link = datasource.gvkey_cik()[["gvkey", "cik"]]
    turn = gt[code.notna() & (code != 9)].merge(link, on="gvkey")[["cik", "fyear"]]
    turn_years = turn.groupby("cik")["fyear"].apply(set).to_dict()
    members = sp500_members()

    # --- the firm at t-1 and the buckets
    rows = []
    for e in d.itertuples():
        y = e.day0.year - 1
        r = {"event_id": e.event_id, "ticker": e.ticker, "coname": e.coname, "day0": e.day0, "dated": e.dated}
        if (e.ticker, y) in fy.index:
            f = fy.loc[(e.ticker, y)]
            r.update(
                mv=f["marketcap"] * to23(y) / 1e6,
                rev=f["revenue"] * to23(y) / 1e6,
                bm=f["equity"] / f["marketcap"] if f["equity"] > 0 and f["marketcap"] > 0 else np.nan,
                mcap_nom=f["marketcap"],
            )
        if pd.notna(e.first_px):
            r["years_listed"] = (e.day0 - e.first_px).days / 365.25
            r["censored"] = int(e.first_px <= PRICE_START)
        r["sp500"] = int(e.ticker in members(e.day0))
        rows.append(r)
    b = pd.DataFrame(rows)

    def meets(t):
        mv, rev, yrs = t
        listed = (b["years_listed"] >= yrs) | (b["censored"] == 1)
        return ((b["mv"] >= mv) & (b["rev"] >= rev) & listed).fillna(False)

    b["stable"] = meets(STABLE).astype(int)
    b["loose"] = meets(LOOSE).astype(int)
    b["size_ge1bn"] = (b["mv"] >= STABLE[0]).astype(int)
    d = d.merge(b.drop(columns=["ticker", "coname", "day0", "dated"]), on="event_id", how="left")
    cases_csv = HERE.parent / "paper" / "founder_cases" / "founder_cases.csv"  # D-48c: clearly forced out
    fc = pd.read_csv(cases_csv) if cases_csv.exists() else pd.DataFrame(columns=["event_id", "push_class"])
    pushed = set(fc.loc[fc["push_class"] == "pushed", "event_id"].astype(int))
    buckets = {
        "all": d["event_id"].notna(),
        "pushed": d["event_id"].astype(int).isin(pushed),
        "pushed_stable": d["event_id"].astype(int).isin(pushed) & (d["stable"] == 1),
        "stable": d["stable"] == 1,
        # D-48b correction: a firm without the fundamentals to judge is neither stable nor "not stable"
        "notstable": (d["stable"] != 1) & d["mv"].notna() & d["rev"].notna() & d["years_listed"].notna(),
        "loose": d["loose"] == 1,
        "sp500": d["sp500"] == 1,
        "nonsp500": d["sp500"] != 1,
        "ge1bn": d["size_ge1bn"] == 1,
        "lt1bn": (d["size_ge1bn"] != 1) & d["mv"].notna(),
    }
    for k, m in buckets.items():
        s = d[m]
        put(f"lh.bucket.{k}.n", len(s), n=len(s))
        for c in ("mv", "rev", "years_listed"):
            x = s[c].dropna()
            if len(x):
                put(f"lh.bucket.{k}.{c}.median", float(x.median()), n=int(len(x)))
        put(f"lh.bucket.{k}.sp500_share", float(s["sp500"].mean()) if len(s) else np.nan, n=len(s))
    put("lh.bucket.missing_fundamentals", int(d["mv"].isna().sum()), n=len(d))

    # --- characteristic match (size 70-130% at t-1, nearest book-to-market), up to ten candidates per event,
    # drawn from the firms in founder_value's price cache (every SF1 firm with an industry), so the cache is not rebuilt
    cached = set(json.loads((HERE / "out" / "fv_px_closeadj.tickers.json").read_text()))
    cand = {}
    for e in d.itertuples():
        y = e.day0.year - 1
        if not (np.isfinite(e.bm) and np.isfinite(e.mcap_nom)):
            continue
        pool = sf[(sf["year"] == y) & (sf["ticker"] != e.ticker) & (sf["marketcap"] > 0) & (sf["equity"] > 0)]
        pool = pool[pool["ticker"].isin(cached)]
        ratio = pool["marketcap"] / e.mcap_nom
        pool = pool[(ratio >= CHAR_BAND[0]) & (ratio <= CHAR_BAND[1])]
        y0 = e.day0.year
        pool = pool[[not any(y0 - 3 <= q <= y0 for q in turn_years.get(c, ())) for c in pool["cik"]]]
        if pool.empty:
            continue
        gap = (pool["equity"] / pool["marketcap"] - e.bm).abs()
        cand[e.event_id] = list(pool.assign(g=gap).sort_values(["g", "ticker"]).head(10)["ticker"])

    # --- prices
    ff = datasource.factors()
    ff["date"] = pd.to_datetime(ff["date"])
    ff = ff.set_index("date").sort_index()
    cal = ff.index
    M = np.cumprod(1 + (ff["mkt_rf"].astype(float) + ff["rf"].astype(float)).values / 100.0)
    pr3 = {e: str(t).split(";") for e, t in zip(d["event_id"], d["pr3_ticker"]) if isinstance(t, str) and t}
    pool_t = fa.industry_pools(d)
    tickers = (
        set(d["ticker"].dropna())
        | {t for ts in pr3.values() for t in ts}
        | {t for ts in pool_t.values() for t in ts}
        | {t for ts in cand.values() for t in ts}
        | {t for t in ctrl.values() if isinstance(t, str)}
    )
    px = fa.load_prices(tickers & cached, cal)
    act = datasource._sql("select ticker, date::date as date, action from sharadar.actions")
    act["date"] = pd.to_datetime(act["date"])
    act = act[act["ticker"].isin(px.columns)]
    dl = fv.delist_table(act, px)
    book = fv.Book(px, M, dl)
    spx = datasource.sp500().set_index("date")["closeadj"].astype(float)
    spx = spx[~spx.index.duplicated()].reindex(cal)
    sp_last = spx.last_valid_index()
    SP = spx.ffill().where(cal <= sp_last).values
    px_last = px.apply(lambda s: s.last_valid_index()).dropna().max()
    end = cal.get_loc(min(sp_last, px_last))
    put("lh.data_end", float(cal[end].year + (cal[end].dayofyear - 1) / 366), date=str(cal[end].date()))

    def col(t):
        return book.col.get(t) if isinstance(t, str) else None

    def gone(c, i0, i1):
        """(delisted before i1, kind) for column c, kind in bankrupt / takeover / other."""
        last = book.last[c]
        if last >= i1 or last < i0:
            return 0, None
        k = book.dl[c]
        return 1, ("bankrupt" if k <= -1 else "takeover" if k == 0 else "other")

    rows = []
    for e in d.itertuples():
        me = col(e.ticker)
        if me is None or e.day0 not in cal:
            continue
        i0 = cal.get_loc(e.day0) + 1
        if np.isnan(book.P[i0, me]):
            continue
        comp3 = [col(t) for t in pr3.get(e.event_id, []) if col(t) is not None]
        pool = np.array([col(t) for t in pool_t.get(e.event_id, []) if col(t) is not None], dtype=int)
        ch = next(
            (col(t) for t in cand.get(e.event_id, []) if col(t) is not None and not np.isnan(book.P[i0, col(t)])), None
        )
        rc = col(ctrl.get(e.event_id))
        r = {"event_id": e.event_id, "entry": cal[i0], "char_ticker": px.columns[ch] if ch is not None else None}
        for h, months in HOR.items():
            i1 = i0 + MONTH * months
            if i1 > end:
                continue
            r[f"firm_{h}"] = book.ret([me], i0, i1)[0]
            r[f"sp_{h}"] = SP[i1] / SP[i0] - 1 if not (np.isnan(SP[i0]) or np.isnan(SP[i1])) else np.nan
            if len(pool):
                x = book.ret(pool, i0, i1)
                x = x[~np.isnan(x)]
                r[f"ind_{h}"] = x.mean() if len(x) >= 3 else np.nan
                r[f"indmed_{h}"] = float(np.median(x)) if len(x) >= 3 else np.nan
            if len(comp3) == 3:
                x = book.ret(comp3, i0, i1)
                r[f"pr3_{h}"] = x.mean() if not np.isnan(x).any() else np.nan
                g3 = [gone(c, i0, i1) for c in comp3]
                r[f"pr3_gone_{h}"] = np.mean([g for g, _ in g3])
                r[f"pr3_bankrupt_{h}"] = np.mean([k == "bankrupt" for _, k in g3])
            if ch is not None:
                r[f"char_{h}"] = book.ret([ch], i0, i1)[0]
                g, k = gone(ch, i0, i1)
                r[f"char_gone_{h}"], r[f"char_bankrupt_{h}"] = g, int(k == "bankrupt")
            if rc is not None:
                r[f"roa_{h}"] = book.ret([rc], i0, i1)[0]
            g, k = gone(me, i0, i1)
            r[f"gone_{h}"], r[f"kind_{h}"] = g, k
        rows.append(r)
    w = pd.DataFrame(rows).merge(d, on="event_id", how="left")

    # --- operating performance at fiscal years +1, +2, +3, +5 against t-1
    def op(t, y0, k):
        if not isinstance(t, str) or (t, y0 - 1) not in fy.index or (t, y0 + k) not in fy.index:
            return np.nan, np.nan
        a, z = fy.loc[(t, y0 - 1)], fy.loc[(t, y0 + k)]
        droa = (z["roa"] - a["roa"]) * 100
        g = np.log(z["revenue"] / a["revenue"]) if a["revenue"] > 0 and z["revenue"] > 0 else np.nan
        return droa, g

    for i, e in w.iterrows():
        y0 = e["day0"].year
        for k in FY:
            f = op(e["ticker"], y0, k)
            cs = [op(t, y0, k) for t in pr3.get(e["event_id"], [])]
            c = op(e["char_ticker"], y0, k)
            for j, name in ((0, "droa"), (1, "grev")):
                w.at[i, f"{name}_firm_y{k}"] = f[j]
                vals = [x[j] for x in cs if np.isfinite(x[j])]
                w.at[i, f"{name}_pr3_y{k}"] = np.mean(vals) if vals else np.nan
                w.at[i, f"{name}_char_y{k}"] = c[j]
    w.drop(columns=["notes", "sources"], errors="ignore").to_parquet(HERE / "out" / "founder_horizons.parquet")

    name = (w["coname"].astype(str) + " (" + w["day0"].dt.year.astype(str) + ")").to_numpy()
    bmask = {k: w["event_id"].isin(d.loc[m, "event_id"]) for k, m in buckets.items()}
    for k, m in bmask.items():
        for samp, sm_ in (("", m), (".wd", m & (w["dated"] == 1))):
            s = w[sm_]
            nm = name[sm_.to_numpy()]
            for h in HOR:
                if f"firm_{h}" not in s:
                    continue
                for bb in BENCH:
                    if f"{bb}_{h}" in s:
                        describe(
                            f"lh.{k}{samp}.{bb}.{h}", s[f"firm_{h}"].to_numpy(float), s[f"{bb}_{h}"].to_numpy(float), nm
                        )
                if samp:
                    continue
                # survival: the firm against its competitors and its match
                g = s[f"gone_{h}"].dropna()
                n = int(len(g))
                put(f"lh.{k}.surv.{h}.n", n, n=n)
                if n >= MIN_CELL:
                    put(f"lh.{k}.surv.{h}.gone", float(g.mean()), n=n)
                    for kind in ("bankrupt", "takeover", "other"):
                        put(f"lh.{k}.surv.{h}.{kind}", float((s.loc[g.index, f"kind_{h}"] == kind).mean()), n=n)
                    for bb in ("pr3", "char"):
                        cc = f"{bb}_gone_{h}"
                        if cc not in s:
                            continue
                        pair = s[[f"gone_{h}", cc, f"kind_{h}", f"{bb}_bankrupt_{h}"]].dropna(subset=[f"gone_{h}", cc])
                        np_ = int(len(pair))
                        if np_ < MIN_CELL:
                            continue
                        diff = pair[f"gone_{h}"] - pair[cc]
                        p = float(stats.ttest_1samp(diff, 0).pvalue) if diff.std() > 0 else None
                        put(f"lh.{k}.surv.{h}.{bb}.gone", float(pair[cc].mean()), n=np_)
                        put(f"lh.{k}.surv.{h}.{bb}.gone_firm", float(pair[f"gone_{h}"].mean()), n=np_)
                        put(f"lh.{k}.surv.{h}.{bb}.gap", float(diff.mean()), n=np_, p=p)
                        bdiff = (pair[f"kind_{h}"] == "bankrupt").astype(float) - pair[f"{bb}_bankrupt_{h}"]
                        pb = float(stats.ttest_1samp(bdiff, 0).pvalue) if bdiff.std() > 0 else None
                        put(f"lh.{k}.surv.{h}.{bb}.bankrupt_gap", float(bdiff.mean()), n=np_, p=pb)
                        put(f"lh.{k}.surv.{h}.{bb}.bankrupt", float(pair[f"{bb}_bankrupt_{h}"].mean()), n=np_)
            if samp:
                continue
            for kk in FY:
                for var in ("droa", "grev"):
                    fcol = f"{var}_firm_y{kk}"
                    put(f"lh.{k}.op.{var}.y{kk}.filing", int(s[fcol].notna().sum()), n=len(s))
                    for bb in ("pr3", "char"):
                        x = (s[fcol] - s[f"{var}_{bb}_y{kk}"]).dropna().to_numpy(float)
                        n = int(len(x))
                        put(f"lh.{k}.op.{var}.{bb}.y{kk}.n", n, n=n)
                        if n >= MIN_CELL:
                            put(f"lh.{k}.op.{var}.{bb}.y{kk}.median", float(np.median(x)), n=n, p=wilcoxon_p(x))
                    xf = s[fcol].dropna().to_numpy(float)
                    if len(xf) >= MIN_CELL:
                        put(f"lh.{k}.op.{var}.firm.y{kk}.median", float(np.median(xf)), n=int(len(xf)))

    # D-48a: the record before the dismissal, by bucket (context, added after the D-48 results were seen)
    for k, m in bmask.items():
        s = w[m]
        pre = {
            "sp": s["sp_slideann"],
            "ind": s["ind_slideann"],
            "pr3": s["pr3_slideann"],
            "prior": s["prior12"] - s["sp_prior12"],
        }
        for bb, x in pre.items():
            x = x.dropna().to_numpy(float)
            n = int(len(x))
            put(f"lh.{k}.pre.{bb}.n", n, n=n)
            if n >= MIN_CELL:
                t, p = fa.skew_t(x)
                put(f"lh.{k}.pre.{bb}.mean", float(x.mean()), n=n, t=t, p=p)
                put(f"lh.{k}.pre.{bb}.median", float(np.median(x)), n=n, p=wilcoxon_p(x))

    # Holm across the investor family: each sample's 4 horizons x 4 benchmarks, medians and means
    fam = {}
    for k in ("all", "stable"):
        for stat in ("median", "mean"):
            keys = [f"lh.{k}.{bb}.{h}.gap.{stat}" for bb in HEAD for h in HOR]
            fam[f"{k}.{stat}"] = holm(keys, "p_holm16")
        put(f"lh.{k}.family_size", 16, n=16)
    holm([f"lh.{k}.{bb}.{h}.gap.median" for k in ("all", "stable") for bb in HEAD for h in HOR], "p_holm32")

    # --- calendar-time portfolios
    ev_t = sorted((set(w["ticker"].dropna()) | {t for ts in pr3.values() for t in ts}) & set(px.columns))
    rets = fa.monthly_from_matrix(px[ev_t], dl, cal[end]).set_index(["ticker", "month"])["ret"]
    book = None  # free the price matrix before the portfolios
    fac = ca.monthly_factors()
    cal_keys = {"all": [], "stable": []}
    for k in ("all", "stable", "sp500", "loose"):
        ev = w[bmask[k]].drop_duplicates("event_id")
        for H in HOR.values():
            hold, spread = [], []
            for e in ev.itertuples():
                start = pd.Timestamp(e.entry).to_period("M") + 1
                months = pd.period_range(start, periods=H, freq="M")
                for mth in months:
                    fr_ = rets.get((e.ticker, mth))
                    if fr_ is None or not np.isfinite(fr_):
                        continue
                    hold.append((mth, fr_))
                    cs = [rets.get((t, mth)) for t in pr3.get(e.event_id, [])]
                    cs = [c for c in cs if c is not None and np.isfinite(c)]
                    if cs:
                        spread.append((mth, fr_ - float(np.mean(cs))))
            for kind, data, excess in (("ff6", hold, True), ("capm", hold, True), ("spread", spread, False)):
                if not data:
                    continue
                x = pd.DataFrame(data, columns=["month", "ret"]).groupby("month")["ret"].agg(["mean", "size"])
                x = x.join(fac, how="inner")
                if len(x) < 24:
                    continue
                y = x["mean"] - (x["rf"] if excess else 0)
                cols = ["mkt_rf"] if kind == "capm" else ["mkt_rf", "smb", "hml", "rmw", "cma", "mom"]
                fit = sm.OLS(y, sm.add_constant(x[cols])).fit(cov_type="HAC", cov_kwds={"maxlags": 6})
                a, se = fit.params["const"], fit.bse["const"]
                key = f"lh.{k}.cal.{kind}.{H}m"
                put(
                    key,
                    a,
                    n=int(fit.nobs),
                    t=float(fit.tvalues["const"]),
                    p=float(fit.pvalues["const"]),
                    se=float(se),
                    ci_low=float(a - 1.96 * se),
                    ci_high=float(a + 1.96 * se),
                    firms=float(x["size"].mean()),
                    firms_min=int(x["size"].min()),
                    mde=float(2.8 * se),
                )
                if k in cal_keys and kind in ("ff6", "spread"):
                    cal_keys[k].append(key)
    holm(cal_keys["all"] + cal_keys["stable"], "p_holm16")

    # named stable firms: $100 after 36 months against the S&P 500 and the competitors (cases, as Table IA.9)
    s = w[bmask["stable"]]
    R["lh.stable.cases"] = {
        "value": None,
        "rows": [
            {
                "firm": str(r.coname),
                "year": int(r.day0.year),
                "why": str(r.why),
                "sp500": int(r.sp500),
                "mv_bn": None if pd.isna(r.mv) else round(float(r.mv) / 1000, 1),
                "inv_firm_m36": None if pd.isna(getattr(r, "firm_m36", np.nan)) else round(100 * (1 + r.firm_m36)),
                "inv_sp_m36": None if pd.isna(getattr(r, "sp_m36", np.nan)) else round(100 * (1 + r.sp_m36)),
                "inv_pr3_m36": None if pd.isna(getattr(r, "pr3_m36", np.nan)) else round(100 * (1 + r.pr3_m36)),
                "gone_m60": None if pd.isna(getattr(r, "gone_m60", np.nan)) else int(r.gone_m60),
                "kind_m60": getattr(r, "kind_m60", None) if isinstance(getattr(r, "kind_m60", None), str) else None,
            }
            for r in s.sort_values("day0").itertuples()
        ],
    }
    OUT.joinpath("founder_horizons_stats.json").write_text(json.dumps(R, indent=1, default=str))
    for k in sorted(R):
        if (
            k.startswith(("lh.stable.", "lh.all.", "lh.bucket."))
            and k.endswith((".n", ".median", "16m", "12m", "24m", "36m", "60m"))
            and ".wd." not in k
        ):
            r = R[k]
            print(
                k,
                None if r.get("value") is None else round(r["value"], 4),
                r.get("n"),
                None if r.get("p") is None else round(r["p"], 3),
                r.get("p_holm16"),
            )


if __name__ == "__main__":
    main()
