#!/usr/bin/env python3
"""Verify the skill certification registry.

A certification is a claim about a specific SKILL.md: its hash must still match,
the evidence must be named, and the expiry must not have passed. The script does
not certify anything; a human records the level and the evidence.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import date, datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
REGISTRY = REPO_ROOT / "certifications.json"
LEVELS = {"draft", "verified", "certified", "retired"}


def sha256(path: Path) -> str:
    """Return the lowercase SHA-256 of a file's raw bytes."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_day(value: str) -> date:
    """Parse an ISO date, rejecting a datetime or a missing value."""
    return datetime.strptime(value, "%Y-%m-%d").date()


def load() -> dict:
    """Read the registry, failing loudly when it is absent."""
    if not REGISTRY.exists():
        raise SystemExit(f"missing {REGISTRY.name}")
    return json.loads(REGISTRY.read_text(encoding="utf-8"))


def check(entry: dict, today: date) -> list[str]:
    """Return the problems with one certification entry."""
    problems: list[str] = []
    name = entry.get("name", "")
    level = entry.get("level", "")
    if level not in LEVELS:
        problems.append(f"{name}: unknown level {level!r}")
        return problems
    if level in {"draft", "retired"}:
        return problems
    path = entry.get("path", "")
    if not path:
        problems.append(f"{name}: missing path")
        return problems
    skill = REPO_ROOT / path
    if not skill.is_file():
        problems.append(f"{name}: no such file {path}")
        return problems
    if entry.get("content_sha256") != sha256(skill):
        problems.append(f"{name}: content hash changed; re-certify")
    try:
        expires = parse_day(entry.get("expires_at", ""))
    except ValueError:
        problems.append(f"{name}: invalid expires_at")
    else:
        if expires < today:
            problems.append(f"{name}: expired on {expires.isoformat()}")
    for key in ("certified_at", "reviewer"):
        if not entry.get(key):
            problems.append(f"{name}: missing {key}")
    if not entry.get("evidence"):
        problems.append(f"{name}: no evidence named")
    return problems


def main(argv: list[str] | None = None) -> int:
    """Check every entry and report a level summary."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--today",
        default=date.today().isoformat(),
        help="override the date for a reproducible check",
    )
    args = parser.parse_args(argv)
    today = parse_day(args.today)
    entries = load().get("skills", [])
    problems: list[str] = []
    for entry in entries:
        problems.extend(check(entry, today))
    if problems:
        print("certification problems:")
        for problem in problems:
            print(f"  {problem}")
        return 1
    counts: dict[str, int] = {}
    for entry in entries:
        counts[entry["level"]] = counts.get(entry["level"], 0) + 1
    summary = ", ".join(f"{level}={counts[level]}" for level in sorted(counts))
    print(f"certifications: {len(entries)} entries, {summary or 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
