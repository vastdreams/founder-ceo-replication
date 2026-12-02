#!/bin/bash
# The Level 2 pipeline, in order, from the licensed tables (FCE_DATA_DIR) to the paper and its figures.
# Usage: bash run_all.sh  (from analysis/). Stops at the first failure. Needs the licensed Sharadar tables as files
# (see datasource.py), the free inputs written by export_free_inputs.py, and redate.py's out/redate.parquet.
set -e
P=${PY:-python}
export FCE_DATA_SOURCE=${FCE_DATA_SOURCE:-files}
# 1. Events, returns, controls, case coding, founder flag and the main statistics
for s in build_events event_study controls paths ops_matched delist_dates coding_final screen founder_final stats_returns stats_ops board_outcomes referee_checks founder_reason founder_value founder_growth founder_alpha founder_appendix d44_compare pre1998_tsr describe calendar_alpha figure_series; do
  echo "== $s"
  $P -W ignore $s.py | tail -3
done
echo "== founder_value (screened)"
FV_SCREEN=1 FV_STATS_FILE=founder_value_stats_screen.json $P -W ignore founder_value.py | tail -3
# 2. The long run after a founder is fired, its checks, and the benchmark checks added after the main results
for s in founder_horizons founder_horizons_checks founder_close_checks figure_series_lh; do
  echo "== $s"
  $P -W ignore $s.py | tail -3
done
# 3. Steps that need inputs outside the tables, run separately before step 4 (see each file's header):
#    scandal_scan.py scan|extract|build, then scandal_stats.py   (New York Times Archive files)
#    founder_missed_check.py                                      (Wikidata founders file)
#    founder_timing.py extract|release|minute|analyse             (8-K acceptance times, minute bars)
#    founder_cases.py                                             (writes the case files)
# 4. The numbers, the text and the figures
for s in combine_results draft_paper figures; do
  echo "== $s"
  $P -W ignore $s.py | tail -3
done
echo RUN_ALL_DONE
