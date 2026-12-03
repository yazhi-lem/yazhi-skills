#!/usr/bin/env python3
"""Score the skill catalog per collection and gate regressions.

`validate_skills.py` checks that one SKILL.md is well-shaped. This script asks a
different question: is the *catalog* healthy, collection by collection? It reads
`collections/membership.json` (the authoritative skill -> collection map) and
`evals/routing-cases.json` (the trigger golden set), then reports size, word
budget, description collisions, map/boundary presence, and routing coverage.

Usage:
    python3 scripts/eval_skills.py              # human scorecard on stdout
    python3 scripts/eval_skills.py --json       # same data as JSON
    python3 scripts/eval_skills.py --check      # invariants + baseline ratchet
    python3 scripts/eval_skills.py --write evals/scorecard.md

Exit code 0 unless an invariant fails (always) or a baseline metric regresses
(with --check).
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from lib_skills import REPO_ROOT, discover  # noqa: E402

MEMBERSHIP_PATH = REPO_ROOT / "collections" / "membership.json"
ROUTING_PATH = REPO_ROOT / "evals" / "routing-cases.json"
BASELINE_PATH = REPO_ROOT / "evals" / "baseline.json"

WORD_TARGET_MAX = 700
WORD_TARGET_MIN = 400
WORD_HARD_MAX = 850
DESC_WARN_JACCARD = 0.30
DESC_FAIL_JACCARD = 0.45
MIN_COLLECTION_SIZE = 3
MIN_ROUTING_CASES = 3
MAX_DESCRIPTION_CHARS = 1024
MIN_CATEGORY_SIZE = 3

# Package categories allowed to stay below MIN_CATEGORY_SIZE, each with the
# reason. A category is a loader path, not an audience; merging two of these
# would rename directories, break bundles, and blur an identity the collection
# layer already routes correctly. Add a category here only with a reason.
SEAM_CATEGORIES = {
    "design": "one discipline, routed under the expression collection",
    "agentic": "the two halves of one job — building and securing an unattended agent",
    "yazhi-purpose": "the two decision gates: feature fit before build, verdict before merge",
}

STOPWORDS = set(
    "use when and or the a an of to for in on with that this it as is are be "
    "your you not but if then than from by at into over under only when".split()
)


def content_tokens(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z]+", text.lower()) if t not in STOPWORDS}


def jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def check_membership(skills, membership: dict) -> list[str]:
    """Every skill in exactly one collection; every listed name is real."""
    errors: list[str] = []
    names = {s.name for s in skills}
    seen: dict[str, str] = {}
    for cid, entry in membership["collections"].items():
        for name in entry.get("skills", []):
            if name not in names:
                errors.append(f"membership: {cid} lists unknown skill '{name}'")
            elif name in seen:
                errors.append(
                    f"membership: '{name}' is in both {seen[name]} and {cid}"
                )
            else:
                seen[name] = cid
    for name in sorted(names - set(seen)):
        errors.append(f"membership: '{name}' has no primary collection")
    return errors


def check_routing(cases: list[dict], membership: dict, skills_by_name: dict) -> list[str]:
    errors: list[str] = []
    per_collection: dict[str, int] = {c: 0 for c in membership["collections"]}
    prompts: set[str] = set()
    for i, case in enumerate(cases):
        where = f"routing-cases[{i}]"
        for key in ("collection", "prompt", "expect"):
            if key not in case:
                errors.append(f"{where}: missing '{key}'")
        if errors:
            continue
        cid, expect = case["collection"], case["expect"]
        if cid not in membership["collections"]:
            errors.append(f"{where}: unknown collection '{cid}'")
            continue
        per_collection[cid] += 1
        if expect not in skills_by_name:
            errors.append(f"{where}: expect '{expect}' is not a skill")
        elif expect not in membership["collections"][cid]["skills"]:
            errors.append(f"{where}: expect '{expect}' is not in collection '{cid}'")
        for alt in case.get("alternates", []):
            if alt not in skills_by_name:
                errors.append(f"{where}: alternate '{alt}' is not a skill")
        prompt = case["prompt"].strip().lower()
        if prompt in prompts:
            errors.append(f"{where}: duplicate prompt {case['prompt']!r}")
        prompts.add(prompt)
    for cid, count in per_collection.items():
        if count < MIN_ROUTING_CASES:
            errors.append(
                f"routing-cases: collection '{cid}' has {count} cases "
                f"(min {MIN_ROUTING_CASES})"
            )
    return errors


def score(skills, membership: dict, routing: list[dict]) -> dict:
    by_name = {s.name: s for s in skills}
    tokens = {s.name: content_tokens(s.description) for s in skills}
    collection_of = {
        name: cid
        for cid, entry in membership["collections"].items()
        for name in entry["skills"]
    }

    # Every pair above the warn threshold, regardless of collection.
    pairs = []
    ordered = sorted(by_name)
    for i, left in enumerate(ordered):
        for right in ordered[i + 1 :]:
            score_value = jaccard(tokens[left], tokens[right])
            if score_value >= DESC_WARN_JACCARD:
                pairs.append(
                    {
                        "a": left,
                        "b": right,
                        "jaccard": round(score_value, 3),
                        "a_collection": collection_of.get(left),
                        "b_collection": collection_of.get(right),
                    }
                )
    pairs.sort(key=lambda p: -p["jaccard"])

    collections = []
    for cid, entry in membership["collections"].items():
        members = [by_name[n] for n in entry["skills"] if n in by_name]
        words = [m.word_count for m in members]
        descs = [len(m.description) for m in members]
        map_path = REPO_ROOT / entry.get("map", "")
        map_text = map_path.read_text(encoding="utf-8") if map_path.is_file() else ""
        internal = [
            p for p in pairs if p["a_collection"] == cid and p["b_collection"] == cid
        ]
        collections.append(
            {
                "id": cid,
                "title": entry.get("title", cid),
                "count": len(members),
                "words_mean": round(statistics.mean(words)) if words else 0,
                "words_max": max(words) if words else 0,
                "over_budget": sum(1 for w in words if w > WORD_TARGET_MAX),
                "under_budget": sum(1 for w in words if w < WORD_TARGET_MIN),
                "desc_mean": round(statistics.mean(descs)) if descs else 0,
                "desc_max": max(descs) if descs else 0,
                "collisions": internal,
                "map": entry.get("map"),
                "map_present": bool(map_text),
                "map_has_boundary": bool(
                    re.search(r"^Boundary:|^Order of use|^\*\*Boundary", map_text, re.M)
                ),
                "routing_cases": sum(
                    1 for c in routing if c.get("collection") == cid
                ),
                "failure_cost": entry.get("failure_cost", ""),
            }
        )

    categories = []
    for cat in sorted({s.category for s in skills}):
        members = [s for s in skills if s.category == cat]
        categories.append(
            {
                "id": cat,
                "count": len(members),
                "seam": SEAM_CATEGORIES.get(cat),
                "words_max": max(m.word_count for m in members),
            }
        )

    all_words = [s.word_count for s in skills]
    return {
        "count": len(skills),
        "collections": collections,
        "categories": categories,
        "pairs": pairs,
        "totals": {
            "words": sum(all_words),
            "words_mean": round(statistics.mean(all_words)) if all_words else 0,
            "words_max": max(all_words) if all_words else 0,
            "over_budget": sum(1 for w in all_words if w > WORD_TARGET_MAX),
            "over_hard_max": sum(1 for w in all_words if w > WORD_HARD_MAX),
            "collisions": len(pairs),
            "max_jaccard": pairs[0]["jaccard"] if pairs else 0.0,
        },
    }


def render_markdown(report: dict) -> str:
    lines = [
        "<!-- generated by scripts/eval_skills.py — do not edit by hand -->",
        "",
        f"# Skill catalog scorecard — {report['count']} skills, "
        f"{len(report['collections'])} collections",
        "",
        "| Collection | Skills | Words (mean) | Words (max) | Over 700 | "
        "Desc (mean) | Collisions | Map | Boundary | Routing cases |",
        "|---|---:|---:|---:|---:|---:|---:|---|---|---:|",
    ]
    for c in report["collections"]:
        lines.append(
            f"| {c['title']} (`{c['id']}`) | {c['count']} | {c['words_mean']} | "
            f"{c['words_max']} | {c['over_budget']} | {c['desc_mean']} | "
            f"{len(c['collisions'])} | {'yes' if c['map_present'] else 'MISSING'} | "
            f"{'yes' if c['map_has_boundary'] else 'no'} | {c['routing_cases']} |"
        )
    t = report["totals"]
    lines += [
        "",
        f"Total {t['words']} words · mean {t['words_mean']} · max {t['words_max']} · "
        f"{t['over_budget']} over {WORD_TARGET_MAX} · "
        f"{t['collisions']} description pairs ≥ {DESC_WARN_JACCARD:.2f}",
        "",
    ]
    thin = [c for c in report["categories"] if c["count"] < MIN_CATEGORY_SIZE]
    if thin:
        lines += ["", "## Package categories below the floor", ""]
        for c in thin:
            reason = c["seam"] or "NOT JUSTIFIED — merge it or add a seam reason"
            lines.append(f"- `{c['id']}` ({c['count']}): {reason}")
        lines.append("")
    if report["pairs"]:
        lines += ["## Description collisions", "", "| Jaccard | A | B |", "|---:|---|---|"]
        for p in report["pairs"]:
            lines.append(f"| {p['jaccard']:.2f} | `{p['a']}` | `{p['b']}` |")
        lines.append("")
    return "\n".join(lines)


def check_baseline(report: dict, baseline: dict) -> list[str]:
    """Ratchet: metrics may improve, never worsen. Update the baseline in the
    same commit that improves them."""
    failures: list[str] = []
    t = report["totals"]
    for key in ("over_budget", "words_max", "collisions"):
        if key in baseline and t[key] > baseline[key]:
            failures.append(
                f"baseline: {key} is {t[key]}, worse than recorded {baseline[key]}"
            )
    if t["max_jaccard"] > DESC_FAIL_JACCARD:
        failures.append(
            f"description collision {t['max_jaccard']:.2f} exceeds hard limit "
            f"{DESC_FAIL_JACCARD:.2f}"
        )
    for cat in report["categories"]:
        if cat["count"] < MIN_CATEGORY_SIZE and not cat["seam"]:
            failures.append(
                f"category '{cat['id']}' has {cat['count']} skills (min "
                f"{MIN_CATEGORY_SIZE}); merge it or record it in SEAM_CATEGORIES"
            )
    for c in report["collections"]:
        if c["count"] < MIN_COLLECTION_SIZE:
            failures.append(
                f"collection '{c['id']}' has {c['count']} skills "
                f"(min {MIN_COLLECTION_SIZE}; merge it or grow it)"
            )
        if not c["map_present"]:
            failures.append(f"collection '{c['id']}' has no map file")
        if c["desc_max"] > MAX_DESCRIPTION_CHARS:
            failures.append(
                f"collection '{c['id']}' has a description over "
                f"{MAX_DESCRIPTION_CHARS} chars"
            )
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit JSON")
    parser.add_argument(
        "--check", action="store_true", help="fail on invariant or baseline regression"
    )
    parser.add_argument("--write", metavar="PATH", help="write the Markdown scorecard")
    args = parser.parse_args()

    skills = discover()
    skills_by_name = {s.name: s for s in skills}
    membership = load_json(MEMBERSHIP_PATH)
    routing = load_json(ROUTING_PATH).get("cases", [])

    errors = check_membership(skills, membership)
    errors += check_routing(routing, membership, skills_by_name)
    report = score(skills, membership, routing)

    if args.check:
        baseline_path = BASELINE_PATH
        if baseline_path.is_file():
            errors += check_baseline(report, load_json(baseline_path))
        else:
            errors.append(f"baseline missing at {baseline_path.relative_to(REPO_ROOT)}")

    if args.json:
        print(json.dumps({"report": report, "errors": errors}, indent=2))
    else:
        print(render_markdown(report))
        for c in report["collections"]:
            for p in c["collisions"]:
                print(
                    f"warning: {c['id']}: `{p['a']}` and `{p['b']}` "
                    f"descriptions overlap at {p['jaccard']:.2f}"
                )
        for err in errors:
            print(f"error: {err}", file=sys.stderr)
        if not args.check:
            print(
                f"\n{len(errors)} invariant error(s). "
                "Run with --check to gate CI.",
            )

    if args.write:
        Path(args.write).write_text(render_markdown(report), encoding="utf-8")
        print(f"wrote {args.write}", file=sys.stderr)

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
