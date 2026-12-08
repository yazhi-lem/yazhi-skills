---
name: yazhi-pr-comment
description: Use when a review verdict has to become a comment on a pull request — after `yazhi-review` has run, or when a stack of PRs is waiting and you need to know what a green board is not proving. Helps you check the gates CI silently skips and publish one short Tanglish comment the author can act on, instead of an essay nobody finishes.
---

The comment is the only artifact a review leaves behind: one decision, one next action, in the register the team speaks.

## What a green board is not proving

| Check | Why CI misses it |
|---|---|
| Did the gate run on **this** PR? | Workflows commonly trigger only on pull requests to the default branch, so a stacked PR on a feature branch gets zero check runs. Read the check runs for the head SHA. |
| Is the new test wired into a command **and** that command into CI? | A new manifest entry runs nothing on its own; repos carry test commands no workflow calls. |
| Do the normalisers fail closed? | An empty list for a broken upstream reads as "nothing here" instead of "upstream broke". A missing nested block throwing a bad-gateway error is the correct shape. |
| Does anything secret reach a cookie? | An HMAC-signed base64 value is integrity, not confidentiality: a token readable through devtools and XSS. Seal it, or store an opaque id. |
| Is user input mapped to a 5xx? | Decoding an already-decoded route param throws, and a generic error mapper calls that a 502. Malformed input is 400. |
| Is Tamil cut by grapheme? | `Intl.Segmenter("ta", { granularity: "grapheme" })` only. A preview that trusts upstream text has already cut by code unit. |

## Workflow

1. **List the PRs before reading a diff**, and record each base ref. A base that is not the default branch is a stack, and a stack changes what green means.
2. **Fetch the real gate state per head SHA.** A missing build check is a finding; a preview deploy proves only that something built.
3. **Read the diff, then the file it lives in** — the file shows whether the change matches the shape already there.
4. **Read the test's negative case.** One proving key material cannot leak beats another happy path.
5. **Map each user-reachable path to a status.** 400 bad input, 401 no session, 403 wrong role, 404 unknown, 502 upstream broke, 503 not configured.
6. **Request the reviewer the rotation names** — domain owner minus the author, fewest open requests first — plus a named human on auth, secrets, CI, deploy, migrations, or any diff of 300 lines.
7. **Write one comment, not five.** Numbered findings, each naming a file and a fix.
8. **Post it with `gh pr comment <n> -R <org>/<repo> --body-file <path>`.**
9. **Never approve, never merge, never push to someone else's branch.**

## Required comment tags

| Tag | Use | Merge |
|---|---|---|
| **BLOCK** | Auth bypass, injection, data loss, a green test that fails, a missing migration, a secret. | Blocks |
| **JUSTIFICATION** | Required after every **BLOCK**: impact, evidence (file:line, test, request), why it is unsafe. | — |
| **SUGGESTION** | Optional improvement; the code is correct without it. | Non-blocking |
| **NIT** | Cosmetic or naming preference. | Non-blocking |
| **QUESTION** | Cannot decide until the author explains; re-tag **BLOCK** if the answer reveals a defect. | Non-blocking |
| **PRAISE** | Something done well. | Non-blocking |
| **FOLLOW-UP** | Work outside this PR; link the issue. | Non-blocking |

BLOCKs first; one issue per comment; JUSTIFICATION carries evidence. An
`APPROVED` plus "blocked by" is contradictory — request changes if any BLOCK
exists.

## The comment shape

Ten lines of substance, maximum.

```
**PRAISE** — <one specific thing that is good>

**BLOCK** — <the finding>
**JUSTIFICATION** — <why it bites: evidence, file:line, test, request shape>
**FIX** — <the smallest change that clears it>

**NIT** — <cosmetic preference>
**FOLLOW-UP** — <out-of-scope item> (<issue link>)

Verdict: <merge / fix then merge / needs a follow-up>.
```

| Rule | Do | Not |
|---|---|---|
| Address | `da` for a peer, `nga` for anyone you use respect with, and the verb agrees: `pannu`, `sollu`, `paaru` | Mixing `da` with `pannunga` |
| Length | Three to five findings, one clause each | A forty-line essay on one PR |
| Verdict | Say merge or do not, in one line | Leaving the author to guess |
| Technical nouns | Keep them English: 401, grapheme, fail closed | Coining a Tamil word for HMAC |
| Emoji | None, per the brand voice reference | A flower after every sentence |

## Anti-patterns

- **Trusting the green preview deploy.** It runs whether or not a type check executed, and on a stack it is the only check.
- **Praising first, burying the blocker in paragraph four.** A finding the author has to hunt for is a finding that ships.
- **Reviewing the PR the title describes.** The title says layout tokens while the diff adds a normaliser.
- **Filing every nit as a request.** Split blocking from follow-up, or the author cannot tell what blocks merge.
- **Switching to formal English because Tanglish feels informal.** Simple Tanglish around English technical nouns is the house style.

Route the verdict to `yazhi-review`; security findings to `secure-code-review` or `pr-loophole-review`; credentials to `secrets-management`.
