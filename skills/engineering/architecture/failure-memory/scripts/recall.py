"""Look up confirmed regressions by scoped component and decision, never by prose.

>>> known = [("i4", "orders", "edge", "rev1", "shared-import", None)]
>>> recall(known, {"orders"}, "edge")
(('i4', 'orders', 'edge', 'rev1', 'shared-import', None),)
>>> recall(known, {"orders"}, "wording")
()
"""
from collections.abc import Iterable

# Case, component, decision, failing revision, fixture ID, fix revision if known.
Case = tuple[str, str, str, str, str, str | None]


def recall(cases: Iterable[Case], affected: set[str], decision: str) -> tuple[Case, ...]:
    """Only supply authorized, confirmed cases. Return exact matches in input order."""
    if not isinstance(affected, (set, frozenset)):
        return ()
    return tuple(dict.fromkeys(
        row for row in cases if isinstance(row, tuple) and len(row) == 6
        and all(isinstance(field, str) and field.strip() for field in row[:5])
        and (row[5] is None or isinstance(row[5], str))
        and row[1] in affected and row[2] == decision
    ))
