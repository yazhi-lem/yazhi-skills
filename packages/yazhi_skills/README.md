# yazhi_skills · the skills library

An installable, versioned view of the Yazhi Agent Skills catalogue, with
first-class support for **11 Indian languages**.

The skills themselves stay exactly where Claude and every other host expects
them — `skills/<category>/<name>/SKILL.md` — so the plugin format is unchanged.
This package adds what a *library* needs: discovery, search, validation,
translation state, and honest provenance.

```python
from yazhi_skills import Library

lib = Library.discover()
len(lib)                              # every skill in the catalogue
lib.get("tamil-aksharas").body_for("ta")   # Tamil rendition, English fallback
lib.search("sandhi", language="ta")
lib.coverage()["ta"]                  # {'verified': 0, 'unverified': 0, ...}
```

## Install

```bash
pip install -e packages/yazhi_skills        # stdlib only, no dependencies
yazhi-skills coverage
```

## Languages

| Code | Language | Script | Direction |
|---|---|---|---|
| `en` | English | Latin | LTR — **canonical** |
| `ta` | தமிழ் Tamil | Tamil | LTR |
| `hi` | हिन्दी Hindi | Devanagari | LTR |
| `bn` | বাংলা Bengali | Bengali | LTR |
| `gu` | ગુજરાતી Gujarati | Gujarati | LTR |
| `kn` | ಕನ್ನಡ Kannada | Kannada | LTR |
| `ml` | മലയാളം Malayalam | Malayalam | LTR |
| `mr` | मराठी Marathi | Devanagari | LTR |
| `or` | ଓଡ଼ିଆ Odia | Oriya | LTR |
| `pa` | ਪੰਜਾਬੀ Punjabi | Gurmukhi | LTR |
| `te` | తెలుగు Telugu | Telugu | LTR |
| `ur` | اردو Urdu | Arabic | **RTL** |

## The review policy (read before using a translation)

A machine-translated instruction that says the wrong thing is worse than an
English instruction. So every rendition is **`verified: false` until a speaker
reviews it**, and that flag is enforced, not decorative:

| Guard | Behaviour |
|---|---|
| `lib.get(name, language="ta", require_verified=True)` | raises `UnverifiedRendition` rather than serving unreviewed text |
| `yazhi-skills show <name> --lang ta` | prints a visible unverified banner on stderr |
| `yazhi-skills coverage` | counts unverified and stale renditions separately |
| `sha_of_skill()` → `source_sha` | a rendition goes **stale** the moment the English skill changes |
| `validate` | rejects a "Tamil" file whose text is not actually Tamil |

Nothing in the library ever presents an unverified rendition as authoritative.

## Translations

```bash
# see what is missing
yazhi-skills coverage

# translate one skill into three languages using a local model
yazhi-skills localize --skill tamil-aksharas --lang ta --lang hi --lang kn \
  --translator qwen3:8b --base-url http://127.0.0.1:11434/v1

# dry run: structure only, no model, no writes
yazhi-skills localize --skill tamil-aksharas --lang ta --translator dry-run
```

Translation is **structure-preserving**: headings, tables, numbered steps and
code fences are kept intact, and inline code plus skill-name references
(`` `tamil-aksharas` ``, `` `data-testid` ``) are protected from translation —
models happily "translate" identifiers into things that no longer resolve.

A `translation-manifest.json` records every run: generator, timestamp,
per-skill status. It is the audit trail for "who produced this text, and when".

## Rendition file layout

```
skills/tamil/tamil-aksharas/
├── SKILL.md          # English, canonical, two-key frontmatter (unchanged)
└── locales/
    ├── ta.md         # Tamil
    └── hi.md         # Hindi
```

A rendition's frontmatter:

```yaml
---
name: tamil-aksharas
description: <translated description>
language: ta
source: tamil-aksharas
source_sha: 4f2a9c1b7e30     # sha256 of SKILL.md when translated
generator: qwen3:8b
generated_at: 2025-11-05
verified: false               # ← true only after human review
reviewer:                     # ← set with verified: true
---
```

## CLI

| Command | Purpose |
|---|---|
| `yazhi-skills list [--category X] [--language ta]` | list skills and their languages |
| `yazhi-skills show NAME --lang ta` | print a skill (English fallback, with banner) |
| `yazhi-skills search "query"` | rank by name, description and body |
| `yazhi-skills coverage` | verified / unverified / stale / missing per language |
| `yazhi-skills languages` | locale table with coverage % |
| `yazhi-skills localize …` | generate renditions |
| `yazhi-skills validate [--strict]` | full contract check |

Exit codes: `0` ok · `1` validation errors · `2` not found · `3` bad arguments
· `4` translation failed.

## What validation enforces

**Canonical skill** (unchanged from the repo contract): exactly two frontmatter
keys; description starts with "Use when"; body has a table, a numbered workflow,
and an anti-patterns section; 350–850 words (warning).

**Rendition** (new): provenance keys present; the text is really in the target
script (shared-script languages like Hindi/Marathi are exempt from same-script
checks but still catch Latin leakage); table, heading and workflow counts
survive translation; an unverified rendition must record its generator.

The structure check is the one that catches real damage — a translator that
silently drops the table has broken the skill even if every sentence reads well.

## Adding a language

1. Add a `Locale` row to `yazhi_skills/locales.py` (and its script range in
   `validate.py` if it is a new script).
2. Add glossary terms in `translators.py` (dry-run only) — optional.
3. `yazhi-skills localize --lang <code>`.
4. Both `test_twelve_locales_with_english_canonical` and the coverage test will
   need updating; that is deliberate, so a language is never half-added.

## Scope and limits

- **No renditions are shipped yet.** The library builds and validates the
  machinery; the catalogue is still English-only until someone runs `localize`
  and a speaker reviews the output.
- The translator is an adapter, not a quality guarantee. `GlossaryTranslator`
  is a structural stub for tests and dry runs and must never be published.
- Translation quality is not measured here. Pair this with
  `packages/harness` (`yazhi-harness`, `aram-harness`) when you need to know
  whether a model actually *works* in the language, not just whether a doc
  exists in it.
