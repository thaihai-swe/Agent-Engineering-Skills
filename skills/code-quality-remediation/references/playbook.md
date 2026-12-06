# Domain playbook

## Procedure
1. Run existing configured analyzer if authorized.
2. Normalize findings by rule and location.
3. Classify semantic risk.
4. Propose minimal fixes.
5. Apply approved batches.
6. Rerun analyzer and regression tests.
7. Compare baseline.

## Evidence
Inspect analyzer configuration, baseline report, tests, source diagnostics. Record revision and exact locator, observed behavior, confidence and limitations. Prefer existing project tools; do not install tools automatically.

## Exit criteria
No disabling rules or deleting tests to achieve a clean report; no new findings; failed checks block completion.

## Example
A lint rule suggests removing an apparently unused import with side effects; investigate before removal.
