---
name: tamil-transliteration
description: Use when Tamil script must become Latin characters or back — search keys, URL slugs, SMS and voice normalization, or "Tanglish" typing. Helps you choose the Tamil scheme and rank candidates, because reverse mapping is many-to-one and lossy.
---

Transliteration between Tamil (U+0B80–U+0BFF) and Latin is several operations with different goals: a reversible academic scheme (ISO 15919), a phonetic approximation for search, and informal "Tanglish". They disagree, and Latin-to-Tamil is inherently ambiguous — Tamil's consonant and vowel distinctions collapse many Latin spellings onto one word. Lossless reverse mapping needs added context or a dictionary/language model.

## Workflow

1. **Decide direction and reversibility requirement first.** Tamil→Latin for display/search is easy and mostly deterministic. Latin→Tamil (e.g., converting "Tanglish" user input to native script) is ambiguous and needs a ranked-candidate approach, not a single deterministic function.
2. **Pick a scheme matched to the use case**, not the most "correct" one — see table. Mixing schemes within one product (e.g., ISO 15919 in URLs but ad-hoc phonetics in search) causes inconsistent lookups.
3. **For Tamil→Latin (forward), map at the cluster level**, not the code point level — a consonant+vowel-sign cluster like மி must map to one syllable unit (`mi`), not to `m` followed by a separate vowel-sign transliteration that could misorder.
4. **For Latin→Tamil ("Tanglish" input), generate candidate sets, not one answer.** "eppadi" could be எப்படி; "zh" for ழ versus "l" for ள/ழ creates systematic ambiguity — keep a substitution table and rank candidates by frequency/dictionary match.
5. **Normalize before comparing or searching.** Fold vowel length, `zh`/`z`/`l` variants, and aspirated/unaspirated spellings (`th`/`t`, `dh`/`d`) into one canonical key so "தமிழ்" typed as "tamil", "thamil", or "thamizh" resolves to the same record.
6. **Handle mixed script and numerals explicitly.** Tamil digits (U+0BE6–U+0BEF) are rare in modern text — most content uses Western numerals inline ("10 நிமிடம்"). Never assume a string is pure-script; detect and preserve embedded Latin words, brand names, and numbers.
7. **Validate round-trips on real ambiguous words** before shipping reverse transliteration — confirm the common Tanglish spellings of high-frequency words resolve.

## Scheme comparison

| Scheme | Purpose | Example for வணக்கம் | Reversible? |
|---|---|---|---|
| ISO 15919 | Academic/library standard, diacritics encode exact phonemes | vaṇakkam | Yes, near-lossless |
| IAST-style / Madras Lexicon | Linguistic scholarship | vaṇakkam (similar) | Yes |
| Simplified ASCII (search/URL slugs) | No diacritics, ASCII-only | vanakkam | No — loses retroflex vs. dental distinction |
| Tanglish (user-generated) | Fast informal typing | vanakkam / vannakam | No — many spellings per word, ambiguous both ways |

## Glyph → ISO 15919 reference

| Native class | Glyphs | ISO 15919 |
|---|---|---|
| உயிர் vowels (12) | அ ஆ இ ஈ உ ஊ எ ஏ ஐ ஒ ஓ ஔ | a ā i ī u ū e ē ai o ō au |
| வல்லினம் (hard) | க ச ட த ப ற | k c ṭ t p ṟ |
| மெல்லினம் (nasal) | ங ஞ ண ந ம ன | ṅ ñ ṇ n m ṉ |
| இடையினம் (medium) | ய ர ல வ ழ ள | y r l v ḻ ḷ |
| Grantha (loanwords) | ஜ ஶ ஷ ஸ ஹ | j ś ṣ s h |
| ஆய்தம் | ஃ | ḵ |

The simplified schemes collapse three "l"-like and two "n"-like distinctions — ல l vs ள ḷ vs ழ ḻ, and ந n vs ன ṉ (plus ண ṇ) — which is exactly where reverse transliteration loses information. The full grid is in `tamil-aksharas`; vowel-length folding is in `tamil-swaram-vowels`.

## Ambiguity example

"kali" could map to கலி, காலி (long a), or களி (retroflex ள) — a character-by-character reverse map cannot disambiguate. Treat reverse transliteration as a ranking/search problem, not a function.

## Anti-patterns / common failure modes

- **Building a single deterministic Latin→Tamil function** and expecting correct round-trips — the mapping is inherently many-to-one; ship candidate ranking or a lookup dictionary instead.
- **Mapping consonants and vowel signs independently** instead of per cluster — some vowel signs sit visually before the consonant, so independent mapping puts the vowel in the wrong order.
- **Assuming digits in Tamil text are Tamil numerals** — most real content uses Western digits, so "helpfully" converting 10 → ௰ looks wrong to native readers.

See `tamil-text-processing` for cluster-boundary mechanics, `tamil-aksharas` for the inventory behind the mapping tables, and `tamil-localization` for transliterated slugs and labels in UI.
