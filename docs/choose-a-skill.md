# Choose a skill

Status: current · Owner: Vajra · Verified: 2026-11-28
Scope: A task-first front door for the 168 skills in this repo.

The full catalog is ordered by category. This page is ordered by **who is asking** and **what they are trying to do**. Pick one primary skill; follow its cross-references only when it names another skill. If two skills seem to fit, the narrower trigger wins.

## Maintainers and operators

| Task | Start here | Then, only if needed |
|---|---|---|
| Orient in a repository | [`yazhi-code-orient`](../skills/yazhi-code/yazhi-code-orient/SKILL.md) | The repo's `README.md` / `docs/README.md` |
| Start a person-specific session | [`yazhi-work-start`](../skills/yazhi-org/yazhi-work-start/SKILL.md) | [`yazhi-code-orient`](../skills/yazhi-code/yazhi-code-orient/SKILL.md) for the repo map |
| Decide values, privacy, publication chamber | [`org-ethos`](../skills/yazhi-org/org-ethos/SKILL.md) | `org-service-boundaries` |
| Run the day / week / month / quarter | [`yazhi-ops`](../skills/yazhi-org/yazhi-ops/SKILL.md) | [`yazhi-work-status`](../skills/yazhi-org/yazhi-work-status/SKILL.md) for the cross-repo queue, then [`yazhi-code-action`](../skills/yazhi-code/yazhi-code-action/SKILL.md) |
| Write or retire a doc | [`technical-documentation`](../skills/tools/technical-documentation/SKILL.md) | [`org-doc-authoring`](../skills/yazhi-org/org-doc-authoring/SKILL.md) for the green/blue/orange decision |
| Open or review a PR | [`org-impactful-change`](../skills/yazhi-org/org-impactful-change/SKILL.md) | `org-healthy-code`, `secure-code-review` |
| Decide who may approve | [`approval-eligibility`](../skills/ops/approval-eligibility/SKILL.md) | `change-management` for the tier, `reviewer-matrix` for the axis |
| Name the maintainer and backup | [`maintainer-role`](../skills/yazhi-org/maintainer-role/SKILL.md) | `yazhi-code-maintain` for the health pass |
| Draft a contentful issue or PR | [`yazhi-code-writeup`](../skills/yazhi-code/yazhi-code-writeup/SKILL.md) | `org-impactful-change` for the PR contract, `yazhi-code-handoff` for the change |
| Daily PR/issue status across repos | [`yazhi-work-status`](../skills/yazhi-org/yazhi-work-status/SKILL.md) | [`yazhi-code-action`](../skills/yazhi-code/yazhi-code-action/SKILL.md) for sanitized comments and next actions |
| Ship a release | [`org-release`](../skills/yazhi-org/org-release/SKILL.md) | `deployment-runbook` for customer sites |
| Clean up stale docs/tasks/issues | [`org-repo-audit`](../skills/yazhi-org/org-repo-audit/SKILL.md) (files) or [`org-issue-triage`](../skills/yazhi-org/org-issue-triage/SKILL.md) (issues/PRs) | `org-plan-reset-recovery` for authority |
| Change something across repos | [`org-cross-repo-change`](../skills/yazhi-org/org-cross-repo-change/SKILL.md) | `org-service-boundaries` for ownership |

Rules of thumb: every repo map or status note is dated orientation, not the source of truth — each repo's `README.md` / `docs/README.md` is. Read one repo's docs at a time; do not load the whole catalog.

## Developers

| Task | Start here | Boundary |
|---|---|---|
| Design an API, CLI, or MCP surface | [`api-design`](../skills/tools/api-design/SKILL.md), [`cli-tool-design`](../skills/tools/cli-tool-design/SKILL.md), [`mcp-server-development`](../skills/tools/mcp-server-development/SKILL.md) | One interface at a time |
| Design tables, tenancy, and backups | [`database-architecture`](../skills/yazhi-code/database-architecture/SKILL.md) | `fde-data-migration` runs the move. `code-architect` owns the service boundary |
| Review a normal PR diff | [`secure-code-review`](../skills/security/secure-code-review/SKILL.md) | Use `pr-loophole-review` only when a control looks bypassed; `codebase-vulnerability-audit` is for whole-codebase sweeps |
| Design a trust boundary | [`threat-modeling`](../skills/security/threat-modeling/SKILL.md) | `secure-design-patterns` for the code shape; `llm-security-review` for LLM/agent features |
| Build an unattended agent | [`agentic-reliability`](../skills/agentic/agentic-reliability/SKILL.md) + [`agentic-security`](../skills/agentic/agentic-security/SKILL.md) | `gui-agent-design` only for screenshot/coordinate control |
| Build LLM features | [`prompt-engineering`](../skills/ai-ml/prompt-engineering/SKILL.md), [`rag-pipeline-design`](../skills/ai-ml/rag-pipeline-design/SKILL.md), [`llm-evaluation`](../skills/ai-ml/llm-evaluation/SKILL.md), [`model-monitoring`](../skills/ai-ml/model-monitoring/SKILL.md) | Pick the stage you are in; `fine-tuning-workflow` is for training decisions |
| Handle Tamil strings or input | [`tamil-text-processing`](../skills/tamil/tamil-text-processing/SKILL.md) for code; [`tamil-input-methods`](../skills/tamil/tamil-input-methods/SKILL.md) for keyboards; [`tamil-morphology-nlp`](../skills/tamil/tamil-morphology-nlp/SKILL.md) for search/NLP | `tamil-aksharas` / `tamil-aksharas` are reference inventories, not workflows |
| Deploy to a customer | [`poc-to-production`](../skills/fde/poc-to-production/SKILL.md) → [`deployment-runbook`](../skills/fde/deployment-runbook/SKILL.md) | `fde-support-escalation` / `incident-response` after go-live |
| Work in a specific repo | Read the repo's `README.md` and `docs/README.md` | [`yazhi-code-orient`](../skills/yazhi-code/yazhi-code-orient/SKILL.md) for the map |

## Founders and company operators

Use these for internal company decisions — strategy, pricing, hiring, market entry, and capital allocation — not only product code. Start with the narrowest pillar; `yazhi-work-start` names the person and the pillar they own.

| Task | Start here | Then, only if needed |
|---|---|---|
| Decide if a problem is a real opportunity | [`startup-opportunity`](../skills/startup/startup-opportunity/SKILL.md) | [`startup-evidence`](../skills/startup/startup-evidence/SKILL.md), [`startup-lean-learning`](../skills/startup/startup-lean-learning/SKILL.md) |
| Decide under uncertainty with a capped downside | [`startup-effectuation`](../skills/startup/startup-effectuation/SKILL.md) | [`startup-bricolage`](../skills/startup/startup-bricolage/SKILL.md) |
| Choose what to own, buy, or partner for | [`startup-resource-advantage`](../skills/startup/startup-resource-advantage/SKILL.md) | `org-service-boundaries` |
| Make progress with scarce resources | [`startup-bricolage`](../skills/startup/startup-bricolage/SKILL.md) | [`startup-effectuation`](../skills/startup/startup-effectuation/SKILL.md) |
| Design pricing, channels, and unit economics | [`startup-business-model`](../skills/startup/startup-business-model/SKILL.md) | [`startup-firm-drivers`](../skills/startup/startup-firm-drivers/SKILL.md) |
| Test a plan with validated learning | [`startup-lean-learning`](../skills/startup/startup-lean-learning/SKILL.md) | [`startup-evidence`](../skills/startup/startup-evidence/SKILL.md) |
| Read location, capital, policy, and networks | [`startup-ecosystem`](../skills/startup/startup-ecosystem/SKILL.md) | `data-residency-compliance` |
| Diagnose why growth stalled | [`startup-firm-drivers`](../skills/startup/startup-firm-drivers/SKILL.md) | [`startup-ecosystem`](../skills/startup/startup-ecosystem/SKILL.md) |
| Judge a study, benchmark, or “studies show” claim | [`startup-evidence`](../skills/startup/startup-evidence/SKILL.md) | `technical-documentation` |

Company work enters the pipeline at `startup-opportunity` or `startup-business-model`, then hands to `yazhi-code-frame` when a decision becomes code. Do not load all nine pillars; pick the one that matches the decision.
| Choose the first Indian beachhead | [`yazhi-growth-india-entry`](../skills/yazhi-growth/yazhi-growth-india-entry/SKILL.md) | `startup-opportunity`, `startup-business-model` |
| Turn a first run into a habit | [`yazhi-growth-adoption`](../skills/yazhi-growth/yazhi-growth-adoption/SKILL.md) | [`yazhi-growth-possession`](../skills/yazhi-growth/yazhi-growth-possession/SKILL.md) |
| Make users and communities own it | [`yazhi-growth-possession`](../skills/yazhi-growth/yazhi-growth-possession/SKILL.md) | `data-residency-compliance`, `org-ethos` |
| Design a word-of-mouth or WhatsApp loop | [`yazhi-growth-reach-loops`](../skills/yazhi-growth/yazhi-growth-reach-loops/SKILL.md) | [`yazhi-growth-market-share`](../skills/yazhi-growth/yazhi-growth-market-share/SKILL.md) |
| Read or defend share honestly | [`yazhi-growth-market-share`](../skills/yazhi-growth/yazhi-growth-market-share/SKILL.md) | `pricing-strategy`, `startup-business-model` |

## Designers and content people

There is no dedicated visual-design skill yet — the nearest reliable guidance is split across these:

| Task | Start here | Notes |
|---|---|---|
| Tamil UI copy, fonts, layout, dates/numbers | [`tamil-localization`](../skills/tamil/tamil-localization/SKILL.md) | Font shaping and layout breakage live here |
| Make an agent speak grounded Tamil/Tanglish | [`tamil-agent-voice`](../skills/tamil/tamil-agent-voice/SKILL.md) | [`tamil-tani-tamil`](../skills/tamil/tamil-tani-tamil/SKILL.md), [`tamil-content-writing`](../skills/tamil/tamil-content-writing/SKILL.md) |
| Natural Tamil copy / register | [`tamil-content-writing`](../skills/tamil/tamil-content-writing/SKILL.md), [`tamil-tani-tamil`](../skills/tamil/tamil-tani-tamil/SKILL.md), [`tamil-technical-terms`](../skills/tamil/tamil-technical-terms/SKILL.md) | One writing decision per string; do not load all three |
| Sign off Tamil before merge | [`tamil-review`](../skills/tamil/tamil-review/SKILL.md) | `language-native-review` for the record shared with other locales |
| Brand voice | [`tone-of-voice-application`](../skills/social-media/tone-of-voice-application/SKILL.md) + [`../brand-voice-reference.md`](../brand-voice-reference.md) | The reference overrides the skill's default voice |
| Social assets | [`social-content-master`](../skills/social-media/social-content-master/SKILL.md) only for multi-piece batches | Single caption → `social-caption-writing`; single reel → `reel-script-generation`; Tamil → `tamil-social-content` |
| Kid-facing UI/copy | [`age-appropriate-explaining`](../skills/yazh-life/age-appropriate-explaining/SKILL.md) | Safety escalation rules stay in `online-safety` / `first-aid-and-emergencies` |

## Commons / learners / families

The `yazh-life` skills are written as guidance for the assistant helping a ~12-year-old, not as text to read aloud. Start with [`age-appropriate-explaining`](../skills/yazh-life/age-appropriate-explaining/SKILL.md) for tone, then pick the topic: homework, study, planning, speaking, first coding, science projects, money, feelings, habits, kitchen/home, online safety, misinformation, or emergencies. Emergency and abuse/safety questions override the normal teaching flow and escalate to a trusted adult immediately.

## Code pipeline — idea to client

Use one stage at a time; each stage hands a short artifact to the next. Do not jump straight from frame to code when the change touches a UI, a shared contract, or a client environment.

| Stage | Skill | Output |
|---|---|---|
| 1. Frame | [`yazhi-code-frame`](../skills/yazhi-code/yazhi-code-frame/SKILL.md) | Outcome, out-of-scope, main risk |
| 2. Design | [`yazhi-code-design`](../skills/yazhi-code/yazhi-code-design/SKILL.md) | Boundary, interface, data flow, proof |
| 3. Implement and shred | [`yazhi-code-implement`](../skills/yazhi-code/yazhi-code-implement/SKILL.md) + [`yazhi-code-shredder`](../skills/yazhi-code/yazhi-code-shredder/SKILL.md) | Small runnable local slices with verified symbols and no dead code |
| 4. Test | [`yazhi-code-test`](../skills/yazhi-code/yazhi-code-test/SKILL.md) | A check that fails on the bug, real assertions, and a fast suite |
| 5. Handoff | [`yazhi-code-handoff`](../skills/yazhi-code/yazhi-code-handoff/SKILL.md) | Cold-read diff, named checks, honest PR |
| 6. Deliver | [`yazhi-code-deliver`](../skills/yazhi-code/yazhi-code-deliver/SKILL.md) | Client-environment proof, rollback, feedback loop |

Stages 3 and 5 both consult [`yazhi-code-standards`](../skills/yazhi-code/yazhi-code-standards/SKILL.md) — the shared Google-leaning code/write/review/push checklist — stage 3 runs the [`yazhi-code-shredder`](../skills/yazhi-code/yazhi-code-shredder/SKILL.md) no-slop pass, and stage 4 runs [`yazhi-code-test`](../skills/yazhi-code/yazhi-code-test/SKILL.md) before handoff. Harness-specific patterns live in [`pi-harness-lessons.md`](./pi-harness-lessons.md). For visual decisions inside stage 2, use [`visual-design`](../skills/design/visual-design/SKILL.md); for Tamil glyph/layout details use `tamil-localization`.

## Code support loop

The core pipeline handles a change from idea to client. These fifteen skills handle the work around it in any repository, and each can open a new frame rather than expanding the current one.

| Situation | Skill | What it produces |
|---|---|---|
| Start a person-specific session | [`yazhi-work-start`](../skills/yazhi-org/yazhi-work-start/SKILL.md) | Person, role, pillar, decision rights, task, repo, and first move |
| New repo or unfamiliar task | [`yazhi-code-orient`](../skills/yazhi-code/yazhi-code-orient/SKILL.md) | Read-only map: truth source, gates, boundary, risks |
| Cross-boundary or scaling design | [`code-architect`](../skills/yazhi-code/code-architect/SKILL.md) | Ownership, contracts, data, failure, observability, rollout |
| Readable code or image/asset design | [`code-designer`](../skills/yazhi-code/code-designer/SKILL.md) | Names, boundaries, types, tokens, and asset rules |
| Daily queue and light review across repos | [`yazhi-work-status`](../skills/yazhi-org/yazhi-work-status/SKILL.md) | Dated queue plus JSON handoff |
| Turn review findings into GitHub actions | [`yazhi-code-action`](../skills/yazhi-code/yazhi-code-action/SKILL.md) | Sanitized, idempotent comments and routed next actions |
| Build/test/runtime failure with unknown cause | [`yazhi-code-debug`](../skills/yazhi-code/yazhi-code-debug/SKILL.md) | Repro, root cause, regression check, recovery note |
| A prompt, skill, or harness change needs proof the agent still works | [`yazhi-code-eval`](../skills/yazhi-code/yazhi-code-eval/SKILL.md) | Checkable task suite, blind grading, hard fails, cost ratchet |
| Structure change, behavior must stay the same | [`yazhi-code-refactor`](../skills/yazhi-code/yazhi-code-refactor/SKILL.md) | Characterization checks and small mechanical steps |
| Proof a code change is safe, or a flaky/lying suite | [`yazhi-code-test`](../skills/yazhi-code/yazhi-code-test/SKILL.md) | Lowest useful rung, failing first check, flake quarantine |
| Slop in a local change or PR diff, or dead code met while editing | [`yazhi-code-shredder`](../skills/yazhi-code/yazhi-code-shredder/SKILL.md) | Grounded symbols, meaningful names, on-contact removal |
| Dead code, unused deps, duplication | [`yazhi-code-prune`](../skills/yazhi-code/yazhi-code-prune/SKILL.md) | Evidence-backed reduction with measurements |
| Draft or create an issue or PR | [`yazhi-code-writeup`](../skills/yazhi-code/yazhi-code-writeup/SKILL.md) | Contentful body, acceptance criteria, and a confirmed `gh` create |
| Routine repo health between features | [`yazhi-code-maintain`](../skills/yazhi-code/yazhi-code-maintain/SKILL.md) | Dated health note with exactly one next improvement |
| Repeated friction worth automating | [`yazhi-code-improve`](../skills/yazhi-code/yazhi-code-improve/SKILL.md) | Small owned artifact with baseline and adoption path |

## Indic and multilingual work

Two collections split the language work. The [Tamil collection](../collections/tamil.md) owns everything Tamil: script, input, copy, and tooling. The [`indic/` collection](../collections/indic.md) owns the cross-script seams — [`indic-script-fundamentals`](../skills/indic/indic-script-fundamentals/SKILL.md) for multi-script text, [`indic-transliteration`](../skills/indic/indic-transliteration/SKILL.md) for generic romanization, [`indic-multilingual-content`](../skills/indic/indic-multilingual-content/SKILL.md) for copy, [`indic-localization`](../skills/indic/indic-localization/SKILL.md) for UI surfaces, and [`indic-cultural-context`](../skills/indic/indic-cultural-context/SKILL.md) for the living cultural register. Pick Tamil when the language is Tamil; pick `indic/` when two or more scripts or cultures are in play.

## Purpose and review

| Need | Skill | Boundary |
|---|---|---|
| Decide if a feature fits the product before building it | [`yazhi-purpose-gate`](../skills/yazhi-purpose/yazhi-purpose-gate/SKILL.md) | Feature-fit gate; values themselves stay in `org-ethos` |
| One verdict before merge or release | [`yazhi-review`](../skills/yazhi-purpose/yazhi-review/SKILL.md) | Routes to security/code/language owners instead of duplicating their checks |
| Assign one signer per axis | [`reviewer-matrix`](../skills/yazhi-purpose/reviewer-matrix/SKILL.md) | `approval-eligibility` decides whether that person may sign |
| Sign off any user-visible language | [`language-native-review`](../skills/indic/language-native-review/SKILL.md) | Tamil detail stays in `tamil-review` |

In Pi, the [Yazhi extension](../extensions/yazhi/README.md) adds `/yazhi-start`, `/yazhi-purpose`, `/yazhi-review`, `/yazhi-issue`, and `/yazhi-change` to queue these skills.

## Collision rules

- **Social media:** `social-content-master` is the batch orchestrator. For one post or one script, use the format-specific skill directly.
- **Security:** `secure-code-review` for any PR diff; `pr-loophole-review` for a suspected bypass; `codebase-vulnerability-audit` for legacy code; `security-posture-health-check` for recurring scorecards.
- **Docs:** `technical-documentation` owns headers, placement, size, and archives; `org-doc-authoring` owns only green/blue/orange and promotion.
- **Status:** every repo map is dated orientation; read the repo's `README.md` / `docs/README.md` first.
- **Tamil:** reference inventories (`tamil-aksharas`, `tamil-aksharas`, `tamil-numerals-symbols`) answer "what glyphs exist"; processing/writing skills answer "what should I do with them".
- **Issues and PRs:** `yazhi-code-writeup` owns the draft and the create step; `org-impactful-change` owns the PR body contract; `org-issue-triage` owns close/keep decisions.
- **Session start:** `yazhi-work-start` resolves the person, Plane task, and repo; `yazhi-code-orient` maps the repo once the task is chosen.

See [`skills-audit-2026-11-27.md`](./skills-audit-2026-11-27.md) for why these boundaries exist and what is still being consolidated.
