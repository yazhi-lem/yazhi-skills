"""Localisation: producing and tracking renditions of a skill.

The policy this module enforces, because a wrong Tamil instruction is worse than
no Tamil instruction:

1. **Every rendition carries provenance** — the generator, the date, and the
   sha256 of the canonical source it was built from.
2. **Every rendition is ``verified: false`` until a speaker reviews it.** The
   flag is not advisory: ``Library.get(..., require_verified=True)`` refuses an
   unverified rendition, the CLI prints a banner, and the report counts them.
3. **Staleness is detectable.** ``source_sha`` lets a rendition be flagged the
   moment the English skill changes, so a doc cannot silently drift from the
   guidance it translates.

Structure is preserved mechanically, prose is not. Headings, tables, numbered
steps and code fences keep their shape so the translated file remains a valid
skill; only human-readable text is sent to the translator.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Dict, Iterable, List, Optional, Sequence

from .locales import CANONICAL_LANGUAGE, TRANSLATION_TARGETS, locale
from .skill import Skill, split_document

#: A translator turns plain text into the target language.
Translator = Callable[[str, str], str]  # (text, language_code) -> translated text


class RenditionStatus:
    MISSING = "missing"
    STALE = "stale"
    UNVERIFIED = "unverified"
    VERIFIED = "verified"


def sha_of_skill(skill: Skill) -> str:
    """Short hash of the canonical file — the rendition's provenance anchor."""
    return hashlib.sha256(skill.path.read_bytes()).hexdigest()[:12]


# --------------------------------------------------------------------------
# Markdown-aware segmentation
# --------------------------------------------------------------------------
_CODE_FENCE = re.compile(r"^```")
_HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
_TABLE_ROW = re.compile(r"^\|")
_NUMBERED = re.compile(r"^(\s*\d+\.)\s+(.*)$")
_BULLET = re.compile(r"^(\s*[-*])\s+(.*)$")

#: Phrases that must survive translation verbatim: skill names, code, paths.
_PROTECTED = re.compile(r"`[^`]+`|\b[\w./-]+\.(?:py|md|json|yaml|yml|sh|skill)\b")


def segment(body: str) -> List[tuple[str, str]]:
    """Split a skill body into ``(kind, text)`` units.

    Kinds: ``code`` (fenced or inline-only line), ``heading``, ``table``,
    ``list``, ``prose``, ``blank``. Translators see ``prose``, ``heading``,
    ``table`` cell text and ``list`` item text; everything structural is
    re-emitted unchanged.
    """
    units: List[tuple[str, str]] = []
    in_fence = False
    for line in body.split("\n"):
        if _CODE_FENCE.match(line.strip()):
            in_fence = not in_fence
            units.append(("code", line))
            continue
        if in_fence:
            units.append(("code", line))
            continue
        if not line.strip():
            units.append(("blank", line))
            continue
        if _HEADING.match(line):
            units.append(("heading", line))
        elif _TABLE_ROW.match(line.strip()):
            units.append(("table", line))
        elif _NUMBERED.match(line) or _BULLET.match(line):
            units.append(("list", line))
        else:
            units.append(("prose", line))
    return units


def _translate_text(text: str, translator: Translator, language: str) -> str:
    """Translate one unit, protecting inline code and skill-name references.

    Protected spans are swapped for placeholders before translation and
    restored after, because a model happily "translates" `tamil-aksharas` or
    `data-testid` into something that no longer resolves.
    """
    protected: List[str] = []

    def stash(match: re.Match) -> str:
        protected.append(match.group(0))
        return f"\u2063{len(protected) - 1}\u2063"

    stashed = _PROTECTED.sub(stash, text)
    translated = translator(stashed, language)

    def restore(match: re.Match) -> str:
        index = int(match.group(1))
        return protected[index] if index < len(protected) else match.group(0)

    return re.sub("\u2063(\\d+)\u2063", restore, translated)


def translate_body(body: str, translator: Translator, language: str) -> str:
    """Translate a skill body, preserving its Markdown structure exactly."""
    out: List[str] = []
    for kind, line in segment(body):
        if kind in ("code", "blank"):
            out.append(line)
        elif kind == "heading":
            match = _HEADING.match(line)
            if match is None:  # segment() promised a heading; keep the line safe
                out.append(line)
                continue
            out.append(f"{match.group(1)} {_translate_text(match.group(2), translator, language)}")
        elif kind == "table":
            # Translate each cell's text, keep pipes and the separator row.
            if set(line.replace("|", "").replace(" ", "")) <= {"-", ":"}:
                out.append(line)
                continue
            cells = line.split("|")
            cells = [
                cell if not cell.strip() else f" {_translate_text(cell.strip(), translator, language)} "
                for cell in cells
            ]
            out.append("|".join(cells))
        elif kind == "list":
            match = _NUMBERED.match(line) or _BULLET.match(line)
            if match is None:
                out.append(line)
                continue
            out.append(f"{match.group(1)} {_translate_text(match.group(2), translator, language)}")
        else:
            out.append(_translate_text(line, translator, language))
    return "\n".join(out)


# --------------------------------------------------------------------------
# Rendition documents
# --------------------------------------------------------------------------
def render_rendition(
    skill: Skill,
    language: str,
    translated_description: str,
    translated_body: str,
    *,
    generator: str,
    generated_at: Optional[str] = None,
    verified: bool = False,
    reviewer: str = "",
) -> str:
    """Build the text of a ``locales/<code>.md`` file."""
    loc = locale(language)
    stamp = generated_at or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    frontmatter = [
        "---",
        f"name: {skill.name}",
        f"description: {translated_description.strip()}",
        f"language: {loc.code}",
        f"source: {skill.name}",
        f"source_sha: {sha_of_skill(skill)}",
        f"generator: {generator}",
        f"generated_at: {stamp}",
        f"verified: {'true' if verified else 'false'}",
    ]
    if reviewer:
        frontmatter.append(f"reviewer: {reviewer}")
    frontmatter.append("---")
    return "\n".join(frontmatter) + "\n\n" + translated_body.strip() + "\n"


def write_rendition(
    skill: Skill,
    language: str,
    translated_description: str,
    translated_body: str,
    *,
    generator: str,
    verified: bool = False,
    reviewer: str = "",
    dry_run: bool = False,
) -> Path:
    loc = locale(language)
    if loc.is_canonical:
        raise ValueError("the canonical language is SKILL.md; it is not a rendition")
    text = render_rendition(
        skill,
        loc.code,
        translated_description,
        translated_body,
        generator=generator,
        verified=verified,
        reviewer=reviewer,
    )
    path = skill.path.parent / "locales" / f"{loc.code}.md"
    if not dry_run:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return path


@dataclass
class LocalizeResult:
    skill: str
    language: str
    path: Optional[Path] = None
    status: str = RenditionStatus.MISSING
    error: Optional[str] = None

    def to_dict(self) -> Dict[str, object]:
        return {
            "skill": self.skill,
            "language": self.language,
            "path": self.path.as_posix() if self.path else None,
            "status": self.status,
            "error": self.error,
        }


def localize_skill(
    skill: Skill,
    languages: Sequence[str],
    translator: Translator,
    *,
    generator: str,
    dry_run: bool = False,
    skip_verified: bool = True,
) -> List[LocalizeResult]:
    """Translate one skill into each requested language.

    A failed translation is recorded against that language and the others
    continue — one API hiccup must not discard a whole run. A rendition already
    marked ``verified`` is never overwritten unless ``skip_verified=False``.
    """
    results: List[LocalizeResult] = []
    for code in languages:
        loc = locale(code)
        if loc.is_canonical:
            continue
        existing = skill.renditions.get(loc.code)
        if skip_verified and existing and existing.verified:
            results.append(LocalizeResult(skill.name, loc.code, existing.path, RenditionStatus.VERIFIED))
            continue
        try:
            description = translator(skill.description, loc.code)
            body = translate_body(skill.body, translator, loc.code)
            path = write_rendition(
                skill, loc.code, description, body, generator=generator, dry_run=dry_run
            )
            results.append(LocalizeResult(skill.name, loc.code, path, RenditionStatus.UNVERIFIED))
        except Exception as exc:  # noqa: BLE001 - recorded per language
            results.append(LocalizeResult(skill.name, loc.code, None, "failed", f"{type(exc).__name__}: {exc}"))
    return results


# --------------------------------------------------------------------------
# Manifest
# --------------------------------------------------------------------------
@dataclass
class TranslationManifest:
    """A record of one localisation run: what was translated, by what, when."""

    generator: str
    generated_at: str
    languages: List[str]
    entries: List[Dict[str, object]] = field(default_factory=list)

    def add(self, result: LocalizeResult) -> None:
        self.entries.append(result.to_dict())

    @property
    def counts(self) -> Dict[str, int]:
        out: Dict[str, int] = {}
        for entry in self.entries:
            key = str(entry.get("status"))
            out[key] = out.get(key, 0) + 1
        return out

    def to_dict(self) -> Dict[str, object]:
        return {
            "generator": self.generator,
            "generated_at": self.generated_at,
            "languages": self.languages,
            "counts": self.counts,
            "verification_policy": (
                "All renditions are machine-translated and start as verified=false. "
                "Do not present them as authoritative guidance until a speaker of "
                "the language has reviewed them and set verified: true."
            ),
            "entries": self.entries,
        }

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(self.to_dict(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def rendition_status(skill: Skill, language: str) -> str:
    """Where a rendition stands relative to its canonical source."""
    code = locale(language).code
    if code == CANONICAL_LANGUAGE:
        return RenditionStatus.VERIFIED
    rend = skill.renditions.get(code)
    if rend is None:
        return RenditionStatus.MISSING
    if rend.source_sha and rend.source_sha != sha_of_skill(skill):
        return RenditionStatus.STALE
    return RenditionStatus.VERIFIED if rend.verified else RenditionStatus.UNVERIFIED
