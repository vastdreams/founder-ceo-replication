"""Internet Appendix exhibits numbered in the order they appear (D-48 restructure, 28 Nov 2026).

The template keeps each appendix table's and figure's earlier label; this module reads paper/template.md and maps each
label to its number by order of appearance: a table by its <!-- TABLE:IA.x --> marker, a figure by its image line.
combine_results.py renames the table titles with the map and draft_paper.py rewrites every reference in the text, so the
payload and the manuscript always agree.
"""

import pathlib
import re

TEMPLATE = pathlib.Path(__file__).resolve().parents[1] / "paper" / "template.md"


def maps(text: str | None = None) -> tuple[dict, dict]:
    """Pure on its input: ({old IA table number: new}, {old IA figure number: new}), numbers as strings."""
    t = TEMPLATE.read_text() if text is None else text
    tabs, figs = [], []
    for m in re.finditer(r"<!-- TABLE:IA\.(\d+) -->|!\[Figure IA\.(\d+)\.", t):
        if m.group(1) and m.group(1) not in tabs:
            tabs.append(m.group(1))
        if m.group(2) and m.group(2) not in figs:
            figs.append(m.group(2))
    return {o: str(i + 1) for i, o in enumerate(tabs)}, {o: str(i + 1) for i, o in enumerate(figs)}


def rename(text: str, tab: dict, fig: dict) -> str:
    """Every 'Table IA.x', 'Tables IA.x and IA.y', 'TABLE:IA.x' and 'Figure IA.x' rewritten at once."""
    text = re.sub(
        r"(Table |Tables |TABLE:|and |, )IA\.(\d+)\b",
        lambda m: f"{m.group(1)}IA.{tab.get(m.group(2), m.group(2))}",
        text,
    )
    return re.sub(r"(Figure |Figures )IA\.(\d+)\b", lambda m: f"{m.group(1)}IA.{fig.get(m.group(2), m.group(2))}", text)
