# Pylint Fix Report

## Scope

- **Target:** `<path>`
- **Mode:** `fix` | `collect` | `verify`
- **Pylint:** `<version>`
- **Config:** `<rcfile or defaults>`
- **Files scanned:** `<count>`

## Counts

| | Baseline | Current |
| --- | ---: | ---: |
| Total | 0 | 0 |
| Fatal | 0 | 0 |
| Error | 0 | 0 |
| Warning | 0 | 0 |
| Refactor | 0 | 0 |
| Convention | 0 | 0 |

## Files Changed

- `<path>` — `<what changed>`

## Issues Fixed

| Path | Symbol | Message-id | Resolution |
| --- | --- | --- | --- |
| `src/example.py` | `unused-import` | `W0611` | Removed unused import |

## Issues Remaining

| Path | Line | Symbol | Message | Blocker |
| --- | ---: | --- | --- | --- |
| — | — | — | — | None. Scan is clean. |

## Verification

```bash
python3 scripts/collect-pylint.py <target> --output artifacts/pylint/current.json
python3 scripts/verify-pylint.py --baseline artifacts/pylint/baseline.json --current artifacts/pylint/current.json
```

- Collector result: `<clean | remaining N>`
- New symbols introduced: `<none | list>`
- Tests or import checks run: `<commands or none>`
