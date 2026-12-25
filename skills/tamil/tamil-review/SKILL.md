---
name: tamil-review
description: Use when Tamil user-visible copy, UI strings, or agent replies need a native sign-off before merge. Helps you catch calque, wrong register, broken shaping, and an unsigned purity claim. Tamil in this skill is a draft until a native speaker signs it.
---

Tamil that follows English word order can be grammatical and still fail a native reader. This skill is the Tamil sign-off. `language-native-review` owns the record shape for every locale. `tamil-content-writing` owns how to draft. `tamil-localization` owns fonts and layout. `tamil-purity-scoring` owns the metric. An agent may flag a line. Only a native speaker signs.

Until that signature exists, mark the Tamil draft. Do not publish it as final.

## What the native pass checks

| Check | Fail |
|---|---|
| Word order | English sentence wearing Tamil words |
| Register | Court Tamil in a child's screen, or slang in a legal answer |
| Shaping | Split grapheme, stray pulli, or letter-spacing on Tamil |
| Terms | A coined word that `tamil-technical-terms` does not list and the reviewer did not accept |
| Purity | A "pure Tamil" claim with no `tamil-purity-scoring` run, or a run the reviewer rejects |
| Grantha | Grantha letters left in when the surface asked for `tamil-tani-tamil` |

## Workflow

1. **Collect the Tamil surfaces.** UI strings, errors, agent replies, and docs. Quote the strings. A screenshot alone hides combining marks.
2. **Name the native reviewer.** The author is not enough. A history or lexicon agent may comment. The signer column stays human. See `reviewer-matrix`.
3. **Read for calque first.** If the line only makes sense when you translate it back to English, rewrite it before debating vocabulary. Follow `tamil-content-writing`.
4. **Check the glyphs.** No letter-spacing. Process clusters with `tamil-text-processing`. Fonts and dates follow `tamil-localization`.
5. **Check register and terms.** One decision per term via `tamil-tani-tamil` or `tamil-technical-terms`. Do not invent a proverb to sound native.
6. **Record the sign-off.** Reviewer name, date, and string ids, in the `language-native-review` table. A purity number without that row is not a pass.
7. **Block merge while any row is open.** Deadline is not a waiver. Hand the closed rows to `yazhi-review`.

## Anti-patterns

- **Skipping review because the text translated cleanly.** Clean translation is the failure mode this skill exists to catch.
- **An agent signing the Tamil.** Draft flags are welcome. The signature is a native speaker.
- **Letter-spacing or a Latin font on Tamil.** It splits clusters. The line can look reviewed and still render broken.
- **A purity percentage with no reviewer.** The metric overstates vocabulary purity. The human accepts or rejects the claim.
- **Shipping the strings and filing the review as follow-up.** The follow-up is how unsigned Tamil becomes public.

Map to `language-native-review` (the record), `tamil-content-writing`, `tamil-localization`, `tamil-text-processing`, `tamil-purity-scoring`, `yazhi-review`.
