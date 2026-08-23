# Visualize Diagram Skill

Generate editable Mermaid diagrams (`.mmd`) and static SVG outputs (`.svg`) for embedding in Markdown documentation, specs, plans, and READMEs. Supports flowcharts, sequence, state, class, ERD, C4, and custom diagram types with optional validation.

## When To Use

| Trigger | Use This Skill |
|---------|----------------|
| "Create a flowchart" | ✅ Yes |
| "Show the API sequence" | ✅ Yes |
| "Generate an ERD for our schema" | ✅ Yes |
| "Add a C4 architecture diagram" | ✅ Yes |
| "Draw a UML class diagram" | ✅ Yes |
| "Embed a diagram in our README" | ✅ Yes |
| "Build a polished interactive HTML map" | ❌ No → use [architecture-diagram](../architecture-diagram/README.md) |
| "Build a branded editorial schematic" | ❌ No → use external [`diagram-design`](https://github.com/cathrynlavery/diagram-design) |

## Output Modes

| Mode | Output | Best For |
|------|--------|----------|
| `mermaid` | `.mmd` text | Embedding in GitHub/Notion, version control, further editing |
| `svg` | `.svg` file | Published docs, slides, static site generation |

## Supported Diagram Types

- Flowchart / Process Flow
- Sequence Diagram
- Class Diagram
- Entity-Relationship Diagram (ERD)
- C4 Architecture (Context, Container, Component, Code)
- State Machine / State Diagram
- Timeline / Gantt
- Mindmap
- User Journey

## Available Context

### References
- `references/mermaid/flowcharts.md`
- `references/mermaid/sequence-diagrams.md`
- `references/mermaid/class-diagrams.md`
- `references/mermaid/erd-diagrams.md`
- `references/mermaid/c4-diagrams.md`
- `references/mermaid/advanced-features.md`
- `references/style-light.md`, `style-dark.md`
- `references/icons.md`
- `references/formats-multi.md`
- `references/style-selection-guide.md`

### Templates (SVG)
- `templates/architecture.svg`
- `templates/agent-architecture.svg`
- `templates/comparison-matrix.svg`
- `templates/data-flow.svg`
- `templates/er-diagram.svg`
- `templates/flowchart.svg`
- `templates/sequence.svg`
- `templates/state-machine.svg`
- `templates/timeline.svg`
- `templates/use-case.svg`

### Scripts
- `scripts/render_mermaid.py` — Render `.mmd` → `.svg` via Mermaid CLI.
- `scripts/validate_mermaid.py` — Lint Mermaid syntax.
- `scripts/generate-from-template.py` — Generate diagrams from templates.
- `scripts/validate-svg.sh` — Shell-based SVG validation.

## Example Usage

**Mermaid Flowchart:**
> *"Use visualize-diagram to create a mermaid flowchart for the order processing pipeline, output to docs/flow.mmd."*

**SVG Sequence Diagram:**
> *"Use visualize-diagram in svg mode to render a sequence diagram for the auth flow, save as docs/auth-sequence.svg."*

**Validate & Render:**
> *"Run the validate_mermaid.py script on docs/flow.mmd, then render to SVG."*

## Output Convention

- Save diagrams to `docs/` or alongside the Markdown file they accompany.
- Use `.mmd` extension for Mermaid source; `.svg` for rendered output.

See the [Agent Architect Toolkit Skills Guide](../../SKILLS-GUIDE.md#8-visualize-diagram) for complete details.
