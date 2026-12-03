---
name: yazhi-daily-rhythm
description: Use when starting an engineering day or when a day has gone sideways and you need the hour-by-hour recovery. Gives the four blocks, three boundaries, and close checks; for weekly/monthly cadence or escalation use yazhi-ops instead.
---

An engineering day has four blocks and three boundaries; the boundaries are the only places you change context. Most lost days are not lazy days — they are days where a block was never protected. This is the day-level companion to `yazhi-ops`.

## The day (IST)

| Block | Window | Hard rule |
|---|---|---|
| Digest | 08:45–09:15 | No deep work until the 48h queue is known |
| Deep work | 09:15–13:00 | No chat, no "quick" review |
| Review window | 14:00–15:30 | Reviewing is work, not a break |
| Close | 17:30–18:00 | Status is a fact, not a summary |

## The digest block (30 minutes)

1. **Read the four digest blocks in order** — status, overdue, what lands this week, PRs with a warning. Not the full backlog.
2. **List PRs older than 24h and 48h.** The 24h list is today's queue; the 48h list is a gate breach and goes first.
3. **Check your overdue items and move the date or do the work.** A passed due date without a decision is the one status always wrong.
4. **Write one outcome** — one sentence. "Finish the tokenizer eval" is an outcome; "work on the model repo" is not.
5. **Stop at 30 minutes.** Longer means you are reading the backlog.

## The deep block (3h45m)

1. **Pick one task and open one repo.** Switching repos mid-block is the most expensive context change there is.
2. **Turn off chat and the digest.** The 48h gate is already known; a second check mid-block is procrastination.
3. **Work in one PR's worth** — a 400-line diff is the target (`org-healthy-code`).
4. **Leave a checkpoint at halfway** — a commit, a note, or a failing test.
5. **Stop at the boundary, even mid-task.** Carrying over silently is how the close loses its meaning.

## The review window (90 minutes)

1. **Review the 48h breaches first**, then the 24h queue. A review is a decision: approve, request changes, or ask — never "LGTM" without reading the diff.
2. **Check the Tamil strings.** Any user-visible Tamil needs a native reviewer; flag it rather than trusting the author.
3. **Check the body against the contract** — what changed, evidence, gaps, contract impact (`org-impactful-change`).
4. **Leave one actionable comment per review.** "Looks good" teaches nothing; "this changes the error contract, update the doc" is a review.
5. **Do not start your own work here.** A review that becomes a code change is a context switch with no boundary.

## The close block (30 minutes)

1. **Move every touched Plane issue to its real state** — in progress, blocked, done, not "still in progress" because the day ended.
2. **Write one line on what changed** in the issue or PR; tomorrow's digest reads it.
3. **Set tomorrow's first move** — the exact task and repo, so the digest starts with a decision made.
4. **Flag escalations** via the ladder in `yazhi-ops`; a blocker raised at close is a day lost, at the review window a day saved.
5. **Stop.** The close is 30 minutes, not an extra work block.

## Recovery when the day goes sideways

1. **Name the lost block** — digest, deep, review, or close. A day without a close is a day without a tomorrow.
2. **Re-run only that block** at the next slot; do not replay the day.
3. **Lost the digest?** Run it now — the 48h queue cannot wait.
4. **Lost the deep block?** Protect the next one and shrink the outcome to one reviewable unit.
5. **Lost the close?** Spend five minutes tomorrow writing it from the commit log.

## Anti-patterns

- **Skipping the digest because "I know what I'm doing".** It finds the 48h breaches you did not know about.
- **Reviewing without reading.** "LGTM" on a 400-line diff is the rubber-stamp the 48h gate exists to prevent.
- **Closing with a status that is not true.** "In progress" on a task you did not touch makes the next digest useless.

For the weekly and monthly loops see `yazhi-ops`; for the cross-repo queue `yazhi-work-status`; for the change contract `org-impactful-change`; for code habits `org-healthy-code`; for gates `org-ethos`.
