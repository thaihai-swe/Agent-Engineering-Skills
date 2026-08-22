# Pylint Fixer Scripts

Helper scripts that collect a complete Pylint inventory and verify a fix pass.

## Scripts

### `collect-pylint.py`

Discover Python files under a target, run Pylint with the JSON reporter, and write a structured report.

Usage:

```bash
python3 ./scripts/collect-pylint.py .
python3 ./scripts/collect-pylint.py src/ --output artifacts/pylint/baseline.json
python3 ./scripts/collect-pylint.py app.py --rcfile .pylintrc
```

Behavior:

- Prefers `python3 -m pylint`, then `pylint` on `PATH`.
- Honors `--rcfile` or the first discovered project config.
- Skips generated and dependency directories.
- Exits `0` when collection succeeds, even if Pylint found issues.
- Exits `2` when Pylint is not installed.
- Exits `1` when the target is invalid or Pylint fails to start.

### `verify-pylint.py`

Compare a baseline collector report with a current report.

Usage:

```bash
python3 ./scripts/verify-pylint.py \
  --baseline artifacts/pylint/baseline.json \
  --current artifacts/pylint/current.json
```

Behavior:

- Prints fixed, remaining, and newly introduced symbols.
- Exits `0` when the current report has zero issues and no new symbols.
- Exits `1` when issues remain or the current scan introduced new symbols.
- Exits `2` when a report file is missing or invalid.

## Scope

These scripts support:

- Inventory collection
- Before/after verification

They do not apply source edits. The agent applies fixes using the skill workflow.