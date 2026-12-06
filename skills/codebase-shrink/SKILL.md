---
name: codebase-shrink
description: Identify and safely remove dead code, unused files, dependencies, assets, stale configuration and redundant implementations using scoped evidence, reversible changes and regression gates. Use for repository slimming, dependency pruning, bundle reduction, legacy cleanup, or reducing agent context. Defaults to read-only discovery; never treats passing tests or absent text references as proof of non-use.
compatibility: Coding agents with repository read access; Git and project-native verification tools for changes. Python 3.9+ for optional inventory and comparison scripts. No external CLI required.
metadata:
  version: "3.0.0"
  category: engineering-maintenance
---

# Codebase Shrink

## Mission

Reduce maintenance burden and measurable footprint while preserving supported behavior, interfaces, data, security, and operational readiness. Prefer fewer defensible changes over arbitrary deletion targets. Apply repository governance and higher-priority instructions first.

## Invocation and authority

- `scan` (default): inspect, measure, propose; no source edits, installs, deployments, or deletion. Run build/test only when authorized and safe in the environment; otherwise record unavailable evidence.
- `plan`: produce ranked candidates, impacted consumers, verification and rollback plans; no source edits.
- `apply`: only when explicitly authorized to edit the specified scope (a broad optimization request is not authority for breaking changes). Start with low-risk approved candidates. Respect tool approvals and file ownership.
- `verify`: independently evaluate a baseline and current state, without changing production sources.
- `report`: summarize observed evidence and limitations. `rollback`: restore only the identified change, with authorization; never overwrite unrelated work.

Examples: “scan this repository for unused dependencies”; “apply the approved internal cleanup candidates in src/cart and verify”; “compare the bundle before and after without editing.”

Do not activate for production data deletion, feature removal, security control removal, history rewriting, or architecture replacement. Route those to the appropriate separately authorized workflow. Database objects are report-only here.

## Input contract

Resolve repository root, target paths, app/library/monorepo mode, owners, build and runtime entry points, protected paths, supported versions/platforms, existing user edits, approved test commands, available environment, and user objectives. Default to preserving public contracts and treating unknown consumers as possible. Infer low-risk details from repository evidence; ask only when essential authority or a safety gate cannot be established. Use [assets/scope-template.md](assets/scope-template.md).

## Procedure

### 1. Establish boundaries

Inspect repository instructions, `git status --short`, relevant diffs and current revision. Do not reset, clean, stash, checkout over user edits, or commit without permission. Prefer an approved isolated worktree or equivalent recoverable workspace; never create/delete one without authority. Capture exact pre-change state for affected files including index state, untracked files, permissions and binary content as relevant. If reliable isolation or restoration is unavailable, stop before edits. Protect tests, fixtures, migrations, compliance evidence, security controls, public APIs, deployment files, lockfiles (except authorized native dependency updates), generated outputs and license notices.

### 2. Establish baseline

Record a baseline identifier, environment and revision, exact commands, exit codes, test identities/counts/skips where obtainable, build artifacts, contract checks and relevant behavior/performance metrics. Use the same inputs, toolchain, configuration and workload for comparisons. Record full check logs in authorized evidence storage; redact secrets. Run project-approved checks before editing. A failed, skipped, missing or flaky mandatory check blocks automatic application; a test count alone is insufficient. If tests are absent, provide scan findings and propose characterization tests via a separate authorized change.

For a reproducible read-only tracked-file footprint, run `python <skill-root>/scripts/inventory.py --root <repo>`; see [references/tooling.md](references/tooling.md). Store snapshots outside measured paths. Do not equate disk bytes with runtime memory or model tokens.

### 3. Discover and classify

Use compiler/linter diagnostics, dependency graphs, package manifests, resource catalogs, build outputs, semantic search, reference checks and runtime telemetry (if authorized). Examine non-code references: templates, config, schemas, routes, manifests, CI, migrations, tests, scripts, service discovery and documentation. Check external consumers, versioned interfaces and dynamically constructed names. Use [references/analysis-playbook.md](references/analysis-playbook.md) and [references/ecosystems.md](references/ecosystems.md) as needed.

Create candidate IDs and evidence records using [assets/candidate-template.md](assets/candidate-template.md). For each, record what would change, observed evidence for/against non-use, all known consumers, unknowns, risk, proposed checks, rollback and expected metric. Never label an unreferenced symbol as conclusively dead on lexical search alone.

### 4. Assess and authorize

- LOW: internal, no known dynamic/public consumers, strong evidence and focused regression coverage, isolated reversible edit. Eligible for scoped apply.
- MEDIUM: dependency, asset, config, duplicated logic or cross-module changes with known impact; require explicit candidate/batch approval and appropriate owner review.
- HIGH: public contracts, security, data, deployment, framework-discovered components, regulatory evidence, or unknown critical consumers. Report only; separate engineering authorization and migration plan required.

When evidence conflicts or is incomplete, keep the item or defer. A risk level never substitutes for authorization. Read [references/verification-and-risk.md](references/verification-and-risk.md).

### 5. Execute and verify each candidate

Only after baseline and scope gates pass, capture a recoverable preimage for the candidate. Make the smallest coherent change. Avoid unrelated formatting, feature changes, test weakening, or broad auto-fixes. For dependency changes, use the project's native package manager and review manifest/lockfile diffs; no opportunistic upgrades. Do not delete a retained license or notice.

Review the diff, run required syntax/build/type/lint and focused behavior checks, then the baseline regression checks. Confirm same test selection/identities where available, no new skips or disabled checks, and no unauthorized modifications. Check contracts, runtime entry points and relevant artifact/performance budgets. Compare like-for-like metrics. Missing or inconclusive mandatory evidence means do not retain the cut. Use `python <skill-root>/scripts/compare_checks.py <baseline.json> <current.json>` for optional structured check comparison; it is not a substitute for reviewing logs and behavioral evidence.

On failure: restore only this candidate's changes from its preimage, verify restoration and previous passing checks, record rejected/deferred status, and stop if restoration cannot be verified. On success: retain within scope, record evidence, refresh affected dependency assumptions. Never automatically broaden scope, suppress checks, or repeatedly attempt a known unsafe deletion. Repeat sequentially; only batch independently justified items when rollback and attribution remain clear.

### 6. Final gate and handoff

Run the full approved regression suite and required builds (Release configuration where required by project policy), contract/integration/security checks and relevant metric comparisons. Inspect final diff and protected paths. If final verification fails, isolate and roll back affected cuts or halt for owner intervention; do not report success. Record accepted/rejected/deferred candidates, baseline and final measurements, coverage gaps, restoration instructions and owners. Use [assets/report-template.md](assets/report-template.md). No deployment, publishing or PR submission unless separately requested.

## Output contract

Return mode; scope and baseline status; candidate table with evidence and risk; change/verification/rollback ledger; before/after metrics with units and measurement method; outstanding limitations; final outcome (`scan-only`, `blocked`, `verified`, `partial`, `rollback-required`). Distinguish measured savings from estimates. For no safe cuts, say so. Keep source artifacts in their owner-approved locations and link to evidence rather than duplicating logs.

## Optional external tool

The workflow is inspired by [shrink-anything](https://github.com/EL4CTEO/shrink-anything). If already installed and authorized, its read-only discovery can supplement analysis. Review local `--help` and [references/tooling.md](references/tooling.md). Do not download, install, invoke destructive commands, or grant MCP permissions implicitly. Use this skill's stricter gates even when external tooling claims an item is removable.

## Advanced execution reference
Load [advanced methodology](references/advanced.md) for nontrivial work and [evidence contract](assets/evidence-contract.md) before handoff. These supplement, not replace, the existing workflow and authorization gates.
