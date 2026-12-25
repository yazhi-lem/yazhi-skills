---
name: database-architecture
description: Use when designing or changing tables, keys, tenancy, or where rows and backups live. Helps you keep one schema owner, a reversible migration, and data inside the approved jurisdiction. Running the migration stays with `fde-data-migration`.
---

A schema is a contract with a blast radius. This skill owns the design. `code-architect` owns the service boundary around it. `fde-data-migration` owns executing a move on real rows. `data-residency-compliance` owns the jurisdiction proof. A schema change is at least T2 in `change-management`.

## Design defaults

| Concern | Default | Reject |
|---|---|---|
| Writer | One service owns each table | A second service writing the same rows |
| Tenancy | Tenant key on every tenant-scoped row, not null | A shared sequence that leaks ids across tenants |
| Change shape | Additive column or table first. Contract step in a later release | Drop, rename, or rewrite in the same release as the new read |
| Rollback | Down script tested on a copy | "Revert the pull request" for a migration that already ran |
| Place | Primary, replica, and backup region named up front | A provider default region, or a backup outside the jurisdiction |
| Proof | Scratch database, row counts, constraint names | A migration merged because it ran on a laptop once |

## Workflow

1. **Name the owning service and the table.** If two services could write it, stop and pick one. Cross-repo consumers follow `org-cross-repo-change`.
2. **Model keys and tenancy.** Every tenant-scoped row carries the tenant key. State what is unique. Do not hide relations in an untyped document column when the access path is relational.
3. **Pin residency.** Name the region for the primary, each replica, and each backup. Citizen data does not leave the approved jurisdiction. Confirm with `data-residency-compliance`.
4. **Split the migration.** Expand first. Deploy the new read only after the new shape is populated. Contract, drop, or rename in a later release.
5. **Write and test the down path.** Restore a backup to a scratch database and run the down script once. An untested down path is not a rollback. Hand execution on customer data to `fde-data-migration`.
6. **Set the tier.** Schema is T2. Deletion, cross-tenant movement, or key rotation is T3 and needs `approval-eligibility` for two board humans.
7. **Record proof.** The command, the scratch database, row counts before and after, and the constraint names. Put the schema owner on the `reviewer-matrix` data axis.

## Anti-patterns

- **Two writers for one table.** Rows diverge and neither service can migrate safely.
- **A destructive change in the first release.** A bad deploy cannot roll back without data loss.
- **Backups left on the provider default.** The default region is how citizen data leaves home.
- **Tenant key optional.** One missing predicate returns another tenant's rows.
- **Designing the schema inside the client.** The client then owns a contract the service cannot version.

Map to `code-architect`, `fde-data-migration`, `data-residency-compliance`, `change-management`, `org-cross-repo-change`, `approval-eligibility`.
