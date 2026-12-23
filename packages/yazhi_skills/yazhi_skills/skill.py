"""The Skill model: one canonical English skill, plus any localised renditions.

A skill on disk looks like this::

    skills/<category>/<name>/
        SKILL.md              # English, canonical — the only file agents load today
        locales/ta.md         # Tamil rendition
        locales/hi.md         # Hindi rendition
        ...

The English ``SKILL.md`` keeps the existing two-key frontmatter contract
(``name``, ``description``) so every existing tool keeps working. A rendition
file carries additional provenance keys; those are documented in
``localization.py`` and validated in ``validate.py``.

Why the canonical file stays untouched: the repo is a published Claude plugin,
and hosts resolve exactly one ``SKILL.md`` per skill. Adding translation keys to
it would break that contract for a benefit only a localised client sees.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterator, List, Optional

from .locales import CANONICAL_LANGUAGE, Locale, locale, resolve_locale

#: Keys permitted in a canonical SKILL.md. Deliberately frozen at two.
CANONICAL_KEYS = ("name", "description")

#: Keys permitted in a rendition file, in addition to name/description.
RENDITION_KEYS = (
    "language",  # BCP-47 tag of this rendition
    "source",  # skill name this is a rendition of
    "source_sha",  # sha256[:12] of the canonical SKILL.md it was built from
    "generator",  # model or tool that produced it
    "generated_at",  # ISO-8601 date
    "verified",  # "false" until a speaker has reviewed it
    "reviewer",  # optional reviewer handle
)


class SkillParseError(ValueError):
    pass


def unquote(value: str) -> str:
    """Strip one layer of matching YAML quotes from a plain scalar.

    A description containing ``": "`` has to be quoted in YAML, so quoted
    scalars must be unwrapped before the ``Use when`` contract is checked.
    Kept byte-identical to ``scripts/lib_skills.py`` on purpose: two parsers
    for one contract already drifted once.
    """
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        quote, inner = value[0], value[1:-1]
        return inner.replace("\\" + quote, quote).replace("\\\\", "\\")
    return value


def parse_frontmatter(text: str) -> Dict[str, str]:
    """Parse a ``---`` delimited block of flat ``key: value`` pairs.

    Values may wrap onto continuation lines, the way YAML plain scalars do;
    they are joined with a single space. Kept dependency-free (no PyYAML) to
    match the rest of the repo's stdlib-only tooling.
    """
    if not text.startswith("---"):
        raise SkillParseError("file does not start with a '---' frontmatter marker")
    lines = text.split("\n")
    closing = None
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            closing = i
            break
    if closing is None:
        raise SkillParseError("frontmatter block is never closed with '---'")

    fields: Dict[str, str] = {}
    current: Optional[str] = None
    for raw in lines[1:closing]:
        if not raw.strip():
            continue
        match = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", raw)
        if match and not raw.startswith((" ", "\t")):
            current = match.group(1)
            if current in fields:
                raise SkillParseError(f"duplicate frontmatter key: {current}")
            fields[current] = match.group(2).strip()
        elif current is not None:
            fields[current] = (fields[current] + " " + raw.strip()).strip()
        else:
            raise SkillParseError(f"cannot parse frontmatter line: {raw!r}")
    return {key: unquote(value) for key, value in fields.items()}


def split_document(text: str) -> tuple[Dict[str, str], str]:
    """Return ``(frontmatter, body)`` for a skill/rendition document."""
    fields = parse_frontmatter(text)
    parts = text.split("\n---", 1)
    body = parts[1].split("\n", 1)[1] if len(parts) == 2 and "\n" in parts[1] else ""
    return fields, body


@dataclass(frozen=True)
class Rendition:
    """A localised version of a skill, with its provenance."""

    language: str
    path: Path
    description: str
    body: str
    source_sha: str = ""
    generator: str = ""
    generated_at: str = ""
    verified: bool = False
    reviewer: str = ""

    @property
    def loc(self) -> Locale:
        return locale(self.language)

    @property
    def word_count(self) -> int:
        # Indic scripts do not separate every word with spaces the way English
        # does; a whitespace count still tracks *relative* completeness, which
        # is what the validation uses it for.
        return len(self.body.split())

    @property
    def review_state(self) -> str:
        return "verified" if self.verified else "unverified"


@dataclass
class Skill:
    """One skill: canonical English plus zero or more renditions."""

    name: str
    category: str
    path: Path  # the canonical SKILL.md
    description: str
    body: str
    renditions: Dict[str, Rendition] = field(default_factory=dict)

    # ---- identity -------------------------------------------------------
    @property
    def language(self) -> str:
        return CANONICAL_LANGUAGE

    @property
    def dir_name(self) -> str:
        return self.path.parent.name

    @property
    def word_count(self) -> int:
        return len(self.body.split())

    @property
    def languages(self) -> List[str]:
        """Every language this skill can be read in, canonical first."""
        return [CANONICAL_LANGUAGE] + sorted(self.renditions)

    # ---- reading --------------------------------------------------------
    def has(self, language: str) -> bool:
        code = resolve_locale(language).code
        return code == CANONICAL_LANGUAGE or code in self.renditions

    def body_for(self, language: str = CANONICAL_LANGUAGE) -> str:
        """Body in ``language`` if available, else canonical English.

        Falling back is deliberate: a Hindi user is better served by an English
        skill than by an error. ``rendition()`` distinguishes the two cases for
        callers that need to know.
        """
        rend = self.rendition(language)
        return rend.body if rend else self.body

    def description_for(self, language: str = CANONICAL_LANGUAGE) -> str:
        rend = self.rendition(language)
        return rend.description if rend else self.description

    def rendition(self, language: str) -> Optional[Rendition]:
        code = resolve_locale(language).code
        return self.renditions.get(code)

    @property
    def has_unverified_renditions(self) -> bool:
        return any(not r.verified for r in self.renditions.values())

    # ---- serialisation --------------------------------------------------
    def to_dict(self, *, include_body: bool = False) -> Dict[str, object]:
        data: Dict[str, object] = {
            "name": self.name,
            "category": self.category,
            "path": self.path.as_posix(),
            "description": self.description,
            "languages": self.languages,
            "renditions": {
                code: {
                    "path": r.path.as_posix(),
                    "verified": r.verified,
                    "generator": r.generator,
                    "generated_at": r.generated_at,
                    "source_sha": r.source_sha,
                }
                for code, r in sorted(self.renditions.items())
            },
        }
        if include_body:
            data["body"] = self.body
        return data


def load_skill(skill_md: Path, *, read_renditions: bool = True) -> Skill:
    """Load one canonical skill and any renditions beside it."""
    text = skill_md.read_text(encoding="utf-8")
    fields, body = split_document(text)
    for key in CANONICAL_KEYS:
        if key not in fields:
            raise SkillParseError(f"{skill_md}: missing required frontmatter key: {key}")
    extra = sorted(set(fields) - set(CANONICAL_KEYS))
    if extra:
        raise SkillParseError(
            f"{skill_md}: unexpected frontmatter key(s): {', '.join(extra)} "
            f"(canonical skills allow only {', '.join(CANONICAL_KEYS)})"
        )

    skill = Skill(
        name=fields["name"],
        category=skill_md.parent.parent.name,
        path=skill_md,
        description=fields["description"],
        body=body,
    )
    if read_renditions:
        skill.renditions = load_renditions(skill_md.parent)
    return skill


def load_renditions(skill_dir: Path) -> Dict[str, Rendition]:
    """Read ``locales/<code>.md`` files next to a canonical SKILL.md."""
    locales_dir = skill_dir / "locales"
    if not locales_dir.is_dir():
        return {}
    out: Dict[str, Rendition] = {}
    for path in sorted(locales_dir.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        fields, body = split_document(text)
        language = fields.get("language") or path.stem
        loc = resolve_locale(language)
        out[loc.code] = Rendition(
            language=loc.code,
            path=path,
            description=fields.get("description", ""),
            body=body,
            source_sha=fields.get("source_sha", ""),
            generator=fields.get("generator", ""),
            generated_at=fields.get("generated_at", ""),
            verified=str(fields.get("verified", "false")).strip().lower() in ("true", "yes", "1"),
            reviewer=fields.get("reviewer", ""),
        )
    return out


@dataclass
class SkillSet:
    """An immutable, ordered collection of skills."""

    skills: List[Skill]

    def __len__(self) -> int:
        return len(self.skills)

    def __iter__(self) -> Iterator[Skill]:
        return iter(self.skills)

    def names(self) -> List[str]:
        return [s.name for s in self.skills]
