"""Command line for the Yazhi Skills library.

    python3 -m yazhi_skills list                      # every skill
    python3 -m yazhi_skills show tamil-aksharas --lang ta
    python3 -m yazhi_skills search "sandhi rules"
    python3 -m yazhi_skills coverage                  # translation matrix
    python3 -m yazhi_skills localize --lang ta --lang hi --translator qwen3:8b
    python3 -m yazhi_skills validate

Exit codes: 0 ok · 1 validation errors · 2 not found · 3 bad arguments ·
4 translation failed.
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional, Sequence

from . import __version__
from .library import Library, SkillNotFound, UnverifiedRendition
from .locales import CANONICAL_LANGUAGE, LOCALES, TRANSLATION_TARGETS, locale, resolve_locale
from .localization import TranslationManifest, localize_skill, rendition_status
from .translators import translator_from_spec
from .validate import validate_library

UNVERIFIED_BANNER = (
    "⚠️  This rendition is machine-translated and has NOT been reviewed by a "
    "speaker. Do not treat it as authoritative guidance."
)


def _cmd_list(args) -> int:
    lib = Library.discover(args.root)
    if lib.errors:
        for err in lib.errors:
            print(f"warning: {err}", file=sys.stderr)
    rows = [s for s in lib if not args.category or s.category == args.category]
    if args.language:
        code = resolve_locale(args.language).code
        rows = [s for s in rows if s.has(code)]
    width = max((len(s.name) for s in rows), default=10)
    for skill in sorted(rows, key=lambda s: (s.category, s.name)):
        langs = ",".join(skill.languages)
        print(f"{skill.name:<{width}}  {skill.category:<13} [{langs}]")
    print(f"\n{len(rows)} skill(s)", file=sys.stderr)
    return 0


def _cmd_show(args) -> int:
    lib = Library.discover(args.root)
    code = resolve_locale(args.language).code
    try:
        skill = lib.get(args.name)
    except SkillNotFound as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    state = rendition_status(skill, code)
    if code != CANONICAL_LANGUAGE:
        if state == "missing":
            print(
                f"note: no {locale(code).english} rendition; showing English\n",
                file=sys.stderr,
            )
        elif state == "unverified":
            print(UNVERIFIED_BANNER + "\n", file=sys.stderr)
        elif state == "stale":
            print(
                "⚠️  Rendition is stale: the English skill changed after translation.\n",
                file=sys.stderr,
            )
    print(skill.description_for(code))
    print()
    print(skill.body_for(code))
    return 0


def _cmd_search(args) -> int:
    lib = Library.discover(args.root)
    results = lib.search(args.query, language=args.language, limit=args.limit)
    if not results:
        print("no matches", file=sys.stderr)
        return 0
    for skill in results:
        print(f"{skill.name:<32} {skill.category:<13} {skill.description[:80]}")
    return 0


def _cmd_coverage(args) -> int:
    lib = Library.discover(args.root)
    coverage = lib.coverage()
    total = len(lib)
    print(f"{total} skills · canonical language: {CANONICAL_LANGUAGE}\n")
    header = f"{'lang':<6}{'name':<12}{'verified':>9}{'unverified':>11}{'stale':>7}{'missing':>9}{'done %':>8}"
    print(header)
    print("-" * len(header))
    for code, counts in coverage.items():
        loc = LOCALES[code]
        done = counts["verified"] + counts["unverified"]
        pct = 100.0 * done / total if total else 0.0
        print(
            f"{code:<6}{loc.english:<12}{counts['verified']:>9}{counts['unverified']:>11}"
            f"{counts['stale']:>7}{counts['missing']:>9}{pct:>7.0f}%"
        )
    unverified = lib.unverified_renditions()
    stale = lib.stale_renditions()
    if unverified or stale:
        print(
            f"\n{len(unverified)} unverified rendition(s), {len(stale)} stale. "
            "None of these should be presented as authoritative.",
            file=sys.stderr,
        )
    if args.json:
        print()
        print(lib.to_index() and __import__("json").dumps(coverage, indent=2))
    return 0


def _cmd_localize(args) -> int:
    lib = Library.discover(args.root)
    languages = args.lang or TRANSLATION_TARGETS
    codes = [resolve_locale(c).code for c in languages if resolve_locale(c).code != CANONICAL_LANGUAGE]
    if not codes:
        print("error: no target languages (English is canonical)", file=sys.stderr)
        return 3

    names: Sequence[str] = args.skill or lib.names()
    if args.category:
        names = [s.name for s in lib.by_category(args.category)]
    unknown = [n for n in names if n not in lib]
    if unknown:
        print(f"error: unknown skill(s): {', '.join(unknown[:5])}", file=sys.stderr)
        return 2

    translator = translator_from_spec(args.translator, base_url=args.base_url)
    generator = getattr(translator, "name", "unknown")
    manifest = TranslationManifest(
        generator=generator,
        generated_at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        languages=codes,
    )
    failures = 0
    for name in names:
        skill = lib.get(name)
        results = localize_skill(
            skill, codes, translator, generator=generator, dry_run=args.dry_run
        )
        for result in results:
            manifest.add(result)
            if result.status == "failed":
                failures += 1
                print(f"  ✗ {result.skill} -> {result.language}: {result.error}", file=sys.stderr)
            elif args.verbose:
                print(f"  ✓ {result.skill} -> {result.language} ({result.status})")

    counts = manifest.counts
    print(f"\nlocalised {len(names)} skill(s) into {len(codes)} language(s)")
    for status, count in sorted(counts.items()):
        print(f"  {status}: {count}")
    if generator.startswith("glossary"):
        print(
            "\n⚠️  dry-run translator: these are structural stubs, not translations. "
            "Validation will reject them; do not commit them as renditions.",
            file=sys.stderr,
        )
    manifest_path = Path(args.root or lib.root) / "translation-manifest.json"
    if not args.dry_run:
        manifest.save(manifest_path)
        print(f"\nmanifest: {manifest_path}")
    print(
        "\nAll new renditions are verified=false until a speaker reviews them.\n"
        f"Review a file, then set `verified: true` in its frontmatter.",
        file=sys.stderr,
    )
    return 4 if failures else 0


def _cmd_validate(args) -> int:
    lib = Library.discover(args.root)
    report = validate_library(lib, strict=args.strict)
    for issue in report.warnings if not args.strict else []:
        print(f"warning: {issue.where}: {issue.message}")
    for issue in report.errors:
        print(f"error: {issue.where}: {issue.message}", file=sys.stderr)
    print(f"\n{report.summary()}")
    if args.json:
        print(
            __import__("json").dumps(
                [{"level": i.level, "where": i.where, "message": i.message} for i in report.issues],
                indent=2,
            )
        )
    return 0 if report.ok else 1


def _cmd_languages(args) -> int:
    lib = Library.discover(args.root)
    for code, loc in LOCALES.items():
        pct = lib.coverage_percent(code)
        flag = " (canonical)" if loc.is_canonical else ""
        rtl = " rtl" if loc.rtl else ""
        print(f"{code:<4}{loc.english:<12}{loc.native:<14}{loc.script:<12}{pct:>5.0f}%{rtl}{flag}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="yazhi-skills",
        description="Query, validate and localise the Yazhi Skills library.",
    )
    parser.add_argument("--version", action="version", version=f"yazhi-skills {__version__}")
    parser.add_argument("--root", help="repo root (defaults to autodetect)")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("list", help="list skills")
    p.add_argument("--category")
    p.add_argument("--language", help="only skills available in this language")
    p.set_defaults(func=_cmd_list)

    p = sub.add_parser("show", help="print one skill")
    p.add_argument("name")
    p.add_argument("--language", default=CANONICAL_LANGUAGE, help="ta, hi, ... (falls back to English)")
    p.set_defaults(func=_cmd_show)

    p = sub.add_parser("search", help="search skills")
    p.add_argument("query")
    p.add_argument("--language")
    p.add_argument("--limit", type=int, default=10)
    p.set_defaults(func=_cmd_search)

    p = sub.add_parser("coverage", help="translation coverage matrix")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=_cmd_coverage)

    p = sub.add_parser("languages", help="list locales")
    p.set_defaults(func=_cmd_languages)

    p = sub.add_parser("localize", help="generate renditions in other languages")
    p.add_argument("--lang", action="append", help="target language (repeatable); default all 11")
    p.add_argument("--skill", action="append", help="skill name (repeatable); default all")
    p.add_argument("--category")
    p.add_argument("--translator", help="model name for an OpenAI-compatible endpoint, or 'dry-run'")
    p.add_argument("--base-url", default="http://127.0.0.1:11434/v1")
    p.add_argument("--dry-run", action="store_true", help="print what would happen")
    p.add_argument("--verbose", action="store_true")
    p.set_defaults(func=_cmd_localize)

    p = sub.add_parser("validate", help="validate skills and renditions")
    p.add_argument("--strict", action="store_true", help="warnings are errors")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=_cmd_validate)
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except UnverifiedRendition as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    except FileNotFoundError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
