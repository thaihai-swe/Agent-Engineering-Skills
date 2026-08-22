---
name: pylint-fixer
description: Collect every Pylint issue in a Python path and fix them until the scan is clean or remaining findings are explicitly blocked. Use when the user wants to run Pylint, clear a Pylint report, fix lint errors/warnings/refactors, or make Python code pylint-clean.
tags: ['python', 'pylint', 'lint', 'refactor', 'quality']
triggers:
  - 'fix pylint'
  - 'pylint issues'
  - 'run pylint'
  - 'make pylint clean'
  - 'fix all pylint'
  - 'lint python'
  - 'pylint fixer'
---

# Pylint Fixer

Collect every Pylint finding in the requested Python scope, fix them in source, and re-scan until the report is clean or each leftover issue has an explicit blocker.

## When To Use

Use for:

- Running Pylint across a file, package, or repository.
- Clearing an existing Pylint report or CI lint failure.
- Fixing convention, warning, error, refactor, and fatal findings.
- Making a Python path pylint-clean before a PR.

Do not use for:

- Generating project coding standards: use `coding-rules-generator`.
- Detecting GoF design patterns: use `design-patterns`.
- Documenting the repository: use `codebase-documenter`.

## Operating Modes

| Mode | Use when | Behavior |
| --- | --- | --- |
| `fix` (default) | User wants issues collected and resolved | Collect, classify, edit source, re-scan, report |
| `collect` | User only wants the current Pylint inventory | Run the collector and write the report; do not edit |
| `verify` | A previous fix pass needs confirmation | Re-scan and compare against a baseline report |

If the user says "get all Pylint issues and fix them", use `fix`.

## Workflow

1. Resolve the target path. Use the user-specified file or directory; otherwise the current project root.
2. Discover Python files, Pylint config, and generated/excluded paths using `references/config-discovery.md`.
3. Confirm Pylint is available (`python3 -m pylint` preferred). Do not install packages globally. If Pylint is missing, stop and report the installer command for the project environment.
4. Collect the baseline:
   ```bash
   python3 scripts/collect-pylint.py <target> --output artifacts/pylint/baseline.json
   ```
5. Classify every issue with `references/message-fix-guide.md` and `references/safety-rules.md`.
6. Fix in this order, one file or tightly related batch at a time:
   1. Fatal / syntax
   2. Error (`E`)
   3. Warning (`W`) that is unused code, encoding, except-handling, or logging
   4. Convention (`C`) formatting and imports
   5. Convention naming, updating every in-repo reference
   6. Refactor (`R`) structure, helpers, and duplication
7. After each batch, re-collect on the touched files. Do not leave a file worse than its previous score.
8. Run a final full scan:
   ```bash
   python3 scripts/collect-pylint.py <target> --output artifacts/pylint/current.json
   python3 scripts/verify-pylint.py --baseline artifacts/pylint/baseline.json --current artifacts/pylint/current.json
   ```
9. Write `artifacts/pylint/fix-report.md` from `templates/fix-report.md`.
10. Stop only when the current report has zero issues, or every remaining issue is listed with a concrete blocker.

## Fix Rules

- Prefer a real source fix over `# pylint: disable`.
- A disable comment is allowed only when the finding is a proven false positive or a generated-code exception, and the comment names the exact symbol plus a one-line reason.
- Do not change public function, class, or CLI names unless every in-repo caller, test, and documented command is updated in the same pass.
- Do not delete code just because Pylint marks it unused when it is a public API, pytest fixture, Django/Flask route, or runtime plugin entry.
- Do not reformat or refactor files that have no findings.
- Do not edit generated files listed in `references/config-discovery.md`.
- Keep runtime behavior the same unless the finding is a real defect (`E`, dangerous `W0702`/`W0703`, wrong comparison, missing encoding, resource leak).
- Never broaden exceptions, swallow errors, or weaken tests to silence Pylint.

## Output Contract

Default output root is `artifacts/pylint/` unless the user names another directory:

```text
artifacts/pylint/baseline.json
artifacts/pylint/current.json
artifacts/pylint/fix-report.md
```

The report must include:

- Target path and Pylint config used
- Baseline vs current counts by type and symbol
- Files changed
- Issues fixed
- Issues remaining, each with a blocker reason
- Commands the user can re-run

## Verification

- Re-run the collector on the full target before finishing.
- Confirm current total is `0`, or every leftover issue is in the report.
- Confirm no new Pylint symbols were introduced.
- Search changed files for leftover `# pylint: disable` comments that lack a reason.
- Confirm tests or importability of touched modules when an `E` or rename was applied.

## Stop Conditions

Stop and report the blocker when:

- The target contains no Python files.
- Pylint is not installed in the project environment.
- The requested path is unreadable.
- A remaining issue requires an unavailable third-party stub, secret, or external contract change.

Do not stop early just because the issue count is high. Continue file by file until the scan is clean or every leftover finding has a blocker.