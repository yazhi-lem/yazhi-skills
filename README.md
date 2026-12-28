# yazhi-skills
Curated list of skills powering Yazhi

Current status and the docs map live in [`docs/README.md`](./docs/README.md). For a human-facing split by audience and domain, see [`collections/`](collections/README.md).

Each skill lives at `skills/<category>/<skill-name>/SKILL.md` and follows a common contract: YAML frontmatter with a `name` (matching its directory) and a `description` starting with "Use when...", followed by a procedural, checklist-driven body. See [`skill-authoring`](skills/tools/skill-authoring/SKILL.md) for the contribution guide and [`technical-documentation`](skills/tools/technical-documentation/SKILL.md) for the docs contract used across repositories. Repo-local skills are indexed in [`skills/README.md`](skills/README.md).

**Portability:** skills are generic by default. No absolute or local paths, internal repo names, employee names, or tracker internals; use `<repo>`, `<workspace>`, `<org>`, and Plane. `validate_skills.py` fails on violations.

New here? Start with [Choose a skill](docs/choose-a-skill.md) — it routes by task and audience (maintainers, developers, designers, commons) instead of by category. The [2026-11-27 skills audit](docs/skills-audit-2026-11-27.md) records what is duplicated, inconsistent, or still being consolidated, and the [evaluation plan](docs/skills-evaluation-plan.md) says how each of the 7 collections is scored and gated.

This is the portable [Agent Skills](https://code.claude.com/docs/en/skills) format, so the same files work in Claude Code, Claude Desktop, Pi, and any other tool that reads `SKILL.md`. See [Install](#install) for how to import them; Pi users can jump to [`docs/pi.md`](docs/pi.md).

## Install

### Claude Code (plugin, recommended)

```
/plugin marketplace add yazhi-lem/yazhi-skills
/plugin install yazhi-skills@yazhi-skills
```

All 168 skills load namespaced as `yazhi-skills:<name>` — Claude picks them up automatically when relevant, or you invoke one directly with `/yazhi-skills:tamil-aksharas`. Update later with `/plugin marketplace update yazhi-skills`.

Non-interactively:

```bash
claude plugin marketplace add yazhi-lem/yazhi-skills
claude plugin install yazhi-skills@yazhi-skills
```

### Pi

Pi reads the same `SKILL.md` tree. Install with the preset, or point Pi at the checkout:

```bash
./install.sh --pi            # all skills -> ~/.pi/agent/skills
./install.sh --pi-project    # all skills -> ./.pi/skills
./install.sh --pi -c yazhi-org # just the yazhi-org/ category
```

Or add the checkout to `~/.pi/agent/settings.json` (or `.pi/settings.json`):

```json
{ "skills": ["<path-to-yazhi-skills>/skills"] }
```

Pi advertises each skill's name and description at startup and loads the body only when the task matches; force one with `/skill:yazhi-ops`. Restart `pi` or run `/reload` after installing. Full details in [`docs/pi.md`](docs/pi.md).

### Any tool that reads a skills directory

One `skills/` tree, a manifest per host: `.claude-plugin/` (Claude Code), `.codex-plugin/`, `.cursor-plugin/` and `.agents/plugins/` all point at the same directory and carry the same version, so a host that reads any of those formats finds the catalog without a second copy.

`install.sh` flattens the category tree into one directory of `<skill-name>/SKILL.md`, which is what Claude Desktop, `~/.claude/skills`, `~/.pi/agent/skills`, and most third-party agents expect:

```bash
git clone https://github.com/yazhi-lem/yazhi-skills.git
cd yazhi-skills

./install.sh                          # all skills -> ~/.claude/skills (symlinks)
./install.sh -c yazh-life -c tamil    # only those categories
./install.sh --project --mode copy    # vendor into ./.claude/skills of your project
./install.sh --dest ~/my-agent/skills --mode copy
./install.sh --list                   # see what's available
./install.sh --dry-run                # change nothing, print the plan
```

Symlinks (the default) mean `git pull` updates every installed skill; `--mode copy` vendors a fixed snapshot.

### Portable install

The portable profile installs 104 skills and skips the four Yazhi-specific categories. It requires Python 3.8 or later.

```bash
./install.sh --profile portable
```

See [`profiles.json`](profiles.json) for the exclusions. Run `./install.sh --list` to see each profile and its current skill count.

### Pre-packaged `.skill` bundles

A `.skill` file is a zip archive containing **exactly one `SKILL.md`, at its root** — the shape Claude accepts for an uploaded skill. Two are built into [`dist/`](dist) and committed, so they can be downloaded straight from GitHub without cloning:

| File | Contains | Use it for |
| --- | --- | --- |
| [`dist/yazhi-skills.skill`](dist/yazhi-skills.skill) | A generated router `SKILL.md` at the root, plus all 168 skills as reference files under `references/<category>/<name>.md` | Importing the whole collection as one skill |
| `dist/skills/<name>.skill` | One skill, its own `SKILL.md` at the archive root, and nothing else | Importing a single skill on its own |

The collection bundle's root `SKILL.md` is a router, not a copy: it carries a trigger line and bundled path per skill, and instructs the reader to open the matching file before acting. That keeps the index small while the full procedural detail stays in the 168 reference files.

Those 168 files are deliberately renamed away from `SKILL.md` on the way in. Shipping them at their repo paths would put 168 `SKILL.md` files in one archive, which is not a valid skill — the builder asserts the one-`SKILL.md` invariant, and CI re-checks it on every bundle.

Rebuild them after changing any skill:

```bash
python3 scripts/build_skill_bundle.py --per-skill   # rewrite dist/
python3 scripts/build_skill_bundle.py --check       # CI: fail if stale
```

Archives are byte-for-byte reproducible — fixed timestamps and sorted entries — so an unchanged skill produces an unchanged bundle and `--check` only fires on real drift.

### Programmatic use

[`skills.json`](skills.json) is a generated index of every skill — name, category, description, and repo-relative path — for tools that want to load or filter them without walking the tree:

```bash
jq -r '.skills[] | select(.category == "yazh-life") | .path' skills.json
```

Regenerate it (and the plugin manifest's skill paths) after adding a skill:

```bash
python3 scripts/build_index.py      # rewrite skills.json + .claude-plugin/plugin.json
python3 scripts/validate_skills.py  # check every SKILL.md against the repo contract
```

## Prompt library

Reusable prompt templates live in [`library/prompts/`](library/prompts/README.md), not as skills: PR execution, code review, knowledge extraction, and Tamil cite-or-refuse. Each has named slots, an output contract, failure cases and a changelog. [`prompt-engineering`](skills/ai-ml/prompt-engineering/SKILL.md) owns when to use one and how to version it. Tamil copy in that library is a draft until a native speaker signs it off.

## Catalog (168 skills)

### Agentic (agentic)

Designing agents that run without a human watching: bounded loops, idempotent side effects, and a trust boundary that survives prompt injection.

| Skill | Covers |
| --- | --- |
| [`agentic-reliability`](skills/agentic/agentic-reliability/SKILL.md) | Idempotency, bounded loops, checkpoints, and measurable success conditions |
| [`agentic-security`](skills/agentic/agentic-security/SKILL.md) | Prompt injection, least privilege, and human confirm for irreversible actions |
| [`agent-platform-hardening`](skills/agentic/agent-platform-hardening/SKILL.md) | Shared runtime, per-tenant isolation, and capability wire types for a hosted agent |
| [`harness-language-contract`](skills/agentic/harness-language-contract/SKILL.md) | One vocabulary for a multi-harness agent so behaviour does not fork per host |

### Go-To-Market (gtm)

| Skill | Covers |
| --- | --- |
| [`positioning-and-messaging`](skills/gtm/positioning-and-messaging/SKILL.md) | Writing a positioning statement and messaging hierarchy before launch copy |
| [`pricing-strategy`](skills/gtm/pricing-strategy/SKILL.md) | Choosing a pricing model and metric, and setting/changing tiers |
| [`launch-planning`](skills/gtm/launch-planning/SKILL.md) | Tiering a launch and sequencing announcements across channels |
| [`sales-enablement`](skills/gtm/sales-enablement/SKILL.md) | Battlecards, objection handling, and certifying reps on a new pitch |
| [`channel-and-partnerships`](skills/gtm/channel-and-partnerships/SKILL.md) | Evaluating resellers, integrations, marketplaces, and co-marketing deals |
| [`gtm-demand-generation`](skills/gtm/gtm-demand-generation/SKILL.md) | Proving one demand channel against a baseline before adding a second |
| [`gtm-customer-references`](skills/gtm/gtm-customer-references/SKILL.md) | Turning a satisfied customer into an approved, dated reference |

### Yazhi Organization (yazhi-org)

How to work inside the organization: ethos (அறம் / அன்பு / அகம்), doc authoring in three colors, healthy code, impactful PRs, releases, and the cross-repo workflows — audits, triage, contract sequencing, plan resets, service boundaries. Repo state stays in each repo's own docs; these skills own the seams between repos and the internal ways of working.

| Skill | Covers |
| --- | --- |
| [`yazhi-work-start`](skills/yazhi-org/yazhi-work-start/SKILL.md) | Person-specific session init: resolve the Plane member, role, startup pillar, decision rights, task, repo, and first move |
| [`org-ethos`](skills/yazhi-org/org-ethos/SKILL.md) | The five அறம் rules, அன்பு in craft and review, and அகம்/புறம் chambers for private vs public work |
| [`org-doc-authoring`](skills/yazhi-org/org-doc-authoring/SKILL.md) | Green, blue and orange docs: which color, header, expiry, and promotion path |
| [`org-healthy-code`](skills/yazhi-org/org-healthy-code/SKILL.md) | Writing code that stays reviewable: small diffs, local-first, honest tests |
| [`org-impactful-change`](skills/yazhi-org/org-impactful-change/SKILL.md) | PRs that land in 48h: scope, evidence, localized-string review, honest status |
| [`org-release`](skills/yazhi-org/org-release/SKILL.md) | Releasing under எண்ணித் துணிக: runbook, rollback, safety and data-residency gates |
| [`yazhi-trinity`](skills/yazhi-org/yazhi-trinity/SKILL.md) | The three-state launch discipline — Intent, Proof, Release — across Adhan, Open Sangam, and Illakiya |
| [`yazhi-ops`](skills/yazhi-org/yazhi-ops/SKILL.md) | The four operating loops — daily, weekly, monthly, quarterly — plus the engineer's day, the recovery path, and the escalation ladder |
| [`yazhi-work-status`](skills/yazhi-org/yazhi-work-status/SKILL.md) | Daily read-only queue across all repos: light PR/issue review on relevance, quality, testing, readability, and size |
| [`vazav-handoff`](skills/yazhi-org/vazav-handoff/SKILL.md) | The daily newsletter: what shipped, what is in review, and the one next ask |
| [`org-repo-audit`](skills/yazhi-org/org-repo-audit/SKILL.md) | Report-only audits of stale, duplicate, or unhealthy docs and task artifacts across repos |
| [`org-issue-triage`](skills/yazhi-org/org-issue-triage/SKILL.md) | Validating open issues and PRs after a strategy reset without discarding contributor work |
| [`org-cross-repo-change`](skills/yazhi-org/org-cross-repo-change/SKILL.md) | Sequencing a proto, data, or doc contract change across producer and consumer repos |
| [`org-plan-reset-recovery`](skills/yazhi-org/org-plan-reset-recovery/SKILL.md) | Checking source authority when an old roadmap or dated issue resurfaces |
| [`org-service-boundaries`](skills/yazhi-org/org-service-boundaries/SKILL.md) | Deciding which repo owns a new capability under the no-weights/local-first rules |
| [`yazhi-agency`](skills/yazhi-org/yazhi-agency/SKILL.md) | Routing work across eighteen roles: code bench, Tamil history bench, owner, dispatch mode, handoff contract, verification |
| [`yazhi-local-stack`](skills/yazhi-org/yazhi-local-stack/SKILL.md) | What this box is hosting: unit, state, last log line, and the one command that restarts it |
| [`maintainer-role`](skills/yazhi-org/maintainer-role/SKILL.md) | Named primary and backup maintainer, merge rights, and the absence path |

### Startup & Company (startup)

Research-backed company pillars for building and operating Yazhi: opportunity, effectuation, resource advantage, bricolage, business model, validated learning, ecosystem, firm drivers, and evidence quality. These skills are for internal company decisions — strategy, pricing, hiring, market entry, and capital allocation — not only product code.

| Skill | Covers |
| --- | --- |
| [`startup-opportunity`](skills/startup/startup-opportunity/SKILL.md) | Deciding whether a customer, pain, timing, and willingness to pay are a real opportunity before the build |
| [`startup-effectuation`](skills/startup/startup-effectuation/SKILL.md) | Deciding under irreducible uncertainty with means at hand, affordable loss, and self-selecting partners |
| [`startup-resource-advantage`](skills/startup/startup-resource-advantage/SKILL.md) | Applying the resource-based view and VRIN test to what to own, buy, or partner for |
| [`startup-bricolage`](skills/startup/startup-bricolage/SKILL.md) | Recombining at-hand resources when money, people, data, or infrastructure are missing |
| [`startup-business-model`](skills/startup/startup-business-model/SKILL.md) | Designing and testing value creation, delivery, capture, pricing, and unit economics |
| [`startup-lean-learning`](skills/startup/startup-lean-learning/SKILL.md) | Running falsifiable hypotheses, MVP tests, and pivot-or-persevere decisions |
| [`startup-ecosystem`](skills/startup/startup-ecosystem/SKILL.md) | Reading human capital, capital, markets, regulation, infrastructure, and networks as ecosystem constraints |
| [`startup-firm-drivers`](skills/startup/startup-firm-drivers/SKILL.md) | Diagnosing the empirical firm drivers — PMF, team, market analysis, timing, alliances |
| [`startup-evidence`](skills/startup/startup-evidence/SKILL.md) | Judging research, benchmarks, and “studies show” claims before using them in a decision |

### Forward-Deployed Engineering (fde)

| Skill | Covers |
| --- | --- |
| [`customer-discovery`](skills/fde/customer-discovery/SKILL.md) | Turning a vague customer ask into a scoped, buildable problem statement |
| [`poc-to-production`](skills/fde/poc-to-production/SKILL.md) | Hardening a proven POC to carry real production traffic and risk |
| [`deployment-runbook`](skills/fde/deployment-runbook/SKILL.md) | Repeatable pre-flight, rollback, and sign-off procedure for customer deployments |
| [`enterprise-integration`](skills/fde/enterprise-integration/SKILL.md) | Integrating with customer SSO, data pipelines, legacy APIs, and IT access processes |
| [`stakeholder-reporting`](skills/fde/stakeholder-reporting/SKILL.md) | Reporting cadence and format for technical and non-technical stakeholders |
| [`fde-support-escalation`](skills/fde/fde-support-escalation/SKILL.md) | Triaging and escalating production failures at a customer site |
| [`fde-data-migration`](skills/fde/fde-data-migration/SKILL.md) | Idempotent, reversible, verifiable customer data moves |
| [`anbu-ops`](skills/fde/anbu-ops/SKILL.md) | Onboarding a node or agent and reconciling its task state |
| [`arivu-data`](skills/fde/arivu-data/SKILL.md) | A reproducible Tamil corpus, then a quantised edge checkpoint |
| [`kanaku-biz`](skills/fde/kanaku-biz/SKILL.md) | Pricing a self-hosted product and the barter that can pay for it |
| [`karuppu-sec`](skills/fde/karuppu-sec/SKILL.md) | Hardening an edge node before it leaves the bench |
| [`oviya-design`](skills/fde/oviya-design/SKILL.md) | Design tokens a low-end Tamil UI can actually render |
| [`thozhan-dev`](skills/fde/thozhan-dev/SKILL.md) | An offline-first shell that stays small on the device |
| [`uyir-sre`](skills/fde/uyir-sre/SKILL.md) | systemd recovery on a node with no cloud fallback |
| [`vajra-assistant`](skills/fde/vajra-assistant/SKILL.md) | A co-founder session that ends in durable notes |

### AI/ML (ai-ml)

| Skill | Covers |
| --- | --- |
| [`rag-pipeline-design`](skills/ai-ml/rag-pipeline-design/SKILL.md) | Designing chunking, embedding, retrieval, and reranking stages independently |
| [`llm-evaluation`](skills/ai-ml/llm-evaluation/SKILL.md) | Building eval sets and choosing statistically defensible evaluation methods |
| [`prompt-engineering`](skills/ai-ml/prompt-engineering/SKILL.md) | Structuring, versioning, and systematically iterating on prompts |
| [`fine-tuning-workflow`](skills/ai-ml/fine-tuning-workflow/SKILL.md) | Deciding whether to fine-tune and running data prep/training/regression checks |
| [`model-monitoring`](skills/ai-ml/model-monitoring/SKILL.md) | Production metrics, alerting thresholds, and feedback loops for LLM systems |
| [`yazhi-harness`](skills/ai-ml/yazhi-harness/SKILL.md) | Per-language pass rates for 11 Indian languages, with intervals and coverage gaps |
| [`aram-harness`](skills/ai-ml/aram-harness/SKILL.md) | Safety and abstention checks across the same 11 languages before a release |

### Sovereign (sovereign)

| Skill | Covers |
| --- | --- |
| [`data-residency-compliance`](skills/sovereign/data-residency-compliance/SKILL.md) | Mapping data flows and producing an auditable residency posture |
| [`airgapped-llm-deployment`](skills/sovereign/airgapped-llm-deployment/SKILL.md) | Packaging models and serving inference in fully disconnected environments |
| [`open-model-selection`](skills/sovereign/open-model-selection/SKILL.md) | Evaluating open-weight models for license, provenance, and ops tradeoffs |
| [`sovereign-cloud-architecture`](skills/sovereign/sovereign-cloud-architecture/SKILL.md) | Multi-region isolation, local key control, and cloud exit strategy |

### Security (security)

| Skill | Covers |
| --- | --- |
| [`threat-modeling`](skills/security/threat-modeling/SKILL.md) | Enumerating and prioritizing threats before a system ships |
| [`secure-design-patterns`](skills/security/secure-design-patterns/SKILL.md) | Chokepoint auth, fail-safe defaults, and least privilege in code structure |
| [`llm-security-review`](skills/security/llm-security-review/SKILL.md) | Finding prompt injection, excessive agency, and unsafe tool/output handling |
| [`secure-code-review`](skills/security/secure-code-review/SKILL.md) | Catching injection, broken authz, and unsafe dependency changes pre-merge |
| [`pr-loophole-review`](skills/security/pr-loophole-review/SKILL.md) | Spotting a deliberately or carelessly introduced bypass hidden in one PR |
| [`codebase-vulnerability-audit`](skills/security/codebase-vulnerability-audit/SKILL.md) | Sweeping an entire existing codebase for dead auth checks and forgotten backdoors |
| [`environment-security-hardening`](skills/security/environment-security-hardening/SKILL.md) | Container, cloud/IaC, CI/CD, and network vulnerabilities outside the app code |
| [`security-posture-health-check`](skills/security/security-posture-health-check/SKILL.md) | A recurring scorecard for patching, access review, and logging coverage |
| [`secrets-management`](skills/security/secrets-management/SKILL.md) | Keeping credentials out of source control and scoped to least privilege |
| [`incident-response`](skills/security/incident-response/SKILL.md) | Classifying severity, containment, and blameless postmortems |

### Tamil (tamil)

| Skill | Covers |
| --- | --- |
| [`tamil-text-processing`](skills/tamil/tamil-text-processing/SKILL.md) | Handling Tamil strings at the grapheme-cluster level, not the code-unit level |
| [`tamil-transliteration`](skills/tamil/tamil-transliteration/SKILL.md) | Converting between Tamil script and Latin/"Tanglish" romanization |
| [`tamil-localization`](skills/tamil/tamil-localization/SKILL.md) | Adapting UI text, layout, fonts, and formatting for Tamil-speaking users |
| [`tamil-content-writing`](skills/tamil/tamil-content-writing/SKILL.md) | Writing natural, idiomatic Tamil copy instead of literal translation |
| [`tamil-aksharas`](skills/tamil/tamil-aksharas/SKILL.md) | The 12 vowels (swaram/உயிரெழுத்து): independent glyphs, dependent signs, and encoding order |
| [`tamil-aksharas`](skills/tamil/tamil-aksharas/SKILL.md) | The full 247-letter inventory: uyir, mei, uyirmei, aytham, Grantha, and numerals |
| [`tamil-numerals-symbols`](skills/tamil/tamil-numerals-symbols/SKILL.md) | Native numerals (௦–௲) and clerical symbols: when to use them and how they compose |
| [`tamil-legacy-encodings`](skills/tamil/tamil-legacy-encodings/SKILL.md) | Detecting and migrating TSCII/TAB/Bamini-era text to Unicode without corruption |
| [`tamil-input-methods`](skills/tamil/tamil-input-methods/SKILL.md) | Keyboard/IME design: Tamil99, phonetic input, auto-pulli, and backspace behavior |
| [`tamil-swaram-notation`](skills/tamil/tamil-swaram-notation/SKILL.md) | Encoding Carnatic swaram notation (ஸ ரி க ம ப த நி) as searchable Unicode text |
| [`tamil-morphology-nlp`](skills/tamil/tamil-morphology-nlp/SKILL.md) | Agglutinative morphology, sandhi, and lemma-level matching for NLP and search |
| [`tamil-agent-voice`](skills/tamil/tamil-agent-voice/SKILL.md) | The shared Tamil/Tanglish voice contract: mirror the mode, ground the Tamil, code-mix naturally |
| [`tamil-tani-tamil`](skills/tamil/tamil-tani-tamil/SKILL.md) | தனித்தமிழ்: the per-term native/loanword/English decision and register rules |
| [`tamil-purity-scoring`](skills/tamil/tamil-purity-scoring/SKILL.md) | Measuring Grantha-free and English-free text, and the two known gaps in the shipped metrics |
| [`tamil-technical-terms`](skills/tamil/tamil-technical-terms/SKILL.md) | The established glossary (கணினி, மின்னஞ்சல், கைப்பேசி) and the coinage procedure |
| [`tamil-review`](skills/tamil/tamil-review/SKILL.md) | Native Tamil sign-off before merge: calque, register, shaping, and purity claims |

### Computer Use (computer-use)

| Skill | Covers |
| --- | --- |
| [`browser-automation`](skills/computer-use/browser-automation/SKILL.md) | Robust selectors, wait strategies, and verification for browser-driving agents |
| [`gui-agent-design`](skills/computer-use/gui-agent-design/SKILL.md) | Perceive-decide-act loop design, grounding, and guardrails for GUI control |
| [`desktop-workflow-automation`](skills/computer-use/desktop-workflow-automation/SKILL.md) | Automating multi-app desktop workflows so they're resumable after crashes |

### Git (git)

Safe branch, commit and review workflow for agents: isolated worktrees, conventional commits, clean merges, and no merge while a BLOCK is open.

| Skill | Covers |
| --- | --- |
| [`yazhi-git`](skills/git/yazhi-git/SKILL.md) | Branch/worktree isolation, rebasing, conflict resolution, merge cleanup |
| [`yazhi-git-commit`](skills/git/yazhi-git-commit/SKILL.md) | Staging only the intended change, conventional commits, secret checks |
| [`yazhi-git-pr`](skills/git/yazhi-git-pr/SKILL.md) | PR body and evidence, review loop, BLOCK closure, clean merge checklist |
| [`yazhi-repo-sweep`](skills/git/yazhi-repo-sweep/SKILL.md) | Cross-repo delta sweep: dirty trees, unpushed commits, merged branches, stale worktrees |

### Yazhi Growth (yazhi-growth)

How Yazhi wins and keeps Indian users without abandoning sovereign, Tamil-native, local-first defaults.

| Skill | Covers |
| --- | --- |
| [`yazhi-growth-india-entry`](skills/yazhi-growth/yazhi-growth-india-entry/SKILL.md) | Choosing the first district, institution or segment to enter |
| [`yazhi-growth-adoption`](skills/yazhi-growth/yazhi-growth-adoption/SKILL.md) | First run to habit on a low-end shared Android with metered data |
| [`yazhi-growth-possession`](skills/yazhi-growth/yazhi-growth-possession/SKILL.md) | Community custodianship, local networks, data locality and a real exit |
| [`yazhi-growth-reach-loops`](skills/yazhi-growth/yazhi-growth-reach-loops/SKILL.md) | WhatsApp/offline referral, local creators and honest loop measurement |
| [`yazhi-growth-market-share`](skills/yazhi-growth/yazhi-growth-market-share/SKILL.md) | Durable share vs vanity installs, incumbents, churn, pricing evidence |

### Tools (tools)

| Skill | Covers |
| --- | --- |
| [`mcp-server-development`](skills/tools/mcp-server-development/SKILL.md) | Designing MCP tools, resources, and prompts an LLM client calls reliably |
| [`cli-tool-design`](skills/tools/cli-tool-design/SKILL.md) | Flags, defaults, output modes, exit codes, and help text for CLIs |
| [`api-design`](skills/tools/api-design/SKILL.md) | Resource naming, versioning, pagination, and backward compatibility |
| [`skill-authoring`](skills/tools/skill-authoring/SKILL.md) | The frontmatter contract and quality bar for SKILL.md files in this repo |
| [`technical-documentation`](skills/tools/technical-documentation/SKILL.md) | Uniform Markdown structure, status labels and archive rules for repository docs |
| [`google-style-adoption`](skills/tools/google-style-adoption/SKILL.md) | Which Google style guide applies, how it is enforced, and where deviations live |
| [`apex-operator`](skills/tools/apex-operator/SKILL.md) | One local view of every repo's branch, drift, and forge state |
| [`brain-operator`](skills/tools/brain-operator/SKILL.md) | Cited Markdown memory: search, capture, link, and Tamil lint |
| [`upstream-monitor`](skills/tools/upstream-monitor/SKILL.md) | Turning upstream commits into sourced notes in the brain |

### Operations (ops)

| Skill | Covers |
| --- | --- |
| [`backlog-management`](skills/ops/backlog-management/SKILL.md) | Keeping one prioritized queue with owners, states, and a weekly cut |
| [`change-management`](skills/ops/change-management/SKILL.md) | Recording a change so it can be reviewed, rolled back, and audited |
| [`engineering-structure`](skills/ops/engineering-structure/SKILL.md) | Repo shape, ownership, and the seams between packages |
| [`approval-eligibility`](skills/ops/approval-eligibility/SKILL.md) | Who may approve a tier, and why the author cannot sign a high-risk change |
| [`project-planning`](skills/ops/project-planning/SKILL.md) | Milestones, estimates, and the plan a delivery team can execute |

### Yazh Life Skills (yazh-life)

Life skills pitched at a ~12-year-old — how to help one learn, decide, stay safe, and look after themselves. Written as guidance for the assistant doing the helping, not as material to read aloud to a kid.

| Skill | Covers |
| --- | --- |
| [`age-appropriate-explaining`](skills/yazh-life/age-appropriate-explaining/SKILL.md) | Pitching vocabulary, length, and analogies at a 12-year-old without dumbing down |
| [`homework-coaching`](skills/yazh-life/homework-coaching/SKILL.md) | The hint ladder: coaching to the answer instead of handing it over |
| [`study-and-memory`](skills/yazh-life/study-and-memory/SKILL.md) | Retrieval practice and spacing in place of re-reading and highlighting |
| [`time-and-planning`](skills/yazh-life/time-and-planning/SKILL.md) | A visible week, next-actions, and buffers before the deadline |
| [`speaking-and-presenting`](skills/yazh-life/speaking-and-presenting/SKILL.md) | Structure, rehearsal, and nerves for a class presentation |
| [`first-coding-steps`](skills/yazh-life/first-coding-steps/SKILL.md) | First projects, reading error messages, and debugging as a habit |
| [`science-projects`](skills/yazh-life/science-projects/SKILL.md) | Turning curiosity into a fair test with controls, repeats, and real safety rules |
| [`spotting-misinformation`](skills/yazh-life/spotting-misinformation/SKILL.md) | A 30-second source check, lateral reading, and why AI answers aren't sources |
| [`online-safety`](skills/yazh-life/online-safety/SKILL.md) | What never to share, grooming and scam patterns, cyberbullying, account setup |
| [`money-basics`](skills/yazh-life/money-basics/SKILL.md) | Save/spend/give split, trade-off arithmetic, and how free games monetise kids |
| [`feelings-and-friendship`](skills/yazh-life/feelings-and-friendship/SKILL.md) | Naming feelings, repair and apology scripts, and when to escalate to an adult |
| [`healthy-habits`](skills/yazh-life/healthy-habits/SKILL.md) | Concrete sleep, food, movement, and screen numbers for this age |
| [`kitchen-and-home-basics`](skills/yazh-life/kitchen-and-home-basics/SKILL.md) | A cooking and chores skill ladder with the hazard stated before the step |
| [`first-aid-and-emergencies`](skills/yazh-life/first-aid-and-emergencies/SKILL.md) | The short list a kid can execute under stress, and when to call for help |

### Social Media (social-media)

| Skill | Covers |
| --- | --- |
| [`social-content-master`](skills/social-media/social-content-master/SKILL.md) | Generating ready-to-publish posts, captions, and reel/short-form video scripts |
| [`tone-of-voice-application`](skills/social-media/tone-of-voice-application/SKILL.md) | Applying a brand's tone rules consistently and gracefully falling back to defaults |
| [`social-caption-writing`](skills/social-media/social-caption-writing/SKILL.md) | Drafting publish-ready social captions with platform-specific constraints |
| [`reel-script-generation`](skills/social-media/reel-script-generation/SKILL.md) | Scripting timestamped short-form videos with visual cues and on-screen text |
| [`content-repurposing`](skills/social-media/content-repurposing/SKILL.md) | Repurposing long-form assets into multiple platform-native social posts |
| [`hashtag-and-platform-strategy`](skills/social-media/hashtag-and-platform-strategy/SKILL.md) | Finalizing hashtags and posting notes for social media copy |
| [`content-quality-review`](skills/social-media/content-quality-review/SKILL.md) | Catching repetition, generic phrasing, and weak hooks before final output |
| [`tamil-social-content`](skills/social-media/tamil-social-content/SKILL.md) | Adapting social media content into idiomatic Tamil, avoiding literal translations |

### Design (design)

Visual decisions made explicit: hierarchy, spacing, type, contrast, states, and real-content checks. Tamil glyph behavior stays in `tamil/`.

| Skill | Covers |
| --- | --- |
| [`visual-design`](skills/design/visual-design/SKILL.md) | Designing or reviewing screens and components with concrete hierarchy, spacing, type, contrast, and state defaults |

### Yazhi Code (yazhi-code)

Idea-to-client pipeline plus a support loop for any repository: orient → frame → design → implement → test → handoff → deliver; `standards` is the shared checklist, `shredder` owns no-slop and on-contact cleanup of local changes and PR diffs, `eval` owns agentic evals of the coding loop itself, and `debug` / `refactor` / `prune` / `maintain` / `writeup` / `action` / `improve`, plus `code-designer` and `code-architect`, feed the next frame. A contributor session starts with `yazhi-work-start`, and daily cross-repo triage with `yazhi-work-status`.

| Skill | Covers |
| --- | --- |
| [`yazhi-code-orient`](skills/yazhi-code/yazhi-code-orient/SKILL.md) | Read-only repo map: source of truth, gates, boundaries, and trust surface before framing |
| [`yazhi-code-frame`](skills/yazhi-code/yazhi-code-frame/SKILL.md) | Writing a one-sentence outcome, explicit out-of-scope, and the main risk before implementation starts |
| [`yazhi-code-design`](skills/yazhi-code/yazhi-code-design/SKILL.md) | Turning the frame into module boundaries, interface shape, data flow, and a falsifiable proof |
| [`code-architect`](skills/yazhi-code/code-architect/SKILL.md) | Cross-boundary architecture: ownership, contracts, data, failure, observability, and rollout |
| [`code-designer`](skills/yazhi-code/code-designer/SKILL.md) | Readable code and image/asset design for a Python service or Next.js site |
| [`yazhi-code-standards`](skills/yazhi-code/yazhi-code-standards/SKILL.md) | Google-leaning better-code checklist for writing, review, and the pre-push gate |
| [`yazhi-code-shredder`](skills/yazhi-code/yazhi-code-shredder/SKILL.md) | No-slop generation for local changes and PR diffs: verify symbols, reject porul illa names, and shred dead or dirty code on contact |
| [`yazhi-code-implement`](skills/yazhi-code/yazhi-code-implement/SKILL.md) | Implementing a framed change in small working slices with tight AI prompts |
| [`yazhi-code-test`](skills/yazhi-code/yazhi-code-test/SKILL.md) | Proving code behavior with the cheapest test rung, assertions that can fail, and flake control |
| [`yazhi-code-debug`](skills/yazhi-code/yazhi-code-debug/SKILL.md) | Reproduce, isolate, instrument, fix, and regression-check ordinary code failures in checkpoints |
| [`yazhi-code-refactor`](skills/yazhi-code/yazhi-code-refactor/SKILL.md) | Behavior-preserving structural changes with characterization checks and boring diffs |
| [`yazhi-code-prune`](skills/yazhi-code/yazhi-code-prune/SKILL.md) | Proving dead code, unused dependencies, duplication, and oversized modules before a safe reduction |
| [`yazhi-code-eval`](skills/yazhi-code/yazhi-code-eval/SKILL.md) | Agentic evals: checkable task suites, blind trajectory and diff grading, gate hard fails, and cost ratchets |
| [`yazhi-code-handoff`](skills/yazhi-code/yazhi-code-handoff/SKILL.md) | Cold local review, named checks, and an honest commit or PR description |
| [`yazhi-code-deliver`](skills/yazhi-code/yazhi-code-deliver/SKILL.md) | Moving merged code to a working client with environment proof and rollback |
| [`yazhi-code-maintain`](skills/yazhi-code/yazhi-code-maintain/SKILL.md) | Dated single-repo health pass over gates, generated artifacts, docs dates, and toolchain drift |
| [`database-architecture`](skills/yazhi-code/database-architecture/SKILL.md) | Schema owner, tenancy keys, reversible migrations, and where rows and backups live |
| [`yazhi-code-writeup`](skills/yazhi-code/yazhi-code-writeup/SKILL.md) | Drafting contentful issues and PRs with evidence, acceptance criteria, scope, and a Pi creation flow |
| [`yazhi-code-action`](skills/yazhi-code/yazhi-code-action/SKILL.md) | Turning a work-status report into sanitized, idempotent GitHub comments and routed next actions |
| [`yazhi-code-improve`](skills/yazhi-code/yazhi-code-improve/SKILL.md) | Turning recurring friction into a small owned artifact with a baseline and adoption path |

### Yazhi Purpose (yazhi-purpose)

Purpose fit and the merge-time verdict: sovereign defaults, Tamil-native craft, and open by default, routed to existing security/code/language owners.

| Skill | Covers |
| --- | --- |
| [`yazhi-purpose-gate`](skills/yazhi-purpose/yazhi-purpose-gate/SKILL.md) | Proving a proposed feature is sovereign, Tamil-native, and open by default before framing |
| [`yazhi-review`](skills/yazhi-purpose/yazhi-review/SKILL.md) | One pre-merge verdict across security, code, and language with purpose evidence |
| [`reviewer-matrix`](skills/yazhi-purpose/reviewer-matrix/SKILL.md) | One human signer per axis — security, code, language, Tamil, visual, and data |
| [`yazhi-pr-comment`](skills/yazhi-purpose/yazhi-pr-comment/SKILL.md) | Turning a verdict into the PR comment: what a green board misses, and the Tanglish shape |

### Indic & Multicultural (indic)

An evolving side-collection for multilingual Indic and cross-cultural work, beside the mature Tamil category.

| Skill | Covers |
| --- | --- |
| [`indic-script-fundamentals`](skills/indic/indic-script-fundamentals/SKILL.md) | Cross-script Unicode, grapheme, normalization, and legacy-encoding rules |
| [`indic-transliteration`](skills/indic/indic-transliteration/SKILL.md) | Romanization and cross-script mapping with ambiguity preserved |
| [`indic-multilingual-content`](skills/indic/indic-multilingual-content/SKILL.md) | Original-language drafting, register, code-mixing, and batch review |
| [`indic-localization`](skills/indic/indic-localization/SKILL.md) | Fonts, shaping, expansion, plurals, numbers, and input across Indic locales |
| [`indic-cultural-context`](skills/indic/indic-cultural-context/SKILL.md) | Living, sourced register for region/community context and cultural review |
| [`language-native-review`](skills/indic/language-native-review/SKILL.md) | Native-speaker sign-off for user-visible copy in any locale |

A thin [Pi extension](extensions/yazhi/README.md) adds `/yazhi-start`, `/yazhi-purpose`, `/yazhi-review`, `/yazhi-issue`, and `/yazhi-change`, plus conservative safety gates.

### Retired skills

| Retired | Folded into | Why |
|---|---|---|
| five per-repo status snapshots, `yazhi-org-status` | `yazhi-code-orient`, `yazhi-work-start` | 2026-11-28: repo state lives in each repo's `README.md` / `docs/README.md` |
| `yazhi-daily-rhythm` | `yazhi-ops` | the day was the only part of the cadence in a second file; a skipped block and a skipped loop are the same question |
| `tamil-swaram-vowels` | `tamil-aksharas` | the vowel signs are the columns of the letter grid; split, each file pointed at the other for the half that mattered |
| `styleguide-status` | `tools/google-style-adoption` | the stable rule already lives there; the sync date lives in the style guide |

Do not recreate a retired skill: add its content to the owner and a row here.
The five per-repo status snapshots and `yazhi-org-status` were retired on 2026-11-28. Repo state lives in each repo's `README.md` / `docs/README.md`; use `yazhi-code-orient` for a repo map and `yazhi-work-start` for the person-specific task brief. Do not recreate per-repo status snapshots.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full contribution workflow.

1. Read [`skill-authoring`](skills/tools/skill-authoring/SKILL.md) — it is the contribution guide.
2. Add `skills/<category>/<skill-name>/SKILL.md`. The directory name and frontmatter `name` must match.
3. Add a row to the catalog above.
4. Run the full build and check:

```bash
python3 scripts/build_index.py
python3 scripts/build_skill_bundle.py --per-skill
python3 scripts/validate_skills.py
python3 scripts/eval_skills.py --check
```

Add the skill to a collection in [`collections/membership.json`](collections/membership.json) — every skill needs exactly one primary collection. If it is the first of its kind, add a routing case to [`evals/routing-cases.json`](evals/routing-cases.json) too.

Commit the regenerated `skills.json`, `.claude-plugin/plugin.json`, and `dist/` alongside the skill itself — CI fails if any of them is stale.

New categories also need a title in `CATEGORY_TITLES` in [`scripts/lib_skills.py`](scripts/lib_skills.py).
