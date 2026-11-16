#!/usr/bin/env python3
"""Validate/catalogue/install this collection. Python 3.10+, standard library only."""
from __future__ import annotations

import argparse
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")


def contained(root: Path, relative: str) -> Path:
    parts = PurePosixPath(relative)
    if parts.is_absolute() or not parts.parts or any(p in (".", "..") for p in parts.parts) or "\\" in relative:
        raise ValueError(f"unsafe relative path: {relative}")
    path = root / relative
    if not path.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"path escapes repository: {relative}")
    for item in (path, *path.parents):
        if item == root:
            break
        if item.is_symlink():
            raise ValueError(f"symlink in repository path: {relative}")
    return path


def load_catalog(root: Path) -> list[dict]:
    data = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    if data.get("schemaVersion") != 1 or not isinstance(data.get("skills"), list) or not data["skills"]:
        raise ValueError("catalogue requires schemaVersion 1 and nonempty skills")
    names, paths = set(), set()
    for row in data["skills"]:
        name, category = row.get("name", ""), row.get("category", "")
        if not isinstance(name, str) or not NAME.fullmatch(name) or len(name) >= 64 or name in names:
            raise ValueError(f"invalid or duplicate skill name: {name}")
        if not isinstance(category, str) or not category or any(not NAME.fullmatch(p) for p in category.split("/")):
            raise ValueError(f"invalid category: {category}")
        expected = f"skills/{category}/{name}"
        if row.get("path") != expected or expected in paths:
            raise ValueError(f"incorrect or duplicate path: {name}")
        path = contained(root, expected)
        if not (path / "SKILL.md").is_file():
            raise ValueError(f"missing SKILL.md: {name}")
        for child in path.rglob("*"):
            if child.is_symlink() or not (child.is_dir() or child.is_file()):
                raise ValueError(f"unsupported resource: {child}")
        if not isinstance(row.get("description"), str) or not row["description"].strip():
            raise ValueError(f"missing description: {name}")
        names.add(name)
        paths.add(expected)
    return data["skills"]


def frontmatter(path: Path) -> tuple[dict, str]:
    """Our deliberately small YAML subset: name and a JSON-quoted description."""
    content = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\nname: ([^\n]+)\ndescription: (\"[^\n]*\")\n---\n", content)
    if not match:
        raise ValueError(f"invalid collection frontmatter: {path}")
    return {"name": match[1], "description": json.loads(match[2])}, content[match.end():]


def validate(root: Path) -> list[dict]:
    rows = load_catalog(root)
    expected = {row["path"] + "/SKILL.md" for row in rows}
    observed = {str(p.relative_to(root)) for p in (root / "skills").rglob("SKILL.md")}
    if expected != observed:
        raise ValueError(f"catalogue coverage differs: missing={expected-observed}, unlisted={observed-expected}")
    for row in rows:
        path = root / row["path"] / "SKILL.md"
        fields, body = frontmatter(path)
        if fields != {k: row[k] for k in ("name", "description")}:
            raise ValueError(f"catalogue/frontmatter mismatch: {path}")
        if not body.strip() or "[TODO:" in body:
            raise ValueError(f"empty or unfinished skill: {path}")
    # Every local Markdown target must exist. Skill links must also stay within
    # that skill so flattening does not break them. External URLs are not fetched.
    for path in root.rglob("*.md"):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)", text):
            target = target.strip("<>").split("#", 1)[0]
            if not target or re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                continue
            dest = (path.parent / target).resolve()
            if not dest.is_relative_to(root.resolve()) or not dest.exists():
                raise ValueError(f"broken local link: {path}: {target}")
            if "skills" in path.relative_to(root).parts:
                owner = next((root / r["path"] for r in rows if path.is_relative_to(root / r["path"])), None)
                if owner is None or not dest.is_relative_to(owner.resolve()):
                    raise ValueError(f"skill link would break after flat install: {path}: {target}")
    return rows


def select(rows: list[dict], skills: list[str], categories: list[str], all_skills: bool) -> list[dict]:
    known = {row["name"] for row in rows}
    missing = set(skills) - known
    if missing:
        raise ValueError(f"unknown skills: {', '.join(sorted(missing))}")
    for category in categories:
        if not any(r["category"] == category or r["category"].startswith(category + "/") for r in rows):
            raise ValueError(f"unknown category: {category}")
    chosen = [r for r in rows if all_skills or r["name"] in skills or any(
        r["category"] == c or r["category"].startswith(c + "/") for c in categories)]
    if not chosen:
        raise ValueError("select --skill, --category or --all")
    return chosen


def install(root: Path, rows: list[dict], destination: Path, dry_run: bool = False) -> list[str]:
    # This is a trusted-local-filesystem installer, not a concurrent-writer sandbox.
    destination = destination.expanduser().absolute()
    for item in (destination, *destination.parents):
        if item.is_symlink():
            raise ValueError(f"destination contains a symlink: {item}")
        if item.exists() and not item.is_dir():
            raise ValueError(f"destination ancestor is not a directory: {item}")
    resolved = destination.resolve()
    if resolved.is_relative_to(root.resolve()) or root.resolve().is_relative_to(resolved):
        raise ValueError("destination must be outside the collection and must not contain it")
    targets = [destination / row["name"] for row in rows]
    collisions = [p for p in targets if p.exists() or p.is_symlink()]
    if collisions:
        raise ValueError("refusing to overwrite existing skills: " + ", ".join(str(p) for p in collisions))
    if dry_run:
        return [str(p) for p in targets]
    destination.mkdir(parents=True, exist_ok=True)
    published = []
    with tempfile.TemporaryDirectory(prefix=".skills-stage-", dir=destination) as stage:
        try:
            for row in rows:
                shutil.copytree(contained(root, row["path"]), Path(stage) / row["name"],
                                ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            for row, target in zip(rows, targets):
                if target.exists() or target.is_symlink():
                    raise ValueError(f"destination changed during install: {target}")
                (Path(stage) / row["name"]).rename(target)
                published.append(target)
        except Exception:
            for target in published:
                shutil.rmtree(target)
            raise
    return [str(p) for p in targets]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    listing = sub.add_parser("list")
    listing.add_argument("--category", action="append", default=[])
    listing.add_argument("--json", action="store_true")
    installing = sub.add_parser("install")
    installing.add_argument("--skill", action="append", default=[])
    installing.add_argument("--category", action="append", default=[])
    installing.add_argument("--all", action="store_true")
    installing.add_argument("--dest", type=Path, required=True)
    installing.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        rows = validate(ROOT)
        if args.command == "validate":
            print(f"Validated {len(rows)} skills: catalogue, frontmatter, resources and local links")
        elif args.command == "list":
            chosen = select(rows, [], args.category, not args.category)
            if args.json:
                print(json.dumps(chosen, indent=2))
            else:
                for row in chosen:
                    print(f"{row['name']}\t{row['category']}\t{row['description']}")
        else:
            chosen = select(rows, args.skill, args.category, args.all)
            for target in install(ROOT, chosen, args.dest, args.dry_run):
                print(("Would install " if args.dry_run else "Installed ") + target)
        return 0
    except (ValueError, OSError, KeyError, TypeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
