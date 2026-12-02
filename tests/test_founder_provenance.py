"""Sacked paper: every printed number has provenance, and the headline numbers are
recomputed independently (25 Nov 2026)."""

import csv
import importlib.util
import json
import pathlib

import pytest

PACK = pathlib.Path(__file__).resolve().parents[1]


def _load(name: str):
    """The pack's own module, loaded from its file under a unique name. Another paper's analysis folder can put a
    module of the same name ('provenance') first on sys.path in the same test process, depending on how CI shards
    the tests."""
    spec = importlib.util.spec_from_file_location(f"founder_ceo_exits_{name}", PACK / "analysis" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


provenance = _load("provenance")


def _payload():
    return json.loads((PACK / "outputs" / "combined_results.json").read_text())


def test_template_has_no_typed_numbers():
    lits = provenance.template_literals((PACK / "paper" / "template.md").read_text())
    assert lits == [], f"numbers typed into the template: {lits[:10]}"


def test_constants_have_sources():
    constants = _load("constants")
    for name, value, source in constants.CONSTANTS:
        assert name and value != "" and source, name


@pytest.mark.skipif(not (PACK / "outputs" / "combined_results.json").exists(), reason="results not built")
def test_every_statistic_has_full_provenance():
    bad = [s["stat_id"] for sec in _payload()["sections"] for s in sec["statistics"] if provenance.complete(s)]
    assert bad == [], f"{len(bad)} statistics lack provenance, e.g. {bad[:5]}"


@pytest.mark.skipif(not (PACK / "paper" / "PROVENANCE.csv").exists(), reason="draft not built")
def test_every_printed_number_is_in_provenance_csv():
    rows = list(csv.DictReader(open(PACK / "paper" / "PROVENANCE.csv")))
    assert rows
    for r in rows:
        assert r["printed"] and r["id"] and r["source"], r
        if r["kind"] != "constant":
            assert (
                r["results_file"] and r["script"] and r["function"] and r["inputs"] and r["window"] and r["formula"]
            ), r
    cells = json.loads((PACK / "outputs" / "table_cell_sources.json").read_text())
    assert all(c["file"] for v in cells.values() for c in v), "a table cell has no source"


HEADLINE_TOL = {
    "fv.founder.sp.slideann.ret.mean": 0.005,
    "fv.founder.pr.slideann.ret.mean": 0.005,
    "fv.founder.pr3.slideann.ret.mean": 0.005,
    "fv.founder.ind.slideann.ret.mean": 1e-9,
    "fv.founder.roa.slideann.ret.mean": 1e-9,
    "exit.forced.bankruptcy_5y": 0.01,
    "exit.retired.bankruptcy_5y": 0.01,
    "car.conduct.mm_m1p1.mean": 0.005,
    "car.criminal.mm_m1p1.mean": 0.005,
    "fvinv.founder.firm_pr3.d1.median": 0.01,
    "fvinv.founder.pr3.d1.median": 0.01,
}
# The single and three-competitor gaps differ from the pack by 0.4 and 0.2 points because of one event (Provell,
# 2001), whose competitor stops trading inside the window: the pack applies its delisting rule (Section 3), this
# check holds the last price. Every other event agrees to 0.2 points (verify/README.md).


@pytest.mark.skipif(not (PACK / "verify" / "headline_recomputed.json").exists(), reason="recomputation not run")
@pytest.mark.parametrize("key,tol", sorted(HEADLINE_TOL.items()))
def test_headline_recomputed_independently(key, tol):
    rec = json.loads((PACK / "verify" / "headline_recomputed.json").read_text())
    if (PACK / "outputs" / "combined_results.json").exists():
        st = {s["stat_id"]: s for sec in _payload()["sections"] for s in sec["statistics"]}
    else:  # CI: outputs are git-ignored; combine_results.py commits this snapshot on every build
        st = json.loads((PACK / "verify" / "headline_pack.json").read_text())
    assert key in rec and key in st
    assert abs(rec[key]["value"] - st[key]["value"]) <= tol, (key, rec[key], st[key]["value"])
    assert abs(rec[key]["n"] - st[key]["n"]) <= max(1, round(0.02 * st[key]["n"])), (key, rec[key]["n"], st[key]["n"])
