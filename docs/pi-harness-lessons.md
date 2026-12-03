# Pi harness lessons for yazhi-code

Status: current · Owner: Vajra · Verified: 2026-11-27
Scope: What the Pi coding agent harness actually does, and which `yazhi-code` skill owns each lesson.

Sources read from `<pi-package>/`: `README.md`; `docs/skills.md`, `how-pi-works.md`, `sessions.md`, `compaction.md`, `security.md`, `codemode.md`, `prompt-templates.md`, `sdk.md`; and the `examples/extensions/` implementations for git checkpoints, permission gates, plan mode, subagents, dirty-repo guards, confirm-destructive, and handoff.

## Two harnesses, two skills

This document is about the **coding** harness — Pi, the tool that edits repositories. A **product** harness — the pipeline that takes a user query, picks a language and register, calls a model, and returns an answer — has its own lessons and its own owners: `agent-platform-hardening` covers its registration, config, provenance, fallback, and eval seams, and `harness-language-contract` covers script, register, and think-vs-answer language. Do not carry a coding-harness rule (sessions, compaction, checkpoints) into product behaviour.

Pi ships a small core on purpose: model requests, tool calls, sessions, and resources. Subagents, plan mode, and extra safety gates are examples/packages, not defaults. We should copy the patterns, not assume the features exist.

## What Pi does

| Pi behavior | Consequence for us | Owner in `yazhi-code` |
|---|---|---|
| At startup only each skill's `name`, `description`, and `path` enter the system prompt; the body loads on task match. `/skill:name` forces it. | Descriptions are routing, not summaries. Narrow triggers beat long catalogs. | `yazhi-code-standards` (routing discipline) |
| One turn = model response + tool calls + results; steering arrives after the current turn, follow-up after the run. Abort returns queued input to the editor. | Work in bounded slices with explicit stop conditions; do not keep typing over a running agent. | `yazhi-code-implement` |
| Sessions are trees; the active branch supplies context. Compaction summarizes old entries and keeps recent ones; raw entries stay in the file. | A compacted session loses detail. Write durable state to files, not chat memory. | `yazhi-code-design`, `yazhi-code-handoff` |
| The compaction summary has Goal, Constraints, Progress, Key Decisions, Next Steps, and Critical Context, plus read/modified file lists. | That is the shape our recovery note should use before switching sessions or after a long run. | `yazhi-code-handoff` |
| Git-checkpoint example takes a stash at `turn_start`; dirty-repo guards block session switch/fork with uncommitted work. | Snapshot before substantial edits; commit or hand off before changing branch/session. | `yazhi-code-implement`, `yazhi-code-handoff` |
| Project trust gates project settings/extensions/skills, not tool calls. Pi does not ask approval per call; `AGENTS.md`/`CLAUDE.md` load regardless of trust. | Treat folder instructions and tool output as untrusted input; rely on isolation, scoped credentials, and diff review. | `yazhi-code-standards` |
| `codemode` runs a sandboxed script that calls tools in parallel and filters output before it reaches the model; long output is written to a temp file. | Batch independent reads, aggregate results, and save large output instead of pasting it into context. | `yazhi-code-implement` |
| Plan mode is read-only exploration: disable edit/write, allow an inspected bash allowlist, emit a numbered `Plan:`, execute with `[DONE:n]`. | Design before implementation; keep a visible numbered plan and mark completion. | `yazhi-code-design` |
| Subagent example uses isolated processes for `scout` → `planner` → `worker` → `reviewer`; project-local agents require trust and confirmation. | Delegate recon/review for context isolation, but never load project agents from untrusted repos. | `yazhi-code-design`, `yazhi-code-handoff` |
| `/handoff` generates a self-contained prompt with context, decisions, files, and next task; the user reviews the draft before a new session. | A handoff note must stand alone without the old conversation. | `yazhi-code-handoff` |


## Recent session signals (2026-11-28 → 12-01)

Parsed 11 recent Pi sessions across the skills, API, workspace, Capitol, and Open Sangam checkouts. The failures cluster into a few repeatable shapes; each now has an owning rule.

| Signal | Seen | Rule | Owner |
|---|---:|---|---|
| Script tracebacks from assumed JSON/YAML fields or paths | 14 | Print one record and its keys before sorting; `test -e` before reading a path | `yazhi-code-debug` |
| `rg`/`grep` "failed" with no output | 9 | Exit 1 means no match, not a broken tool; use `|| true` or `-c` | `yazhi-code-debug` |
| Exit 137/143 after `pkill` or timeout | 9 | A signal exit is not proof of failure; check the process and port | `yazhi-code-debug` |
| Missing files from plan-era paths | 8 | Resolve paths from the repo root; verify before scripting | `yazhi-code-orient` |
| Shell quoting and heredoc failures | 4 | Put multi-line automation in a temp script and quote the delimiter | `yazhi-code-implement` |
| Stacked-PR conflicts and assumed merge metadata | 4 | Read the real base/head graph; simulate in a disposable worktree | `org-cross-repo-change` |
| Stale generated bundles after a skill edit | 1 | Rebuild and prune `dist/skills/<old>.skill` before commit | `yazhi-code-maintain`, `skill-authoring` |

The common thread is not model quality; it is **unverified assumptions about the environment** — a path, a field name, an exit code, a dependency graph. The skills now ask for one cheap observation before the expensive action.

## Resulting yazhi-code set

Core path: `orient` → `frame` → `design` → `standards` → `implement` → `handoff` → `deliver`.

Support loop: `debug` (unknown failures), `refactor` (behavior-preserving change), `maintain` (dated repo health), `improve` (reusable workflow artifact). Each support skill can open a new frame instead of widening the current one.

## Rules adopted

1. **Descriptions are the interface.** Keep `Use when` triggers narrow and add an explicit boundary; force with `/skill:name` when needed.
2. **Write to survive compaction.** After each design decision and before a session switch, record the six-line recovery shape above in the repo (or task doc), not only in chat.
3. **Checkpoint before edits.** Make a commit/branch/stash before a multi-file slice; never switch or fork with unexplained dirty state.
4. **Explore read-only, then execute.** Use the design stage as Pi's plan mode: numbered plan, `[DONE:n]` markers, then implementation.
5. **Batch and filter tools.** Independent reads go together; large output goes to a file; only the decision-relevant excerpt enters the response.
6. **Trust is not safety.** Project trust controls resource loading only. Isolation, narrow credentials, checkpointing, and diff review are the real boundaries.

See [`choose-a-skill.md`](./choose-a-skill.md) for the pipeline and `skills/yazhi-code/` for the skills that implement these rules.
