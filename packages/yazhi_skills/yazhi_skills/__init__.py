"""yazhi_skills — the Yazhi Skills library, as an installable package.

The skills themselves stay where they are (``skills/<category>/<name>/SKILL.md``)
so the Claude plugin format keeps working unchanged. This package is the
*managed* view of them: versioned, queryable, validatable, and localised.

    from yazhi_skills import Library
    lib = Library.discover()
    lib.search("tamil tokenizer")
    lib.get("tamil-aksharas").body(for_language="ta")
    lib.coverage()          # which skills have which translations

Design rule that everything else follows: the canonical skill is English.
Translations are *renditions* with explicit provenance, and a translation that
has not been reviewed by a speaker is marked as such everywhere it surfaces —
in frontmatter, in ``get()``, in the CLI, and in the report.
"""

from __future__ import annotations

__version__ = "2.0.0"

from .locales import LOCALES, Locale, locale, resolve_locale
from .skill import Rendition, Skill, SkillSet
from .library import Library, SkillNotFound, UnverifiedRendition
from .localization import RenditionStatus, TranslationManifest
from .validate import Issue, ValidationReport, validate_library

__all__ = [
    "Issue",
    "LOCALES",
    "Library",
    "Locale",
    "Rendition",
    "RenditionStatus",
    "Skill",
    "SkillNotFound",
    "SkillSet",
    "TranslationManifest",
    "UnverifiedRendition",
    "ValidationReport",
    "__version__",
    "locale",
    "resolve_locale",
    "validate_library",
]
