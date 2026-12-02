"""Every constant the paper prints, in one place, with its source (25 Nov 2026: every number has provenance).

Each entry is (name, value as printed, source). The template refers to a constant as {{name}}; draft_paper.py fills it
from combined_results.json, which carries this list. Values that the analysis also uses are read from here by the
analysis scripts where they are shared; the source names the script or document that fixes each one.
"""

M = "−"  # the minus sign the paper prints

CONSTANTS = (
    # sample and units
    (
        "sample_start",
        "1998",
        "build_events.py: first year of the main sample (Gentry et al. 2021 coverage with prices)",
    ),
    ("sample_end", "2023", "build_events.py: last announcement year in the dismissal database"),
    ("db_start", "1992", "Gentry et al. (2021) open CEO dismissal database: first year covered"),
    ("dollar_year", "2023", "founder_value.py: CPI-U deflator base year (analysis/cpi_u.csv)"),
    ("invest_usd", "$100", "founder_value.py INVEST: the $100 investment line (D-34 addendum)"),
    ("ci_pct", "95%", "convention: two-sided 95% intervals (stats_ops.py, founder_value.py)"),
    (
        "power_pct",
        "80%",
        "convention: power of the smallest-detectable-effect rule, 2.8 standard errors (combine_results.py)",
    ),
    ("lit_gentry_start", "2000", "Gentry et al. (2021), p. 968: the article covers 2000 to 2018"),
    ("lit_gentry_end", "2018", "Gentry et al. (2021), p. 968: the article covers 2000 to 2018"),
    ("op_family", "16", "operating tests on stable firms: two measures, two benchmarks, four years (Holm family)"),
    (
        "fa_founder_redated",
        "13",
        "paper/founder_cases/CASES.md, corrections: founder dates moved to the first public report (redate)",
    ),
    (
        "fa_founder_recoded",
        "4",
        "Internet Appendix A and the Table IA.1 note: founder reasons recoded (two to fraud, one from fraud to personal conduct, one from a boardroom coup to another reason)",
    ),
    ("db_code_dismiss_a", "3", "Gentry et al. (2021) departure code 3: dismissal for job performance"),
    ("db_code_dismiss_b", "4", "Gentry et al. (2021) departure code 4: dismissal for legal violations or concerns"),
    ("db_code_retire", "5", "Gentry et al. (2021) departure code 5: voluntary retirement"),
    ("date_agree_days", "3", "describe.py: database date against 8-K date, agreement window in days"),
    ("ff_industries", "48", "Fama-French 48-industry classification (D-34 broad match)"),
    # event windows, trading days relative to the announcement (day 0)
    ("d_slide0", f"{M}30", "event_study.py / founder_value.py WINDOWS: start of the slide window"),
    ("d_slide1", f"{M}2", "event_study.py / founder_value.py WINDOWS: end of the slide window"),
    ("d_ann0", f"{M}1", "event_study.py: start of the announcement window"),
    ("d_ann1", "+1", "event_study.py: end of the announcement window"),
    ("d_post0", "+2", "event_study.py: start of the post-announcement window"),
    ("d_post1", "+60", "event_study.py: end of the post-announcement window"),
    ("d_wide0", f"{M}5", "referee_checks.py: start of the wide window"),
    ("d_wide1", "+5", "referee_checks.py: end of the wide window"),
    ("d_entry", f"{M}31", "founder_value.py: the close of day -31 starts the six-week window"),
    ("d_prior0", f"{M}282", "founder_value.py PRIOR: start of the prior-year return used for matching"),
    ("d_prior1", f"{M}31", "founder_value.py PRIOR: end of the prior-year return used for matching"),
    ("fig_d0", "-30", "figures.py: Figure 1 first day"),
    ("fig_d1", "+60", "figures.py: Figure 1 last day"),
    ("d_p2", "+2", "founder_timing.py: start of days +2 to +5"),
    ("d_p5", "+5", "founder_timing.py: end of days +2 to +5"),
    ("m_first", "1", "calendar_alpha.py / figures.py: first month after the announcement"),
    ("m12", "12", "founder_value.py / ops_matched.py: one-year horizon in months"),
    ("m36", "36", "founder_value.py / calendar_alpha.py: three-year horizon in months"),
    ("m60", "60", "founder_value.py: five-year horizon in months"),
    ("fy_pre", f"{M}3", "founder_growth.py: first fiscal year before the dismissal"),
    ("fy_pre1", f"{M}1", "founder_growth.py: last fiscal year before the dismissal"),
    ("fy_post3", "+3", "founder_growth.py: three years after"),
    ("fy_post5", "+5", "founder_growth.py: five years after"),
    ("fy_plus1", "+1", "ops_matched.py: fiscal year +1"),
    # rules and thresholds
    ("delist_bankrupt", "100%", "event_study.py: delisting return for a bankruptcy (minus 100%)"),
    ("delist_bankrupt_signed", f"{M}100%", "founder_growth.py: revenue growth assigned to a failed firm"),
    ("delist_other", "30%", "event_study.py shumway_delist_return: other delistings (minus 30%, Shumway 1997)"),
    ("size_band", "50%", "founder_value.py NEW_BAND: competitor market value within 50% (D-37 item 4)"),
    ("screen_sensitivity_req", "70%", "DECISIONS.md D-38: required sensitivity of the succession screen"),
    ("screen_days", "90", "DECISIONS.md D-38: succession screen, days between announcement and exit"),
    ("winsor_low", "1%", "stats_ops.py: winsorising, lower tail"),
    ("winsor_high", "99%", "stats_ops.py: winsorising, upper tail"),
    ("cost_bp", "50", "founder_timing.py: round-trip trading cost in basis points (D-46)"),
    ("crisis_y0", "2008", "referee_checks.py: robustness excludes the financial-crisis years"),
    ("crisis_y1", "2009", "referee_checks.py: robustness excludes the financial-crisis years"),
    ("delist_worst", "100%", "referee_checks.py: every non-takeover delisting set to minus 100%"),
    ("pre_start", "1992", "pre1998_tsr.py: first year of the pre-sample proxy-graph check"),
    ("pre_end", "1997", "pre1998_tsr.py: last year of the pre-sample proxy-graph check"),
    ("size_small_usd", "$300 million", "stats_ops.py SIZE_BANDS: upper edge of the smallest size band"),
    ("size_mega_usd", "$5 billion", "stats_ops.py SIZE_BANDS: lower edge of the largest size band"),
    ("early_bankrupt_days", "180", "stats_ops.py: bankruptcy recorded within 180 days marks a firm already failing"),
    ("fy_plus2", "+2", "ops_matched.py: fiscal year +2"),
    ("fy_minus1_ascii", "-1", "ops_matched.py: base fiscal year -1"),
    ("fy_zero", "0", "ops_matched.py: fiscal year of the departure"),
    ("index_base", "100", "founder_growth.py: revenue index base in the year before the dismissal"),
    ("days_12m", "252", "12 months x 21 trading days (founder_value.py, stats_returns.py)"),
    ("days_36m", "756", "36 months x 21 trading days"),
    ("days_60m", "1,260", "60 months x 21 trading days"),
    # dated events named in the text, each from the case files or a cited source
    ("hook_month", "November 2026", "NVIDIA 8-K and newsroom (nvidia2026form8k, nvidia2026reinstate)"),
    ("metoo_year", "2017", "Baharad et al. (2026), cited in the text"),
    ("case_enron_year", "2000", "paper/founder_cases/founder_cases.csv, event 1923 (Enron, 13 Dec 2000)"),
    ("case_jde_year", "2002", "paper/d44_corrections.csv, event 7861 (J.D. Edwards, 4 Jan 2002)"),
    ("case_mednax_year", "2020", "paper/d44_corrections.csv, event 7188 (Mednax, 13 Jul 2020)"),
    ("case_cypress_year", "2016", "paper/d44_corrections.csv, event 4161 (Cypress Semiconductor, 28 Apr 2016)"),
    ("case_healthsouth_year", "2003", "paper/date_corrections.csv, event 10421 (HealthSouth, 20 Mar 2003)"),
    ("case_adapthealth_year", "2021", "paper/date_corrections.csv, event 10360 (AdaptHealth, 13 Apr 2021)"),
    # D-48: the long-horizon design (design addendum D-48, analysis/founder_horizons.py)
    ("stable_mv_usd", "$1 billion", "founder_horizons.py STABLE: market value floor at t-1, 2023 dollars (D-48)"),
    ("stable_rev_usd", "$250 million", "founder_horizons.py STABLE: revenue floor at t-1, 2023 dollars (D-48)"),
    ("stable_years", "five", "founder_horizons.py STABLE: years listed at the announcement (D-48)"),
    ("loose_mv_usd", "$500 million", "founder_horizons.py LOOSE: market value floor (D-48)"),
    ("loose_rev_usd", "$100 million", "founder_horizons.py LOOSE: revenue floor (D-48)"),
    ("loose_years", "three", "founder_horizons.py LOOSE: years listed (D-48)"),
    ("operator_floor_usd", "$100 million", "author review, 28 Nov 2026: the size floor floated (D-48)"),
    ("char_band", "70% to 130%", "founder_horizons.py CHAR_BAND: size band of the size-and-value match (D-48)"),
    ("price_file_start", "31 December 1997", "Sharadar SEP: first date in the price file (D-48)"),
    ("lit_fahlenbrach_years", "1993 to 2002", "fahlenbrach2009: sample years of the founder-CEO return evidence"),
    ("lit_morck_sample", "Fortune 500 firms", "morck1989: sample (NBER WP 2532, abstract)"),
    ("lit_villalonga_sample", "Fortune 500 firms over 1994 to 2000", "villalonga2006: sample (Table IX)"),
    ("lit_anderson_sample", "S&P 500 firms over 1992 to 1999", "anderson2003: sample"),
    (
        "close_cohort_a",
        "1999 to 2002",
        "design addendum D-49: dismissals whose five-year windows run through the 2000-2002 market fall",
    ),
    (
        "close_cohort_b",
        "2007 to 2009",
        "design addendum D-49: dismissals whose windows run through the 2008-2009 market fall",
    ),
    ("sp_midcap", "S&P MidCap 400", "S&P Dow Jones Indices: the mid-cap index of the S&P 1500"),
    ("sp_smallcap", "S&P SmallCap 600", "S&P Dow Jones Indices: the small-cap index of the S&P 1500"),
    ("alpha_level", "0.05", "convention: the 5% significance level"),
    ("fy_list", "+1, +2, +3 and +5", "founder_horizons.py FY: fiscal years after the announcement year (D-48)"),
    ("months_2y", "24", "founder_horizons.py HOR: the two-year horizon in months (D-48)"),
    ("boot_draws", "10,000", "founder_horizons.py BOOT: bootstrap draws for the interval on mean gaps"),
    ("lh_family", "16", "founder_horizons.py: tests in each investor family, 4 horizons x 4 benchmarks (D-48)"),
    ("lh_family_all", "32", "founder_horizons.py: return tests across both samples (D-48 section 7)"),
    (
        "reason_codes",
        "15",
        "paper/second_coding/rules.md: the reason codes of the written rules the second coders were given",
    ),
    # the edges of the size bands the case tables print instead of firms' market values (analysis/sizeband.py EDGES)
    ("band_1", "$1", "sizeband.py EDGES: lower edge of the $1 to $3 billion band"),
    ("band_3", "$3", "sizeband.py EDGES: lower edge of the $3 to $10 billion band"),
    ("band_10", "$10", "sizeband.py EDGES: lower edge of the $10 to $25 billion band"),
    ("band_1bn", "$1 billion", "sizeband.py EDGES: top edge of the under-$1-billion band"),
    ("band_3bn", "$3 billion", "sizeband.py EDGES: top edge of the $1 to $3 billion band"),
    ("band_10bn", "$10 billion", "sizeband.py EDGES: top edge of the $3 to $10 billion band"),
    (
        "band_25bn",
        "$25 billion",
        "sizeband.py EDGES: top edge of the $10 to $25 billion band, lower edge of the top band",
    ),
)


def _second_coding():
    """Constants read from the second-coding results (analysis/second_coding.py -> outputs/second_coding_stats.json)."""
    import json
    import pathlib

    f = pathlib.Path(__file__).resolve().parent.parent / "outputs" / "second_coding_stats.json"
    if not f.exists():
        return ()
    s = json.loads(f.read_text())
    src = "analysis/second_coding.py: outputs/second_coding_stats.json"

    def rng(view, field, fm, coders="ABC"):
        v = [s[f"sc.{view}.{c}"][field] for c in coders]
        return fm(min(v)), fm(max(v))

    pct = lambda x: f"{x * 100:.1f}%"  # noqa: E731
    k2 = lambda x: f"{x:.2f}"  # noqa: E731
    out = []
    for view, tag in (("founder", "founder"), ("reason", "reason"), ("split", "split")):
        a0, a1 = rng(view, "value", pct)
        k0, k1 = rng(view, "kappa", k2)
        out += [
            (f"sc_{tag}_agree_lo", a0, f"{src}: lowest agreement of the three second coders, {view}"),
            (f"sc_{tag}_agree_hi", a1, f"{src}: highest agreement of the three second coders, {view}"),
            (f"sc_{tag}_kappa_lo", k0, f"{src}: lowest kappa of the three second coders, {view}"),
            (f"sc_{tag}_kappa_hi", k1, f"{src}: highest kappa of the three second coders, {view}"),
        ]
        maj = s[f"sc.{view}.majority"]
        out += [
            (
                f"sc_{tag}_maj_agree",
                pct(maj["value"]),
                f"{src}: first coding against the second coders' majority, {view}",
            ),
            (f"sc_{tag}_maj_kappa", k2(maj["kappa"]), f"{src}: kappa against the second coders' majority, {view}"),
            (f"sc_{tag}_maj_lo", k2(maj["ci_low"]), f"{src}: lower end of its bootstrap interval, {view}"),
            (f"sc_{tag}_maj_hi", k2(maj["ci_high"]), f"{src}: upper end of its bootstrap interval, {view}"),
            (f"sc_{tag}_maj_n", str(maj["n"]), f"{src}: cases with a second-coder majority, {view}"),
            (
                f"sc_{tag}_maj_differ",
                str(maj["differ"]),
                f"{src}: cases where the majority differs from the first coding, {view}",
            ),
        ]
    fk = [s[f"sc.founder.{c}"] for c in "ABC"]
    d = s["sc.draw"]
    f_maj = s["sc.founder.majority"]
    out += [
        (
            "sc_founder_ci_lo",
            k2(min(x["ci_low"] for x in fk)),
            f"{src}: lowest lower end of the founder kappa intervals",
        ),
        (
            "sc_founder_ci_lo_max",
            k2(max(x["ci_low"] for x in fk)),
            f"{src}: highest lower end of the founder kappa intervals",
        ),
        (
            "sc_founder_ci_hi",
            k2(max(x["ci_high"] for x in fk)),
            f"{src}: highest upper end of the founder kappa intervals",
        ),
        (
            "sc_founder_ci_lo_b",
            k2(s["sc.founder.B"]["ci_low"]),
            f"{src}: lower end of the lowest founder kappa's interval",
        ),
        (
            "sc_founder_k_ab",
            k2(s["sc.founder.AB"]["kappa"]),
            f"{src}: kappa between second coders A and B, founder status",
        ),
        (
            "sc_founder_k_ac",
            k2(s["sc.founder.AC"]["kappa"]),
            f"{src}: kappa between second coders A and C, founder status",
        ),
        (
            "sc_founder_k_bc",
            k2(s["sc.founder.BC"]["kappa"]),
            f"{src}: kappa between second coders B and C, founder status",
        ),
        (
            "sc_founder_k_b",
            k2(s["sc.founder.B"]["kappa"]),
            f"{src}: kappa between the first coding and second coder B, founder status",
        ),
        (
            "sc_founder_k_a",
            k2(s["sc.founder.A"]["kappa"]),
            f"{src}: kappa between the first coding and second coder A, founder status",
        ),
        (
            "sc_founder_k_c",
            k2(s["sc.founder.C"]["kappa"]),
            f"{src}: kappa between the first coding and second coder C, founder status",
        ),
        ("sc_n_founder", str(d["founder_n"]), f"{src}: founder codes in the random fifth"),
        ("sc_n_reason", str(d["reason_n"]), f"{src}: reason codes in the random fifth"),
        ("sc_pop_founder", str(d["founder_pop"]), "paper/founder_review.csv: founder codes the first review checked"),
        (
            "sc_pop_reason",
            str(d["reason_pop"]),
            "paper/fraud_review.csv, personal_conduct_review.csv and conduct_review.csv: cases whose reason the first review checked (one case counted once)",
        ),
        ("sc_draws", f"{d['draws']:,}", f"{src}: bootstrap resamples of the cases"),
        (
            "sc_founder_to_yes",
            str(f_maj["differ_to_yes"]),
            f"{src}: founder codes of no or unclear that the majority reads as yes",
        ),
        (
            "sc_founder_to_not",
            str(f_maj["differ_to_not_yes"]),
            f"{src}: founder codes of yes that the majority reads as no or unclear",
        ),
    ]
    return tuple(out)


CONSTANTS = CONSTANTS + _second_coding()


def as_payload():
    """The constants as the payload lists them: name, value, source."""
    return [{"name": n, "value": v, "source": s} for n, v, s in CONSTANTS]
