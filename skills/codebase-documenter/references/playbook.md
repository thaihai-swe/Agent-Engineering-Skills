# Domain playbook

## Procedure
1. Map tracked files and entry points.
2. Trace one representative request through components.
3. Distinguish runtime dependencies from development tools.
4. Record unresolved paths.
5. Write onboarding steps from actual commands.

## Evidence
Inspect manifests, entry points, module boundaries, tests, deployment configuration. Record revision and exact locator, observed behavior, confidence and limitations. Prefer existing project tools; do not install tools automatically.

## Exit criteria
Every component and command has a source locator; unexecuted commands are labeled; no inferred service is presented as deployed.

## Example
A monorepo contains two services and an obsolete README; document both services without assuming they deploy together.
