---
name: engineering-structure
description: Use when creating or reviewing modules, packages, files, or variable names — or when a repo has become a junk drawer of `utils`, `misc`, duplicate entry points and unclear ownership. Helps you apply Google-style naming and a directory layout a new engineer can navigate without a guide.
---

Structure is a form of documentation that cannot go stale. A reader should be able to predict where a change belongs from the directory name, and predict what a symbol does from its name. Google's style guides enforce this at the symbol level; the repository convention enforces it at the module and package level.

## Naming contract

| Element | Convention | Weak | Better |
|---|---|---|---|
| Variable | noun, specific | `data`, `tmp`, `val` | `invoice_total`, `retry_deadline` |
| Boolean | `is_` / `has_` / `can_` / `should_` | `flag`, `active` | `is_tenant_scoped`, `has_consent` |
| Function | verb phrase | `process()`, `handle()` | `reserve_credit()`, `verify_signature()` |
| Constant | `UPPER_SNAKE_CASE` | `defaultTimeout` | `DEFAULT_TIMEOUT_SECONDS` |
| Class | `CapWords`, noun | `Manager`, `Helper` | `PostgresAccountStore` |
| Module | `lowercase_with_underscores` | `Utils.py`, `misc.py` | `tenant_scope.py`, `credits_seed.py` |
| Package | short noun, plural if a collection | `stuff/`, `common2/` | `domains/`, `integrations/` |
| Test | `<module>_test.py` colocated | `test_all.py` | `credits_ledger_test.py` |

A name that needs a comment to explain its role is the wrong name. Suffixes like `Manager`, `Helper`, `Util` and `Misc` are a signal to split the module, not to add another one.

## Workflow

1. **Name the owner first.** Decide which layer owns the behaviour: transport, orchestration, domain, data, or operator tooling. If two layers could own it, the boundary is unclear — fix that before naming files.
2. **Place by responsibility, not by type.** `domains/legal/`, not `models/` plus `services/` plus `helpers/`. A feature should be findable in one directory.
3. **One public purpose per module.** A file with ten unrelated functions is a package waiting to exist. Split at natural seams; do not create a `common/` dump.
4. **Keep files navigable.** Soft ceiling ~400–600 lines. If a file needs a table of contents, split it.
5. **Expose a small public surface.** Re-export intentionally from the package `__init__`; avoid wildcard imports and deep cross-package reaches.
6. **Colocate tests and fixtures.** `<module>_test.py` beside the module. Repo-wide tests live in `tests/` and say why they are global.
7. **Make boundaries enforceable.** Add import-lint rules or ratchets (no new `utils`, no cross-plane import, no new SQLite reader). A convention without a gate decays.
8. **Document the map once.** A short directory table in the README or `AGENTS.md`; link deeper docs instead of repeating them.
9. **Review names in the diff.** If a reviewer has to ask “what is this?”, rename before merge.

## Directory shape that scales

```
<repo>/
├── <transport>/      # thin edges: gRPC/HTTP/CLI
├── <core>/           # orchestration and shared primitives
├── <domains>/        # one package per business capability
├── <data>/           # schema, migrations, corpus
├── <integrations>/   # third-party surfaces
├── <operator>/       # console, dashboards, scripts
├── tests/            # only repo-wide checks and fixtures
└── docs/             # decisions, runbooks, one folder per topic
```

## Anti-patterns

- **`utils.py` growth.** It becomes an unowned dependency of everything. Replace with a named module that states its responsibility.
- **Type-first dumping grounds.** `models/`, `services/`, `helpers/` hide the feature; a reader cannot find the legal path without grep.
- **Name drift across layers.** `company_id` in one place, `account_id` in another, `tenant` in a third. Pick one term per concept and enforce it.
- **Unenforced conventions.** A style doc nobody runs is a preference. A failing lint or ratchet is a convention.
- **Renaming without migrating call sites.** Name changes are breaking changes; update imports and tests in the same commit.

For the backlog view of this work, see `backlog-management`; for review gating, see `secure-code-review`; for API surface naming, see `api-design`.
