#!/usr/bin/env python3
"""Route a task sentence to the skills that answer it — offline, no model.

Ranks every skill by BM25 over its name, description and collection, so an agent
(or a person) can ask "which skill do I need?" before loading a body into
context. The point is not clever retrieval; it is that the catalog is checkable:
`--check` scores the ranking against the routing golden set, so a description
edit that breaks separation shows up as a number.

Usage:
    python3 scripts/route.py "my terminal renders Tamil badly"
    python3 scripts/route.py --check             # score evals/routing-cases.json
    python3 scripts/route.py --check --json      # machine-readable result
    python3 scripts/route.py --top 3 "..."       # change how many are printed

Exit codes: 0 on success, 1 when --check scores below FLOOR, 2 on a usage error.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STOP = set(
    """a an and are as at be been but by can could did do does for from had has have how
    if in into is it its may might must my no not of on or our should so than that the
    their them then there these they this to too us was we were what when where which
    while who why will with would you your""".split()
)

# Top-1 matches required before --check fails. 35/45 today; the floor is a ratchet,
# so raise it when a change genuinely improves separation, never to match a regression.
FLOOR = 30


def tokens(text: str) -> list[str]:
    """Lowercase words, Tamil letters kept whole, crude plural/gerund folding."""
    out: list[str] = []
    for word in re.findall(r"[a-z0-9\u0B80-\u0BFF]+", text.lower()):
        if word in STOP or len(word) < 2:
            continue
        out.append(word)
        if len(word) > 4 and word.endswith("s"):
            out.append(word[:-1])
        if len(word) > 5 and word.endswith("ing"):
            out.append(word[:-3])
    return out


def load_skills() -> list[dict]:
    index = json.loads((ROOT / "skills.json").read_text(encoding="utf-8"))
    skills = []
    for entry in index["skills"]:
        name = entry["name"]
        skills.append(
            {
                "name": name,
                "collection": entry.get("collection") or "",
                "text": " ".join(
                    [name.replace("-", " "), name, entry["description"], entry.get("collection") or ""]
                ),
            }
        )
    return skills


def rank(skills: list[dict], query: str, k1: float = 1.4, b: float = 0.72) -> list[tuple[float, str]]:
    docs = [tokens(s["text"]) for s in skills]
    avg = sum(len(d) for d in docs) / max(1, len(docs))
    df: dict[str, int] = {}
    for doc in docs:
        for word in set(doc):
            df[word] = df.get(word, 0) + 1
    total = len(docs)
    idf = {w: math.log(1 + (total - c + 0.5) / (c + 0.5)) for w, c in df.items()}
    wanted = tokens(query)
    scored: list[tuple[float, str]] = []
    for skill, doc in zip(skills, docs):
        tf: dict[str, int] = {}
        for word in doc:
            tf[word] = tf.get(word, 0) + 1
        score = 0.0
        for word in wanted:
            if word not in tf:
                continue
            score += idf.get(word, 0.0) * (tf[word] * (k1 + 1)) / (
                tf[word] + k1 * (1 - b + b * len(doc) / avg)
            )
        scored.append((score, skill["name"]))
    scored.sort(key=lambda pair: (-pair[0], pair[1]))
    return scored


def check(skills: list[dict], as_json: bool) -> int:
    cases = json.loads((ROOT / "evals" / "routing-cases.json").read_text(encoding="utf-8"))["cases"]
    top1 = top5 = 0
    misses = []
    for case in cases:
        ranked = [name for _, name in rank(skills, case["prompt"])[:5]]
        allowed = [case["expect"], *case.get("alternates", [])]
        if ranked and ranked[0] == case["expect"]:
            top1 += 1
        elif any(name in ranked for name in allowed):
            top5 += 1
        else:
            misses.append({"prompt": case["prompt"], "expect": case["expect"], "got": ranked[:2]})
    total = len(cases)
    result = {
        "cases": total,
        "top1": top1,
        "top1_pct": round(100 * top1 / total, 1),
        "top5_extra": top5,
        "top5_pct": round(100 * (top1 + top5) / total, 1),
        "floor": FLOOR,
        "pass": top1 >= FLOOR,
        "misses": misses,
    }
    if as_json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"top-1 {top1}/{total} ({result['top1_pct']}%)   top-5 {top1 + top5}/{total} ({result['top5_pct']}%)   floor {FLOOR}")
        for miss in misses:
            print(f"  miss: expected {miss['expect']}, got {', '.join(miss['got'])} — {miss['prompt'][:70]}")
    return 0 if result["pass"] else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("query", nargs="*", help="what you are trying to do")
    parser.add_argument("--check", action="store_true", help="score against the routing golden set")
    parser.add_argument("--json", action="store_true", help="print JSON")
    parser.add_argument("--top", type=int, default=5, help="how many skills to print (default 5)")
    args = parser.parse_args()

    skills = load_skills()
    if args.check:
        return check(skills, args.json)
    if not args.query:
        parser.print_help(sys.stderr)
        return 2

    ranked = rank(skills, " ".join(args.query))[: max(1, args.top)]
    if args.json:
        print(json.dumps([{"skill": n, "score": round(s, 3)} for s, n in ranked], indent=2))
        return 0
    for score, name in ranked:
        print(f"{score:6.2f}  {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
