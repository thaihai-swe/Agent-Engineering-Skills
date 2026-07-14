# Coding Rules Generator Skill

Establish clear, LLM-optimized coding rules and standards for a project. This skill auto-detects framework setups or processes a tech stack to generate a root-level `RULES.md` file containing naming conventions, architectural boundaries, testing guidelines, and common patterns.

## When To Use

Use this skill when you need to:
- Establish coding rules, architectural constraints, or style guides for a repository.
- Ensure consistent code generation by AI assistants (like Codex, Cursor, Copilot, etc.).
- Standardize linting, formatting, testing, naming, and architectural conventions.

**Do not use for:** General software design patterns, refactoring suggestions, or OOP design reviews. Use [design-patterns](../design-patterns/README.md) instead.

## Step-by-Step Flow

1. **Stack Identification:** Detect framework and tooling (React, Angular, NestJS, Vue, Express, TypeScript, ORMs, etc.) using `package.json`, configuration files, and project layout.
2. **Standard Selection:** Match the stack with baseline rules and conventions.
3. **Template Composition:** Populate the standards template, organizing rules into logical areas (Code Style, Architecture, Testing, Security).
4. **Customization:** Refine constraints to match the developer's specific project structure and style guidelines.
5. **Output Generation:** Write a structured `RULES.md` file at the repository root.

## Available Context

- `references/general-best-practices.md` — Core rules for naming, error handling, types, and architecture.
- `assets/rules-template.md` — Base template for structuring the generated `RULES.md` file.

## Example Usage

**Stack Detection:**
> *"Use coding-rules-generator to analyze this repository's tech stack and generate a RULES.md for it."*

**Specific Tech Stack:**
> *"Use coding-rules-generator to create a RULES.md for a React, TypeScript, and NestJS project."*

## Output Convention

Generates or updates a `RULES.md` file at the project root. The file uses structured markdown with explicit code examples (DO and DON'T snippets) to make rules easy for humans and AI agents to follow.

See the [Agent Architect Toolkit Skills Guide](../../SKILLS-GUIDE.md#6-coding-rules-generator) for complete details.
