"""Check the bytes in one stable, local CanonFlow review packet. Python 3.10+."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import stat
import sys

MIB = 1 << 20
HEX = re.compile("[a-f0-9]{64}")
COMMIT = re.compile("[a-f0-9]{40}")
REQUIRED = {"HANDOFF.md", "subject.json", "author-manifest.json"}


def unique(pairs):
    """Invalidate objects with ambiguous fields."""
    obj = dict(pairs)
    return obj if len(obj) == len(pairs) else None


def bounded(path: Path, limit: int) -> bytes | None:
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size > limit:
        return None
    return path.read_bytes()


def document(raw: bytes | None) -> dict:
    if raw is None:
        return {}
    data = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    return data if isinstance(data, dict) else {}


def digest(raw: bytes) -> str:
    return sha256(raw).hexdigest()


def inventory(root: Path, expected: dict) -> str:
    """Walk actual entries. No paths from a manifest are opened."""
    if not stat.S_ISDIR(root.lstat().st_mode):
        return "input-directory"
    pending = [root]
    observed = set()
    entries = total = 0
    while pending:
        here = pending.pop()
        for path in here.iterdir():
            entries += 1
            if entries > 20000:
                return "entry-limit"
            info = path.lstat()
            if stat.S_ISDIR(info.st_mode):
                pending.append(path)
                continue
            name = path.relative_to(root).as_posix()
            if name not in expected:
                return "unexpected-file"
            total += info.st_size
            if total > 512 * MIB:
                return "size-limit"
            raw = bounded(path, 64 * MIB)
            if raw is None or digest(raw) != expected[name]:
                return "unsafe-or-changed-file"
            observed.add(name)
    return "" if observed == expected.keys() else "missing-file"


def check(root: Path, pin: str, commit: str) -> dict:
    if not HEX.fullmatch(pin) or not COMMIT.fullmatch(commit):
        return {"stop": "invalid-pin"}
    if not root.is_absolute() or ".." in root.parts or root.resolve(strict=True) != root:
        return {"stop": "attempt-path"}
    packet_bytes = bounded(root / "packet.json", 4 * MIB)
    if packet_bytes is None or digest(packet_bytes) != pin:
        return {"stop": "packet-digest"}
    packet = document(packet_bytes)
    frozen = document(bounded(root / "frozen.json", 4096))
    prompt = bounded(root / "prompt.txt", MIB)
    if (frozen.get("packet_sha256") != pin or not prompt or
            frozen.get("prompt_sha256") != digest(prompt) or packet.get("prompt_sha256") != digest(prompt)):
        return {"stop": "freeze-or-prompt"}
    if "prompt" in packet and packet["prompt"] != prompt.decode("utf-8"):
        return {"stop": "prompt-text"}
    if ("subject" in packet) == ("repositories" in packet):
        return {"stop": "ambiguous-subject"}
    expected = packet.get("input_sha256")
    if not isinstance(expected, dict) or not REQUIRED.issubset(expected):
        return {"stop": "inventory"}
    if not all(isinstance(value, str) and HEX.fullmatch(value) for value in expected.values()):
        return {"stop": "invalid-digest"}
    if expected["author-manifest.json"] != packet.get("author_manifest_sha256"):
        return {"stop": "author-manifest"}
    folder = root / "input"
    issue = inventory(folder, expected)
    if issue:
        return {"stop": issue}
    subject = document(bounded(folder / "subject.json", MIB))
    declared = packet.get("subject", packet.get("repositories"))
    if not subject or subject != declared:
        return {"stop": "subject"}
    repos = subject.get("repositories", subject)
    if not isinstance(repos, dict) or len(repos) != 1:
        return {"stop": "expected-one-repository"}
    repo = next(iter(repos.values()))
    if not isinstance(repo, dict) or repo.get("commit") != commit:
        return {"stop": "revision"}
    fields = ("tree", "parent", "base")
    if not all(isinstance(repo.get(key), str) and COMMIT.fullmatch(repo[key]) for key in fields):
        return {"stop": "identity"}
    source = sum(key.startswith("source/") for key in expected)
    evidence = sum(key.startswith("evidence/") for key in expected)
    if not source or not evidence:
        return {"stop": "empty-source-or-evidence"}
    return {"bytes": "match", "commit": commit, "tree": repo["tree"], "packet_sha256": pin,
            "files": len(expected), "source": source, "evidence": evidence,
            "repair_patch_present": "repair.patch" in expected, "review": "unassessed"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("attempt", type=Path)
    parser.add_argument("packet_sha256")
    parser.add_argument("commit")
    args = parser.parse_args()
    try:
        result = check(args.attempt, args.packet_sha256, args.commit)
    except (OSError, ValueError, RecursionError, RuntimeError):
        result = {"stop": "unreadable-or-malformed"}
    sys.stdout.write(json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n")
    return 2 if "stop" in result else 0


if __name__ == "__main__":
    sys.exit(main())
