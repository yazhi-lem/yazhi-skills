"""The 11 Indian locales a skill can be rendered into.

This mirrors the language inventory in ``packages/harness/yazhi_harness/langs.py``
so the skills library and the evaluation harness agree on codes, names and
scripts. It is duplicated deliberately rather than imported: these are two
independently installable packages, and a skills install must not drag in the
eval harness.

Codes follow BCP-47 primary tags (``ta``, ``hi``, ``bn`` ...). English (``en``)
is the canonical language and is always present.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional


class UnknownLocale(KeyError):
    pass


@dataclass(frozen=True)
class Locale:
    code: str  # BCP-47 primary tag
    english: str
    native: str
    script: str
    #: Right-to-left script — matters for rendering the skill text.
    rtl: bool = False
    #: Where this language is primarily spoken; used in review guidance.
    region: str = "India"

    @property
    def label(self) -> str:
        return f"{self.english} ({self.native})"

    @property
    def is_canonical(self) -> bool:
        return self.code == CANONICAL_LANGUAGE


CANONICAL_LANGUAGE = "en"

LOCALES: Dict[str, Locale] = {
    loc.code: loc
    for loc in [
        Locale("en", "English", "English", "latin", region="international"),
        Locale("ta", "Tamil", "தமிழ்", "tamil"),
        Locale("hi", "Hindi", "हिन्दी", "devanagari"),
        Locale("bn", "Bengali", "বাংলা", "bengali"),
        Locale("gu", "Gujarati", "ગુજરાતી", "gujarati"),
        Locale("kn", "Kannada", "ಕನ್ನಡ", "kannada"),
        Locale("ml", "Malayalam", "മലയാളം", "malayalam"),
        Locale("mr", "Marathi", "मराठी", "devanagari"),
        Locale("or", "Odia", "ଓଡ଼ିଆ", "oriya"),
        Locale("pa", "Punjabi", "ਪੰਜਾਬੀ", "gurmukhi"),
        Locale("te", "Telugu", "తెలుగు", "telugu"),
        Locale("ur", "Urdu", "اردو", "arabic", rtl=True),
    ]
}

#: Every locale except the canonical one — the translation target list.
TRANSLATION_TARGETS: List[str] = [c for c in LOCALES if c != CANONICAL_LANGUAGE]

#: Languages sharing a script; a script-ratio check cannot tell them apart.
SHARED_SCRIPTS = ("devanagari",)  # Hindi and Marathi


def locale(code: str) -> Locale:
    """Resolve ``ta``, ``ta-IN``, ``ta_IN`` or ``Tamil`` to a Locale."""
    key = (code or "").strip()
    if key in LOCALES:
        return LOCALES[key]
    base = key.split("-")[0].split("_")[0].lower()
    if base in LOCALES:
        return LOCALES[base]
    for loc in LOCALES.values():
        if loc.english.lower() == base:
            return loc
    raise UnknownLocale(
        f"unknown locale {code!r}; known: {', '.join(sorted(LOCALES))}"
    )


def resolve_locale(code: Optional[str]) -> Locale:
    """Like ``locale()`` but falls back to the canonical language."""
    if not code:
        return LOCALES[CANONICAL_LANGUAGE]
    try:
        return locale(code)
    except UnknownLocale:
        return LOCALES[CANONICAL_LANGUAGE]


def is_supported(code: str) -> bool:
    try:
        locale(code)
        return True
    except UnknownLocale:
        return False
