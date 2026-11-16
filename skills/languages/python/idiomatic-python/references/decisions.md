# Python decisions

```python
from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Accepted:
    value: int

@dataclass(frozen=True, slots=True)
class Rejected:
    reason: str

def quantity(raw: object) -> Accepted | Rejected:
    # bool is an int subclass, but is not a quantity in this contract.
    if type(raw) is int and raw > 0:
        return Accepted(raw)
    return Rejected("positive integer required")
```

This is an input parser, not a runtime seal on the public dataclass constructor. Test `True`, zero, negatives, strings and positive integers. For an accepted value crossing multiple modules, choose a construction API and ownership discipline that match the trust boundary.

`asyncio.CancelledError` should normally propagate after cleanup. Catch a specific transport timeout rather than translating every cancellation into a timeout. Retrying a database write after a lost response requires deduplication or another idempotency contract.

Choose property tests for actual invariants, such as round-trip parsing and conserved totals; avoid a mandatory property-test framework for every small edit. Expose remaining optional-dependency and platform gaps.

Primary reference: [Python documentation](https://docs.python.org/3/).
