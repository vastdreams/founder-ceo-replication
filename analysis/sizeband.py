"""Size bands for the case tables.

The paper's case tables (Tables IA.20 and IA.42) show a firm's size as a band, never as a value: the underlying
market values come from licensed fundamentals, and only aggregates of them are published. A band spans a factor of
about three, so a firm's value cannot be read back from it. The band edges are in billions of dollars, in the same
dollars as the table that prints them (nominal in Table IA.20, 2023 dollars in Table IA.42).
"""

EDGES = (1.0, 3.0, 10.0, 25.0)
LABELS = ("Under $1 billion", "$1 to $3 billion", "$3 to $10 billion", "$10 to $25 billion", "Over $25 billion")


def band(value_bn):
    """The band label for a market value in billions of dollars; '' when the value is missing."""
    if value_bn is None or value_bn != value_bn:
        return ""
    return LABELS[sum(value_bn >= e for e in EDGES)]


def count_text(bands):
    """How many firms fall in each band, largest band first: an aggregate, not any firm's value."""
    words = dict(
        enumerate(
            "one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split(),
            1,
        )
    )
    parts = []
    for lab in reversed(LABELS):
        n = sum(b == lab for b in bands)
        if n:
            parts.append(f"{words.get(n, str(n))} {lab[0].lower() + lab[1:] if lab[0] != '$' else lab}")
    return ", ".join(parts)
