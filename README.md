# Agent Engineering Skills Toolkit v3.0.0

Independent implementation inspired by [Agent Architect Toolkit](https://github.com/thaihai-swe/Agent-Engineering-Skills). Includes all eight original capability names plus additional engineering skills and the existing codebase-shrink package.

## Quick start
Python 3.10+ is needed only for repository utilities. Install development dependencies with `python -m pip install -r requirements-dev.txt` in an isolated environment. Graphviz `dot` is optional for rendered architecture graphics. Run `python scripts/validate.py` and `python -m unittest discover -s tests -v`. Install selected skills with `python scripts/install.py --dest /path/to/agent/skills --skill technical-docs` (use `--dry-run` to preview). Configure the destination according to your agent documentation. Existing destinations are never overwritten. Alternatively copy individual skill directories manually.

## Catalog
| Skill | Purpose |
|---|---|
| `codebase-documenter` | Document repository architecture, onboarding and implementation flows |
| `technical-docs` | Document API, CLI, schema, event and integration contracts |
| `coding-rules-generator` | Derive and reconcile project coding standards from repository evidence |
| `design-patterns` | Analyze design patterns and propose justified refactoring across languages |
| `architecture-diagram` | Create standalone interactive architecture maps from verified system evidence |
| `visualize-diagram` | Create editable engineering diagrams for documentation |
| `code-quality-remediation` | Analyze and remediate lint and static analysis findings incrementally |
| `pylint-fixer` | Analyze and fix Python Pylint findings using the existing project configuration |
| `prompt-optimizer` | Improve prompts through explicit goals, constraints and repeatable evaluations |
| `architecture-conformance` | Check implementation against approved architectural boundaries |
| `dependency-analysis` | Assess dependency usage, health and upgrade impact |
| `documentation-drift` | Find discrepancies between documentation and implementation |
| `api-contract-analysis` | Detect compatibility changes in API and event contracts |
| `technical-debt-analysis` | Prioritize technical debt using concrete engineering evidence |
| `codebase-health-assessment` | Synthesize engineering health evidence across quality, architecture and delivery |
| `codebase-shrink` | Evidence-based reduction |

## v3 additions
- Advanced methodology and evidence contracts for all 16 skills.
- Ecosystem guidance for .NET, JavaScript/TypeScript, Python, Java/Kotlin, Go, Rust, PHP/Ruby and SQL.
- Architecture graph renderer: HTML, SVG, PNG and DOT. See examples/architecture and the skill playbook.
- Strict YAML metadata and evaluation fixture validation.
- 77 evaluation fixtures and an explicit review-result scoring CLI; see docs/EVALUATIONS.md.
- Installer path profiles and collision protection; see docs/COMPATIBILITY.md.
- Versioned host handoff JSON Schema and semantic checks; see integration/README.md.
- Multi-platform CI configuration and local regression tests.

## Commands
```sh
python scripts/validate.py
python -m unittest discover -s tests -v
python -m unittest discover -s skills/codebase-shrink/tests -v
python scripts/install.py --profile codex --project /path/to/project --all --dry-run
python scripts/evaluate.py export
python scripts/handoff.py integration/handoff-example.json
```

## Status
43 local automated tests passed in Linux with Graphviz available. Live agent evaluation results, runtime discovery, actual Corebase integration and remote CI execution remain unverified. This version implements the local toolkit and integration contracts, not a production certification. Distribution terms remain undecided; see LICENSE-STATUS.md before publishing. See VALIDATION.md for the precise release scope.
