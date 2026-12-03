---
name: security-posture-health-check
description: Use when running a periodic security review of an already-shipped system — a quarterly audit, a pre-funding/compliance due-diligence pass, or picking up ownership of a codebase someone else built. Helps you assess overall security health with a repeatable scorecard instead of an unstructured "looks fine to me" pass that misses slow-accumulating debt.
---

A one-time review (`threat-modeling` at design time, `secure-code-review` per PR) does not catch what accumulates *between* reviews: dependencies quietly unpatched, access grants nobody revoked, logging that stopped firing months ago. A health check is a periodic, scored pass across the whole system — the point is not one critical bug, but whether posture is improving, flat, or decaying.

## Health scorecard

| Dimension | Green | Yellow | Red |
|---|---|---|---|
| Dependency freshness | All deps patched within 30 days of a critical CVE | Some patched within 90 days | Known critical CVEs unpatched 90+ days |
| Access review | Access reviewed quarterly, offboarding revokes same-day | Reviewed annually | No review process; ex-employees/contractors still have access |
| Secrets hygiene | All secrets in a vault, rotated on schedule | Some plaintext env vars, no rotation schedule | Secrets in source control or shared documents |
| Logging & alerting | Auth failures, privilege escalation, and data exports are logged and alerted | Logged but not alerted on | Not logged — an incident would be invisible until reported externally |
| Patch/update cadence | OS, runtime, and framework versions current within one major version | One version behind | Multiple major versions behind or end-of-life |
| Security debt backlog | Findings tracked, triaged, and closed within SLA | Tracked but no SLA, backlog grows | Findings live in old tickets/chat threads, no tracking system |

## Workflow

1. **Score each dimension independently** rather than producing one overall "security score" — a system can be excellent on secrets hygiene and terrible on access review, and averaging those hides the actionable signal.
2. **Pull real data, not impressions**: `npm audit`/`pip-audit` for dependency freshness, the actual IAM list for access review, a grep for hardcoded credentials for secrets — asking the team "is this fine?" reproduces the blind spot that let the issue accumulate.
3. **Check offboarding specifically, not just current access.** Pull the list of people who left or changed roles in the last review period and confirm every one of their access grants was revoked the same day, not "eventually."
4. **Verify alerting fires, don't just check that logging exists.** A system that logs auth failures to a file nobody reads is functionally the same as not logging at all — trigger a test event and confirm a human gets notified.
5. **Track every finding to closure with an SLA by severity** (critical 7 days, high 30, medium 90) — an untracked finding in a chat thread is near-certain never to be fixed.
6. **Compare this scorecard to the last one.** The trend matters more than the absolute score — stuck at "yellow" for three quarters is a process failure even if nothing is on fire.
7. **Set the review cadence to match the system's change rate and risk**: quarterly for actively-developed systems handling sensitive data, semi-annually for stable low-risk internal tools — and put the next review on the calendar before this one ends, since "we'll do it again sometime" reliably means "we won't."
8. **Escalate any red-dimension finding immediately**, don't wait for the report to be finalized — a health check that surfaces a critical unpatched CVE should trigger action that day, not sit in a document until the quarterly readout meeting.

## Anti-patterns

- **Producing one averaged score** — masks a critical red dimension behind green ones and reassures whoever reads only the headline.
- **Reviewing by team self-report instead of pulled data** — "we rotate secrets regularly" is not evidence; the vault timestamps are.
- **Checking that access review happens without verifying offboarding** — a review that never catches an ex-contractor's live API key is not doing its job.
- **Confirming logs exist without confirming alerts fire** — undetected logging is indistinguishable from no logging during an incident.
- **Letting findings sit untracked between cycles** — a check with no follow-through becomes a ritual that documents the same unfixed issues instead of driving them to closure.

See `environment-security-hardening` for the infrastructure checks this scorecard pulls from, `secrets-management` for the rotation practices behind the secrets row, and `incident-response` when a red finding turns out to be an active compromise.
