---
name: yazhi-git
description: Use when an agent is about to branch, worktree, rebase, resolve a conflict, or merge in a Yazhi repository. Keeps the change isolated, main releasable, and the next agent's tree clean.
---

# Yazhi Git workflow

Git is the shared state. Treat every command that rewrites or publishes history as a
change to someone else's workspace, not a local convenience.

## Rules

- **`main` is releasable and protected.** Do not commit, merge or rebase onto it
  from an agent session. Work on a short-lived branch or worktree and open a PR.
- **One logical change per branch.** If the diff grows a second concern, split it.
- **Never force-push a shared branch.** Force-with-lease only on your own PR
  branch, and say why in the PR.
- **Do not merge with an open BLOCK.** An `APPROVED` review that also says
  "blocked by" is contradictory; resolve the block or get an explicit waiver.
- **Do not leave a dirty tree.** A later agent inherits it and commits your
  unfinished work.

| Situation | Do |
|---|---|
| New change | Worktree from `origin/main`, new short-lived branch |
| Review fix | Worktree from the PR head; do not reuse an unrelated tree |
| Branch behind | Rebase your own branch; merge `origin/main` if it is shared |
| Conflict | Read both intents, keep both, re-run the covering test |
| Merge done | Fetch, confirm the merge commit, remove the worktree |

## Workflow

1. **Inspect before acting.**
   ```bash
   git status --short
   git branch --show-current
   git worktree list
   git log --oneline -5
   ```
   If `git rev-parse --git-dir` differs from `--git-common-dir`, you are already
   in a worktree. Do not create another one.
2. **Isolate.** Create a worktree from the correct base:
   ```bash
   git fetch origin
   git worktree add /tmp/<repo>-<slug> -b <type>/<slug> origin/main
   ```
   Use `origin/main` for a new change, or the PR head for a review fix.
3. **Keep the base current.** Rebase only your own branch:
   ```bash
   git fetch origin
   git rebase origin/main
   ```
   If the branch is shared or already reviewed, merge `origin/main` instead and
   say why. Never rewrite a branch someone else is reviewing without asking.
4. **Resolve conflicts by intent.** Read both sides; keep both behaviours unless
   one is explicitly replaced. Re-run the tests that cover the conflict. A
   conflict resolved by deleting the other side needs a written reason.
5. **Commit locally, publish deliberately.** Stage only the files this change
   owns. Do not push or open a PR unless the task asks for it.
6. **Clean up.** After merge:
   ```bash
   git worktree remove /tmp/<repo>-<slug>
   git branch -d <type>/<slug>
   ```
   A merged remote branch is deleted by the PR merge, not by a local guess.

## Safety checks

- `git diff --cached` before every commit: no secret, token, phone number,
  generated artefact or unrelated data file.
- `git diff --stat origin/main...HEAD`: the PR is the size you think it is.
- After a merge, fetch `origin/main` and confirm the merge commit exists; do
  not trust the green button as evidence.
- After a rebase, re-run the smallest test that proves the change.

## Anti-patterns

- Working in the main checkout, then committing someone else's dirty files.
- Using `git add -A` in a repo with generated data, logs or another agent's work.
- `git push --force` on a branch with an open review.
- Resolving a conflict by taking "ours" without reading "theirs".
- Merging because the board is green when the gate never ran on this head.
- Leaving the worktree or branch behind for the next person to discover.

Pair with `yazhi-git-commit` for the commit and `yazhi-git-pr` for the review and
merge loop.
