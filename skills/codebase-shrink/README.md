# codebase-shrink · v3.0.0

A portable engineering skill inspired by EL4CTEO's [shrink-anything](https://github.com/EL4CTEO/shrink-anything). Independent instructions and read-only Python helpers; no upstream implementation bundled, no automatic deletion engine. Designed for a Corebase DevFlow-style risk-based engineering workflow, without requiring that toolkit.

## Install

Copy this entire `codebase-shrink` directory into your agent's configured skills location. Common project locations (confirm with your installed agent version): `.agents/skills/` or `.claude/skills/`. Preserve the folder name and `SKILL.md`. In a toolkit with its own installer, register the folder according to its actual installation contract. No shell permissions are preapproved by this skill.

## Invoke

- Scan for dead code and unused dependencies, without editing sources.
- Plan the safest reductions in the cart module, with evidence and test gates.
- Apply the explicitly approved low-risk candidate C-001, then verify and report.
- Compare the production bundle before and after this cleanup; do not modify sources.

## Files

- `SKILL.md`: activation metadata, workflow, authority, input/output contracts.
- `references/`: discovery playbook, risk/verification gates, ecosystem notes, optional CLI integration.
- `assets/`: scope, candidate and report templates, example check manifest.
- `scripts/`: standard-library Python inventory and check comparator.
- `tests/`: helper unit tests (temporary Git repo fixture; requires Git).

## Run helper tests

From this folder, with Python 3.9+ and Git installed:

```sh
python -m unittest discover -s tests -v
```

The comparison helper requires exact check IDs and test identities. When the real runner does not expose test identities, treat comparison as unavailable and obtain human review; do not fabricate them. Inventory does not identify dead code, estimate tokens, or include untracked files. The agent must perform semantic analysis and execute approved project checks separately.

## Design and limitations

Original skill content, based on the workflow idea in the upstream MIT repository, not a fork. No license selected for this package; choose distribution terms before publishing. Agent Skills specification: https://agentskills.io/specification. No integration with a particular agent runtime or current DevFlow installer has been tested. No production repository was modified.

## v3 advanced guidance
See [advanced methodology](references/advanced.md) and [evidence contract](assets/evidence-contract.md). Domain outputs: Candidate ledger; before/after metrics; regression evidence; restoration record. Evaluation cases are unexecuted model fixtures.
