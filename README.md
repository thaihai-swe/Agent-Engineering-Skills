# Agent Architect Toolkit

A collection of specialized, highly portable workflow and documentation skills for AI coding agents. This toolkit extends LLMs with procedural context, templates, and validation scripts to handle codebase onboarding, technical specifications, database/API contracts, coding standards, design pattern analysis, Pylint cleanup, and diagram generation.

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
| **[pylint-fixer](./skills/pylint-fixer/)**                     | Collect every Pylint issue and fix them until the scan is clean           | In-place Python fixes plus `artifacts/pylint/` baseline and verify reports          |
| **[prompt-optimizer](./skills/prompt-optimizer/)**             | Rewrite and improve system, user, and image prompts                      | Optimized prompt assets with templates, iteration, and evaluation rubrics           |

---

## Quick Start

Install these skills with the [`skills`](https://github.com/vercel-labs/skills) CLI.

### Install all skills

Install every skill from this toolkit into the current project:

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills --all
```

### Install selected skills

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills \
  --skill architecture-diagram \
  --skill technical-docs \
  --skill visualize-diagram
```

You can repeat `--skill`/`-s` to select more than one skill.

### Preview available skills

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills --list
```

### Install globally

Use `--global`/`-g` to make the skills available across projects instead of installing them only in the current project:

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills --all --global
```

### Install for a specific agent

Use `--agent`/`-a` when the skills should be installed for a particular supported agent:

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills \
  --all \
  --agent codex
```

Use multiple `--agent` options when installing the same skills for more than one agent:

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills \
  --all \
  --agent codex \
  --agent claude-code
```

### Install without prompts

Use `--yes`/`-y` for scripts, CI, or automated setup:

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills --all --global --yes
```

### Copy files instead of symlinking

Use `--copy` when the target environment should receive independent copies of the skill files:

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills \
  --all \
  --copy
```

### Install from another source

The CLI accepts GitHub shorthand, a full repository URL, or a local path:

```bash
# GitHub shorthand
npx skills add thaihai-swe/Agent-Engineering-Skills --all

# Full repository URL
npx skills add https://github.com/thaihai-swe/Agent-Engineering-Skills --all

# Local checkout
npx skills add ./Agent-Engineering-Skills --all
```

### Installation options

| Option | Short form | Purpose |
| --- | --- | --- |
| `--all` | — | Install every skill discovered in the source. |
| `--skill <name>` | `-s <name>` | Install only the named skill; repeat for multiple skills. |
| `--list` | `-l` | List available skills without installing them. |
| `--agent <name>` | `-a <name>` | Target a specific supported agent; repeat for multiple agents. |
| `--global` | `-g` | Install globally instead of only in the current project. |
| `--copy` | — | Copy skill files instead of creating symlinks. |
| `--yes` | `-y` | Accept installation prompts automatically. |

For example, install only the documentation skills globally, copy their files, and skip prompts:

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills \
  --skill codebase-documenter \
  --skill technical-docs \
  --global \
  --copy \
  --yes
```

### Manage installed skills

```bash
npx skills list
npx skills check
npx skills update
npx skills remove <skill-name>
```

---

## Basic Invocation Examples

Once loaded by your agent, trigger the skills using these prompts:

#### Project Coding Standards
> *"Use coding-rules-generator to create a RULES.md for a React, TypeScript, and NestJS project."*

#### Repository Onboarding
> *"Use codebase-documenter to write onboarding documentation for this repository under docs/."*

#### API Endpoint Documentation
> *"Use technical-docs in api mode to document the user auth endpoints."*

#### Interactive Architecture Map
> *"Use architecture-diagram to generate an interactive system overview map."*

#### Pylint Cleanup
> *"Use pylint-fixer to get all the Pylint issues and fix all of them."*

---

## External Integrations & Complementary Skills

The Agent Architect Toolkit is designed to pair seamlessly with specialized external skills:

### Editorial Diagrams with `diagram-design`
For high-density, publication-grade editorial schematics (e.g. flywheels, quadrant matrices, Wardley maps, or database schemas aligned to brand tokens), integrate [`cathrynlavery/diagram-design`](https://github.com/cathrynlavery/diagram-design):

```bash
# Install via skills CLI alongside this repository:
npx skills add cathrynlavery/diagram-design --all
```

* **`visualize-diagram` (In-repo):** Use for editable Mermaid syntax (`.mmd`) and static SVGs directly embedded in Markdown documentation.
* **`architecture-diagram` (In-repo):** Use for self-contained interactive browser maps with dynamic theme switching and raster export controls.
* **`diagram-design` (External):** Use for editorial, publication-ready HTML/SVG diagrams adhering to a 39-type visual taxonomy and strict density rules.

---

## Combined Workflows

Combine multiple skills for complex engineering tasks:

*   **Standards + Onboarding:** Use `coding-rules-generator` to define a `RULES.md`, then run `codebase-documenter` to document the codebase according to those rules.
*   **API Docs + Sequence Diagrams:** Run `technical-docs` in `api` mode and let the agent invoke `visualize-diagram` to generate and embed Mermaid sequence flows directly in the final Markdown.
*   **Client Presentation + Interactive Map:** Use `codebase-documenter` or `technical-docs` to establish facts, then `architecture-diagram` for a theme-switchable HTML map.
*   **Editorial Brand Schematics:** Use `technical-docs` or `codebase-documenter` to extract system boundaries, then invoke external `diagram-design` to render brand-tokenized editorial diagrams.
*   **Refactoring + Quality Check:** Use `design-patterns` in `detect` or `suggest` mode to plan refactoring, then evaluate SOLID compliance using `evaluate` mode.
*   **Python Lint Cleanup:** Use `pylint-fixer` to collect every Pylint finding, apply source fixes, and verify the scan is clean before a PR.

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
