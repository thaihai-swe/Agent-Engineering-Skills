# Domain playbook

## Procedure
1. Normalize versions and scope.
2. Compare requiredness, types, enums, status codes, auth and semantics.
3. Assess consumer impact.
4. Distinguish breaking from additive changes.
5. Propose migration and contract tests.

## Evidence
Inspect old and new schemas, routes, event definitions, consumer tests. Record revision and exact locator, observed behavior, confidence and limitations. Prefer existing project tools; do not install tools automatically.

## Exit criteria
No compatibility guarantee without relevant consumer evidence; distinguish unknown consumers.

## Example
Adding a required request field breaks existing clients even if server tests pass.
