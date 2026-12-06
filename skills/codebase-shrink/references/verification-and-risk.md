# Verification and risk gates

## Mandatory checks

| Gate | Pass condition | Block condition |
|---|---|---|
| Authority | Scope and action authorized | No edit approval or protected path |
| Recovery | Preimage available and isolated | Cannot preserve user changes or restore |
| Baseline | Relevant checks pass with stable selection | Failure, unexplained flakes, missing mandatory evidence |
| Candidate | Evidence supports non-use and risk approved | Unknown dynamic consumers or unresolved ownership |
| Regression | Same required checks, test identities and outcome | Failure, selection drift, new skips, removed checks |
| Contract | Required API/schema/behavior checks unchanged | Breaking or unknown critical impact |
| Final | Full checks and diff review complete | Regression, unauthorized edits or unverified rollback |

When test identity is unavailable, record counts, runner selection/filter, discovered suite and limitations; require human review for any uncertainty. Do not pretend count equality proves suite equality. Compare environment, build mode, fixtures, toolchain and feature flags. Validate new warnings under repository policy. Never use snapshots regenerated to hide regressions. Security and license checks are mandatory when affected by the change.

## Recovery policy

Use a clean isolated workspace where feasible. Record exact preimages or use an authorized candidate-specific version control patch plus a verified strategy for untracked/binary files and file modes. Restore only the candidate's changes; avoid destructive repository-wide reset/clean and blanket checkout. Do not overwrite concurrent edits; halt and report conflict. Verify restored bytes/modes and rerun relevant checks. Keep recovery evidence until acceptance.

## Measurement

Use source bytes/files, physical LOC with explicit tool and inclusion rules, direct dependency count, installed size, production bundle raw/compressed bytes, image size, or observed token usage. Record separate denominators. Reduction = (baseline - final) / baseline * 100; if baseline zero, percentage is N/A. Token estimates must identify tokenizer and sampled paths; do not promise lower cost. Compare reproducible builds and compression settings, control cache/warmup and benchmark variance. Measure negative savings too.

## Protected categories

Tests and fixtures (do not edit as part of cleanup), public compatibility surfaces, authentication/authorization, validation, observability, audit and legal evidence, emergency flags, recovery scripts, migrations, data, deployment infrastructure, signing keys and security configs. Report possible redundancies only. For database objects, inspect metadata with approved read-only access, never issue DDL or DML from this skill. Separate approval must include ownership, downstream impact, migration, backups and recovery validation.
