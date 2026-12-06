# Domain playbook

## Procedure
1. Describe the concrete design pressure.
2. Identify existing pattern through participants and responsibilities.
3. Compare simpler alternatives.
4. Assess coupling and migration cost.
5. Propose smallest useful change.

## Evidence
Inspect interfaces, dependency graph, call sites, tests, change history if available. Record revision and exact locator, observed behavior, confidence and limitations. Prefer existing project tools; do not install tools automatically.

## Exit criteria
No pattern recommended solely for conformity; public contracts and tests identified; no source changes during assessment.

## Example
A single conditional dispatch has two cases; compare simple switch with strategy before recommending abstraction.
