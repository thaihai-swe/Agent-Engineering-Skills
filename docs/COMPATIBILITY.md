# Compatibility and installation

Skills use portable Markdown plus YAML frontmatter. Install manually or use `scripts/install.py`. Profiles: `codex` -> `.agents/skills`, `claude` -> `.claude/skills`, `generic` -> `skills` under `--project`. These are configurable path presets, not guaranteed runtime discovery. For other agents specify `--dest` based on actual documentation. No automatic invocation or permission registration is performed.

Local utilities require Python 3.10+. Validator and handoff checker require `requirements-dev.txt`; architecture HTML/SVG/PNG requires Graphviz `dot`. Optional tooling is never installed by skills. DOT export does not require Graphviz. Existing skill directories are protected from overwrite: install upgrades in a new staging directory, review diffs and migrate under explicit authorization.

Compatibility status: local path presets and installation behavior tested; live Codex, Claude Code and other runtime discovery/invocation remain untested. Windows/macOS CI jobs configured but not executed in this environment. Corebase integration is a proposed portable schema, not a verified native adapter.
