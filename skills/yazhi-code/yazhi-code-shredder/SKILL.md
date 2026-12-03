---
name: yazhi-code-shredder
description: Use when generating, editing, or reviewing a local change or a specific PR and the diff risks carrying slop — invented APIs, meaningless names, dead branches, or leftover scaffolding. Helps you verify every symbol against the tree, name things for what they do, and shred dead or dirty code on contact without turning a small change into a repo-wide prune.
---

# Yazhi Shredder — No-Slop Code

Slop is code that looks plausible but refers to nothing: an invented function, a name that could mean anything, a branch nothing calls. It survives a glance and fails at runtime. The Shredder is the on-contact pass for a local change or PR — the file in front of you, not a repo-wide audit. It owns no-slop generation and dead or dirty code met while editing; `yazhi-code-prune` owns the dedicated campaign, `yazhi-code-refactor` owns structural change, and `yazhi-code-debug` owns any bug found on the way.

## Workflow

1. **Ground every symbol before it enters the diff.** Search the whole tree for each function, class, flag, package, and path you intend to call: source, tests, configs, templates, docs, registries, and entrypoints. Open the definition or the installed package. If it does not exist, do not invent a plausible signature — ask, or implement it here.
2. **Reject porul illa names.** A meaningless name is a future bug. Replace shape names (`data`, `temp`, `info`, `utils`, `helpers`, `manager`, `handleStuff`, `process2`, `newNew`) with behavior names: `verify_token`, `is_expired`, `retry_count`. Functions get a verb, values a noun, booleans an `is_`/`has_` prefix. No version suffixes or abbreviations that need a decoder. If a thing cannot be named for what it does, it probably should not exist.
3. **Shred on contact, inside the file you are already editing.** Remove what is provably dead or dirty: unused imports and locals, unreachable branches, commented-out code, stale TODOs, duplicated helpers, and model scaffolding such as placeholder abstractions with no behavior. Do not widen into unrelated files; record those as candidates for `yazhi-code-prune`.
4. **Prove each removal before it ships.** Zero references and a clean linter are the minimum. Check dynamic imports, reflection, registries, string dispatch, templates, and public API before deleting a symbol. Run the named build and test command after each batch; if a test fails, restore the code and route the failure to `yazhi-code-debug`. Never delete the failing test to get green.
5. **Shred the diff before handoff.** Read every added line cold: does it call something real, does the name mean what it says, is anything now dead, is any comment lying? Delete unused imports, speculative layers, and “temporary” debug output the model added, follow `yazhi-code-handoff`.

## What to shred, and when to stop

| Target | Shred when | Proof or move |
|---|---|---|
| Phantom API, flag, package, or path | No definition, export, or docs in the tree | Search and open the definition; do not guess |
| Porul illa name | It describes shape, noise, or a sequence number | Rename to the behavior, or delete the thing |
| Unused local, import, or private function | Zero references and the linter agrees | Remove in the same slice |
| Commented-out code or stale TODO | Git history shows it is abandoned; no owner | Delete, or link an issue with an owner |
| Dead branch or permanently off flag | Config and telemetry prove no live path | Remove flag and branch together |
| Model scaffolding | It adds no behavior and has no owner | Delete before review |

Stop and route when the target is a public API, proto, schema, database migration, localized string, generated file, or a test without a replacement. Those need deprecation or an owner decision, not an on-contact shred.

## Anti-patterns

- **Hallucinated calls.** A plausible name with wrong arguments passes review and fails at runtime; ground every symbol before writing it.
- **`utils`, `helpers`, `manager`, and `data`.** These names hide ownership, so the next reader has to reverse-engineer the behavior and the module grows forever.
- **Deleting dead-looking code without checking runtime entrypoints.** Dynamic imports, reflection, and string dispatch do not show up in one search; the repo stays green while a feature breaks.
- **Deleting the failing test.** The failure is the signal; restore the code and debug it instead.
- **Mixing a shred with a feature change.** The diff no longer proves “no behavior change”; split the shred into its own commit.

Map to: `yazhi-code-standards` (craft and naming), `yazhi-code-implement` (the slice loop), `yazhi-code-prune` (repo-wide reduction), `yazhi-code-refactor` (structure), `yazhi-code-debug` (failures), `code-designer` (readable names and boundaries).
