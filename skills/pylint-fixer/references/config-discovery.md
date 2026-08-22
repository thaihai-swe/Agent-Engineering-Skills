# Pylint Config Discovery

Use the project configuration. Do not invent a new Pylint policy unless the user asked for one.

## Target Resolution

1. Use the path the user named.
2. If the user named no path, scan the current project root.
3. If the path is a single `.py` file, scan only that file.
4. If the path is a directory, scan every non-excluded `.py` file under it.

## Config File Order

Honor `--rcfile` when the user or CI already names one. Otherwise use the first match, walking from the target toward the repository root:

1. `.pylintrc`
2. `pylintrc`
3. `pyproject.toml` with a `[tool.pylint...]` section
4. `setup.cfg` with a `[pylint]` section
5. `tox.ini` with a `[pylint]` section

If no config exists, run Pylint with its defaults. Do not write a new config just to hide findings.

## Excluded Paths

Skip these directories unless the user explicitly targets a file inside them:

- `.git`, `.hg`, `.svn`
- `.venv`, `venv`, `env`, `site-packages`
- `__pycache__`, `.mypy_cache`, `.pytest_cache`, `.ruff_cache`, `.tox`, `.cache`
- `node_modules`, `dist`, `build`, `coverage`, `htmlcov`
- `.eggs`, `eggs`

Skip generated Python unless the user explicitly includes it:

- `*_pb2.py`, `*_pb2_grpc.py`
- Django/Alembic-style `migrations/*.py` other than `__init__.py`

## Environment Rules

- Prefer `python3 -m pylint` from the same interpreter the project uses.
- Do not install Pylint globally.
- If the project has a virtualenv and it is already active, use it.
- If Pylint is missing, report the exact install command for that environment and stop.
- Pass the discovered `--rcfile` through to every collect and verify run so counts stay comparable.

## Command Shape

```bash
python3 scripts/collect-pylint.py <target> --output artifacts/pylint/baseline.json
python3 scripts/collect-pylint.py <target> --output artifacts/pylint/current.json
python3 scripts/verify-pylint.py \
  --baseline artifacts/pylint/baseline.json \
  --current artifacts/pylint/current.json
```
