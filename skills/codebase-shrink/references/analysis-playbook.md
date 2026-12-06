# Candidate discovery playbook

## Evidence ladder

1. Signal: compiler warning, zero lexical matches, duplicate hash, apparent unused package or large artifact. Not sufficient to delete.
2. Structural evidence: language-aware references, imports/exports, build graph and configuration mapping. Search all relevant workspaces, case variants, aliases and resource manifests.
3. Contract evidence: establish visibility, supported consumer boundaries and framework registration. Search authorized downstream clients; unknown external consumers are an explicit uncertainty.
4. Behavioral evidence: baseline tests, characterization, integration, startup and release build checks appropriate to affected paths. Runtime observation covers only its sampled workload and time window.
5. Reversible experiment: remove a scoped candidate, verify against baseline, compare metrics and restore if any gate fails.

## Candidate types

| Type | Investigate | Typical reasons to retain | Verify |
|---|---|---|---|
| Internal symbols | AST/semantic references, dispatch, overrides | reflection, callbacks, decorators, serialization | compilation, targeted tests, full regression |
| Files/modules | imports, package exports, dynamic paths, tooling | discovery, migrations, resource scanning, optional platforms | build, boot, integration |
| Dependencies | source and transitive graph, scripts, plugins, peer deps | CLI, runtime provider, generated code, platform optional deps | native resolution, clean build, deployment smoke test |
| Duplicates | normalized structure and behavior, call sites | independent domains, different error/transaction semantics | boundary cases, contract and performance tests |
| Assets | templates, manifests, runtime URLs, CDN paths, locale variants | CSS URLs, user-selected themes, offline clients | rendered views, production bundle, accessibility |
| Config/flags | defaults, environments, feature owners, remote configuration | compatibility, emergency toggles, operational controls | all supported environments, fallback behavior |
| Generated/bundled files | source of truth, reproducibility, package consumers | published package, legal notices, offline/runtime build use | artifact comparison, clean reproducible build |
| SQL objects | catalog dependencies, dynamic SQL, jobs, external apps, telemetry | rare jobs, reports, constraints, replication, audits | report only; separate database migration process |

## Non-obvious references

Search entry points and registration mechanisms: dependency injection, reflection, annotations, plugins, route discovery, ORM mappings, package entry points, code generation, scheduled jobs, localization, serializers, template engines, test discovery, remote flags and extension contracts. Include configuration outside the repository only when available and authorized. Do not infer that a library method is unused because no internal consumer calls it.

## Duplicate handling

A matching hash identifies identical bytes, not interchangeable roles. A similar AST is a signal, not proof of identical semantics. Compare inputs, outputs, side effects, errors, ordering, authorization, transactions, concurrency, retries, data ownership and lifecycle. Do not consolidate across bounded contexts solely to reduce LOC. Require medium-risk approval for behavior consolidation.

## Example candidate

`C-001`: private `normalizeLegacySku` in an application module. Compiler reports no references; semantic search confirms no exports, callback registration or string references; tests cover the active normalization path. If authorized, remove only that function and validate build, targeted SKU tests and full baseline. If dynamic use is discovered, reject or defer. Savings remain unknown until measured.
