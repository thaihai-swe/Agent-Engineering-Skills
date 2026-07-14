# Technical Docs Skill

Generate feature-level technical documentation grounded in the current implementation and tests. This skill covers APIs, CLI commands, schemas, migrations, state transitions, and complex integrations.

## When To Use

Use for:
- REST, GraphQL, gRPC, library, or CLI contracts.
- Request/response schemas and validation behavior.
- Database migrations and lifecycle/state transitions.
- Cross-component or external-service integration flows.
- Feature-specific developer guides.

**Do not use for:** Repository-wide onboarding or architecture documentation. Use [codebase-documenter](../codebase-documenter/README.md) instead.

## Modes

Choose one primary mode based on the contract being documented:

| Mode | Documents | Typical Output |
|------|-----------|----------------|
| `api` | Routes, authentication, inputs, processing, responses, errors, side effects, dependencies | API reference or endpoint document |
| `flow` | Triggers, entry points, orchestration, data/event handoffs, failure paths | Integration or process flow guide |
| `schema` | Tables, fields, relationships, constraints, migrations, lifecycle implications | Schema and migration reference |
| `cli` | Commands, arguments, options, environment variables, examples, exit behavior | CLI reference |

Combine modes only when a feature genuinely requires multiple contracts, such as an API endpoint backed by a schema migration and asynchronous flow.

## Source-of-Truth Order

Resolve conflicts in this order:
1. Current implementation and validation logic.
2. Tests and executable configuration.
3. API/schema specifications and migration files.
4. Existing documentation.
5. User-provided assumptions, clearly labeled when they cannot be verified.

## Step-by-Step Flow

1. Identify the feature boundary and select the primary mode.
2. Inspect implementation, routes/commands, schemas, tests, configuration, migrations, and external-service adapters.
3. Trace normal, validation-error, dependency-error, and retry/rollback paths.
4. Draft the document using the relevant local template and coverage checklist.
5. Add a diagram through [visualize-diagram](../visualize-diagram/README.md) when the data or control flow is difficult to explain with prose.
6. Verify every field, option, status code, event, command, and example against source code.
7. Record unknowns and assumptions instead of inventing contract behavior.

## Mode Examples

### API
> *"Use technical-docs in api mode to document the user authentication endpoints, including authentication, validation, response examples, errors, and side effects."*

### Flow
> *"Use technical-docs in flow mode to document the checkout flow from the HTTP entry point through payment, inventory, events, retries, and failure handling."*

### Schema
> *"Use technical-docs in schema mode to document the billing tables, relationships, constraints, migration history, and data lifecycle."*

### CLI
> *"Use technical-docs in cli mode to document the `deploy` command, all options and environment variables, examples, exit codes, and failure behavior."*

## Available Context

- `references/api-document-template.md`
- `references/api-coverage-checklist.md`
- `references/flow-document-template.md`
- `references/flow-coverage-checklist.md`

## Output Convention

Write durable Markdown in the repository’s established documentation location. Prefer one document per feature or contract, with stable headings, explicit examples, and links to related source files.

See the [Agent Architect Toolkit Skills Guide](../../SKILLS-GUIDE.md#5-technical-docs) for complete details.
