---
name: technical-docs
description: Generate feature-level technical documentation for APIs, CLI commands, schemas, migrations, state transitions, and complex integrations. Use when the request concerns a specific feature or public contract rather than the whole repository.
tags: ['docs', 'technical', 'api', 'schema', 'cli', 'integration']
triggers:
  - 'technical docs'
  - 'api documentation'
  - 'document this endpoint'
  - 'document the CLI'
  - 'document a schema'
  - 'document a migration'
  - 'document an integration flow'
  - 'write a developer guide for this feature'
---

# Technical Docs

Generate targeted, durable Markdown documentation for one feature, interface, or integration. Ground every contract in implementation and tests.

## When To Use

Use for:

- REST, GraphQL, gRPC, library, or CLI contracts.
- Request/response schemas and validation behavior.
- Database migrations and lifecycle/state transitions.
- Cross-component or external-service integration flows.
- Feature-specific developer guides.

Use `codebase-documenter` for repository-wide onboarding and architecture. Use `visualize-diagram` for standalone Mermaid or SVG diagrams. Use `architecture-diagram` only for polished interactive presentation output. Use the external `diagram-design` skill for branded editorial HTML/SVG.

## Modes

- `api`: routes, authentication, inputs, processing, responses, errors, side effects, dependencies.
- `flow`: triggers, entry points, orchestration, data/event handoffs, failure paths.
- `schema`: tables, fields, relationships, constraints, migrations, lifecycle implications.
- `cli`: commands, arguments, options, environment variables, examples, exit behavior.

Select the mode that matches the primary contract; combine modes only when the feature genuinely requires it.

## Source-of-Truth Precedence

1. Current implementation and validation logic.
2. Tests and executable configuration.
3. API/schema specifications and migration files.
4. Existing documentation and plans.

When sources conflict, document the implemented behavior and call out the discrepancy.

## Workflow

1. Scope the feature, audience, version, and included interfaces.
2. Inspect implementation, route/command registration, validators, serializers, tests, migrations, and integrations.
3. Select the appropriate template under `references/`.
4. Write concrete examples that match actual validation and response behavior.
5. Add a Mermaid flow, sequence, ERD, or state diagram through `visualize-diagram` when useful.
6. Verify symbols, paths, statuses, payloads, constraints, error cases, and side effects.
7. List only unresolved questions that affect correctness or reader trust.

## Output Contract

- Use Markdown unless another format is requested.
- Save to the user-specified output root, or `docs/` by default.
- Use `references/api-document-template.md` for `api` mode.
- Use `references/flow-document-template.md` for `flow` mode.
- Prefer concise tables and valid code blocks over screenshots.
- Do not use generic placeholders or invented payloads.

## Verification

- Confirm every referenced symbol exists.
- Confirm payload examples satisfy current validation.
- Confirm status codes, error shapes, limits, and authentication requirements.
- Confirm migrations and schema descriptions match the current files.
- Validate any included Mermaid or SVG artifact with `visualize-diagram` scripts.
