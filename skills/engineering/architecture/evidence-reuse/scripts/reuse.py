"""Compare a validated receipt with independent expectations. Never skip a mandatory check.

>>> reuse(required=True, permitted=True, validated=True, outcome="Pass",
...       previous={}, current={}, receipt=None, digest="")
'rerun mandatory check'
"""
from collections.abc import Mapping
from hashlib import sha256
import re

FIELDS = frozenset(("candidate", "source", "dependencies", "configuration", "policy",
                    "producer", "environment", "inputs", "scope", "coverage"))


def reuse(*, required: bool, permitted: bool, validated: bool, outcome: str,
          previous: Mapping[str, str], current: Mapping[str, str],
          receipt: bytes | None, digest: str) -> str:
    """Precondition: a trusted validator binds previous and outcome to these bytes.

    The caller independently checks freshness, provenance and policy permission.
    Identity values are lowercase SHA-256 digests of the reviewed inputs.
    """
    if required is not False:
        return "rerun mandatory check"
    if permitted is not True or validated is not True or outcome != "Pass":
        return "rerun without reuse"
    if not isinstance(receipt, bytes) or not receipt.strip() or sha256(receipt).hexdigest() != digest:
        return "rerun for missing or changed receipt"
    if not isinstance(previous, Mapping) or not isinstance(current, Mapping):
        return "rerun for missing identity"
    if set(previous) != FIELDS or set(current) != FIELDS:
        return "rerun for incomplete or unsupported identity"
    for key in sorted(FIELDS):
        value = current[key]
        if not isinstance(value, str) or not re.fullmatch("[0-9a-f]{64}", value) or previous[key] != value:
            return "rerun for " + key
    return "eligible"
