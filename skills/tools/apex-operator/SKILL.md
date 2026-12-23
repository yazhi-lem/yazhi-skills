---
name: apex-operator
description: Use when you need to inspect or maintain the health of the whole Yazhi workspace — every repo's branch/dirty/ahead-behind state, the sovereign forge, brain availability, root-repo gitlink drift, and the daily scan. Apex is the local operator/monitor at <workspace>/Yazhi/apex; prefer it over ad-hoc git commands across repos.
---

The Yazhi workspace is a set of independent git repos plus an umbrella `yazhi.git`
that pins most of them as gitlinks. Doing `cd` + `git status` in each is slow and
error-prone. **Apex** (`<workspace>/Yazhi/apex/bin/apex`) is the single local view.

## Workflow

1. **Look before you touch.** `apex status` prints one row per manifest entry:
   branch, short HEAD, dirty count, `↑ahead↓behind` vs upstream, `forge↑a↓b` vs
   the sovereign remote, and `PIN-DRIFT` for gitlinks whose recorded SHA differs
   from the child's `HEAD`. Add `--json` for a stable schema when scripting.
2. **Check the plumbing once per session.** `apex doctor` verifies the manifest,
   forge reachability (a `403 auth-gated` is *healthy* — Gitea is up but the API
   needs a session), the brain binary, the monitor binary, and `gh auth`.
3. **Fetch, don't guess.** `apex fetch` runs `git fetch --all --prune --tags`
   across every repo. `apex fetch <name>` limits to one.
4. **Mirror to the forge.** `apex push --dry-run` then `apex push` pushes each
   forge-backed repo's current branch to the `sovereign` remote. Never touches
   GitHub.
5. **Reconcile the umbrella.** After children move, `apex reconcile` shows which
   gitlinks drifted; `apex reconcile --apply` stages the new SHAs with
   `update-index --cacheinfo 160000,...`. Then commit the umbrella repo — apex
   will not commit for you.
6. **Delegate, don't duplicate.** `apex monitor <args>` runs the upstream scan;
   `apex brain <args>` runs the brain CLI. Apex owns no state — the brain is the
   memory, `repos.manifest.yaml` is the plan, git is the truth.
7. **Let it run itself.** `apex maintain` = fetch → (push) → (reconcile) →
   monitor run → brain digest → `daily/` health note. A systemd user timer
   (`apex-maintain.timer`, 07:30) does this daily.

## Reading the output

| Column / marker | Meaning |
|---|---|
| `branch`, `HEAD` | current branch and short commit |
| `dirty=N` | N changed/untracked paths in that repo |
| `↑N↓M` | N ahead of / M behind your upstream |
| `forge↑N↓M` | same against the sovereign remote; a `↓` means the forge has work you have not pulled |
| `PIN-DRIFT` | the umbrella pins an old SHA for that child; resolve with `apex reconcile --apply` |
| `ERROR missing` / `ERROR not a git repo` | wrong manifest path, or `track: subrepo` on a plain directory (use `track: local`) |

## Rules

- **No destructive default.** `push` and `reconcile` are explicit; `reconcile`
  only stages, never commits. `maintain --push --reconcile` is opt-in.
- **Manifest is the plan.** Add/remove a repo by editing `repos.manifest.yaml`,
  not by `git submodule`-ing it.
- **The brain is the memory.** If you learn something durable about stack health,
  `apex brain capture ...` it with a `source:` — do not keep a parallel note.
- **Cron-safe.** `apex` runs as your user, uses the ambient `gh` keyring and the
  local forge; it never asks for a password.

## Anti-patterns

- Running `git push` per repo by hand — use `apex push`.
- Treating `403 auth-gated` as the forge being down.
- Editing root gitlinks by hand instead of `apex reconcile`.
- Assuming a ` M repos/x` in the umbrella means a broken submodule — it is just a
  pin that has moved.

## Related

| Skill | Why it is linked |
| --- | --- |
| [`upstream-monitor`](../upstream-monitor/SKILL.md) | what to read when the workspace is healthy |
| [`yazhi-work-status`](../../yazhi-org/yazhi-work-status/SKILL.md) | what the plan says before you touch a repo |

Memory is a separate tool: `apex brain <args>` passes through to it, but the read/search/capture routine lives in `brain-operator`.
