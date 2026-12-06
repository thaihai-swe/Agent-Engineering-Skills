# Domain playbook

## Procedure
1. Identify the existing invocation and version.
2. Collect json diagnostics.
3. Group by message-id and risk.
4. Preserve import side effects and framework conventions.
5. Apply only approved changes.
6. Rerun same command and tests.

## Evidence
Inspect pyproject.toml, pylintrc, Python version, Pylint JSON output, tests. Record revision and exact locator, observed behavior, confidence and limitations. Prefer existing project tools; do not install tools automatically.

## Exit criteria
Do not add blanket disables or change scoring thresholds; missing Pylint is a blocker, not a clean result.

## Example
An unused import registers a plugin; keep it or propose targeted documented suppression after approval.
