# Architecture Diagram Skill

Generate polished, browser-ready architecture and technical diagrams as self-contained HTML files. This skill packages inline SVG elements alongside theme-switching controls and export tools, providing presentation-quality system maps that work locally without external scripts, fonts, or network access.

## When To Use

Use this skill when you explicitly need:
- A presentation-ready, client-facing architecture map.
- A browser-openable diagram with a dark/light theme toggle.
- Built-in PNG, JPEG, WebP, or SVG export controls.
- To convert a conceptual layout or existing Mermaid chart into a polished interactive layout.

**Do not use for:** Editable Markdown-embedded diagrams or static images for documentation. Use [visualize-diagram](../visualize-diagram/README.md) instead. For branded editorial HTML/SVG, 39 visual types, or brand-token matching, install and use the external [`diagram-design`](https://github.com/cathrynlavery/diagram-design) skill.

## Diagram Modes

| Mode | Best For |
|------|----------|
| `architecture` | Services, cloud infrastructure, databases, networking, security boundaries. |
| `workflow` | Processes, approvals, CI/CD pipelines, runbooks, swimlanes. |
| `sequence` | API calls, lifecycles, and request/response interactions. |
| `data-flow` | Data pipelines, ETL/ELT flows, lineage, PII paths. |
| `lifecycle` | State machines, status transitions. |

## Available Context

- **`templates/diagram-skeleton.html`**: The structural shell containing the interactive viewer, theme CSS, pan/zoom JS, and export functionality.
- **`references/layout-guides.md`** & **`references/svg-patterns.md`**: Aesthetic standards and construction rules for building the internal SVGs.

## Example Usage

**Client Presentation:**
> *"Use the architecture-diagram skill to generate a high-fidelity cloud deployment map for our new microservices, save it to docs/presentation.html."*

**Interactive Flow:**
> *"Generate an interactive sequence diagram showing the OAuth2 login flow using the architecture-diagram skill."*

## Output format
The skill loads the structural template, populates the `<svg id="diagram-svg">` and `<g id="diagram-content">` elements with nodes and edges adhering to visual guidelines, and produces a single, self-contained `.html` file.

See the [Agent Architect Toolkit Skills Guide](../../SKILLS-GUIDE.md#9-architecture-diagram) for complete details.
