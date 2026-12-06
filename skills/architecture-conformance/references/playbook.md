# Domain playbook

## Procedure
1. Extract explicit allowed and forbidden edges.
2. Map imports and runtime wiring separately.
3. Compare against approved rules.
4. Identify exceptions and owners.
5. Report unsupported dynamic edges.

## Evidence
Inspect ADRs, dependency rules, imports, deployment model. Record revision and exact locator, observed behavior, confidence and limitations. Prefer existing project tools; do not install tools automatically.

## Exit criteria
No violation without an explicit rule; static findings not treated as full runtime proof.

## Example
Domain module imports infrastructure despite an ADR forbidding it; cite both rule and import.
