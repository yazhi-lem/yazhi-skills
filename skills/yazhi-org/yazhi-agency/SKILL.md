---
name: yazhi-agency
description: Use when delegating a task to one or more specialist agents or roles, or when a request spans several domains and needs routing. Helps you pick the right owner, sequence the handoffs, and avoid dispatching a read-only auditor to patch code.
---

A roster is not an org. Eighteen roles produce nothing until work is routed to one of them with a clear owner, a bounded task, and a definition of done. This skill is the routing layer: it decides *who* acts, in *what order*, and what the handoff must contain so the next agent does not re-derive the context.

## The roster

| Role | Agent | Use when | Writes? |
|---|---|---|---|
| Coordinator | `vajra` | The task is vague, architectural, or spans roles | no |
| Coder Lead | `thozhar` | Code quality, dispatch, and final code review | yes |
| Pair Programmer | `minnal` | Fast local slice, component edit, test update | yes |
| Deep Worker | `nilavu` | Multi-file refactor, migration, recovery | yes |
| Parallel Runner | `thendral` | Independent batch, isolated branch, PR evidence | yes |
| Data | `arivu` | Corpus, ETL, schemas, dataset cleaning | yes |
| Operations | `uyir` | Services, units, logs, backups, mesh | yes |
| Security | `karuppu` | Secrets, permissions, CVEs, PR loopholes | no |
| Business | `kanaku` | Market, pricing, positioning, pitch docs | docs only |
| Design Lead | `oviya` | UI, tokens, typography, accessibility, design review | yes |
| Docs/Ops | `anbu` | Roster, briefs, onboarding, doc drift | docs only |
| Local/Offline | `agam` | Offline personal tooling, local vaults | yes |
| Tamil History Bench | `muthu`, `kalvettu`, `solai`, `then`, `olai`, `nigandu` | Tamil literature, epigraphy, grammar, Bhakti, manuscripts, lexicography | docs only |

## Routing workflow

1. **Classify the request** into one primary domain. If two domains are equally primary, the task is not ready — split it.
2. **Check the owner.** One role owns the task end to end. Other roles are consulted, not co-owners.
3. **Choose the mode.** Single for one issue, parallel for independent issues, chain when step two needs step one's output.
4. **Write the task** with the target path, the constraint, and the done condition. A task that says "improve auth" is not a task.
5. **Respect the read-only boundary.** Coordinator and Security investigate and report. If the task needs a patch, the chain is Security → Coder Lead.
6. **Verify before closing.** Read the agent's verification command and result, not just its summary.

## Dispatch modes

| Mode | Shape | Use |
|---|---|---|
| single | `{ agent, task }` | one issue, one owner |
| parallel | `{ tasks: [...] }` | independent issues; max 8 tasks, 4 concurrent |
| chain | `{ chain: [...] }` | sequential, `{previous}` carries the output |

## Handoff contract

Every dispatched task states four things: the **goal** in one sentence, the **first file** to read, the **boundary** (what not to touch), and the **done condition** (the command or artifact that proves it). Missing any one of these is why agents return plausible-sounding work that cannot be merged.

## Chain patterns

- **Unknown scope:** Coordinator (plan) → Coder Lead (implement) → Security (review).
- **New surface:** Design Lead (tokens) → Coder Lead (build) → Operations (deploy).
- **Coding bench:** Coder Lead (frame) → Minnal / Nilavu / Thendral by task shape → Coder Lead (review).
- **Data change:** Data (pipeline) → Coder Lead (code) → Operations (storage).
- **Tamil source:** Coordinator (scope) → Tamil history bench (evidence) → Arivu (structure) → Anbu (publish).

## Anti-patterns

- **Dispatching the auditor to patch.** Coordinator and Security have no write tools by design; asking them to fix what they found produces a refusal or, worse, a fabricated diff. Chain to Coder Lead instead.
- **Parallelising dependent work.** Two agents editing the same files race and lose changes. Parallel is for independent issues only; use a chain when step two reads step one.
- **Task without a first file.** The agent burns its context rediscovering the repo. Name the entry point.
- **No done condition.** "Make it better" returns an essay. Name the test, build, or artifact.

For repo-level sequencing, see `org-issue-triage` and `org-cross-repo-change`. For the reliability and security procedures the roles apply, see `agentic-reliability` and `agentic-security`.
