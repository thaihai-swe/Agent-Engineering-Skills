# Domain playbook

## Procedure
1. Separate direct and transitive dependencies.
2. Map usage including runtime loading.
3. Identify version constraints and known advisories from available evidence.
4. Assess upgrade/removal compatibility.
5. Propose verification.

## Evidence
Inspect manifests, lockfiles, imports, build configuration, advisory reports. Record revision and exact locator, observed behavior, confidence and limitations. Prefer existing project tools; do not install tools automatically.

## Exit criteria
No claim of current vulnerability status without dated advisory evidence; no install or removal without approval.

## Example
A package is referenced only by a build plugin; do not label it unused based on source imports.
