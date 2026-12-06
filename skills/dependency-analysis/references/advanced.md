# Advanced methodology — dependency-analysis

## Decision procedure
Build direct/transitive and runtime/build/test dependency views from manifests and lockfiles. Inspect native plugins, generated code, configuration, optional feature flags and external consumers. Record licenses from authoritative local metadata and advisories with dates.

## Verification and exception handling
Rank removals/upgrades by usage evidence, compatibility, license and advisory severity; check lockfile changes and reproducibility. No network access or installation without authority.

## Worked scenario
An optional production driver has no source import because it is loaded by configuration; retain pending runtime evidence.

## Deliverables
Dependency inventory; usage evidence; dated advisory status; upgrade/removal plan.

## Completion rule
Record observed/inferred/unknown evidence, source revision, scope, exact checks, authorization and residual risk. Missing required checks block a verified outcome. Never treat a proposed action as executed.
