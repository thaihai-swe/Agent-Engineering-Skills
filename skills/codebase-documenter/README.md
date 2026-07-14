# Codebase Documenter Skill

Generate repository-level documentation for onboarding and maintenance, covering project purpose, architecture, components, setup, development, deployment, testing, and contribution guidance.

## When To Use

Use for:
- New-team onboarding documentation.
- Full repository structure and architecture documentation.
- Development, test, deployment, and contribution guides.
- A comprehensive README or multi-page project documentation set.

**Do not use for:** Single feature APIs, CLI references, or schema contracts. Use [technical-docs](../technical-docs/README.md) instead.

## Depth Options

| Level | Output Files |
|-------|--------------|
| **Quick** | `README.md`, `ARCHITECTURE.md` |
| **Moderate** (default) | Quick + `COMPONENTS.md`, `DEVELOPMENT.md`, `DEPLOYMENT.md`, `CONTRIBUTING.md` |
| **Deep** | Moderate + walkthroughs for 2–3 key flows, test-coverage map, onboarding validation script |

## Available Context

- `references/templates.md` — Markdown templates for each output file.
- `references/best-practices.md` — Authoring guidelines and style conventions.
- `references/diagram-patterns.md` — Diagram types and placement suggestions.
- `evals/evals.json` — Quality evaluation criteria.

## Step-by-Step Flow

1. Inspect root configuration, package/build manifests, entry points, tests, deployment files, and existing docs.
2. Map directories and identify public/runtime boundaries.
3. Trace key flows only far enough to explain ownership, data handoffs, and failure behavior.
4. Draft documentation using templates and best practices.
5. Add a Mermaid or SVG diagram through `visualize-diagram` when it reduces explanation complexity.
6. Validate every command, path, symbol reference, and stated dependency against the repository.
7. In update mode, preserve developer-authored sections and update only stale generated material.

## Example Usage

**Moderate Onboarding Set:**
> *"Use codebase-documenter to write onboarding documentation for this repository under docs/."*

**Deep Documentation:**
> *"Use codebase-documenter at deep level to generate full onboarding docs including flow walkthroughs and a test map."*

## Output Convention

Files are written to the repository root or a specified `docs/` directory. Each file is self-contained and cross-referenced.

See the [Agent Architect Toolkit Skills Guide](../../SKILLS-GUIDE.md#4-codebase-documenter) for complete details.
