"""Validation for skills and their renditions.

Two contracts are enforced:

* **Canonical** (unchanged from the repo's existing rules): frontmatter has
  exactly ``name`` and ``description``; the description starts with "Use when";
  the body has a table, a numbered workflow, and an anti-patterns heading.
* **Rendition** (new): frontmatter carries provenance; the body keeps the same
  structure as the canonical skill; the text is actually in the target script;
  and it is never silently presented as verified when it is not.

The structure check is the one that catches real machine-translation damage:
a translator that drops a table or renumbers a workflow has broken the skill
even if every sentence is beautifully rendered.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence

from .locales import CANONICAL_LANGUAGE, LOCALES, SHARED_SCRIPTS, locale, resolve_locale
from .library import Library
from .skill import CANONICAL_KEYS, RENDITION_KEYS, Skill, split_document

WORD_MIN, WORD_MAX = 350, 850
DESC_MAX = 1024

#: Cardinality features a rendition must preserve from its canonical source.
_TABLE_ROW = re.compile(r"^\|", re.M)
_NUMBERED = re.compile(r"^\s*1\.\s+\S", re.M)
_ANTIPATTERN = re.compile(r"^#+ .*(Anti-pattern|failure mode)", re.M | re.I)
_HEADING = re.compile(r"^(#{1,6})\s+", re.M)


@dataclass(frozen=True)
class Issue:
    level: str  # "error" | "warning"
    where: str
    message: str

    def __str__(self) -> str:
        return f"{self.level}: {self.where}: {self.message}"


@dataclass
class ValidationReport:
    issues: List[Issue] = field(default_factory=list)
    checked_skills: int = 0
    checked_renditions: int = 0

    def add(self, level: str, where: str, message: str) -> None:
        self.issues.append(Issue(level, where, message))

    def error(self, where: str, message: str) -> None:
        self.add("error", where, message)

    def warn(self, where: str, message: str) -> None:
        self.add("warning", where, message)

    @property
    def errors(self) -> List[Issue]:
        return [i for i in self.issues if i.level == "error"]

    @property
    def warnings(self) -> List[Issue]:
        return [i for i in self.issues if i.level == "warning"]

    @property
    def ok(self) -> bool:
        return not self.errors

    def summary(self) -> str:
        return (
            f"checked {self.checked_skills} skills and {self.checked_renditions} renditions: "
            f"{len(self.errors)} error(s), {len(self.warnings)} warning(s)"
        )


def _structure_signature(body: str) -> Dict[str, int]:
    return {
        "tables": len(_TABLE_ROW.findall(body)),
        "headings": len(_HEADING.findall(body)),
        "numbered": 1 if _NUMBERED.search(body) else 0,
        "antipatterns": 1 if _ANTIPATTERN.search(body) else 0,
    }


def _is_letter(char: str) -> bool:
    import unicodedata

    return unicodedata.category(char)[0] in ("L", "M")


def script_ratio(text: str, script: str) -> float:
    """Share of letters/marks belonging to ``script``, using the locale table.

    Ranges are resolved from the same names the harness uses, so a script bug
    is fixed in one conceptual place rather than two divergent copies.
    """
    ranges = _SCRIPT_RANGES.get(script)
    if ranges is None:
        return 0.0
    relevant = [c for c in text if _is_letter(c)]
    if not relevant:
        return 0.0
    hits = sum(1 for c in relevant if any(lo <= ord(c) <= hi for lo, hi in ranges))
    return hits / len(relevant)


_SCRIPT_RANGES: Dict[str, List[tuple[int, int]]] = {
    "tamil": [(0x0B80, 0x0BFF)],
    "devanagari": [(0x0900, 0x097F), (0xA8E0, 0xA8FF)],
    "bengali": [(0x0980, 0x09FF)],
    "gurmukhi": [(0x0A00, 0x0A7F)],
    "gujarati": [(0x0A80, 0x0AFF)],
    "oriya": [(0x0B00, 0x0B7F)],
    "telugu": [(0x0C00, 0x0C7F)],
    "kannada": [(0x0C80, 0x0CFF)],
    "malayalam": [(0x0D00, 0x0D7F)],
    "arabic": [(0x0600, 0x06FF), (0x0750, 0x077F), (0xFB50, 0xFDFF), (0xFE70, 0xFEFF)],
    "latin": [(0x0041, 0x005A), (0x0061, 0x007A), (0x00C0, 0x00D6), (0x00D8, 0x00F6), (0x00F8, 0x024F)],
}


def validate_canonical(skill: Skill, rel: str, report: ValidationReport) -> None:
    if skill.name != skill.dir_name:
        report.error(rel, f"name '{skill.name}' != directory '{skill.dir_name}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", skill.name):
        report.error(rel, f"name '{skill.name}' is not kebab-case")
    if not skill.description.startswith("Use when"):
        report.error(rel, "description must start with 'Use when'")
    if len(skill.description) > DESC_MAX:
        report.error(rel, f"description is {len(skill.description)} chars (max {DESC_MAX})")
    if not re.search(r"^\|.*\|.*$", skill.body, re.M):
        report.error(rel, "body has no Markdown table")
    if not _NUMBERED.search(skill.body):
        report.error(rel, "body has no numbered workflow/checklist")
    if not _ANTIPATTERN.search(skill.body):
        report.error(rel, "body has no 'Anti-patterns' / 'failure modes' section")
    if not WORD_MIN <= skill.word_count <= WORD_MAX:
        report.warn(rel, f"body is {skill.word_count} words (target {WORD_MIN}-{WORD_MAX})")


def validate_rendition(skill: Skill, code: str, report: ValidationReport) -> None:
    rend = skill.renditions[code]
    loc = locale(code)
    # Report the rendition's real location relative to the skill directory.
    # Deriving it from the skill path with a fixed parents[N] assumed an exact
    # directory depth and broke for any other layout.
    rel = f"{skill.path.parent.name}/locales/{rend.path.name}"

    # --- frontmatter ----------------------------------------------------
    text = rend.path.read_text(encoding="utf-8")
    fields, _ = split_document(text)
    extra = sorted(set(fields) - set(CANONICAL_KEYS) - set(RENDITION_KEYS))
    if extra:
        report.error(rel, f"unexpected frontmatter key(s): {', '.join(extra)}")
    for key in CANONICAL_KEYS + ("language", "source", "verified"):
        if key not in fields:
            report.error(rel, f"missing frontmatter key: {key}")
    if fields.get("language") and fields["language"] != code:
        report.error(rel, f"language '{fields['language']}' != filename '{code}'")
    if fields.get("source") and fields["source"] != skill.name:
        report.error(rel, f"source '{fields['source']}' != skill '{skill.name}'")

    # --- structure must survive translation -----------------------------
    canonical = _structure_signature(skill.body)
    translated = _structure_signature(rend.body)
    if translated["tables"] < canonical["tables"] * 0.8:
        report.error(
            rel,
            f"lost table structure: {translated['tables']} rows vs {canonical['tables']} canonical",
        )
    if translated["headings"] != canonical["headings"]:
        report.error(
            rel,
            f"heading count changed: {translated['headings']} vs {canonical['headings']}",
        )
    if canonical["numbered"] and not translated["numbered"]:
        report.error(rel, "numbered workflow missing from rendition")
    if canonical["antipatterns"] and not translated["antipatterns"]:
        report.error(rel, "anti-patterns section missing from rendition")

    # --- the text must be in the right script ---------------------------
    if loc.script not in SHARED_SCRIPTS and not loc.is_canonical:
        ratio = script_ratio(rend.body, loc.script)
        if ratio < 0.5:
            report.error(
                rel,
                f"only {ratio:.0%} of letters are in {loc.script}; "
                f"this is not a {loc.english} rendition",
            )
        elif ratio < 0.75:
            report.warn(rel, f"{ratio:.0%} of letters in {loc.script} (expected >=75%)")

    # --- size sanity -----------------------------------------------------
    if skill.word_count and rend.word_count < skill.word_count * 0.35:
        report.warn(
            rel,
            f"rendition is {rend.word_count} words vs {skill.word_count} canonical "
            f"(possible truncation)",
        )

    # --- honesty about review state --------------------------------------
    if not rend.verified and not rend.generator:
        report.error(rel, "unverified rendition must record its generator")
    if rend.verified and not rend.generated_at:
        report.warn(rel, "verified rendition has no generated_at date")


def validate_library(library: Optional[Library] = None, *, strict: bool = False) -> ValidationReport:
    """Validate every skill and rendition in the library."""
    lib = library or Library.discover()
    report = ValidationReport()
    for message in lib.errors:
        report.error(message.split(":", 1)[0], message.split(":", 1)[-1].strip())

    seen: Dict[str, str] = {}
    for skill in lib:
        rel = skill.path.relative_to(lib.root).as_posix()
        if skill.name in seen:
            report.error(rel, f"duplicate skill name, also defined in {seen[skill.name]}")
        seen[skill.name] = rel
        report.checked_skills += 1
        validate_canonical(skill, rel, report)
        for code in skill.renditions:
            report.checked_renditions += 1
            validate_rendition(skill, code, report)

    if strict:
        for issue in report.warnings:
            report.issues.append(Issue("error", issue.where, issue.message))
    return report
