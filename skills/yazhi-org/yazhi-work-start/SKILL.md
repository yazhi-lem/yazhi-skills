---
name: yazhi-work-start
description: Use when a named contributor starts a session and needs their identity, role, startup pillar, repository, and task focus settled before touching code. Reads the Plane tracker and repository metadata to produce one start brief and one first move; it does not edit code or change tracker state.
---

Re-deriving the person, the owner, and today's task costs an hour. Plane names the person and the task; local logs add repo, action, and skill counts only. Plane is read-only.

## Workflow

1. **Resolve the person, not “the contributor”.** Use an email or member ID, else match `git config user.email` and `gh api user --jq .login` to Plane. Read `agents/<name>.md` and name the person, role, and pillar.
2. **Check tracker freshness.** If the newest issue `updated_at` is older than 24h, mark `tracker: stale` and use GitHub plus the repo docs.
3. **Pull the person's queue.** Keep Plane issues in `backlog`, `unstarted`, `started`, and `triage`. Overdue means a target date before today. Add open authored PRs and unreviewed repo PRs older than 48h.
4. **Map to one surface.** Use the task's project for the repo. Run `git status --short`, `git branch --show-current`, and `git rev-parse --short HEAD`. Non-code work sets `repo: none` and names the artifact.
5. **Choose one task inside their decision rights.** Order: overdue urgent issue, current cycle, 48h review breach, recent repo issue. A tie shows three and asks. No task means `task: none`.
6. **Write the brief.** Save `docs/reports/work-start/YYYY-MM-DD-<slug>.md` with the fields below, an IST date, and `tracker: live|stale`.
7. **Load only the first context.** Read the repo `README.md` and the first file the task names. Run the smallest build or test if it is cheap. Full map: `yazhi-code-orient`.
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
| Pattern (local agents) | 7-day repos, top 3 actions, most-used skill (counts only) |
| Out of scope | What not to touch |

## Plane reads

```bash
: "${PLANE_BASE_URL:=https://api.plane.so}"
: "${PLANE_WORKSPACE:?set PLANE_WORKSPACE}"
: "${PLANE_API_TOKEN:?set PLANE_API_TOKEN}"
curl -fsS -H "X-API-Key: $PLANE_API_TOKEN" \
  "$PLANE_BASE_URL/api/v1/workspaces/$PLANE_WORKSPACE/projects/"
```

## Local agent patterns

Read counts and names only from `$CLAUDE_DIR/projects/`, `$CLAUDE_DIR/history.jsonl`, `$PI_DIR/sessions/`, `$PI_DIR/skills/`, and `<repo>/.pi/` or `<repo>/CLAUDE.md`. Record 7-day repos, the top 3 actions, and the most-used skill. Never open a prompt, a secret, or customer text.

## Anti-patterns

- **Reading private session content.** A log is a count, not a diary.
- **Guessing the person from a name.** Two contributors can share a name; show candidates and ask.
- **Generic contributor brief.** No named person, pillar, and decision rights is a rumor with a date.
- **Reading the whole roster.** One person's agent file, not all eighteen. The roster is a lookup.

For the repo map see `yazhi-code-orient`; for framing see `yazhi-code-frame`; for the cross-repo queue see `yazhi-work-status`; for GitHub actions see `yazhi-code-action`; for routing see `yazhi-agency`.
