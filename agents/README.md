# Yazhi Pi Agents

The Yazhi roster as **Pi subagent definitions** — one markdown file per agent, with
YAML frontmatter. These are the runtime form of the roster table in
[`yazhi-work-start`](../skills/yazhi-org/yazhi-work-start/SKILL.md), one file per role.

This directory is the single source of truth for the roster. Do not copy these files
by hand; install them as symlinks.

## Format

```markdown
---
name: thozhar
description: Use when implementing or refactoring application code ...
tools: read, bash, edit, write, grep, find, ls
---

System prompt for the agent.
```

- `name` — the name you pass to the `subagent` tool.
- `description` — shown to the model; start with "Use when…".
- `tools` — optional allowlist. Omit to inherit Pi's default tools.
- `model` — optional. **Omit it** so the agent inherits the dispatching session's
  model. Hard-coding a model id is how the OpenClaw cron job failed 177 times.

## Roster

| Agent | Role | Tools | Write? |
|---|---|---|---|
| the coordinator | Coordinator / architect / IAM audit | read, grep, find, ls, bash | no |
| `thozhar` | **Coder Lead** — code quality, dispatch, final review | full | yes |
| `minnal` | Pair programmer — fast local slices | full | yes |
| `nilavu` | Deep worker — refactors, migrations, recovery | full | yes |
| `thendral` | Parallel runner — isolated batches, PR evidence | full | yes |
| `arivu` | Data / ETL / corpus | full | yes |
| `uyir` | Reliability / SRE / mesh | full | yes |
| `karuppu` | Security audit | read, grep, find, ls, bash | no |
| `kanaku` | Business / market | read, grep, find, ls, write | docs only |
| `oviya` | **Design Lead** — visual system, UI review | read, grep, find, ls, edit, write | yes |
| `anbu` | Operations / onboarding | read, grep, find, ls, edit, write | docs only |
| `agam` | Sovereign local-first tooling | full | yes |

Read-only agents (`karuppu`) are deliberately denied write tools: they
investigate and report, they do not patch.

- **Voice contract:** every agent loads `skills/tamil/tamil-agent-voice/SKILL.md` — mirror Tamil/Tanglish/English, ground Tamil, no invented proverb or forced slang.

### Tamil history bench

Docs-only contributors for six distinct Tamil source types. They read Tamil
sources first and never invent a verse, date, or etymology.

| Agent | Source type | Tools |
|---|---|---|
| `muthu` | Sangam literature — anthologies, tiṇai, akam/puram | read, grep, find, ls, bash, edit, write |
| `kalvettu` | Epigraphy and archaeology — Tamil-Brahmi, hero stones, copper plates | read, grep, find, ls, bash, edit, write |
| `solai` | Grammar, poetics, prosody — Tolkappiyam, Nannul, yāppu | read, grep, find, ls, bash, edit, write |
| `then` | Bhakti and medieval literature — Tevaram, Divya Prabandham, Kampan | read, grep, find, ls, bash, edit, write |
| `olai` | Manuscripts and textual criticism — palm-leaf, colophons, editions | read, grep, find, ls, bash, edit, write |
| `nigandu` | Lexicography and modern Tamil — nigandus, Madras Lexicon, Cre-A | read, grep, find, ls, bash, edit, write |

## Install

Pi does not ship a subagent feature. The `subagent` extension from Pi's own examples
provides it.

```bash
# 1. Install the subagent extension
mkdir -p ~/.pi/agent/extensions/subagent
cp "$(dirname "$(command -v pi)")/../lib/node_modules/@earendil-works/pi-coding-agent/examples/extensions/subagent/"{index.ts,agents.ts} \
  ~/.pi/agent/extensions/subagent/

# 2. Install the agents (symlinks to this directory)
./install.sh --pi-agents
```

Then restart `pi` or run `/reload`.

## Use

Ask the main agent:

```text
Use thozhar to add the sandhi rule tests to apps/<app>
Run karuppu and anbu in parallel: secret scan, then roster drift check
Use a chain: the coordinator plans the Circle IAM cutover, thozhar implements step 1
```

The `subagent` tool exposes three modes:

- **single** — `{ agent, task }`
- **parallel** — `{ tasks: [...] }` (max 8 tasks, 4 concurrent)
- **chain** — `{ chain: [...] }` with `{previous}` substitution

## Adding an agent

1. Add `agents/<name>.md` here.
2. Run `./install.sh --pi-agents --force`.
3. Add the row to the roster table above and to `AGENTS.md`.

Keep briefs pointing at paths that exist. `anbu`'s job is to catch it when they don't.
