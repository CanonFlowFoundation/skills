"""Classify one reviewed rule against a consumer. Dates are inclusive.

>>> today = date(2027, 1, 12)
>>> scope(approved=True, revision="v1", expected="v1", consumer="api", consumers={"api"},
...       conditions_match=True, conflict=False, on=today, start=today)
'applicable'
"""
from datetime import date


def scope(*, approved: bool, revision: str, expected: str, consumer: str,
          consumers: set[str], conditions_match: bool | None, conflict: bool,
          on: date, start: date, end: date | None = None) -> str:
    """A conflict or unknown condition requires human review. No release decision."""
    if approved is not True or conflict is not False or revision != expected:
        return "review"
    if not isinstance(consumers, (set, frozenset)) or not consumers:
        return "review"
    if any(not isinstance(x, str) or not x.strip() for x in (revision, consumer, *consumers)):
        return "review"
    if type(conditions_match) is not bool or type(on) is not date or type(start) is not date:
        return "review"
    if end is not None and (type(end) is not date or end < start):
        return "review"
    if consumer not in consumers or conditions_match is False:
        return "outside scope"
    if on < start or (end is not None and on > end):
        return "outside dates"
    return "applicable"
