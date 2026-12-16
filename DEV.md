# Everyday development — start here

The catalogue answers *what exists*; this page answers *start where*. It is the path an
agent takes through a normal working day in this workspace, in the order the work happens.

Rule of thumb: **one skill per step**. If you are reading two skills at once, the task is
bigger than one step — split it.

## 0. Before you plan anything

| Situation | Skill |
| --- | --- |
| New session, unknown state | [`yazhi-org-status`](skills/org/yazhi-org-status/SKILL.md) |
| Is the workspace healthy? branches, drift, timers | [`apex-operator`](skills/tools/apex-operator/SKILL.md) |
| What does the workspace already know about this | [`brain-operator`](skills/tools/brain-operator/SKILL.md) |
| What changed upstream that we depend on | [`upstream-monitor`](skills/tools/upstream-monitor/SKILL.md) |
| Which repo am I in, what phase is it | `adhan-status`, `open-sangam-status`, `illakiya-status`, `yazh-unity-status`, `yazhi-dev-status`, `styleguide-status` |

`apex status` and `brain context --query "…"` do most of this in one command; the skills
explain what to do with the output.

## 1. Decide and plan

| Situation | Skill |
| --- | --- |
| Turning a goal into milestones with owners and exit gates | [`project-planning`](skills/ops/project-planning/SKILL.md) |
| A backlog with no owners, duplicates, or a wall of epics | [`backlog-management`](skills/ops/backlog-management/SKILL.md) |
| A change that needs a record, approval path and rollback | [`change-management`](skills/ops/change-management/SKILL.md) |
| Deciding whether it is worth building at all | [`customer-discovery`](skills/fde/customer-discovery/SKILL.md), [`poc-to-production`](skills/fde/poc-to-production/SKILL.md) |
| A working session that must end in a durable decision | [`vajra-assistant`](skills/fde/vajra-assistant/SKILL.md) |

## 2. Write the code

| Situation | Skill |
| --- | --- |
| Where does this module/file/variable go | [`engineering-structure`](skills/ops/engineering-structure/SKILL.md) |
| Any Tamil string in the code path | [`tamil-text-processing`](skills/tamil/tamil-text-processing/SKILL.md) |
| Letter inventory, vowels, numerals, notation | `tamil-aksharas`, `tamil-swaram-vowels`, `tamil-numerals-symbols`, `tamil-swaram-notation` |
| Morphology, sandhi, search/lemma matching | [`tamil-morphology-nlp`](skills/tamil/tamil-morphology-nlp/SKILL.md) |
| Typing, IME, layout, backspace behaviour | [`tamil-input-methods`](skills/tamil/tamil-input-methods/SKILL.md) |
| Old encodings (TSCII/TAB/Bamini) in the input | [`tamil-legacy-encodings`](skills/tamil/tamil-legacy-encodings/SKILL.md) |
| A new CLI, API or MCP server surface | `cli-tool-design`, `api-design`, `mcp-server-development` |
| An offline-first surface, no network allowed | [`thozhan-dev`](skills/fde/thozhan-dev/SKILL.md) |
| Colours/spacing drifting between web and mobile | [`oviya-design`](skills/fde/oviya-design/SKILL.md) |

## 3. Review before merge

| Situation | Skill |
| --- | --- |
| Any diff touching auth, input handling, deserialisation, deps | [`secure-code-review`](skills/security/secure-code-review/SKILL.md) |
| A diff that seems to work *around* a control | [`pr-loophole-review`](skills/security/pr-loophole-review/SKILL.md) |
| Writing the review comments themselves, with blocking tags | [`review-finding-tags`](skills/security/review-finding-tags/SKILL.md) |
| New LLM feature, chatbot, or agent with tools | [`llm-security-review`](skills/security/llm-security-review/SKILL.md) |
| Designing where the checks live, not just adding them | [`secure-design-patterns`](skills/security/secure-design-patterns/SKILL.md) |
| Prompt or output shape changing | [`prompt-engineering`](skills/ai-ml/prompt-engineering/SKILL.md) |

Review order that actually catches things: **loophole → secure diff → tests → style.**

## 4. Prove it works

| Situation | Skill |
| --- | --- |
| "Did this change make it better?" | [`llm-evaluation`](skills/ai-ml/llm-evaluation/SKILL.md) |
| Release gate for an Indian-language model | [`yazhi-harness`](skills/ai-ml/yazhi-harness/SKILL.md) |
| Safety, cultural respect, in-language refusal | [`aram-harness`](skills/ai-ml/aram-harness/SKILL.md) |
| Building or repairing the Tamil corpus behind it | [`arivu-data`](skills/fde/arivu-data/SKILL.md) |
| Fine-tune finished — did it break other capabilities | [`fine-tuning-workflow`](skills/ai-ml/fine-tuning-workflow/SKILL.md) |
| RAG answers missing context or hallucinating | [`rag-pipeline-design`](skills/ai-ml/rag-pipeline-design/SKILL.md) |

## 5. Ship and keep it alive

| Situation | Skill |
| --- | --- |
| Deploying into a customer environment | [`deployment-runbook`](skills/fde/deployment-runbook/SKILL.md) |
| A node you cannot physically reach | [`uyir-sre`](skills/fde/uyir-sre/SKILL.md), [`karuppu-sec`](skills/fde/karuppu-sec/SKILL.md) |
| Keys, tokens, env vars anywhere near the repo | [`secrets-management`](skills/security/secrets-management/SKILL.md) |
| Model live in production, watching latency/cost/quality | [`model-monitoring`](skills/ai-ml/model-monitoring/SKILL.md) |
| Something is on fire | [`incident-response`](skills/security/incident-response/SKILL.md) |
| Customer or exec asking "where are we" | [`stakeholder-reporting`](skills/fde/stakeholder-reporting/SKILL.md) |

## Two commands instead of reading this page

```bash
yazhi-skills search "sandhi" --language ta     # or: pip install -e packages/yazhi_skills
jq -r '.skills[].name' skills.json | fzf       # names only, pick one
```

## What is *not* on this path

`gtm/`, `social-media/`, `yazh-life/` and `computer-use/` are real skills that are not part
of shipping code. Reach for them when the task is that task — pricing, a launch post, a
kid's homework question, a browser flow — not as a first stop.

## Anti-patterns

- **Reading the catalogue top-to-bottom before starting.** It answers "what exists"; this
  page answers "start where". Pick one row, open one skill.
- **Opening the repo-status skill to do repo work.** Status skills tell you the phase; the
  technique skill tells you the move.
- **Treating a hub skill as the answer.** `yazhi-org-status` and `social-content-master` are
  routers; they should send you onward within two steps.
