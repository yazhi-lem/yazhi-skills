---
name: yazhi-git-pr
description: Use when opening, reviewing, rebasing or merging a pull request. Keeps the PR small, makes the evidence visible, and merges only after every BLOCK is closed.
---

# Pull requests and clean merges

A PR is a decision document, not a dump of commits. The reviewer should be able
to answer "what changed, why, how do I know it works, what is still missing" in
one read.

## Opening

1. **Choose the base.** `main` for normal work; the parent branch for a stack.
   Say "stacked on #N" in the body so a green board is not mistaken for a gate.
2. **Keep it small.** One logical change. If the diff is over ~300 lines or
   mixes concerns, split it before asking for review.
3. **Write the body:**
   ```markdown
   ## What
   ## Why
   ## Test plan      # the command and the result
   ## Evidence       # failing test now green, screenshot, report
   ## Gaps / risk    # what this does not cover
   ```
4. **Request the right reviewer**, not the whole team. Name the owner for auth,
   secrets, CI, migrations or any large diff.
5. **Never describe a test as passing without the command.** "Tests pass" is
   not evidence.

## Review loop

- Read every comment before changing code.
- Use the `yazhi-pr-comment` tags: **BLOCK**, **JUSTIFICATION**, **SUGGESTION**,
  **NIT**, **QUESTION**, **PRAISE**, **FOLLOW-UP**.
- A **BLOCK** is not closed by a reply; it is closed by a change or an explicit
  waiver from the owner.
- If a reviewer approved but the comment says "blocked by", treat it as open and
  ask for a corrected review.
- Rebase your own branch onto `origin/main`; re-run the smallest test that
  proves the review fix. Do not force-push a branch with an active reviewer
  without saying why.

## Merge

Merge only when all of these are true:

- the diff is the one reviewed (no unreviewed commits after approval);
- no **BLOCK** is open;
- the required check ran on **this head SHA** (a green preview is not a test);
- the PR body names the evidence and the remaining gaps;
- the base branch is correct.

Use the repository's merge style. Do not merge someone else's PR without their
request or an explicit instruction. After merge, fetch and confirm the result:

```bash
git fetch origin
git log --oneline origin/main -3
```

Then remove the worktree and local branch. Record follow-ups as issues, not as
comments on a merged PR.

| Gate | Evidence |
|---|---|
| Diff reviewed | Head SHA unchanged since approval |
| Tests run | The command and its result in the PR |
| BLOCKs closed | Every BLOCK has a change or a written waiver |
| Check ran here | A check run on this head SHA, not a preview |
| Merge landed | Merge commit visible on `origin/main` |

## Clean-merge checklist

- [ ] Rebased or merged current `main`; conflicts resolved by intent.
- [ ] Test command re-run on the final head.
- [ ] No secret, generated bundle or unrelated data in the diff.
- [ ] BLOCK comments closed; APPROVED review matches the head.
- [ ] Merge commit visible on `origin/main`.
- [ ] Worktree and branch cleaned up.

## Anti-patterns

- Merging on the approval state while a BLOCK comment is unresolved.
- Treating a skipped or missing check as a pass.
- Rebasing a shared branch to make the diff look cleaner.
- A PR body that says "misc fixes" and leaves the reviewer to guess.
- Deleting the branch before confirming the merge landed.

Pair with `yazhi-git` for isolation, `yazhi-git-commit` for the commit, and
`yazhi-pr-comment` for the exact tags.
