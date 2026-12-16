---
name: vazav-handoff
description: Use when the founder (or an agent on their behalf) must hand off today's work to Vazav and the fedrals — what shipped, what is still open, and the next top of mind. Helps you write one detailed, standard handoff note into Yazhi/brain/ instead of a vague status paragraph nobody can act on.
---

A handoff is a daily newsletter, not a diary entry. It reads like a changelog: what changed for whom, measured, in three sections. Whoever opens it must know the outcomes, the review queue, and the one thing to pick up first — without re-reading nine repos. Vazav is the adhan contributor (`vazav-spear/public-claims`); the fedrals are the stream owners in `yazhi-org-status`. One note, written once, linked from the brain every session pulls from. Format follows `skill-authoring`; brain commands follow `brain-operator`.

## The three sections (every day)

| # | Section | Tone | Content |
|---|---|---|---|
| 1 | **Shipped — outcomes** | Changelog: outcome verbs, numbers | What changed and who benefits, per workstream |
| 2 | **In review — needs you** | Review queue, by name | Open PRs with reviewer, triaged Discord queue, fix prompts sent |
| 3 | **Next — top of mind** | One ask, then queue | The single first item with a name, then ordered next work |

Everything else (decisions pending, sources, blockers) is a subsection line, not a new section. Three sections, every day — a fourth section means the newsletter became a report.

## Tone: newsletter, outcome-first

- Lead with the outcome, not the work: "All 11 agents now have test suites (182 passing)" before "we wrote four test files."
- Every claim carries a number, a PR, or a commit — pasted from `gh`/`git` output at write time, never recalled.
- Changelog entries are one line each: `PR #n — outcome for <stream/owner>`.
- No diary verbs ("worked on", "discussed"). Only outcome verbs: shipped, merged, proven, blocked, next.

## Review triage (the Discord queue)

Famentals tag PRs in Discord by PR-link + @mention. A screenshot is not a review list — most of it is already merged. Triage mechanically: extract every PR number, run `gh pr view <n> --json state,title` per PR, keep only OPEN ones, record the rest as one aggregate ("25 of 26 tagged PRs already merged/closed; 1 open"). Paste the triaged numbers, never the raw screenshot.

## Fix prompts (the review output)

A fix request is a prompt the author can paste into their agent verbatim, in five parts: (1) PR + file + line; (2) observed vs expected — failing command and output; (3) smallest fix plus what must not change; (4) acceptance command and expected output; (5) out-of-scope items. Paste it as a PR review comment and quote it in the handoff's "In review" section.

## Workflow

1. **Collect facts, never memory.** `gh pr list --state merged/open --json number,title` per repo; `git log --oneline -10` where you worked. No number, branch, or line — no claim.
2. **Map outcomes to workstreams.** The `yazhi-org-status` table: Domains, Agents, Apps, Tamil, Console, Circle, Swaram/Adhan, Platform. Every stream gets a line, even "no movement today". Keep a running grid so a quiet stream is visible at a glance:

| Workstream | Owner | Today | Next |
|---|---|---|---|
| Agents | @parottaaah | suites shipped | delegation slice |
| Circle | @Deepika1224-tech | role grants proven | credits merge |
| Swaram/Adhan | @ParthibanS2810 | branch backed up | open the PR |
3. **Triage the review queue.** Discord mentions → `gh pr view` states → OPEN subset only, with reviewer or "needs reviewer" per PR.
4. **Write into the brain, not a chat.** `brain capture -t "Newsletter <date> — shipped, in review, next" -b "<three sections>" -f daily --tags handoff,newsletter,vazav --source <repo file>#L1`, then `brain digest`. Budget 500–650 words.
5. **Name the ask.** "Next" opens with one item and one name — e.g. "Vazav: rebase `vazav-spear/public-claims` onto adhan main and open the PR."
6. **Check before sending.** Three sections, every PR numbered, every ask named; `brain check` for orphans.

## Source discipline

PR numbers, branches, hashes from `gh`/`git` at write time. Counts from command output. A quiet workstream says so — never invent progress. Private-repo detail stays in the brain note, never in a public repo or chat.

## Anti-patterns

- **The diary handoff.** "Worked on agents and credits." No numbers, no outcomes — fails the newsletter tone.
- **The untriaged queue.** 26 tagged PRs pasted as "pending review" when 25 merged. Check state first.
- **The vague fix request.** "Fix the failing test" with no file, output, or acceptance command.
- **Three first priorities.** A "Next" section with three first items has none.
- **Chat-only handoff.** Posted in Discord, forgotten. If it is not in `Yazhi/brain/`, tomorrow cannot find it.
