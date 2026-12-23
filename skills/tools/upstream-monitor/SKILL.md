---
name: upstream-monitor
description: Use when you want to know what changed in the projects Yazhi depends on (llama.cpp, transformers, JAX/Flax, tokenizers, ONNX, agents, Rust text) and to turn that momentum into durable, sourced notes in the Yazhi Brain. The tool lives at <workspace>/Yazhi/repos/monitor.
---

Upstream moves faster than any one person reads. `repos/monitor` tracks a curated
list, collects only what is *new since last run*, distils it into a Markdown
digest, and writes the strong signals into the brain as source-linked notes.

## Workflow

1. **See what is tracked.** `monitor list` — repo, category, and the `watch:`
   keywords that decide what counts as a signal. Keep the list short and relevant;
   every entry is noise you will skim later.
2. **Check the pipes.** `monitor doctor` — `gh` auth (it uses the keyring token),
   brain binary, state/cache/digest paths. No secrets live in the repo.
3. **Run the scan.** `monitor run` = sync working copies + collect commits,
   releases and merged PRs since the stored cursor + write
   `digests/YYYY-MM-DD.md` + push to the brain. For a dry first look use
   `monitor collect --no-brain`.
4. **Read the digest, not the firehose.** The **Signals** section lifts commits/
   PRs/releases whose text matches a `watch:` keyword (tokenization, grapheme,
   quantization, ONNX, JAX, rope, agents, …). Start there.
5. **Feed the brain — always with a source.** `monitor run` already captures a
   summary note and ingests the full digest (`source: repos/monitor/digests/…`).
   When you draw a conclusion, `brain capture` one atomic `permanent` note that
   links to that digest — the note is a pointer, the digest is the evidence.
6. **Tune, don't flood.** Add a `watch:` term when a theme matters; remove a repo
   when its churn is irrelevant. Cold start reports the current window once;
   after that the cursor (`<workspace>/.cache/yazhi-monitor/state.json`) reports only new
   items, so a quiet week stays quiet and a busy day is not truncated.

## Interpreting a digest

| Section | What it means |
|---|---|
| **Signals** | highest value; a change that touches a thing Yazhi builds |
| **Releases** | stable checkpoints; read the name, not every commit |
| **Commits / PRs** | context; `… N more` means the window was capped (`max_commits_per_repo`) |
| **Collection errors** | a `404` is usually a renamed repo (fix `config.yaml`); rate-limit means wait, not retry in a loop |

## Rules

- **Source every learning.** The brain refuses near-duplicates and will name the
  note to update instead — update it, do not force a second one.
- **Sovereign by default.** It runs on the local machine, writes only to the local brain,
  and needs nothing but the ambient `gh` auth. No tokens in files, no SaaS.
- **One insight per note.** "llama.cpp improved INT4 decoding" is a note;
  "…and also transformers changed rope" is a second one.

## Anti-patterns

- Scraping GitHub HTML instead of `gh api`.
- Re-reporting the same commits daily — the cursor prevents it; do not reset
  state for no reason.
- Dumping raw commit lists into the brain instead of a distilled, sourced note.

## Related

| Skill | Why it is linked |
| --- | --- |
| [`apex-operator`](../apex-operator/SKILL.md) | the workspace state you annotate |
| [`brain-operator`](../brain-operator/SKILL.md) | where a digested upstream note must land |
