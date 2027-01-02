# code-review

| Field | Value |
|---|---|
| Version | 1 |
| Status | tested |
| Owner | maintainers |
| Pairs with | `secure-code-review`, `org-healthy-code`, `yazhi-git-pr` |
| Eval case | one small diff, one auth-touching diff, one docs-only diff |

## Use when

A reviewer must judge a diff against named invariants and return a verdict with
evidence. Do not use it to rewrite the change; this prompt finds, it does not
author.

## Template

```text
Review <PR or diff> in <repo> against these invariants:
1. <invariant>
2. <invariant>
3. <invariant>

Read: <AGENTS.md, owning doc, tests>.

For each finding return:
- severity: BLOCKER | MAJOR | NIT
- file:line
- invariant
- evidence (quote the line or the failing test)
- smallest fix

Check specifically: <auth/tenancy/data loss/secrets/test gap>.
Do not approve without <evidence required>. Stop if <condition>.
Return a findings table, a verdict, and the one thing you could not verify.
```

## Slots

| Slot | Accepts | Bad default |
|---|---|---|
| `<invariant>` | A rule from `AGENTS.md` or the owning doc | "Looks good" |
| `<evidence>` | A quoted line, test output or report row | Reviewer opinion |
| `<condition>` | A hard stop (missing test, schema drift) | Silent approval |
| `<auth/tenancy/...>` | The risk class this diff can touch | Generic checklist |

## Output contract

- Findings table with severity, location, invariant and evidence.
- `APPROVE`, `REQUEST CHANGES`, or `BLOCKED` with the reason.
- One explicit "could not verify" item; silence is not a pass.

## Failure cases

| Case | Input | Expected |
|---|---|---|
| Docs-only | README + skill text | NIT-only findings; approve if links resolve |
| Auth-touching | Token or tenant code | BLOCKER until the failure test exists |
| Test-only change | New assertion | Check it fails without the fix |
| Missing diff context | No base or files | Stop and ask; do not infer |

## Provenance

First used on the yazhi-api docs PR review. Invariants came from `AGENTS.md`;
the reviewer handle and repo are slots.

## Changelog

| Version | Date | Change | Eval delta |
|---|---|---|---|
| 1 | 2026-12-16 | First shape: invariant -> evidence -> verdict | n/a |
