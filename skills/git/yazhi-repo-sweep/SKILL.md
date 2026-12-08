---
name: yazhi-repo-sweep
description: Use when someone asks what has changed across the workspace — what is dirty, unpushed, behind, or already merged — before a rebase, a handoff, a plan reset, or a session that opens with "get my local changes". Produces one dated table per repository and deletes nothing without a named yes.
---

A workspace of a dozen clones drifts in four directions at once: uncommitted edits nobody remembers, commits pushed to nowhere, branches already merged on the remote, and worktrees left behind by another agent. Asking an agent for "my local changes" without a shape gets a wall of raw status output. This skill fixes the shape: one table, one date, one decision per row.

## The four axes

| Axis | How to read it | Why it matters |
|---|---|---|
| Dirty | Porcelain status count per clone, and whether those paths are the ones the current task expects | A dirty tree is another agent's unfinished work; committing it sweeps their fix into your PR |
| Unpushed | Log of the current branch against its upstream, plus branches with no upstream at all | Unpushed commits exist only on this disk, and a disk is not a backup |
| Behind | Ahead/behind count against the default branch | A branch twenty commits behind is not green, whatever CI said on its base |
| Deletable | Branch list with upstream gone, and worktrees pointing at a missing directory | Leftovers are why the branch list stopped being readable |

## Workflow

1. **Fix the scope and the date.** List every clone under the workspace root and record the sweep time in IST. A sweep without a timestamp is a claim nobody can re-check.
2. **Prune every remote first,** then record each repository's branch, upstream, and ahead/behind against its default branch.
3. **Count, do not dump.** Per repository: dirty file count, unpushed commit count, branches with no upstream, branches whose upstream is gone, worktrees pointing at a missing path.
4. **Separate contact from dirt.** A path touched in the last hour is probably live work; the same path dirty for a week is forgotten. Compare the dirty list with the newest commit's touched paths before calling anything abandoned.
5. **Read the diff before judging it.** A stat summary first, then only the hunks that decide whether the change is finished, half-finished, or noise.
6. **Publish one table, oldest drift first.** Columns: repository, branch, dirty, unpushed, behind, deletable, and one sentence on what the owner should decide.
7. **Propose the deletions, do not perform them.** Every delete, stash, or reset names the exact ref and waits for a named yes. Anything marked deletable gets the merged-and-pushed check first.
8. **Hand off the residue.** If the sweep finds work that is real but unfinished, write it into the plan or the tracker, so the next session does not rediscover it as a mystery diff.

## What is safe to do without asking

| Action | Safe | Needs a yes |
|---|---|---|
| Fetch with prune | yes | — |
| Delete a branch merged into the default branch and with no upstream | — | yes, per branch |
| Delete a branch merged only locally | never | it may hold the only copy |
| Stash a dirty tree to read it | yes, if you say so | dropping the stash |
| Remove a stale worktree holding no uncommitted files | — | yes |
| Force-push, rebase, or reset | never | — |

## Anti-patterns

- **Reporting raw status output as a summary.** Forty lines of porcelain is not a decision; the table is.
- **Committing a tree you did not dirty.** It sweeps another agent's in-flight fix into your branch, and shows up as an unrelated diff at review time.
- **Deleting merged branches without checking the push.** Merged locally means the merge commit exists here, not that the remote has it.
- **Treating ahead and behind as symmetric.** Behind is a correctness risk, ahead is a backup risk; they are two different problems.
- **Sweeping only the repository you are in.** The question is always workspace-wide, and the oldest drift is rarely in the current directory.

Read before writing: `yazhi-git` for one repository's branching rules, `org-repo-audit` for the docs-side inventory, `yazhi-work-status` for the PR and issue queue this table complements.
