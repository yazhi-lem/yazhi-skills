---
name: vazav-handoff
description: Use when the founder (or an agent on their behalf) must hand off today's work to Vazav and the fedrals — what shipped, what is still open, and the next top of mind. Helps you write one detailed, standard handoff note into Yazhi/brain/ instead of a vague status paragraph nobody can act on.
---

A handoff is a work instruction, not a diary entry. Whoever reads it in the morning must know exactly what landed, what is still open, and which single thing to pick up first — without re-reading nine repos. Vazav is the adhan contributor (branch `vazav-spear/public-claims`); the fedrals are the stream owners in `yazhi-org-status`. One note, written once, linked from the brain every session pulls from. The note format itself follows the contribution contract in `skill-authoring`, and the brain commands are the ones `brain-operator` documents.

## The standard format

Every handoff carries these six sections, in this order, dated and sourced:

| Section | Content | Rule |
|---|---|---|
| Today — shipped | Merged PRs with numbers, one line each | A number or it did not happen |
| Today — opened | Open PRs with reviewer sent or "needs reviewer" | Never leave a PR ownerless |
| Progress by workstream | One row per `yazhi-org-status` stream | 8 streams, no skipping |
| Next top of mind | Ordered list, first item is the ask | One first item, not three |
| Decisions pending | Named decider + PR/issue | "Owner call" is not a decider |
| Handoff ask | Who picks what next | A name per item, not "someone" |

## Workflow

1. **Collect facts, never memory.** `gh pr list --state merged --json number,title` and `--state open` for today; `git log --oneline -10` per repo you touched. If a claim has no number, a branch, or a file line, it does not go in.
2. **Map work to workstreams.** Use the `yazhi-org-status` table: Domains, Agents, Apps, Tamil, Console, Circle, Swaram/Adhan, Platform. Every stream gets a row, even "no PRs today" — silence is a status too.
3. **Write the note into the brain, not a chat.** One atomic note per handoff:
   `brain capture -t "Handoff 2026-12-16 — today, progress, next" -b "<the six sections>" -f daily --tags handoff,vazav --source <repo file>#L1`, then `brain digest` folds it into `daily/<date>-daily.md`. Link it to the workstream notes with `brain link`. Budget the note at 600-700 words: under 350 reads as a stub, over 850 will not be read whole.
4. **Keep sources attached.** Every brain note carries a `source:` line (file + line range). The brain note is a pointer; the repo file is the fact. A handoff without sources is a rumor.
5. **Name the ask.** The "Next top of mind" section opens with one item and one name — e.g. "Vazav: rebase `vazav-spear/public-claims` onto adhan main and open the PR." The fedrals get the same treatment per stream.
6. **Check the standard before sending.** Six sections present, every PR numbered, every decision has a decider, every ask has a name. Run `brain check` — orphans and broken links mean the handoff will not be found tomorrow.

## Source discipline

- PR numbers, branch names, and commit hashes are copied from `gh`/`git` output at write time — never recalled.
- Counts (PRs merged today, tests passing) come from the command output, pasted as numbers.
- A workstream with no activity says so explicitly; do not invent progress to fill the row.
- Private-repo detail (`yazhi-api` is private) stays in the brain note; never paste its code into a public repo, issue, or chat.

## Anti-patterns

- **The diary handoff.** "Today we worked on agents and credits." No numbers, no owners, no next step — the reader re-derives everything. Fails the format table.
- **Memory-sourced claims.** PR numbers recalled from the session transcript instead of `gh pr list`. One wrong number and the whole note is untrustworthy.
- **Three first priorities.** A "Next top of mind" with three first items has none. One ask, one name; the rest is a queue.
- **Chat-only handoff.** Posted in Discord and forgotten. If it is not in `Yazhi/brain/`, tomorrow's session cannot find it — `brain digest` is the publish step.
- **Source-free notes.** A brain capture without `--source` is a pointer to nothing. The brain refuses to be an oracle; the handoff must point at files.
