---
name: coding-rules-generator
description: Generates a comprehensive RULES.md file for project coding standards and AI-followable guidelines based on a specific tech stack (e.g., C#, .NET, React, TypeScript). Use this when a user wants to establish coding rules, naming conventions, and architectural patterns for their project.
---

# Coding Rules Generator

## Overview

This skill helps establish a set of clear, AI-optimized coding rules for a project. By providing a tech stack, the skill generates a `RULES.md` file that ensures consistency and high-quality code generation by LLMs.

## Workflow

1.  **Identify Tech Stack**: Ask the user for their primary languages, frameworks, and databases (e.g., "C#, .NET 8, EF Core, React, Tailwind").
2.  **Gather Context**:
    *   Read `references/general-best-practices.md` for core principles like SOLID.
3.  **Generate Rules**:
    *   Use `assets/rules-template.md` as the base structure.
    *   Fill in the sections based on the gathered context and the user's specific stack.
    *   Customize naming conventions and architectural patterns to match the project's needs.
4.  **Finalize**: Write the generated content to `RULES.md` in the project root.

## Guidelines

- **AI-Optimized**: Ensure the rules are explicit. AI performs better with "Always use X" rather than "Consider using X".
- **Consistency**: Align naming conventions across the frontend and backend where appropriate.
- **Pragmatism**: Focus on rules that provide the most value for code quality and maintainability.

## Resources

### references/
- `general-best-practices.md`: Core principles (SOLID, DRY, KISS).


### assets/
- `rules-template.md`: A markdown template for the final `RULES.md` file.
