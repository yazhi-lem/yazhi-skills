---
name: yazhi-work-start
description: Use when a named contributor starts a session and needs their identity, role, startup pillar, repository, and task focus settled before touching code. Reads the Plane tracker and repository metadata to produce one start brief and one first move; it does not edit code or change tracker state.
---

Memory costs an hour to re-derive who you are, what you own, and which task is due. This skill resolves the person against Plane, picks one task and one repo, and writes a brief the chain can execute. Plane is read-only.

Plane is the source of truth for the member, issue, project, and repo mapping; if stale, fall back to GitHub and the repo docs.

## Workflow

1. **Resolve the person, not “the contributor”.** Use an explicit email or member ID. Otherwise match `git config user.email` and `gh api user --jq .login` to Plane members. Read `agents/<name>.md`; name the person, role, and pillar.
2. **Check tracker freshness.** Read the newest issue `updated_at` or the last webhook time. If it is older than 24h, mark `tracker: stale` and fall back to GitHub and repo docs.
3. **Pull the person's queue, filtered by role.** Read Plane projects, then their issues; keep state groups `backlog`, `unstarted`, `started`, and `triage`. Overdue is a target date before today. Add open authored PRs, plus repo PRs with no review over 48h old.
4. **Map to one surface.** Use the task's project for the repo and checkout path. Run `git status --short`, `git branch --show-current`, and `git rev-parse --short HEAD`. For non-code, set `repo: none` and name the artifact.
5. **Choose one task inside their decision rights.** Priority: overdue urgent/high issue, then current cycle, then 48h review breach, then recent repo issue. If two tie, show three and ask. No task means `task: none`; do not invent work.
6. **Write the brief.** Save `docs/reports/work-start/YYYY-MM-DD-<slug>.md` with the fields below, IST date, and `tracker: live|stale`.
7. **Load only the first context.** Read the repo's `README.md` or `docs/README.md`, and the first file named by the task. Run the smallest build/test gate if cheap. Full map: `yazhi-code-orient`.
8. **Hand off by pillar.** Company work goes to the matching `startup-*` skill; code to `yazhi-code-frame`; review to `yazhi-work-status`. No code edits or Plane writes.

## Individual resolution

| People | Owns | Startup pillars | Decision rights |
|---|---|---|---|
| `vajra`, `agam` | Architecture, sovereign tooling | `startup-opportunity`, `startup-resource-advantage`, `startup-bricolage` | Boundary, sequence, local-first infrastructure |
| `thozhar`, `minnal`, `nilavu`, `thendral`, `arivu` | Code bench, data | `startup-lean-learning`, `startup-bricolage`, `startup-evidence` | Implementation, review, batch tasks, data contracts |
| `uyir`, `oviya` | Social, design lead | `startup-opportunity`, `startup-business-model` | Integration, GTM fit, design review |
| `karuppu` | Security | `startup-evidence`, `startup-resource-advantage` | Security and trust gates |
| `kanaku`, `anbu` | Business, operations | `startup-business-model`, `startup-ecosystem`, `startup-firm-drivers` | Pricing, market entry, hiring, cadence |
| `muthu`, `kalvettu`, `solai`, `then`, `olai`, `nigandu` | Tamil history bench | `tamil-tani-tamil`, `tamil-content-writing`, `org-doc-authoring` | Source dating, transliteration, citation |

## Start brief

| Field | Content |
|---|---|
| Person | Member ID, display name, email, agent file, focus |
| Role and pillar | One owned pillar from the table and the decision it carries |
| Decision rights | Can decide / must ask / must not touch |
| Task | One issue ID, title, source, target date, priority |
| Why today | Overdue, due, review SLA, or blocker |
| Surface | Repo, branch, HEAD, clean/dirty; or `none` + artifact |
| Done when | Issue acceptance criterion or tracker checklist |
| First file | Path and why it is first |
| First command | Smallest build or test command |
| Review queue | PRs in the person's repos past 48h |
| Provenance | IST date, `tracker: live|stale`, last update |
| Out of scope | What not to touch |

## Plane reads

```bash
: "${PLANE_BASE_URL:=https://api.plane.so}"
: "${PLANE_WORKSPACE:?set PLANE_WORKSPACE}"
: "${PLANE_API_TOKEN:?set PLANE_API_TOKEN}"
curl -fsS -H "X-API-Key: $PLANE_API_TOKEN" \
  "$PLANE_BASE_URL/api/v1/workspaces/$PLANE_WORKSPACE/projects/"
```


## Anti-patterns

- **Guessing the person from a name.** Two contributors can share a name; show candidates and ask.
- **Generic contributor brief.** “The contributor” without a named person, pillar, and decision rights is a rumor with a date.
- **Reading the whole roster.** Read one person's agent file, not all eighteen; the roster is a lookup, not a briefing.

For the repo map see `yazhi-code-orient`; for framing see `yazhi-code-frame`; for the cross-repo queue see `yazhi-work-status`; for GitHub actions see `yazhi-code-action`; for routing see `yazhi-agency`.
