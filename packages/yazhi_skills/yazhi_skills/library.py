"""The Library: discovery, search, coverage, and rendition access.

This is the object a consumer touches. Everything is file-backed and read-only
unless a method says otherwise, so two processes can share a checkout safely.

    lib = Library.discover()                  # or Library(root=Path(...))
    lib.get("tamil-aksharas")
    lib.search("sandhi", language="ta")
    lib.coverage()
    lib.missing_translations("ta")
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence

from .locales import CANONICAL_LANGUAGE, LOCALES, TRANSLATION_TARGETS, locale, resolve_locale
from .localization import RenditionStatus, rendition_status
from .skill import Skill, SkillParseError, load_skill

#: Token split for search: word characters, plus `-` so skill names match whole.
_TOKEN = re.compile(r"[\w\u0900-\u0DFF\u0600-\u06FF]+", re.UNICODE)


class SkillNotFound(KeyError):
    def __init__(self, name: str, available: Optional[Sequence[str]] = None) -> None:
        hint = ""
        if available:
            close = [n for n in available if name.split("-")[0] in n][:5]
            if close:
                hint = f"; did you mean: {', '.join(close)}?"
            else:
                hint = f"; {len(available)} skills available"
        super().__init__(f"no skill named {name!r}{hint}")


def find_repo_root(start: Optional[Path] = None) -> Path:
    """Locate the repo root: the nearest ancestor containing ``skills/``.

    Works from an installed package (walks up from this file), from a checkout,
    or from any working directory inside the repo.
    """
    candidates: List[Path] = []
    if start is not None:
        candidates.append(Path(start).resolve())
    candidates.append(Path(__file__).resolve())
    candidates.append(Path.cwd().resolve())
    for origin in candidates:
        for parent in [origin, *origin.parents]:
            if (parent / "skills").is_dir() and any((parent / "skills").glob("*/*/SKILL.md")):
                return parent
    raise FileNotFoundError(
        "could not find a skills/ tree; pass Library(root=...) explicitly"
    )


@dataclass
class Library:
    """An in-memory view of every skill in a checkout."""

    root: Path
    skills: Dict[str, Skill] = field(default_factory=dict)
    errors: List[str] = field(default_factory=list)

    # ---- construction ---------------------------------------------------
    @classmethod
    def discover(cls, root: Optional[Path] = None) -> "Library":
        """Load every ``skills/<category>/<name>/SKILL.md`` under ``root``."""
        base = Path(root) if root else find_repo_root()
        lib = cls(root=base)
        for path in sorted((base / "skills").glob("*/*/SKILL.md")):
            try:
                skill = load_skill(path)
            except (SkillParseError, UnicodeDecodeError) as exc:
                lib.errors.append(f"{path.relative_to(base).as_posix()}: {exc}")
                continue
            lib.skills[skill.name] = skill
        return lib

    def reload(self) -> "Library":
        return Library.discover(self.root)

    # ---- lookup ---------------------------------------------------------
    def __len__(self) -> int:
        return len(self.skills)

    def __iter__(self):
        return iter(sorted(self.skills.values(), key=lambda s: (s.category, s.name)))

    def __contains__(self, name: str) -> bool:
        return name in self.skills

    def names(self) -> List[str]:
        return sorted(self.skills)

    def get(self, name: str, *, language: str = CANONICAL_LANGUAGE, require_verified: bool = False) -> Skill:
        """Fetch a skill by name.

        ``require_verified`` is the safety switch for localised use: with it,
        the returned skill's requested rendition is guaranteed to have passed
        review, and an unverified one raises instead of being served silently.
        """
        skill = self.skills.get(name)
        if skill is None:
            raise SkillNotFound(name, self.names())
        code = resolve_locale(language).code
        if require_verified and code != CANONICAL_LANGUAGE:
            state = rendition_status(skill, code)
            if state != RenditionStatus.VERIFIED:
                raise UnverifiedRendition(
                    f"{name} has no verified {locale(code).english} rendition "
                    f"(status: {state}); review it or drop require_verified"
                )
        return skill

    def by_category(self, category: str) -> List[Skill]:
        return sorted(
            (s for s in self.skills.values() if s.category == category), key=lambda s: s.name
        )

    def categories(self) -> List[str]:
        return sorted({s.category for s in self.skills.values()})

    # ---- search ---------------------------------------------------------
    def search(
        self,
        query: str,
        *,
        language: Optional[str] = None,
        limit: int = 20,
    ) -> List[Skill]:
        """Rank skills by term overlap over name, description and body.

        ``language`` searches that rendition's text when present, else English —
        so a Tamil query finds a skill by its Tamil wording once translated.
        Ranking is intentionally simple (term frequency with a name boost); it
        runs offline with no model and no index to rebuild.
        """
        terms = [t.lower() for t in _TOKEN.findall(query) if len(t) > 1]
        if not terms:
            return []
        scored: List[tuple[float, Skill]] = []
        for skill in self.skills.values():
            haystack_name = skill.name.lower().replace("-", " ")
            haystack_desc = skill.description_for(language or CANONICAL_LANGUAGE).lower()
            haystack_body = skill.body_for(language or CANONICAL_LANGUAGE).lower()
            score = 0.0
            for term in terms:
                if term in haystack_name:
                    score += 5.0
                if term in haystack_desc:
                    score += 2.0
                score += min(haystack_body.count(term), 10) * 0.2
            if score > 0:
                scored.append((score, skill))
        scored.sort(key=lambda pair: (-pair[0], pair[1].name))
        return [skill for _, skill in scored[:limit]]

    # ---- localisation coverage -----------------------------------------
    def coverage(self) -> Dict[str, Dict[str, int]]:
        """Per language: how many skills are translated, verified, stale, missing."""
        report: Dict[str, Dict[str, int]] = {}
        for code in LOCALES:
            counts = {
                RenditionStatus.VERIFIED: 0,
                RenditionStatus.UNVERIFIED: 0,
                RenditionStatus.STALE: 0,
                RenditionStatus.MISSING: 0,
            }
            for skill in self.skills.values():
                state = rendition_status(skill, code)
                counts[state] = counts.get(state, 0) + 1
            report[code] = counts
        return report

    def coverage_percent(self, language: str) -> float:
        code = resolve_locale(language).code
        if not self.skills:
            return 0.0
        present = sum(
            1
            for s in self.skills.values()
            if rendition_status(s, code) in (RenditionStatus.VERIFIED, RenditionStatus.UNVERIFIED)
        )
        return 100.0 * present / len(self.skills)

    def missing_translations(self, language: str) -> List[str]:
        code = resolve_locale(language).code
        return [
            s.name
            for s in sorted(self.skills.values(), key=lambda s: s.name)
            if rendition_status(s, code) == RenditionStatus.MISSING
        ]

    def stale_renditions(self) -> List[tuple[str, str]]:
        """``(skill, language)`` pairs whose source changed after translation."""
        out: List[tuple[str, str]] = []
        for skill in self.skills.values():
            for code in skill.renditions:
                if rendition_status(skill, code) == RenditionStatus.STALE:
                    out.append((skill.name, code))
        return sorted(out)

    def unverified_renditions(self) -> List[tuple[str, str]]:
        out: List[tuple[str, str]] = []
        for skill in self.skills.values():
            for code, rend in skill.renditions.items():
                if not rend.verified:
                    out.append((skill.name, code))
        return sorted(out)

    # ---- export ---------------------------------------------------------
    def to_index(self) -> Dict[str, object]:
        """A machine-readable index including localisation state."""
        return {
            "name": "yazhi-skills",
            "canonicalLanguage": CANONICAL_LANGUAGE,
            "languages": list(LOCALES),
            "count": len(self.skills),
            "coverage": self.coverage(),
            "skills": [
                skill.to_dict()
                for skill in sorted(self.skills.values(), key=lambda s: (s.category, s.name))
            ],
        }

    def save_index(self, path: Optional[Path] = None) -> Path:
        target = Path(path) if path else self.root / "skills.locales.json"
        target.write_text(
            json.dumps(self.to_index(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        return target


class UnverifiedRendition(LookupError):
    """Raised when a verified rendition was required but none is available."""
