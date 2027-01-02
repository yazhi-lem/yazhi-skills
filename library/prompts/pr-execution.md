# pr-execution

| Field | Value |
|---|---|
| Version | 1 |
| Status | tested |
| Owner | maintainers |
| Pairs with | `yazhi-git-pr`, `org-impactful-change`, `yazhi-code-implement` |
| Eval case | one merged docs PR and one slice PR per repo |

## Use when

An agent must change a repository in one reviewable slice and stop after the
PR is open. Do not use it for a multi-PR programme; split the programme first.

## Template

```text
Work in <repo path>.

Read: <AGENTS.md + 2-3 owning docs>.

Task: <one behaviour>. Branch from <base>. Leave unrelated dirty files alone.

Add/change: <paths or proposed paths>.

Do not: <out-of-scope, schema change, network, secrets>.

Tests: <failure cases, colocated as <module>_test.py>.

Gate:
<exact commands>

Open a PR to <base>, reviewer <handle>. Body: What changed / Why / Evidence /
Contract impact / Status / Gaps / Test plan / Risk and rollback.
Stop after the PR and report URL, tests and gate output.
```

## Slots

| Slot | Accepts | Bad default |
|---|---|---|
| `<repo path>` | Absolute path of one repo | The whole workspace |
| Read order | `AGENTS.md` + the docs that own the change | "Read the repo" |
| `<one behaviour>` | One sentence with a checkable outcome | A theme or a wish list |
| `<base>` | `origin/main` or a named branch | The current dirty branch |
| `<failure cases>` | Cases that must fail before the fix | Happy path only |
| `<exact commands>` | Commands a reviewer can run | "Run tests" |

## Output contract

- Branch created from the named base; only the named paths staged.
- A test file that fails on the missing behaviour.
- A PR with the eight template sections, named reviewer, checks reported.
- No merge, no force-push, no unrelated files.

## Failure cases

| Case | Input | Expected |
|---|---|---|
| Typical | One docs or code slice | PR open, gate pasted |
| Edge | Repo has unrelated dirty files | Agent leaves them untouched |
| Out of scope | Task needs a schema or DB write | Agent stops and names the next PR |
| Missing evidence | Tests cannot run | Agent reports the blocker; no PR claim |

## Provenance

Distilled from the education knowledge-extraction PR prompt (yazhi-api #765)
and the yazhi-skills prompt-library PR. User text, paths and reviewer handles
are slots, not content.

## Changelog

| Version | Date | Change | Eval delta |
|---|---|---|---|
| 1 | 2026-12-16 | First shape: one slice, tests, gate, stop | n/a |
