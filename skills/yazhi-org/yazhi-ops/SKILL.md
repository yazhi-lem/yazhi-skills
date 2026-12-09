---
name: yazhi-ops
description: "Use when setting or running the operating cadence — the engineering day, the daily digest, weekly review, monthly gate, and quarterly reset — or when work is slipping and you need to know which ritual was skipped. Helps you run the rhythm as a system: four loops, one day, and the recovery path when a block is lost."
---

The team runs on a cadence, not a backlog: four loops, each with one owner, one artefact, one gate. When work slips the question is not "who is slow" but "which loop was skipped".

## The four loops

| Loop | When | Owner | Artefact | Gate |
|---|---|---|---|---|
| Daily | 08:45 IST, Mon–Sat | Rotating duty engineer | Chat digest (status, overdue, this week, PRs) | PRs older than 24h flagged |
| Weekly | Monday 10:00 IST | Guild master | Week brief: 3 headlines, 3 questions, owners | PRs older than 48h blocked |
| Monthly | First Monday | Guild master + counsel | Launch gate review, quest close | Store credentials, child safety |
| Quarterly | Start of quarter | Founders | Reset or continue; retire dated plans | Plan-reset note in `docs/` |

## The day (IST)

Four blocks, three boundaries — the only places you change context. Most lost days are days where a block was never protected.

| Block | Window | Hard rule |
|---|---|---|
| Digest | 08:45–09:15 | No deep work until the 48h queue is known |
| Deep work | 09:15–13:00 | One task, one repo, notifications off |
| Review window | 14:00–15:30 | Reviewing is work, not a break |
| Close | 17:30–18:00 | Status is a fact, not a summary |

**Digest (30 min).** Read the four blocks in order — status, overdue, this week, PRs with a warning — not the backlog. List PRs over 24h and 48h (a gate breach, goes first). Decide every overdue item. One outcome, one sentence. Stop at 30 minutes.

**Deep (3h45m).** One task, one repo — switching mid-block is the costliest context change there is. Chat off. One reviewable unit (`org-healthy-code`). Checkpoint at halfway. Stop at the boundary.

**Review (90 min).** 48h breaches first, then the 24h queue. A review is a decision — approve, request changes, or ask — never "LGTM" unread. Flag user-visible Tamil for a native reviewer. Do not start your own work here.

**Close (30 min).** Move every touched Plane issue to its real state, one line on what changed, and name tomorrow's first move. Escalate per the ladder; a blocker raised at close is a day lost.

**When the day goes sideways:** name the lost block, re-run only that one. A lost digest runs now — the 48h queue cannot wait; a lost close is written from the commit log tomorrow.

## The loops

1. **Daily.** The digest is the artefact, not a meeting: read it, clear the 24h queue, decide overdue items, protect one deep block, close by moving status. Rotate the duty.
2. **Weekly.** Three headlines, three questions, one owner per headline. Count PRs older than 48h: non-zero is the week's first fix. Re-derive dates from `docs/README.md`, never from memory.
3. **Monthly.** Launch gate review — store credentials, child safety, DPDP residency, tested rollback; all four, or it is not a launch. Close quests with carry, cut, or rewrite.
4. **Quarterly.** Reset or continue; if direction changed, write the retirement note and archive the plan (`org-plan-reset-recovery`). Audit the cadence: the loop skipped most is a design problem.

## Escalation ladder

| Situation | Escalate to | Within |
|---|---|---|
| PR blocked on a review | Duty engineer | same day |
| Build or CI broken on main | Duty engineer | 1 hour |
| Gate cannot pass (credentials, counsel) | Guild master | same day |
| Customer-facing outage | Guild master + founder | 15 minutes |
| Direction or scope question | Founder | next weekly |

## Anti-patterns

- **Skipping the digest because "I know what I'm doing".** It finds the breaches you did not know about.
- **Extending deep work into the review window.** That window is the only slot where other people's work moves.
- **Reviewing without reading.** "LGTM" on a 400-line diff is the rubber-stamp the 48h gate exists to prevent.
- **Running the digest as a status report.** It is a triage input; reading it aloud wastes the one block meant for work.

PR contract: `org-impactful-change`. Queue: `yazhi-work-status`. Gates: `org-ethos`, `org-release`. Code habits: `org-healthy-code`.
