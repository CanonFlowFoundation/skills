"""Choose optional checks by additive cost within a complete, finite inventory.

>>> checks = {"compile": (2, ()), "fast": (1, ("edge",)), "slow": (5, ("edge",))}
>>> plan(checks, {"compile"}, {"edge"}, complete=True)
(('compile', 'fast'), ())
>>> plan(checks, {"compile"}, {"edge"}, complete=False)[1]
('incomplete inventory',)
"""
from collections.abc import Mapping, Sequence


def plan(checks: Mapping[str, tuple[int, Sequence[str]]], mandatory: set[str],
         obligations: set[str], *, complete: bool = False) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Return proposed IDs and gaps. Gaps keep the full known set and block narrowing.

    Supply only independent checks, or bundle prerequisites into one costed unit.
    Each coverage label names one consumer, configuration and obligation.
    """
    all_ids = tuple(sorted(checks))
    if not all(isinstance(group, (set, frozenset)) for group in (mandatory, obligations)):
        return all_ids, ("unknown requirements",)
    if any(not isinstance(k, str) or not k.strip() for k in (*all_ids, *mandatory, *obligations)):
        return all_ids, ("invalid identity",)
    gaps = []
    if complete is not True:
        gaps.append("incomplete inventory")
    if not obligations:
        gaps.append("no obligations")
    gaps.extend("missing mandatory check " + name for name in sorted(mandatory - checks.keys()))
    coverage = {}
    for name, (cost, labels) in checks.items():
        if type(cost) is not int or cost < 0:
            gaps.append("invalid cost for " + name)
        if isinstance(labels, str):
            labels = (labels,)
        if labels is None or any(not isinstance(k, str) or not k.strip() for k in labels):
            gaps.append("unknown coverage for " + name)
            labels = ()
        coverage[name] = frozenset(labels)
    missing = obligations.difference(*coverage.values())
    gaps.extend("uncovered " + name for name in sorted(missing))
    needed = obligations.difference(*(coverage[k] for k in mandatory if k in checks))
    if len(needed) > 12:
        gaps.append("more than twelve remaining obligations")
    if gaps:
        return all_ids, tuple(gaps)

    # For each subset keep the lowest cost, then fewest checks, then lexical IDs.
    best = {frozenset(): (0, 0, ())}
    for name in sorted(checks.keys() - mandatory):
        labels = coverage[name] & needed
        for seen, (cost, count, ids) in tuple(best.items()):
            covered = seen | labels
            choice = (cost + checks[name][0], count + 1, ids + (name,))
            if covered not in best or choice < best[covered]:
                best[covered] = choice
    selected = mandatory.union(best[frozenset(needed)][2])
    return tuple(sorted(selected)), ()
