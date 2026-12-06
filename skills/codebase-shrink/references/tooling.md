# Tooling and interoperability

## Bundled read-only helpers

- `python <skill-root>/scripts/inventory.py --root <repo>`: counts current on-disk regular Git-tracked files by extension and byte size, lists missing/unsupported paths and records Git HEAD/status. It skips symlinks and submodule directories, does not inspect file contents, does not enumerate untracked files, and does not infer unused code. Use identical scope and record exclusions. Current disk state can differ from HEAD and index; snapshots are not a backup.
- `python <skill-root>/scripts/compare_checks.py before.json after.json`: compares structured verification manifests, check IDs, exact commands, statuses, test IDs/counts/skips and environment identifier. Returns nonzero on mismatch or malformed input. It cannot verify whether logs or manifests are truthful; review actual evidence separately. Use the template `assets/checks-example.json` (replace example fields with observed values).

Run helpers without writing into the measured repository, or store results in approved evidence storage excluded from metrics. Neither script executes project tests or edits target sources.

## Optional shrink-anything CLI

Upstream: https://github.com/EL4CTEO/shrink-anything (MIT). Its documented operations include discovery, removal, agent-assisted review, size measurement, verification, restoration and reports. Check installed version and local help; do not assume upstream CLI/MCP behavior or parser support. Use `shrink-anything scan` only if confirmed read-only with respect to source and authorized state writes (it may create tool state). Review all outputs as candidate signals. Do not run `cut`, `go`, `task`, `undo`, aggressive flags or agent delegation without appropriate approval, isolation, and verified preimages. Do not install or enable MCP automatically. Prefer native tooling and independent gates for enterprise projects. This package does not include or depend on upstream executable code.

## References

- Agent Skills format: https://agentskills.io/specification
- Inspiration: https://github.com/EL4CTEO/shrink-anything
