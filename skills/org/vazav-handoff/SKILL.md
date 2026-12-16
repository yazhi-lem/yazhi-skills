---
name: vazav-handoff
description: Use when the founder (or an agent on their behalf) must hand off today's work to Vazav and the fedrals — what shipped, what is still open, and the next top of mind. Helps you write one detailed, standard handoff note into Yazhi/brain/ instead of a vague status paragraph nobody can act on.
---

A handoff is a work instruction, not a diary entry. Whoever reads it in the morning must know exactly what landed, what is still open, and which single thing to pick up first — without re-reading nine repos. Vazav is the adhan contributor (branch `vazav-spear/public-claims`); the fedrals are the stream owners in `yazhi-org-status`. One note, written once, linked from the brain every session pulls from. Format follows `skill-authoring`; brain commands follow `brain-operator`.

## The standard format

Eight sections, in this order, dated and sourced:

| Section | Content | Rule |
|---|---|---|
| Today — shipped | Merged PRs with numbers, one line each | A number or it did not happen |
| Today — opened | Open PRs with reviewer sent or "needs reviewer" | Never leave a PR ownerless |
| Review queue | Discord/mention triage, states checked live | Merged/closed leave the queue; only OPEN stays |
| Progress by workstream | One row per `yazhi-org-status` stream | 8 streams, no skipping |
| Next top of mind | Ordered list, first item is the ask | One first item, not three |
| Decisions pending | Named decider + PR/issue | "Owner call" is not a decider |
| Fix prompts sent | Each fix request, verbatim | A fix without acceptance is a wish |
| Handoff ask | Who picks what next | A name per item, not "someone" |

## Review triage (the Discord queue)

Famentals tag PRs in Discord by PR-link + @mention. A screenshot of that queue is not a review list — most of it is already merged. Triage mechanically: extract every PR number, run `gh pr view <n> --json state,title` per PR, keep only OPEN ones for reviewer/fix-prompt/handoff lines, and record the rest as one aggregate ("25 of 26 tagged PRs already merged/closed; 1 open"). Never paste the raw screenshot into the brain note — paste the triaged numbers.

## Fix prompts (the review output)

A fix request is a prompt the author can paste into their agent verbatim. Every fix prompt carries: (1) PR + file + line; (2) observed vs expected — failing command and output against the gate that should pass; (3) the smallest fix, one behaviour, plus what must not change; (4) acceptance — the proving command and expected output; (5) out-of-scope items. Example:

```
PR #778, credits_metering.py:40.
Observed: pytest credits_metering_test.py -q -> 2 failed (tier 4 accepted).
Expected: tier outside 1-3 raises InvalidUsageError.
Fix: validate tier in tier_margin(); do not change the 1.30 multiplier.
Accept: pytest credits_metering_test.py -q -> 5 passed. Out of scope: Postgres.
```

Paste the prompt as a PR review comment and into the handoff's "Fix prompts sent" section, so the fix survives the session that wrote it.

## Workflow

1. **Collect facts, never memory.** `gh pr list --state merged/open --json number,title` for today; `git log --oneline -10` per repo touched. No number, branch, or file line — no claim.
2. **Map work to workstreams.** The `yazhi-org-status` table: Domains, Agents, Apps, Tamil, Console, Circle, Swaram/Adhan, Platform. Every stream gets a row, even "no PRs today".
3. **Write into the brain, not a chat.** `brain capture -t "Handoff <date> — today, progress, next" -b "<eight sections>" -f daily --tags handoff,vazav --source <repo file>#L1`, then `brain digest` folds it into `daily/<date>-daily.md`. Budget 600–700 words.
4. **Keep sources attached.** Every note carries `source:` (file + line range). The brain note is a pointer; the repo file is the fact.
5. **Name the ask.** "Next top of mind" opens with one item and one name — e.g. "Vazav: rebase `vazav-spear/public-claims` onto adhan main and open the PR."
6. **Check before sending.** Eight sections, every PR numbered, every decision has a decider, every ask has a name; `brain check` for orphans.

## Source discipline

PR numbers, branches, and hashes come from `gh`/`git` output at write time, never recall. Counts come from command output, pasted as numbers. A quiet workstream says so — never invent progress. Private-repo detail (`yazhi-api`) stays in the brain note, never in a public repo or chat.

## Anti-patterns

- **The diary handoff.** "Worked on agents and credits." No numbers, no owners — the reader re-derives everything.
- **The untriaged queue.** 26 Discord-tagged PRs pasted as "pending review" when 25 merged. Check state first.
- **The vague fix request.** "Fix the failing test" with no file, no output, no acceptance command.
- **Three first priorities.** A "Next top of mind" with three first items has none.
- **Chat-only handoff.** Posted in Discord, forgotten. If it is not in `Yazhi/brain/`, tomorrow cannot find it.
