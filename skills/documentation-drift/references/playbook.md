# Domain playbook

## Procedure
1. Extract testable claims.
2. Resolve each claim to authoritative source.
3. Classify confirmed, stale, ambiguous or unverified.
4. Propose minimal corrections.
5. Preserve historical adrs.

## Evidence
Inspect documentation, code, schemas, commands, revision history. Record revision and exact locator, observed behavior, confidence and limitations. Prefer existing project tools; do not install tools automatically.

## Exit criteria
Every stale claim has contradictory evidence; historical decisions are not silently rewritten.

## Example
README names an old CLI option; compare actual parser definition and tests.
