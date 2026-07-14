# Repository Guidelines

This document provides instructions for contributors and AI agents working on the Agent Architect Toolkit.

## Project Structure & Module Organization

The project organizes reusable skills within the `skills/` directory:
- `skills/<skill-name>/`: Individual, self-contained skill packages (e.g., `skills/architecture-diagram/`).
- `skills/<skill-name>/SKILL.md`: Skill definition and frontmatter.
- `skills/<skill-name>/README.md`: Instruction manual for the specific skill.
- `skills/<skill-name>/{references,scripts,templates}/`: Optional resources for execution and validation.

All paths in skill configurations and scripts must be relative and machine-independent. Do not reference local user paths, runtime environments, or agent-specific system paths (`.codex`, `.agents`, `CoreZero`, etc.).

## Build, Test, and Development Commands

Before submitting code, validate all skills using the following script from the root directory:
- `./validate-skills.sh`: Runs check on skill package structures, frontmatter properties, file conventions, and path portability rules.

## Coding Style & Naming Conventions

- **Skill Directories**: Lowercase, hyphenated (e.g., `visualize-diagram`).
- **YAML Frontmatter**: All `SKILL.md` files must start with `name` and `description` properties.
- **Markdown Documentation**: Every skill's `README.md` must include a title (`#`), a `When To Use` section, and concrete usage examples.
- **Paths**: Always use relative paths (e.g., `./templates/` instead of absolute paths).

## Testing Guidelines

- There is no central unit testing framework.
- Individual skills may contain local validation scripts (e.g., Python validation or bash linters under `scripts/`).
- Make sure `./validate-skills.sh` runs and returns a `PASSED` status before proposing changes.

## Commit & Pull Request Guidelines

- **Commit Messages**: Use clean, imperative mood messages detailing the specific package updated (e.g., `Add validations to visualize-diagram skill` or `Update technical-docs api templates`).
- **Pull Requests**:
  - Ensure any new or updated skill passes `./validate-skills.sh`.
  - Update the inventory table and selections inside `SKILLS-GUIDE.md` when introducing a new skill.
