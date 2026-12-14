"""Resolve install profiles for install.sh and the generated skills index."""

from __future__ import annotations

import json
import sys
from collections import Counter
from typing import Iterable, NamedTuple

from lib_skills import REPO_ROOT, SKILLS_ROOT


class Profile(NamedTuple):
    categories: list[str]
    count: int


def resolve_profiles(skill_categories: Iterable[str]) -> dict[str, Profile]:
    """Count each skill once and validate exclusions against the live catalog."""
    counts = Counter(skill_categories)
    raw = json.loads((REPO_ROOT / "profiles.json").read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError("profiles.json must map profile names to definitions")

    profiles = {}
    for name, spec in raw.items():
        excluded = spec.get("excludeCategories") if isinstance(spec, dict) else None
        if not isinstance(excluded, list) or not all(isinstance(c, str) for c in excluded):
            raise ValueError(f"profile {name!r}: expected an excludeCategories list of strings")
        unknown = set(excluded) - counts.keys()
        if unknown:
            raise ValueError(
                f"profile {name!r}: unknown categories: {', '.join(sorted(unknown))}. "
                f"Valid categories: {', '.join(sorted(counts))}"
            )
        included = sorted(counts.keys() - excluded)
        profiles[name] = Profile(included, sum(counts[c] for c in included))
    return profiles


def main() -> None:
    files = SKILLS_ROOT.glob("*/*/SKILL.md")
    profiles = resolve_profiles(path.parent.parent.name for path in files)
    if len(sys.argv) == 1:
        for name, profile in profiles.items():
            print(f"  {name} ({profile.count} skills)")
        return

    name = sys.argv[1]
    if name not in profiles:
        raise ValueError(f"unknown profile {name!r}. Valid profiles: {', '.join(profiles)}")
    for category in profiles[name].categories:
        print(category)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
