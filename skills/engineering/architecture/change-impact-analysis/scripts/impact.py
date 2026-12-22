"""Trace consumers in two evaluated snapshots of the same configuration.

>>> graph = {"shared": (), "domain": ("shared",), "api": ("domain",)}
>>> paths, gaps = impact(graph, graph, {"shared"})
>>> paths["api"], gaps
(('shared', 'domain', 'api'), ())
"""
from collections import defaultdict, deque
from collections.abc import Mapping, Sequence

Graph = Mapping[str, Sequence[str] | None]


def impact(base: Graph, candidate: Graph, changed: set[str]) -> tuple[dict[str, tuple[str, ...]], tuple[str, ...]]:
    """Use consumer -> inputs. Include leaves with (), failed loads with None.

    The caller supplies changed identities including added and removed inputs.
    An empty gap list cannot certify that the inventories are exhaustive.
    """
    reverse: dict[str, set[str]] = defaultdict(set)
    if not isinstance(changed, (set, frozenset)) or not changed:
        return {}, ("missing change set",)
    if any(not isinstance(key, str) or not key.strip() for key in (*changed, *base, *candidate)):
        return {}, ("invalid component identity",)
    unknown = set(changed).difference(base, candidate)
    for graph in (base, candidate):
        for consumer, inputs in graph.items():
            if inputs is None:
                unknown.add(consumer)
                continue
            for source in ((inputs,) if isinstance(inputs, str) else inputs):
                if not isinstance(source, str) or not source.strip():
                    unknown.add(consumer)
                    continue
                if source not in graph:
                    unknown.add(source)
                reverse[source].add(consumer)
    paths = {name: (name,) for name in sorted(changed)}
    queue = deque(paths)
    while queue:
        source = queue.popleft()
        for consumer in sorted(reverse[source]):
            if consumer not in paths:
                paths[consumer] = paths[source] + (consumer,)
                queue.append(consumer)
    return paths, tuple(sorted(unknown))
