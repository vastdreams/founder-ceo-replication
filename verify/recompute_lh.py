"""Independent recomputation of the D-48 headline: stable founder firms against the S&P 500 at 12, 36 and 60 months.

Written without founder_value.py or founder_horizons.py: it reads the event list (which firms, which day) from
analysis/out/founder_horizons.parquet, then rebuilds every return from the raw price tables with plain pandas:
the firm's split- and dividend-adjusted close (sharadar.sep closeadj), SPY's close with dividends reinvested, the
trading calendar of the Fama-French factor file, and the delisting rule stated in the paper (-100% bankruptcy or
liquidation, 0 for a takeover, -30% otherwise, then the proceeds held in the market). Prints each recomputed median
beside the pipeline's value; exits 1 if any differs by more than 0.5 percentage points.
"""

import json
import pathlib
import sys

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "analysis"))
import datasource  # noqa: E402  (raw tables only)

H = {"m12": 252, "m36": 756, "m60": 1260}
BANKRUPT = {"bankruptcyliquidation"}
ZERO = {"acquisitionby", "mergerfrom", "mergerto", "acquisitionof"}


def main():
    ev = pd.read_parquet(HERE.parent / "analysis" / "out" / "founder_horizons.parquet")
    ev = ev[ev["stable"] == 1]
    ff = datasource.factors()
    ff["date"] = pd.to_datetime(ff["date"])
    ff = ff.set_index("date").sort_index()
    cal = ff.index
    mkt = np.cumprod(1 + (ff["mkt_rf"].astype(float) + ff["rf"].astype(float)).values / 100.0)
    spy = datasource.sp500().set_index("date")["closeadj"].astype(float)
    spy = spy[~spy.index.duplicated()].reindex(cal).ffill()
    res = {h: [] for h in H}
    for e in ev.itertuples():
        px = datasource._sql(
            "select date, closeadj from sharadar.sep where ticker = %(t)s and closeadj > 0 order by date",
            {"t": e.ticker},
        )
        px["date"] = pd.to_datetime(px["date"])
        s = px.set_index("date")["closeadj"].astype(float)
        s = s[~s.index.duplicated()]
        last_day = s.index.max()
        s = s.reindex(cal).ffill()
        s[s.index > last_day] = np.nan
        i0 = cal.get_loc(pd.Timestamp(e.day0)) + 1
        act = datasource._sql(
            "select date::date as date, lower(action) as action from sharadar.actions where ticker = %(t)s",
            {"t": e.ticker},
        )
        act["date"] = pd.to_datetime(act["date"])
        near = set(
            act[(act["date"] >= last_day - pd.Timedelta(days=10)) & (act["date"] <= last_day + pd.Timedelta(days=60))][
                "action"
            ]
        )
        dl = -1.0 if near & BANKRUPT else (0.0 if near & ZERO else -0.30)
        for h, n in H.items():
            i1 = i0 + n
            if i1 >= len(cal) or np.isnan(spy.iloc[i1]) or np.isnan(spy.iloc[i0]):
                continue
            p0 = s.iloc[i0]
            if np.isnan(p0):
                continue
            if not np.isnan(s.iloc[i1]):
                firm = s.iloc[i1] / p0 - 1
            else:
                il = cal.get_loc(last_day)
                firm = s.iloc[il] / p0 * (1 + dl) * (mkt[i1] / mkt[il]) - 1
            res[h].append(firm - (spy.iloc[i1] / spy.iloc[i0] - 1))
    pipe = json.loads((HERE.parent / "outputs" / "founder_horizons_stats.json").read_text())
    bad = 0
    for h in H:
        x = np.array(res[h])
        mine = float(np.median(x)) if len(x) else float("nan")
        theirs = pipe[f"lh.stable.sp.{h}.gap.median"]["value"]
        n = pipe[f"lh.stable.sp.{h}.gap.median"]["n"]
        ok = abs(mine - theirs) <= 0.005 and len(x) == n
        bad += not ok
        print(
            f"stable vs S&P 500 {h}: recomputed {mine:+.4f} (n={len(x)}), pipeline {theirs:+.4f} (n={n}) {'OK' if ok else 'DIFF'}"
        )
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
