---
name: visualize-diagram
description: Generate Mermaid or static SVG diagrams for embedding in Markdown documentation, specs, plans, and READMEs. Supports flowchart, sequence, state, class, ERD, C4, and custom diagram types. Produces editable `.mmd` files, renderable `.svg` outputs, and structurally correct Mermaid syntax with optional validation. Use this skill for documentation-embedded diagrams; use the external `diagram-design` skill (https://github.com/cathrynlavery/diagram-design) for branded, presentation-quality HTML/SVG maps.
tags: ['visualization', 'diagram', 'mermaid', 'chart', 'svg', 'uml']
triggers:
  - 'visualize-diagram'
  - 'diagram'
  - 'mermaid'
  - 'flowchart'
  - 'sequence diagram'
  - 'erd'
  - 'c4'
  - 'class diagram'
  - 'state diagram'
  - 'svg'
  - 'embed flowchart'
  - 'generate diagram'
  - 'documentation diagram'
---

# Visualize Diagram

Generate powerful, version-controllable diagrams for Markdown documentation.  
This skill produces **editable Mermaid syntax** (`.mmd`) and **static SVGs** for embedding in specs, docs, plans, and READMEs.

## When To Use

| Trigger                                    | Use This Skill |
|--------------------------------------------|----------------|
| "Create a flowchart"                       | ✅ Yes         |
| "Show the API sequence"                    | ✅ Yes         |
| "Generate an ERD for our schema"           | ✅ Yes         |
| "Add a C4 architecture diagram"            | ✅ Yes         |
| "Draw a UML class diagram"                 | ✅ Yes         |
| "Embed a diagram in our README"            | ✅ Yes         |
| "Build a polished interactive HTML map"    | ❌ No → use the external `diagram-design` skill |

## Mode Selection

| Mode | Output | Best For | Example Invocation |
|------|--------|----------|--------------------|
| `mermaid` | `.mmd` text | Embedding in GitHub/Notion, version control, further editing | "Create a mermaid flowchart for the order pipeline" |
| `svg`     | `.svg` file | Published docs, slides, static site generation | "Render this sequence diagram as SVG" |

## Quick Start

1. **Identify** the diagram type needed (Flowchart, Sequence, ERD, C4, Class, State).
2. **Define** the core entities, actors, or systems.
3. **Establish** the relationships and flows.
4. **Refine** with styling and notes.

### Example: Simple Flowchart

```
flowchart LR
    A[Start] --> B{Is it working?}
    B -- Yes --> C[Done]
    B -- No --> D[Fix it]
    D --> B
```

## Diagram Selection Guide

| Type | Best For | Reference |
|------|----------|-----------|
| **Flowchart** | Processes, algorithms, user journeys | `references/mermaid/flowcharts.md` |
| **C4 Diagram** | Multi-level system architecture | `references/mermaid/c4-diagrams.md` |
| **Sequence Diagram** | Temporal interactions, API flows | `references/mermaid/sequence-diagrams.md` |
| **ERD** | Database schema, data modeling | `references/mermaid/erd-diagrams.md` |
| **Class Diagram** | OO design, domain modeling | `references/mermaid/class-diagrams.md` |
| **Advanced** | Themes, styling, configuration | `references/mermaid/advanced-features.md` |

## Mermaid Syntax Rules

- Use `%%` for comments within Mermaid code.
- Prefer `TD` (top-down) or `LR` (left-right) orientation.
- Use meaningful node IDs and label edges clearly.
- Validate syntax with `scripts/validate_mermaid.py` before finalizing.

## SVG Rules

- Use system fonts only (no external font or icon fetches).
- Keep SVG XML valid and fully escaped.
- Prefer increased canvas size over dense packing.
- Add label backgrounds when overlap would reduce readability.
- Validate with `scripts/validate-svg.sh` before finalizing.

## Shape Vocabulary

| Concept | Shape |
|-|-|
| User / Human | Circle head + body path |
| LLM / Model | Rounded rect, double border |
| Agent / Orchestrator | Hexagon |
| Memory (short-term) | Dashed rounded rect |
| Memory (long-term) | Cylinder |
| Vector Store | Ringed cylinder |
| Graph DB | 3-circle cluster |
| Tool / Function | Rect with gear cue |
| API / Gateway | Smaller hexagon |
| Queue / Stream | Horizontal pipe |
| Document / File | Folded-corner rect |
| Browser / UI | Window rect with title bar |
| Decision | Diamond |
| External Service | Dashed rect |

## Arrow Semantics

| Flow Type | Meaning |
|-|-|
| `control` | Main system control path |
| `read` | Retrieval or request path |
| `write` | Storage or writeback path |
| `data` | Data transformation path |
| `async` | Non-blocking or event flow |
| `feedback` | Loop or feedback path |

## Diagram Types & Layout Rules

### Architecture Diagram
- Horizontal layers: Client → Gateway/LB → Services → Data/Storage.
- Group related nodes with dashed containers.

### Data Flow Diagram
- Label every arrow with the data type.
- Use wider strokes for primary data paths.

### Flowchart / Process Flow
- Top-to-bottom; use left-to-right for wide flows.
- Diamonds for decisions, rounded rects for processes.

### Agent Architecture Diagram
- Layers: Input, Agent Core, Memory, Tools, Output.
- Use loop arcs for iterative reasoning.

### Memory Architecture Diagram
- Separate read and write paths.
- Label operations: `store()`, `retrieve()`, `consolidate()`.

### Sequence Diagram
- Vertical lifelines, top-to-bottom time flow.
- Activation boxes for active processing.

### Comparison / Feature Matrix
- Compact columns, readable row spacing.
- Split into multiple diagrams when columns exceed five.

### Mind Map / Concept Map
- Center the root concept.
- Curved branches instead of straight spokes.

### Class Diagram (UML)
- Three compartments: name, attributes, methods.
- Standard UML arrowheads for relationships.

### Use Case Diagram (UML)
- Actors outside the system boundary.
- Verb-phrase use case labels.

### State Machine Diagram (UML)
- Rounded state boxes with initial/final markers.
- Transitions: `event [guard] / action`.

### ER Diagram
- Entity boxes with underlined PKs.
- Cardinality labels close to the related entity edge.

## Format Specifications

- Mermaid source output: `.mmd` files.
- Static SVG output: `.svg` files.
- File naming: kebab-case.
- Output root: user-specified directory, or `artifacts/diagrams/` by default.

## Validation

- Run `python3 scripts/validate_mermaid.py <file.mmd>` to check Mermaid syntax.
- Run `bash scripts/validate-svg.sh <file.svg>` to validate SVG structure.
- Optional: render Mermaid to SVG with `python3 scripts/render_mermaid.py <file.mmd> <output.svg>` (requires `mmdc` CLI).

## Core Rules

- **Semantic Shapes:** Use the shape vocabulary consistently.
- **Readable Labels:** Keep labels short (1–5 words).
- **Arrow Semantics:** Label arrows with data types or flow names.
- **Validation Required:** Always run validation scripts before finalizing.
- **No External Dependencies:** SVG must use system fonts only.
- **Prefer Canvas Size Over Density:** Increase canvas rather than cramming.
- **Mermaid for Editability:** Prefer `.mmd` when the user wants to edit later.
- **SVG for Polish:** Prefer `.svg` for published docs.

## Stop Conditions

- Ask for clarification when the description is too vague to resolve into nodes and edges.
- Do not generate a one-box diagram with no relationships.
