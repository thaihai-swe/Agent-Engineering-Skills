---
name: architecture-diagram
description: Create polished, browser-ready architecture and technical diagrams as self-contained HTML files with inline SVG, theme switching, and local export controls. Use for presentation-quality, client-facing, interactive, or exportable system maps; use `visualize-diagram` for editable Mermaid or documentation-embedded diagrams.
tags: ['architecture', 'diagram', 'svg', 'html', 'presentation', 'interactive']
triggers:
  - 'interactive architecture diagram'
  - 'presentation diagram'
  - 'high-fidelity architecture'
  - 'exportable system flow'
  - 'polished architecture map'
  - 'client-facing diagram'
  - 'self-contained diagram html'
---

# Architecture Diagram

Generate a self-contained HTML artifact containing an inline, dynamically themed SVG. The artifact must work when opened locally without external scripts, fonts, or network access.

## When To Use

Use this skill when the user explicitly needs:

- A polished or presentation-ready architecture map.
- A browser-openable diagram with dark/light theme switching.
- PNG, JPEG, WebP, or SVG export controls.
- A client-facing system, infrastructure, security, workflow, or data-flow visual.
- A conversion from Mermaid into a more polished interactive layout.

Use `visualize-diagram` instead when the user wants editable Mermaid, a Markdown-embedded diagram, or a static SVG without the interactive HTML wrapper. Use the external `diagram-design` skill (`cathrynlavery/diagram-design`) when the user wants branded editorial HTML/SVG, 39 visual types, or brand-token matching.

## Diagram Modes

| Mode | Best For |
|------|----------|
| `architecture` | Services, cloud, databases, networking, security boundaries |
| `workflow` | Processes, approvals, CI/CD, runbooks, swimlanes |
| `sequence` | API calls, lifecycles, request/response interactions |
| `data-flow` | Pipelines, ETL/ELT, lineage, PII paths |
| `lifecycle` | States, status transitions, state machines |

## Workflow

1. **Classify** the diagram mode and audience.
2. **Extract** nodes, boundaries, relationships, direction, and labels from the prompt or supplied Mermaid.
3. **Load** `templates/diagram-skeleton.html`.
4. **Plan** coordinates using `references/layout-guides.md`; increase canvas size rather than compressing content.
5. **Construct** SVG arrows before component nodes so nodes mask connector lines.
6. **Use** reusable shapes and CSS variables from `references/svg-patterns.md`.
7. **Assemble** the complete HTML artifact with title, subtitle, inline SVG, theme controls, and export controls. Keep generated nodes and connectors inside `#diagram-content`; the template fits the viewBox to this group with 40px padding at runtime. Retain a valid static fallback `viewBox` for non-browser inspection and validation.
8. **Validate** the final SVG with `scripts/validate-svg.py`.
9. **Report** the absolute path to the generated HTML file.

## Design Rules

- Bind colors to CSS variables; do not hardcode colors on individual SVG elements.
- Use system fonts only.
- Keep at least 40px between major components when practical.
- Route connectors through gaps, not through node interiors.
- Label arrows with data types, operations, or control semantics.
- Use semantic shapes consistently: hexagons for agents/gateways, cylinders for storage, diamonds for decisions, dashed rectangles for external systems.
- Keep labels short; split crowded diagrams into multiple views.
- Preserve an opaque background mask behind each component when connectors could bleed through.
- Do not add content outside `#diagram-content` except SVG definitions and background layers; only the content group participates in automatic viewport sizing.

## Output Contract

- Output exactly one complete `.html` file unless the user requests additional source artifacts.
- Keep SVG inline and HTML self-contained.
- Use kebab-case filenames.
- Save to the user-specified directory, or `artifacts/diagrams/` by default.
- Never return a partial HTML patch as the final artifact.

## Validation

Run:

```bash
python3 scripts/validate-svg.py path/to/output.svg
```

If the SVG is embedded in HTML, extract or inspect the inline SVG and validate its structure before reporting success. Do not claim raster export was tested unless an actual browser/export path was available.

## Stop Conditions

- Ask for clarification when the prompt does not identify meaningful nodes and relationships.
- Do not generate a one-box diagram with no relationships.
- Report missing optional tooling instead of silently claiming rendered/exported output.
