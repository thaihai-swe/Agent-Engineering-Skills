# Domain playbook

## Procedure
1. Collect existing rules and scope.
2. Detect contradictions.
3. Distinguish mandatory policy, observed convention and proposal.
4. Map each rule to enforcement.
5. Draft changes without overwriting existing policy.

## Evidence
Inspect existing instruction files, formatter and analyzer settings, CI, representative modules. Record revision and exact locator, observed behavior, confidence and limitations. Prefer existing project tools; do not install tools automatically.

## Exit criteria
No generated rule overrides existing mandatory policy; all proposed conventions labeled; owners approve before activation.

## Example
Formatter uses two spaces but README says four; report conflict without silently choosing a rule.
