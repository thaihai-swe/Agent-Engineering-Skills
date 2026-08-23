---
name: codebase-documenter
description: Generate repository-level documentation for onboarding and maintenance, including project purpose, architecture, components, setup, development, deployment, testing, and contribution guidance. Use for whole-codebase documentation, not a single API or feature contract.
tags: ['docs', 'codebase', 'architecture', 'onboarding', 'readme']
triggers:
  - 'document this repository'
  - 'document the codebase'
  - 'create onboarding docs'
  - 'write architecture documentation'
  - 'generate a project README'
  - 'document setup and deployment'
  - 'explain the repository structure'
---

# Codebase Documenter

Produce a repository-level Markdown documentation set grounded in the current source code, configuration, tests, and operational files.

## When To Use

Use for:

- New-team onboarding.
- Repository structure and architecture documentation.
- Development, test, deployment, and contribution guides.
- A full README or multi-page project documentation set.

Use `technical-docs` for one feature's API, CLI, schema, or integration contract. Use `visualize-diagram` when a diagram materially improves the documentation. Use `architecture-diagram` only when the user explicitly requests a polished interactive artifact. Use the external `diagram-design` skill when the user wants branded editorial HTML/SVG.

## Depth

- **Quick:** `README.md` and `ARCHITECTURE.md`.
- **Moderate (default):** README, architecture, components, development, deployment, and contributing docs.
- **Deep:** Moderate set plus walkthroughs for 2–3 key flows, a test-coverage map, and an onboarding validation script.

## Workflow

1. Inspect root configuration, package/build manifests, entry points, tests, deployment files, and existing docs.
2. Run `bash scripts/map-workspace.sh <repository-root>` to inventory non-generated directories, file types, file counts, and line counts. Use the report to map directories and identify public/runtime boundaries; inspect representative source files before assigning responsibilities.
3. Trace key flows only far enough to explain ownership, data handoffs, and failure behavior.
4. Draft documentation using `references/templates.md` and `references/best-practices.md`.
5. Add a Mermaid or SVG diagram through `visualize-diagram` when it reduces explanation complexity.
6. Validate every command, path, symbol reference, and stated dependency against the repository.
7. In update mode, preserve developer-authored sections and update only stale generated material.

## Required Coverage

1. Project purpose and audience.
2. High-level architecture and boundaries.
3. Directory structure.
4. Key component responsibilities.
5. External dependencies and integrations.
6. Data models or schemas when relevant.
7. Development prerequisites and setup.
8. Coding conventions and testing.
9. Deployment and operations.
10. Contribution workflow.

## Output Contract

- Use Markdown files unless another format is explicitly requested.
- Save to the user-specified output root, or `docs/` by default.
- Use exact commands from project manifests; do not invent commands.
- Ground claims in source files and include file paths for important implementation facts.
- For `COMPONENTS.md`, derive the directory tree and metrics from `scripts/map-workspace.sh`; do not estimate file counts or line counts manually.
- Mark genuinely unresolved facts as open questions rather than guessing.

## Verification

- Search output for unresolved `TODO`, `PLACEHOLDER`, and `TBD` markers.
- Verify every listed directory and command.
- Confirm the `COMPONENTS.md` directory tree agrees with the workspace-mapper report and excludes generated/dependency directories unless they are operationally relevant.
- Confirm examples match current source and configuration.
- Confirm at least one current architecture or flow diagram is embedded when diagrams are requested.

## Stop Conditions

Stop and report the blocker when the repository cannot be read or the required source of truth is inaccessible.
