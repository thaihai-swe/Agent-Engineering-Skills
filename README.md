# Agent Architect Toolkit

A collection of specialized, highly portable workflow and documentation skills for AI coding agents. This toolkit extends LLMs with procedural context, templates, and validation scripts to handle codebase onboarding, technical specifications, database/API contracts, coding standards, design pattern analysis, and diagram generation.

For complete instructions, decision trees, recommended skill combinations, and troubleshooting guidelines, refer to the [Skills User Guide](./SKILLS-GUIDE.md).

---

## The Skill Catalog

| Skill                                                          | Primary Job                                                               | Key Outputs                                                                         |
| -------------------------------------------------------------- | ------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| **[architecture-diagram](./skills/architecture-diagram/)**     | Polished, interactive presentation diagrams and system maps               | Self-contained `.html` wrappers with inline SVGs, theme toggle, and export controls |
| **[visualize-diagram](./skills/visualize-diagram/)**           | Documentation-embedded diagrams (Flowcharts, ERDs, C4, UML, Sequence)     | Raw editable `.mmd` (Mermaid) syntax or static `.svg` renders                       |
| **[codebase-documenter](./skills/codebase-documenter/)**       | Large-scale, multi-file repository onboarding documentation               | Comprehensive set: `README.md`, `ARCHITECTURE.md`, `COMPONENTS.md`, etc.            |
| **[technical-docs](./skills/technical-docs/)**                 | Feature-level contracts (APIs, CLI references, schemas, and integrations) | Granular, code-grounded Markdown specifications in multiple modes                   |
| **[coding-rules-generator](./skills/coding-rules-generator/)** | Project coding standards and AI-followable guidelines                     | A root-level `RULES.md` tailored to your specific tech stack                        |
| **[design-patterns](./skills/design-patterns/)**               | Detect, suggest, and evaluate GoF design patterns in TS/JS codebases      | Markdown refactoring suggestions or detailed JSON quality assessments               |

---

## Quick Start

### 1. Install with `npx skills`

After this repository is published at `thaihai-swe/Agent-Engineering-Skills`, install the package with the Skills CLI.

#### Preview the available skills

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills --list
```

#### Install all six skills

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills --all
```

#### Install selected skills

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills \
  --skill architecture-diagram \
  --skill technical-docs \
  --skill visualize-diagram
```

#### Install globally

Use `-g` when the skills should be available across projects instead of only in the current project.

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills --all -g
```

#### Install non-interactively

Use `-y` for scripts, CI, or automated setup.

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills --all -g -y
```

The CLI also accepts a full repository URL or a local path:

```bash
npx skills add https://github.com/thaihai-swe/Agent-Engineering-Skills --all
npx skills add ./Agent-Engineering-Skills --all
```

#### Manage installed skills

```bash
npx skills list
npx skills check
npx skills update
npx skills remove
```

---

### 2. Basic Invocation Examples

Once loaded by your agent, trigger the skills using these prompts:

#### Project Coding Standards
> *"Use coding-rules-generator to create a RULES.md for a React, TypeScript, and NestJS project."*

#### Repository Onboarding
> *"Use codebase-documenter to write onboarding documentation for this repository under docs/."*

#### API Endpoint Documentation
> *"Use technical-docs in api mode to document the user auth endpoints."*

#### Interactive Architecture Map
> *"Use architecture-diagram to generate an interactive system overview map."*

---

## Combined Workflows

Combine multiple skills for complex engineering tasks:

*   **Standards + Onboarding:** Use `coding-rules-generator` to define a `RULES.md`, then run `codebase-documenter` to document the codebase according to those rules.
*   **API Docs + Sequence Diagrams:** Run `technical-docs` in `api` mode and let the agent invoke `visualize-diagram` to generate and embed Mermaid sequence flows directly in the final Markdown.
*   **Refactoring + Quality Check:** Use `design-patterns` in `detect` or `suggest` mode to plan refactoring, then evaluate SOLID compliance using `evaluate` mode.

---

## Verification & Portability

This toolkit is designed to be fully portable. All paths, references, and scripts are relative and do not assume a specific local machine setup.

To validate that your local skill folder is correctly formatted and free of hardcoded paths, run:
```bash
./validate-skills.sh
```

---

## License

This project is licensed under the MIT License. See [LICENSE](./LICENSE) for details.
