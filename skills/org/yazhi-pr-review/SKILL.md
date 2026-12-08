---
name: yazhi-pr-review
description: Use when reviewing a pull request in any yazhi-lem repository, or when writing the comment that goes on one. Helps you catch what CI silently skips — a stacked branch that never ran the gate, a test no job calls, a key in a signed-but-unencrypted cookie, user input mapped to a 502 — and leave one short Tanglish comment the author can act on.
---

Yazhi PRs rotate through a review pool, and no agent merges. The comment is the deliverable: it carries the finding, names the fix, and still reads like a brother wrote it. Most misses below are invisible to `gh pr checks`.

## What to check that CI will not

| Check | Why it bites here |
|---|---|
| Did the gate run on *this* PR? | `yazhi-dev` triggers on `pull_request: branches: [main]`. A stacked PR on another feature branch gets **zero** check runs; 400 lines of TypeScript can reach review never type-checked. Read check-runs. |
| Is the new test wired into a script **and** that script into CI? | Repos carry `npm run test:*` scripts no workflow calls. A `test:console` entry in `package.json` proves nothing. |
| Do normalisers fail closed? | `{ domains: [] }` for a broken upstream says "nothing here" instead of "upstream broke". A missing nested block throwing 502 is the right shape. |
| Does anything secret reach `Set-Cookie`? | HMAC-signed base64 is integrity, not confidentiality. A key or admin token in a cookie is readable via devtools, XSS, browser sync. Seal it, or store an opaque id. |
| Is user input mapped to a 5xx? | `decodeURIComponent` on already-decoded params throws `URIError`, and a generic mapper turns that into **502 internal**. Malformed input is 400. |
| Does the doc sentence match the code? | "Public and secret-free" beside a response carrying `memoryUsedMb`; "cut by grapheme" beside a preview that trusts upstream text. |
| Tamil cut by grapheme, never by code unit | `Intl.Segmenter("ta", { granularity: "grapheme" })`. Check the test uses a கு / கா cluster. |
| No `any` at a boundary, no raw hex in a component | Violates the repo's `AGENTS.md` rules 1 and 3. |
| Both languages, or the string fails review | Local language first, English second. No Tamil counterpart is a blocker. |

## Workflow

1. **List the PRs first.** `gh search prs --author <login> --owner yazhi-lem --state open`, and record each `base.ref`; a non-`main` base is a stack, and stacks change what "green" means.
2. **Fetch the real gate state** per head SHA: `gh api repos/yazhi-lem/<repo>/commits/<sha>/check-runs --jq '.check_runs[].name'`.
3. **Read the diff, then the file it lives in** — the file shows whether the change matches the existing shape (contract leaf, `import "server-only"`, pure normaliser).
4. **Read the test's negative case.** One proving key material cannot leak beats another happy path.
5. **Map every user-reachable path to a status.** 400 bad input, 401 no session, 403 wrong role, 404 unknown, 502 upstream broke, 503 not configured.
6. **Run the repo's gate locally** when runnable here: `npm run test:console`, `pytest tests/`, `python3 scripts/validate_skills.py`. No `cargo` on `yazhi-one`, so `illakiya` gets read, not run.
7. **Request the reviewer the rotation names** — domain owner from `review_pool` minus the author, fewest open requests first. `valav-lem` on auth, secrets, CI, deploy, migrations, the private API, or ≥300 lines; `vizi-lem` for design sign-off on UI.
8. **Write one comment, not five** — numbered findings, each naming a file and a fix. Post with `gh pr comment <n> -R yazhi-lem/<repo> --body-file /tmp/c<n>.md`.
9. **Never approve, never merge, never push to someone's branch.** An agent's review is a comment with a verdict line.

## Writing the comment — Tanglish, brother touch

Ten lines of substance, maximum.

```
<one line of real praise, naming the specific thing that is good>

Points:
1. <finding> — <why it bites> — <the fix>
2. ...

Verdict: <merge / fix then merge / needs a follow-up issue>. <praise again>.
```

| Rule | Do | Not |
|---|---|---|
| Address form | `da` for a peer, `nga` for anyone you would use respect with — and the verb agrees: `pannu`, `sollu`, `paaru` | Mixing `da` with `pannunga` |
| Length | 3-5 findings, one clause each, warm and first person | A 40-line essay on one PR |
| Emoji | None — `brand-voice-reference.md` bans them; the warmth is in the words | A flower after every sentence |
| Verdict | Say merge or don't, in one line | Leaving the author to guess |
| Technical nouns | Keep them English: `Set-Cookie`, `fail closed`, `401`, `grapheme` | Forcing a Tamil coinage for `HMAC` |

## Anti-patterns

- **Trusting the green Vercel check.** It deploys a preview whether or not a type check ran; on a stack it is the *only* check, so the board looks healthier the deeper you go.
- **Praising first, burying the blocker.** A finding the author must hunt for is a finding that ships.
- **Reviewing the PR the author says they wrote.** The title reads "layout tokens" while the diff adds a normaliser.
- **Filing every nit as a request.** Split blocking from follow-up, or the author cannot tell what merge depends on.
- **Switching to formal English because Tanglish feels informal.** Simple Tanglish around English technical nouns is the house register.

Pair with `pr-loophole-review` when the diff touches a control, `secure-code-review` for the vulnerability sweep, and `skill-authoring` when the thing under review is a `SKILL.md`.
