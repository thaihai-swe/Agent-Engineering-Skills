# Pylint Fixer Skill

Collect every Pylint finding in a Python file, package, or repository and fix them in source until the scan is clean or each leftover issue has an explicit blocker.

## When To Use

Use this skill when you need to:

- Run Pylint and produce a complete issue inventory.
- Clear Pylint errors, warnings, refactors, and convention findings.
- Make a path pylint-clean before a pull request or CI run.
- Re-verify a previous lint-fix pass against a baseline report.

**Do not use for:** Writing project coding standards or detecting GoF patterns. Use [coding-rules-generator](../coding-rules-generator/README.md) or [design-patterns](../design-patterns/README.md) instead.

## Operating Modes

| Mode | Trigger | Output | Best For |
| --- | --- | --- | --- |
| `fix` | "Fix all Pylint issues" | Edited Python files plus before/after reports | Default cleanup |
| `collect` | "Show all Pylint issues" | JSON inventory only | Audits with no edits |
| `verify` | "Re-check Pylint after fixes" | Comparison of baseline vs current | Confirming a cleanup |

## Available Context

- `scripts/collect-pylint.py` — Discover Python files, run Pylint, and write a structured JSON report.
- `scripts/verify-pylint.py` — Compare two collector reports and fail if issues remain or regress.
- `references/config-discovery.md` — Config files, exclusions, and environment rules.
- `references/message-fix-guide.md` — How to fix common Pylint symbols.
- `references/safety-rules.md` — What not to change while cleaning lint.
- `templates/fix-report.md` — Final human-readable report template.

## Step-by-Step Flow

1. Resolve the target path and discover Pylint configuration.
2. Collect a baseline report with `scripts/collect-pylint.py`.
3. Classify findings by severity and safety.
4. In `fix` mode, edit source in severity order and re-scan after each batch.
5. Run `scripts/verify-pylint.py` against the baseline.
6. Write `artifacts/pylint/fix-report.md`.

## Example Usage

**Fix an entire project:**
> *"Use pylint-fixer to get all the Pylint issues and fix all of them."*

**Fix one package:**
> *"Use pylint-fixer in fix mode on src/payments/."*

**Inventory only:**
> *"Use pylint-fixer in collect mode and write the report under artifacts/pylint/."*

**Verify a previous pass:**
> *"Use pylint-fixer in verify mode against artifacts/pylint/baseline.json."*

## Output Convention

Reports are written under `artifacts/pylint/` unless another directory is requested:

```text
artifacts/pylint/baseline.json
artifacts/pylint/current.json
artifacts/pylint/fix-report.md
```

Source fixes are applied in place. Generated or third-party files are left unchanged.

See the [Agent Architect Toolkit Skills Guide](../../SKILLS-GUIDE.md#10-pylint-fixer) for complete details.