---
name: language-native-review
description: Use when user-visible copy in any language needs a native-speaker sign-off before merge. Helps you record the reviewer, the exact strings, and the date so machine-fluent text cannot pass as reviewed.
---

Machine-fluent text is the common care failure. A model can be grammatical and still sound translated. This skill is the sign-off procedure for every locale. Tamil sign-off detail stays in `tamil-review`. Layout, fonts, and expansion stay in `indic-localization`. Natural Tamil prose stays in `tamil-content-writing`.

A pass in one language does not cover another. Unsigned copy stays a draft and does not ship.

## Sign-off record

| Field | What to write |
|---|---|
| Locale | BCP 47 tag, one row per locale |
| Surface | Screen, error, notification, or doc |
| String ids | The exact ids or the quoted strings |
| Reviewer | A native speaker's name |
| Date | Calendar date |
| Result | Pass, or the rewrite that is still open |

The author does not sign their own strings unless a second native speaker also signs.

## Workflow

1. **List every user-visible string.** Include errors, empty states, notifications, and alt text. A string hidden behind a flag is still in scope if the flag can turn on.
2. **Assign one native reviewer per locale.** "The team speaks it" is not a name. Record the person.
3. **Review meaning, not just spelling.** Check register, word order copied from another language, plurals, and whether a short widget still fits after the translation grows. Use `indic-localization` for the layout numbers.
4. **Compare locales as a batch.** Hook, action, and specificity should match. Do not let one locale invent a claim the source never made.
5. **Write the record before merge.** Name, locale, date, and string ids. "Looks fine" is not a sign-off.
6. **Block on any unsigned locale.** Shipping the others first is allowed only when the unsigned locale is behind a flag that defaults off, and the flag owner is named.
7. **Hand the rows to `yazhi-review`.** The language axis passes only when every in-scope locale has a row. Tamil rows also need `tamil-review`.

## Anti-patterns

- **Treating a translator's accuracy pass as native review.** Accurate and natural are different bars.
- **One reviewer signing every language they can read.** Reading is not native sign-off.
- **Reviewing a screenshot and missing the error strings.** Errors are what users see when the product fails.
- **Publishing unsigned copy as final.** Mark it draft until the row exists.
- **Reusing last release's sign-off for edited strings.** A changed string is unsigned again.

Map to `tamil-review` (Tamil instance), `indic-localization` (layout), `indic-multilingual-content` (batch copy), `reviewer-matrix` (who signs), `org-ethos` (care gate).
