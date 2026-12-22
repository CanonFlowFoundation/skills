"""Compare complete paired measurements. A missing count is never zero.

>>> totals([(s, 10, 0.5) for s in STAGES])
(40, 2.0)
>>> paired([((100, 8), (65, 6)), ((40, 1), (30, 3))])
(30.0, 0.0)
"""
from collections.abc import Sequence
from math import isfinite
from statistics import median

STAGES = ("Discovery", "Implementation", "Verification", "Repair")
Measurement = tuple[int | None, float | None]


def _tokens(n: object) -> bool:
    return type(n) is int and n >= 0


def _minutes(n: object) -> bool:
    return type(n) in (int, float) and isfinite(n) and n >= 0


def totals(rows: Sequence[tuple[str, int | None, float | None]]) -> Measurement:
    """Supply exactly one measurement per stage of one task and view."""
    if len(rows) != len(STAGES) or {r[0] for r in rows} != set(STAGES):
        return None, None
    _, tokens, minutes = zip(*rows)
    return (sum(tokens) if all(map(_tokens, tokens)) else None,
            sum(minutes) if all(map(_minutes, minutes)) else None)


def paired(pairs: Sequence[tuple[Measurement, Measurement]]) -> tuple[float | None, float | None]:
    """Median paired input reduction (%) and change in review minutes (brief minus full)."""
    savings, changes = [], []
    for (full, before), (brief, after) in pairs:
        if _tokens(full) and full and _tokens(brief):
            savings.append(100 * (full - brief) / full)
        if _minutes(before) and _minutes(after):
            changes.append(after - before)
    return (median(savings) if pairs and len(savings) == len(pairs) else None,
            median(changes) if pairs and len(changes) == len(pairs) else None)
