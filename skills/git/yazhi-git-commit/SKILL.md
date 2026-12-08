---
name: yazhi-git-commit
description: Use when staging and committing a change. Keeps the diff to one intent, writes a conventional message that explains why, and stops secrets or generated files entering history.
---

# Commit with intent

A commit is a reviewable unit and a future explanation. It is not a save button.

## Before staging

1. **Read the diff.** `git status --short` then `git diff` (or `git diff --staged`).
   Name the one behaviour this commit changes.
2. **Split mixed work.** A fix plus a refactor plus a formatting sweep is three
   commits, not one. If the changes cannot be separated cleanly, say so before
   committing.
3. **Check for forbidden content.** No `.env`, token, key, password, phone
   number, customer data, `__pycache__`, log or generated bundle that the repo
   does not track. If one is already staged, unstage it and ask whether it was
   intentional.

## Stage

```bash
git add path/to/file.py path/to/test_file.py
git diff --cached
```

Never `git add -A` in a tree with another agent's work, generated data or logs.
Stage the files you can name. If a file is genuinely generated and tracked, say
why it belongs in this commit.

## Message

Use Conventional Commits:

```
<type>(<scope>): <imperative summary>

<why the change is needed, and what it replaces>

<breaking change or issue link, if any>
```

| Type | Use |
|---|---|
| `feat` | New behaviour |
| `fix` | Bug fix |
| `refactor` | No behaviour change |
| `test` | Tests only |
| `docs` | Documentation only |
| `perf` | Measured performance change |
| `build` / `ci` | Tooling or workflow |
| `chore` | Maintenance |
| `revert` | Revert an earlier commit |

- Summary in the imperative mood, under ~72 characters.
- Body explains **why**, not a restatement of the diff. Mention the failing test,
  the incident or the review that motivated it.
- One logical change; do not hide a security fix inside a rename.
- Do not add `Co-Authored-By` unless the user asks.
- Do not skip hooks with `--no-verify` unless the user explicitly asks and the
  reason is recorded.

## Verify

```bash
git show --stat --oneline HEAD
git status --short
```

The tree should be clean except for files that were already dirty and are not
yours. If the commit introduced a failing test, fix it or say the commit is a
work-in-progress and do not push it as ready.

## Anti-patterns

- A 60-file commit with the message "updates".
- Staging a secret and removing it in the next commit; history remembers.
- Amending or force-pushing a published commit without a lease and a reason.
- Mixing a data refresh with a code change so the reviewer cannot see either.
- Claiming a test passes without running the command that proves it.

Next: `yazhi-git-pr` for the review and merge loop.
