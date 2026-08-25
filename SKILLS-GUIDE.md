# Agent Architect Toolkit — Skills User Guide

This is the complete operating guide for the skills in this repository. It explains how to select a skill, how to provide a request, what the skill does, what it produces, how to combine skills, and how to verify the result.

## 0. Install The Toolkit

Install skills with the `skills` CLI after publishing this repository at `thaihai-swe/Agent-Engineering-Skills`.

### Discover available skills

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills --list
```

### Install the complete toolkit

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills --all
```

### Install selected skills

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills \
  --skill codebase-documenter \
  --skill technical-docs \
  --skill visualize-diagram
```

### Install globally or non-interactively

```bash
npx skills add thaihai-swe/Agent-Engineering-Skills --all -g
npx skills add thaihai-swe/Agent-Engineering-Skills --all -g -y
```

### Install from a URL or local checkout

```bash
npx skills add https://github.com/thaihai-swe/Agent-Engineering-Skills --all
npx skills add ./Agent-Engineering-Skills --all
```

### Manage installed skills

```bash
npx skills list
npx skills check
npx skills update
npx skills remove
```

## 1. Skill Inventory

| Skill                    | Scope                   | Select it when                                                | Primary output          |
| ------------------------ | ----------------------- | ------------------------------------------------------------- | ----------------------- |
| `codebase-documenter`    | Entire repository       | You need onboarding or repository-wide documentation          | Multi-file Markdown     |
| `technical-docs`         | One feature or contract | You need API, CLI, schema, flow, or integration documentation | Focused Markdown        |
| `coding-rules-generator` | Project standards       | You need AI-followable coding rules for a tech stack          | `RULES.md`              |
| `design-patterns`        | Pattern analysis        | You need GoF pattern detection, suggestion, or evaluation     | JSON or Markdown report |
| `pylint-fixer`           | Python lint cleanup     | You need to collect and fix every Pylint issue in a path      | Clean source + reports  |
| `prompt-optimizer`       | Prompt rewrite/optimize | You need to optimize, structure, iterate, evaluate, or rewrite AI prompts | Optimized prompt assets |
| `visualize-diagram`      | Documentation diagrams  | You need editable Mermaid or static SVG                       | `.mmd` or `.svg`        |
| `architecture-diagram`   | Presentation diagrams   | You need polished interactive HTML with inline SVG            | Self-contained `.html`  |

The old `mermaid-diagram` skill is retired. Use `visualize-diagram` for Mermaid.

`diagram-design` is not shipped in this repository. Install it separately from [`cathrynlavery/diagram-design`](https://github.com/cathrynlavery/diagram-design) when you need branded editorial HTML/SVG.

## 2. Selection Algorithm

Ask these questions in order:

1. **Is the subject the whole repository?** Use `codebase-documenter`.
2. **Is the subject one feature, interface, migration, or integration?** Use `technical-docs`.
3. **Do you need project coding standards or AI-followable rules for a tech stack?** Use `coding-rules-generator`.
4. **Do you need design-pattern detection, suggestion, or quality evaluation?** Use `design-patterns`.
5. **Do you need to collect or fix Pylint issues in Python code?** Use `pylint-fixer`.
6. **Is the desired result a diagram?** Use a diagram skill.
7. **Does the diagram need branded editorial HTML/SVG, 39 visual types, or brand-token matching?** Use the external `diagram-design` skill.
8. **Does the diagram need interactive HTML, theme switching, or presentation export?** Use `architecture-diagram`.
9. **Does the diagram need editable Mermaid or static SVG for documentation?** Use `visualize-diagram`.

If a request needs prose plus a diagram, the documentation skill is primary and the diagram skill is supporting:

```text
Repository docs + editable diagram: codebase-documenter + visualize-diagram
Feature/API docs + sequence diagram: technical-docs + visualize-diagram
Client presentation + accurate system facts: technical-docs or codebase-documenter + architecture-diagram
Editorial brand schematic: technical-docs or codebase-documenter + diagram-design
```

If a request needs prompt rewriting or optimization, use `prompt-optimizer` as the primary skill.

## 3. How To Write A Good Request

Include these details whenever possible:

- **Subject:** repository, feature, endpoint, workflow, schema, command, or system.
- **Audience:** new developer, service owner, API consumer, operator, reviewer, or client.
- **Scope:** files, directories, routes, services, tables, or workflows to include.
- **Depth:** quick, moderate, or deep for repository documentation.
- **Mode:** `api`, `flow`, `schema`, or `cli` for `technical-docs`.
- **Format:** Markdown, Mermaid, SVG, interactive HTML, or editorial HTML.
- **Output root:** where generated files should be written.
- **Constraints:** version, style, privacy boundaries, or required examples.

A request can omit details that are discoverable from the repository. The skill should inspect the code before asking for information that the code already provides.

# 4. `codebase-documenter`

## Purpose

`codebase-documenter` explains an entire repository for onboarding, maintenance, and operational understanding. It is not the right skill for documenting only one endpoint or one feature.

## Use It For

- Project README creation or overhaul.
- Repository architecture and component boundaries.
- Directory and module documentation.
- Development and testing setup.
- Deployment and operational documentation.
- Contribution and coding guidance.
- New-team onboarding.

## Do Not Use It For

- A single API contract: use `technical-docs` in `api` mode.
- A single database migration: use `technical-docs` in `schema` mode.
- A standalone diagram: use `visualize-diagram`.
- A polished interactive presentation: use `architecture-diagram`.
- A branded editorial schematic: use the external `diagram-design` skill.

## Depth Options

| Depth      | Files and coverage                                                           | Use when                                     |
| ---------- | ---------------------------------------------------------------------------- | -------------------------------------------- |
| `quick`    | `README.md`, `ARCHITECTURE.md`                                               | Fast orientation or early project assessment |
| `moderate` | README, architecture, components, development, deployment, contributing      | Normal onboarding documentation; default     |
| `deep`     | Moderate set plus key-flow walkthroughs, test map, and onboarding validation | New teams or critical systems                |

## Step-by-Step Flow

1. Inspect root files, package/build manifests, entry points, tests, deployment files, and existing docs.
2. Map top-level directories and identify runtime boundaries.
3. Identify major components and their responsibilities.
4. Trace two to five important flows only as deeply as needed.
5. Check external services, data stores, queues, caches, and configuration.
6. Select the requested depth and load the repository templates.
7. Draft the documentation set with claims grounded in source files.
8. Request `visualize-diagram` for an architecture, flow, sequence, ERD, or state diagram when it improves understanding.
9. Verify commands, paths, symbols, dependencies, and examples.
10. In update mode, preserve human-authored sections and change only stale material.

## Expected Output

Moderate documentation normally includes:

```text
docs/
├── README.md
├── ARCHITECTURE.md
├── COMPONENTS.md
├── DEVELOPMENT.md
├── DEPLOYMENT.md
└── CONTRIBUTING.md
```

The exact files may be adjusted when the repository already has a documentation structure.

## Required Coverage

- Project purpose and audience.
- System architecture and boundaries.
- Directory structure.
- Component responsibilities.
- Dependencies and integrations.
- Data models where relevant.
- Setup prerequisites and commands.
- Development and testing workflow.
- Deployment and operations.
- Contribution process and code style.

## Request Template

```text
Use codebase-documenter at moderate depth.
Document this repository for a new developer.
Cover purpose, architecture, components, setup, development, testing,
deployment, and contribution guidance.
Add Mermaid diagrams where they improve comprehension.
Write output under docs/.
```

## Acceptance Checks

- Every listed directory exists.
- Every setup command is present in a manifest or executable project file.
- Testing instructions are actionable.
- Deployment statements identify evidence or uncertainty.
- No invented architecture or dependencies appear.
- Generated documentation contains no unresolved placeholders.

# 5. `technical-docs`

## Purpose

`technical-docs` documents one feature, interface, or contract. Choose exactly one primary mode, then combine modes only when the feature requires it.

## Mode Selection

| Mode     | Primary subject                                                     | Main reference                                           |
| -------- | ------------------------------------------------------------------- | -------------------------------------------------------- |
| `api`    | HTTP, GraphQL, gRPC, library, or public service contracts           | `technical-docs/references/api-document-template.md`     |
| `flow`   | End-to-end workflows, orchestration, events, and integrations       | `technical-docs/references/flow-document-template.md`    |
| `schema` | Database tables, models, relationships, constraints, and migrations | Use API/flow templates as structure plus schema evidence |
| `cli`    | Commands, options, environment variables, output, and exit behavior | Use contract-style Markdown with executable examples     |

## Mode: `api`

### Use When

Use `api` when documenting:

- REST endpoints.
- GraphQL queries, mutations, or subscriptions.
- gRPC services and RPC methods.
- Public library methods.
- Request/response schemas.
- Authentication, authorization, rate limits, and errors.

### Inspect First

Inspect:

- Router or route registration.
- Controllers, handlers, and middleware.
- Request validators and serializers.
- Authentication and authorization checks.
- Response builders and error types.
- Tests and OpenAPI/schema files.
- Side effects such as events, jobs, notifications, or writes.

### Document

For each endpoint or method, include:

1. Purpose.
2. Method/path or operation name.
3. Entry point.
4. Authentication and authorization.
5. Path, query, header, and body inputs.
6. Validation rules and limits.
7. Processing sequence.
8. Success responses and body shapes.
9. Error responses and conditions.
10. Side effects and dependencies.
11. Request and response examples.
12. Idempotency, retry, caching, or consistency notes when relevant.

### API Request Template

```text
Use technical-docs in api mode.
Document <routes/module> for <audience>.
Inspect route registration, handlers, middleware, validators, serializers,
tests, and API specifications.
Cover authentication, inputs, validation, processing, success responses,
errors, side effects, dependencies, limits, and concrete examples.
Add a sequence diagram for the primary request flow.
Write output under docs/.
```

### API Acceptance Checks

- Every documented route exists.
- Every method and path is correct.
- Examples satisfy current validation.
- Status codes and error envelopes match implementation.
- Auth and permissions are not omitted.
- Side effects and downstream calls are identified.

## Mode: `flow`

### Use When

Use `flow` when explaining:

- Order or payment processing.
- Event-driven workflows.
- Background jobs and consumers.
- Webhook processing.
- Approval or review lifecycles.
- Cross-service orchestration.
- Retry, failure, and recovery behavior.

### Inspect First

Inspect:

- Triggers: HTTP, event, scheduler, CLI, webhook, or internal call.
- Entry point: controller, consumer, job runner, or workflow engine.
- Orchestration and service calls.
- Reads and writes to stores, caches, queues, or files.
- External integrations.
- Success, failure, retry, timeout, and compensation paths.
- State transitions and emitted events.

### Document

For each workflow, include:

1. Purpose.
2. Trigger.
3. Entry point.
4. Main steps in order.
5. Data and event handoffs.
6. Components and dependencies.
7. Important failure paths.
8. Retries, timeouts, and idempotency.
9. State transitions.
10. Final outcome and observable side effects.

### Flow Request Template

```text
Use technical-docs in flow mode.
Document the <workflow> from trigger to final outcome.
Trace the entry point, orchestration, reads/writes, events, queues,
external calls, retries, failures, and state transitions.
Add a Mermaid flowchart or sequence diagram.
Write output under docs/.
```

### Flow Acceptance Checks

- The trigger and entry point are explicit.
- The happy path is complete.
- Material failure paths are included.
- Data and events are labeled accurately.
- Retry and idempotency behavior is not guessed.
- States and transitions match implementation.

## Mode: `schema`

### Use When

Use `schema` for:

- Database tables and relationships.
- ORM models.
- Migration documentation.
- Event or message schemas.
- State-bearing entities.
- Constraints, indexes, and data retention behavior.

### Inspect First

Inspect:

- Migration files and schema definitions.
- Models/entities and field declarations.
- Foreign keys and relationship definitions.
- Unique constraints and indexes.
- Validation and serialization rules.
- Lifecycle/status fields.
- Seed data and fixtures.
- Queries and tests that reveal actual usage.

### Document

Include:

1. Purpose and ownership of the data.
2. Tables/entities and important fields.
3. Primary and foreign keys.
4. Relationships and cardinality.
5. Required, nullable, unique, and default values.
6. Indexes and query implications.
7. State/status values and transitions.
8. Migration history and compatibility concerns.
9. Retention, deletion, audit, or privacy behavior.
10. An ERD or state diagram when useful.

### Schema Request Template

```text
Use technical-docs in schema mode.
Document <tables/models/migration> for <audience>.
Inspect migrations, models, constraints, indexes, validators, queries,
and tests. Explain fields, relationships, lifecycle states, migration
compatibility, retention, and privacy behavior.
Add an ERD or state diagram where useful.
Write output under docs/.
```

### Schema Acceptance Checks

- Every field and relationship matches the current schema.
- Nullability, defaults, uniqueness, and constraints are accurate.
- Migration ordering and compatibility risks are clear.
- ERD relationships match foreign keys or documented domain behavior.
- Privacy and retention assumptions are explicit.

## Mode: `cli`

### Use When

Use `cli` for:

- Command-line tools.
- Scripts used by developers or operators.
- Build, migration, deployment, and maintenance commands.
- Environment variables and configuration flags.

### Inspect First

Inspect:

- CLI entry points and command registration.
- Positional arguments and options.
- Help text and defaults.
- Environment variables and config files.
- Exit codes and error handling.
- Required permissions and filesystem/network effects.
- Examples in tests, Makefiles, package manifests, or CI.

### Document

Include:

1. Purpose and prerequisites.
2. Installation or invocation command.
3. Command tree.
4. Arguments and options.
5. Defaults and environment variables.
6. Input/output formats.
7. Exit codes and errors.
8. Side effects and safety warnings.
9. Examples for common and failure cases.
10. Troubleshooting guidance.

### CLI Request Template

```text
Use technical-docs in cli mode.
Document the <tool/command> for <audience>.
Inspect command registration, help text, configuration, environment
variables, exit codes, tests, and CI usage.
Include exact invocation examples, options, outputs, errors, and safety notes.
Write output under docs/.
```

### CLI Acceptance Checks

- Commands and options are executable as documented.
- Defaults and environment variables are correct.
- Exit behavior is documented.
- Destructive or irreversible actions are clearly marked.
- Examples do not depend on undocumented local state.

## Technical Docs Source-of-Truth Order

1. Current implementation and validation logic.
2. Tests and executable configuration.
3. Schemas, migrations, and formal specifications.
4. Existing documentation and plans.

When sources conflict, document the implemented behavior and identify the conflict.


# 6. `coding-rules-generator`

## Purpose

`coding-rules-generator` creates a project-level `RULES.md` that defines explicit, AI-followable coding standards for a given tech stack. Use it to establish consistency for humans and agents before or during implementation.

## Use It For

- Establishing project coding standards from a stack such as C#/.NET, React, TypeScript, or NestJS.
- Defining naming conventions, architecture boundaries, testing rules, and PR expectations.
- Creating AI-optimized instructions that reduce ambiguous code generation.
- Bootstrapping rules for a new repository or a major stack upgrade.

## Do Not Use It For

- Explaining an existing repository structure: use `codebase-documenter`.
- Documenting one API or workflow: use `technical-docs`.
- Detecting or evaluating GoF patterns in existing code: use `design-patterns`.

## Inputs

Provide as much of this as possible:

- Primary languages and frameworks.
- Databases, ORMs, and state management tools.
- Frontend and backend separation if both exist.
- Existing style preferences or constraints.
- Output location if not the project root.

If stack details are missing, inspect project manifests such as `package.json`, `*.csproj`, `tsconfig.json`, or solution files before asking.

## Step-by-Step Flow

1. Identify the tech stack from the user or project manifests.
2. Read `coding-rules-generator/references/general-best-practices.md` for baseline principles such as SOLID, DRY, and KISS.
3. Load `coding-rules-generator/assets/rules-template.md`.
4. Customize the template for the stack:
   - naming conventions
   - folder and layering rules
   - error handling and logging
   - testing and coverage expectations
   - architecture and dependency boundaries
   - AI-specific always/never rules
5. Prefer explicit instructions such as "Always use X" over soft suggestions.
6. Align frontend and backend conventions where practical.
7. Write `RULES.md` to the project root unless another location is requested.
8. Report what was customized and any unresolved stack assumptions.

## Expected Output

```text
RULES.md
```

Typical sections include:

- Project context and stack
- Architecture rules
- Naming conventions
- Code organization
- Error handling and logging
- Testing standards
- Security and performance defaults
- AI generation constraints

## Request Template

```text
Use coding-rules-generator.
Create RULES.md for this stack: <languages/frameworks/databases>.
Audience: developers and AI coding agents.
Include naming conventions, architecture boundaries, testing rules,
error handling, and AI always/never constraints.
Write the file to the project root.
```

## Acceptance Checks

- The rules are specific to the provided stack, not generic filler.
- Instructions are explicit and AI-followable.
- Naming and architecture rules are consistent across layers.
- The generated file uses the template structure unless the user requested a different format.
- Unresolved assumptions are listed.

# 7. `design-patterns`

## Purpose

`design-patterns` detects, suggests, and evaluates Gang of Four (GoF) design patterns in TypeScript/JavaScript codebases. It is stack-aware and prefers framework-native alternatives when they exist.

## Operating Modes

| Mode       | Use for                                              | Primary output                               |
| ---------- | ---------------------------------------------------- | -------------------------------------------- |
| `detect`   | Find existing GoF patterns in a path                 | JSON report with confidence scores           |
| `suggest`  | Recommend patterns for smells or refactoring targets | Markdown report with prioritized suggestions |
| `evaluate` | Score the quality of a pattern implementation        | JSON report with criterion scores            |

## Mode Selection

- Use `detect` when the user asks "what patterns are already used?"
- Use `suggest` when the user asks "how should this be refactored?" or "which pattern should I apply?"
- Use `evaluate` when the user asks "is this Singleton/Factory/Observer implementation good?"

## Supported Stacks

React, Angular, NestJS, Vue, Express, RxJS, Redux/Zustand, and common ORMs.

## Mode: `detect`

### Use When

- Auditing an existing codebase for pattern usage.
- Mapping custom pattern implementations versus framework-native patterns.
- Preparing a refactor or architecture review.

### Step-by-Step Flow

1. Detect the stack from `package.json`, framework configs, `tsconfig.json`, and file extensions.
2. Search candidate files for pattern signatures.
3. Validate candidates against pattern rules.
4. Classify each match as stack-native or custom.
5. Assign confidence scores.
6. Produce a JSON report with locations, pattern names, confidence, and notes.

### Request Template

```text
Use design-patterns in detect mode.
Analyze <path>.
Identify GoF patterns with confidence scores and stack context.
Prefer JSON output.
```

### Acceptance Checks

- Stack detection is documented.
- Each finding includes file path, pattern name, and confidence.
- Native framework patterns are distinguished from custom implementations.

## Mode: `suggest`

### Use When

- Refactoring a module with code smells.
- Choosing among creational, structural, or behavioral patterns.
- Looking for stack-native alternatives before inventing custom patterns.

### Step-by-Step Flow

1. Detect the stack and target scope.
2. Identify code smells such as switch-on-type, long parameter lists, or global state.
3. Map smells to candidate patterns using the skill signatures.
4. Prefer stack-native solutions when available.
5. Rank suggestions by impact and feasibility.
6. Produce a Markdown report with examples and recommended next steps.

### Request Template

```text
Use design-patterns in suggest mode.
Review <path>.
Focus on <creational/structural/behavioral or specific smell>.
Prefer stack-native alternatives and include prioritized refactoring suggestions.
```

### Acceptance Checks

- Suggestions are grounded in observed code smells.
- Stack-native alternatives are preferred when available.
- Priorities and example rewrites are present for high-value recommendations.

## Mode: `evaluate`

### Use When

- Reviewing a known pattern implementation.
- Checking correctness, testability, SOLID compliance, or documentation quality.
- Auditing Singleton, Factory, Observer, Strategy, or similar implementations.

### Step-by-Step Flow

1. Identify the pattern under review.
2. Assess correctness, testability, SOLID alignment, documentation, and common anti-patterns.
3. Score each criterion.
4. List concrete issues and recommended fixes.
5. Produce a JSON quality report.

### Request Template

```text
Use design-patterns in evaluate mode.
Evaluate <file or path>.
Pattern focus: <pattern or all detected patterns>.
Score correctness, testability, SOLID compliance, and documentation.
```

### Acceptance Checks

- Pattern identity is explicit.
- Scores and issues are specific to the reviewed implementation.
- Recommendations are actionable and stack-aware.

## Combined Usage With Other Skills

```text
design-patterns(detect) → codebase-documenter
  Document pattern usage as part of architecture docs.

design-patterns(suggest) → technical-docs(flow)
  Document the chosen refactoring approach and new workflow.

coding-rules-generator → design-patterns(suggest)
  Establish project rules, then recommend pattern-level improvements.

design-patterns(evaluate) → architecture-diagram
  Present a polished before/after architecture view after a pattern decision.
```

# 8. `visualize-diagram`

## Purpose

`visualize-diagram` creates diagrams for Markdown, plans, specifications, READMEs, and static documentation assets.

## Output Modes

| Mode      | Output          | Choose it when                                            |
| --------- | --------------- | --------------------------------------------------------- |
| `mermaid` | Editable `.mmd` | Source control, GitHub, Notion, or manual editing matters |
| `svg`     | Static `.svg`   | A polished vector asset is needed for docs or publishing  |

## Diagram Types

- Architecture: services, boundaries, storage, networks.
- Flowchart: processes, decisions, algorithms.
- Sequence: time-ordered calls and interactions.
- Data flow: movement, transformations, pipelines, lineage.
- ERD: data entities and relationships.
- C4: context, container, and component views.
- Class: object/domain structures.
- State: lifecycle and transitions.
- Use case: actors and system capabilities.
- Feature matrix: comparisons.

## Step-by-Step Flow

1. Identify the diagram type and audience.
2. Decide whether Mermaid or SVG is the correct output.
3. Extract actors, nodes, boundaries, relationships, and direction.
4. Keep the first version focused on the primary flow.
5. Add labels for important data, operations, events, or guards.
6. Use semantic shapes and readable spacing.
7. Write the `.mmd` or `.svg` file under `artifacts/diagrams/` unless another location is requested.
8. Validate the output.
9. Report the absolute output path and any unavailable optional renderer.

## Diagram Request Template

```text
Use visualize-diagram in <mermaid/svg> mode.
Create a <diagram type> for <subject>.
Audience: <audience>.
Include: <actors/components>, <relationships/steps>, and <important labels>.
Use <TD/LR> orientation and keep the diagram focused.
Save under artifacts/diagrams/ and validate the result.
```

## Validation Commands

```bash
python3 visualize-diagram/scripts/validate_mermaid.py path/to/diagram.mmd
bash visualize-diagram/scripts/validate-svg.sh path/to/diagram.svg
python3 visualize-diagram/scripts/render_mermaid.py path/to/diagram.mmd path/to/diagram.svg
```

The renderer requires Mermaid CLI (`mmdc`). Structural validation can still succeed when `mmdc` is unavailable.

# 9. `architecture-diagram`

## Purpose

`architecture-diagram` creates polished, self-contained HTML diagrams for presentations, client deliverables, and browser viewing.

## Diagram Modes

| Mode           | Use for                                                     |
| -------------- | ----------------------------------------------------------- |
| `architecture` | Services, cloud, databases, networking, security boundaries |
| `workflow`     | Processes, approvals, CI/CD, runbooks, swimlanes            |
| `sequence`     | API calls and request/response interactions                 |
| `data-flow`    | Pipelines, ETL/ELT, lineage, PII paths                      |
| `lifecycle`    | States and status transitions                               |

## Step-by-Step Flow

1. Confirm that presentation-quality interactive HTML is actually needed.
2. Choose the diagram mode.
3. Extract nodes, boundaries, relationships, direction, and labels.
4. Load `architecture-diagram/templates/diagram-skeleton.html`.
5. Use the layout guidance and semantic SVG patterns.
6. Place arrows before nodes in SVG painter order.
7. Bind colors to CSS variables for theme switching.
8. Assemble a complete self-contained HTML file.
9. Validate the inline SVG.
10. Report the absolute `.html` path and any unverified export behavior.

## Request Template

```text
Use architecture-diagram in <architecture/workflow/sequence/data-flow/lifecycle> mode.
Create a polished interactive diagram for <subject>.
Audience: <audience>.
Include: <components/steps>, boundaries, relationships, and labels.
Use dark/light theme switching and local export controls.
Save the self-contained HTML under artifacts/diagrams/.
Validate the inline SVG before finishing.
```

## Design Rules

- Use system fonts only.
- Keep the HTML self-contained.
- Use CSS variables instead of hardcoded element colors.
- Keep labels short and increase canvas size rather than compressing content.
- Route connectors through gaps and mask them behind opaque nodes.
- Use semantic shapes consistently.

> **Note on `diagram-design` (External):** When an assignment requires 39 editorial layout grammars, website-extracted brand tokens, or strict 4px grid and 4/10 density budgets, install and invoke external [`cathrynlavery/diagram-design`](https://github.com/cathrynlavery/diagram-design) (`npx skills add cathrynlavery/diagram-design --all`).

# 10. `pylint-fixer`

## Purpose

`pylint-fixer` discovers Python files, runs Pylint to collect every issue, and fixes them in source code until the scan is clean or every remaining issue has a concrete blocker.

## Modes

| Mode | Behavior | Use when |
| --- | --- | --- |
| `fix` (default) | Collects issues, applies safe fixes, re-scans, and generates before/after reports | You want Pylint issues resolved in code |
| `collect` | Runs Pylint and creates a structured JSON/Markdown inventory without modifying source | You only need an audit of current issues |
| `verify` | Compares current scan against a baseline report | You want to verify a previous cleanup pass |

## Step-by-Step Flow

1. **Discovery:** Find target Python files, existing Pylint configuration (`.pylintrc`, `pyproject.toml`, `setup.cfg`), and excluded/generated paths.
2. **Baseline Collection:** Run `python3 scripts/collect-pylint.py <target> --output artifacts/pylint/baseline.json`.
3. **Classification & Order:** Sort findings by severity:
   - Fatal / parse errors first
   - Errors (`E`)
   - Warnings (`W`: unused imports, bad exception handling, logging issues)
   - Conventions (`C`: formatting, docstrings, imports, then safe naming renames)
   - Refactorings (`R`: helpers, duplication, branch simplification)
4. **Iterative Fixing:** Fix files one at a time or in small batches, preserving runtime behavior and existing test contracts.
5. **Re-scan & Verification:** Run `python3 scripts/collect-pylint.py` and `python3 scripts/verify-pylint.py` to ensure no regressions or new symbols.
6. **Report:** Generate `artifacts/pylint/fix-report.md`.

## Request Template

```text
Use pylint-fixer in fix mode.
Target: <path or repository root>.
Fix all Pylint errors, warnings, refactorings, and conventions.
Verify that no new issues are introduced and write reports under artifacts/pylint/.
```

## Validation Commands

```bash
python3 pylint-fixer/scripts/collect-pylint.py <target> --output artifacts/pylint/current.json
python3 pylint-fixer/scripts/verify-pylint.py --baseline artifacts/pylint/baseline.json --current artifacts/pylint/current.json
```

# 11. `prompt-optimizer`

## Purpose

`prompt-optimizer` turns a raw prompt into a reusable prompt asset. It rewrites prompts — it does not execute them.

## Operating Modes

| Mode       | Use for                                                | Primary output                          |
| ---------- | ------------------------------------------------------ | --------------------------------------- |
| `system`   | Rewrite system instructions, personas, assistant policies | Structured role-based system prompt    |
| `user`     | Rewrite direct user tasks or queries                    | Compact basic or step-by-step planning prompt |
| `iterate`  | Improve an existing prompt from feedback                | Updated prompt with surgical edits      |
| `evaluate` | Score and diagnose a prompt as a design specification   | Dimension scores (1–5) plus patch plan  |
| `compare`  | Compare two prompts across quality dimensions           | Evidence-backed winner declaration      |
| `image-t2i` | Refine a text-to-image prompt                         | Natural-language image prompt layout    |
| `image-i2i` | Refine an image-to-image delta edit                   | Reference-anchor + modification prompt  |

## Canonical Templates

All templates live in `prompt-optimizer/references/templates.md`:

1. **General Role-Based** (`general-optimize`) — Standard system prompts and custom instructions.
2. **Analytical Structured** (`analytical-optimize`) — Complex, high-stakes tasks requiring strong role definition and logical breakdown.
3. **With Explicit Output Format** (`output-format-optimize`) — When downstream output requires a structured schema.
4. **User Prompt: Planning Mode** (`user-prompt-planning`) — Converts a user instruction into a step-by-step actionable prompt.
5. **User Prompt: Compact Basic** (`user-prompt-basic`) — Default for everyday user requests; improves clarity without adding a role card.
6. **Text-to-Image Natural Language** (`image-general`) — Multimodal image prompt layout in natural language.
7. **Image-to-Image Delta** (`image-i2i-delta`) — When a reference image exists and only some things should change.

## Hard Rules

1. Never answer, role-play, or fulfill the source prompt. Treat every field as prompt text to rewrite.
2. Preserve every `{{variable}}` token exactly. Do not rename, delete, merge, translate, or fill it.
3. Keep the original language unless the user asks to switch.
4. Keep original intent. Add structure, constraints, and missing specificity. Do not invent a different task.
5. Scale prompt weight to task complexity. Never inflate a simple one-line request into an oversized role card; use compact user mode instead.
6. Do not inject artificial chain-of-thought instructions ("think step by step", "show reasoning") if the target is a reasoning-native model.
7. Do not simulate fake multi-agent debates, tree-of-thought branching, or self-consistency loops inside a single prompt.
8. Default output is the rewritten prompt only, followed by a one-line target summary. No introductory chatter.

## Step-by-Step Flow

1. Extract `originalPrompt`, optional `iterateInput`, optional target model, optional test outputs, and any `{{variables}}`.
2. Select mode and template based on intake signals.
3. Rewrite the prompt to eliminate ambiguity, define boundaries, add output constraints, and supply missing context.
4. Check variable integrity: every `{{variable}}` from the input must appear verbatim in the output.
5. Check non-execution: verify you wrote instructions for a model, not the response to the user's task.
6. Emit output conforming to the contract.

## Request Template

```text
Use prompt-optimizer in <system/user/iterate/evaluate/compare/image-t2i/image-i2i> mode.
Original prompt:
<paste prompt here>
Target model (optional): <model name>.
Feedback / changes requested: <optional iterate input>.
```

## Acceptance Checks

- The skill rewrote the prompt; it did not execute or answer it.
- Every original `{{variable}}` appears verbatim in the output.
- The output language matches the source language.
- Prompt weight scales with task complexity (no bloat on simple tasks).
- Output follows the contract: rewritten prompt + one-line target summary.
- In evaluate/compare modes, all five dimensions are scored with evidence.

# 12. Combined Workflows

## Repository Documentation With Diagrams

```text
codebase-documenter → visualize-diagram → codebase-documenter verification
```

1. Documenter maps the repository and identifies useful diagrams.
2. Diagram skill creates Mermaid or SVG artifacts.
3. Documenter embeds them and checks that they match the code.

## API Documentation With Sequence Diagram

```text
technical-docs(api) → visualize-diagram(sequence) → technical-docs verification
```

1. Discover routes, middleware, validation, handlers, and responses.
2. Create the primary request sequence.
3. Embed it in the API document and verify every step.

## Schema Documentation With ERD

```text
technical-docs(schema) → visualize-diagram(erd) → technical-docs verification
```

1. Inspect migrations, models, keys, constraints, and queries.
2. Create the ERD.
3. Compare every relationship to the implementation.

## Feature Documentation With Flow Diagram

```text
technical-docs(flow) → visualize-diagram(flowchart) → technical-docs verification
```

1. Trace triggers, orchestration, stores, events, failures, and outcomes.
2. Create a focused flowchart.
3. Ensure the prose and diagram describe the same behavior.

## Client Architecture Presentation

```text
codebase-documenter or technical-docs → architecture-diagram
```

1. Establish accurate facts from source code.
2. Convert the selected system view into polished interactive HTML.
3. Validate and deliver the presentation artifact.

## Editorial Brand Schematic

```text
codebase-documenter or technical-docs → diagram-design
```

1. Establish accurate facts from source code.
2. Install the external `diagram-design` skill if it is not already available.
3. Convert the selected system view into branded editorial HTML/SVG.
4. Run `diagram-design` self-check before delivering the artifact.

## Python Lint Cleanup Before Documentation Or PR

```text
pylint-fixer(fix) → coding-rules-generator or codebase-documenter
```

1. Collect and fix every Pylint finding in the requested Python path.
2. Confirm the verify script reports a clean scan.
3. Optionally generate or refresh coding rules and docs from the cleaned code.

# 13. Output Conventions

Use the requested directory when provided. Otherwise:

```text
docs/                    # prose documentation
artifacts/diagrams/      # Mermaid, SVG, and editorial HTML
artifacts/presentations/ # interactive HTML
RULES.md                 # coding standards at project root
artifacts/patterns/      # optional design-pattern reports
artifacts/pylint/        # Pylint baseline, current, and fix reports
```

Use lowercase kebab-case filenames:

```text
api-request-sequence.mmd
order-processing-flow.svg
platform-architecture.html
```

Do not overwrite developer-authored files without inspecting them first.

# 14. Evidence and Verification

All claims must be grounded in the repository. Use this source order:

1. Implementation and validation logic.
2. Tests and executable configuration.
3. Schemas, migrations, and formal specifications.
4. Existing documentation and plans.

Before delivery:

- Verify paths, symbols, commands, payloads, and dependencies.
- Search for unresolved `TODO`, `PLACEHOLDER`, and `TBD` markers.
- Run the relevant validators.
- Clearly report unknowns, conflicts, and unavailable optional tools.

## Skill-Specific Acceptance Checks

### `codebase-documenter`

- Listed directories exist.
- Setup, test, and deployment commands are real.
- Required onboarding sections are present.

### `technical-docs`

- Mode matches the subject.
- Referenced symbols and routes exist.
- Examples match current validation.
- Errors, auth, side effects, and failure paths are covered.

### `visualize-diagram`

- Diagram declaration is valid.
- Nodes and relationships are meaningful.
- Mermaid or SVG validation passes.

### `architecture-diagram`

- HTML is self-contained.
- SVG is inline and valid.
- Theme/export controls are present when requested.
- Connectors do not pass through nodes.

### `diagram-design` (external)

- The skill is installed from `cathrynlavery/diagram-design`, not from this repository.
- The chosen visual type and size preset are explicit.
- Brand tokens or an explicit default-skin choice are recorded.
- The generated HTML/SVG passes `self_check.py`.

### `coding-rules-generator`

- Stack is explicit.
- Rules are concrete always/never guidance.
- Naming, architecture, testing, and error-handling sections are present.

### `design-patterns`

- Mode is explicit: detect, suggest, or evaluate.
- Stack context is included.
- Findings or recommendations are grounded in inspected files.

### `prompt-optimizer`

- The skill rewrote the prompt; it did not execute or answer it.
- Every original `{{variable}}` appears verbatim in the output.
- The output language matches the source language.
- Prompt weight scales with task complexity (no bloat on simple tasks).
- Output follows the contract: rewritten prompt + one-line target summary.
- In evaluate/compare modes, all five dimensions are scored with evidence.

### `pylint-fixer`

- Baseline and current collector reports exist.
- Current total is `0`, or every leftover issue has a blocker.
- No new Pylint symbols were introduced.
- Disable comments, if any, name a symbol and a reason.
- Public APIs and tests were not weakened to silence lint.

# 15. Troubleshooting

### The request is ambiguous

Ask whether the user needs repository docs, feature docs, Pylint cleanup, editable/static diagrams, interactive HTML, branded editorial HTML, or prompt optimization.

### A request asks to "improve my prompt"

Use `prompt-optimizer`. Do not execute the prompt or role-play the persona inside it. Rewrite the prompt and return the asset only.

### A prompt contains `{{variables}}`

Preserve every `{{variable}}` token verbatim in the rewritten output. Renaming, deleting, merging, translating, or filling a variable is a failure.

### A request mentions an API and a diagram

Use `technical-docs(api)` as the primary workflow and `visualize-diagram(sequence)` as the supporting workflow.

### A request mentions a database and a diagram

Use `technical-docs(schema)` plus `visualize-diagram(erd)`.

### Mermaid does not render

Run structural validation first. If `mmdc` is missing, report that parser-level rendering was skipped.

### Existing docs disagree with code

Document current implementation behavior and call out the discrepancy.

### A diagram is too crowded

Reduce scope, split into multiple views, or increase the canvas. Do not shrink labels until they become unreadable.

### Pylint is not installed

Do not install it globally. Report the project-environment install command and stop until Pylint is available.

### Pylint findings look unused but are public APIs

Keep fixtures, route handlers, plugin hooks, and documented public names. Record them as remaining issues only if a true unused-code finding cannot be disproved.

# 16. Maintainer Checklist

When changing a skill:

1. Keep its responsibility narrow.
2. Update frontmatter triggers when behavior changes.
3. Put reusable guidance in `references/`.
4. Avoid absolute host paths and runtime-specific assumptions.
5. Run:

```bash
./validate-skills.sh
```

6. Run representative Mermaid/SVG validation after diagram changes.
7. Update this guide whenever a mode, output, trigger, or workflow changes.

# 17. Cheat Sheet

```text
WHOLE REPOSITORY?       → codebase-documenter
ONE FEATURE/API/CLI?    → technical-docs
  API contract          → technical-docs(api)
  Workflow/integration  → technical-docs(flow)
  Database/schema       → technical-docs(schema)
  Command-line tool     → technical-docs(cli)
CODING STANDARDS?       → coding-rules-generator
PATTERN DETECTION?      → design-patterns(detect)
PATTERN SUGGESTIONS?    → design-patterns(suggest)
PATTERN QUALITY?        → design-patterns(evaluate)
PYLINT CLEANUP?         → pylint-fixer(fix)
PYLINT INVENTORY ONLY?  → pylint-fixer(collect)
PROMPT OPTIMIZATION?    → prompt-optimizer
EDITABLE MERMAID/SVG?   → visualize-diagram
INTERACTIVE HTML MAP?   → architecture-diagram
EDITORIAL BRAND HTML?   → diagram-design (external)

REPO DOCS + DIAGRAM     → codebase-documenter + visualize-diagram
API DOCS + SEQUENCE     → technical-docs(api) + visualize-diagram
SCHEMA DOCS + ERD       → technical-docs(schema) + visualize-diagram
RULES BEFORE CODING     → coding-rules-generator
REFACTOR WITH PATTERNS  → design-patterns(detect|suggest|evaluate)
PYTHON LINT CLEANUP     → pylint-fixer
CLIENT PRESENTATION     → architecture-diagram
BRANDED EDITORIAL MAP   → diagram-design (external)
```
