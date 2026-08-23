# Diagram Selection Guide

Use this guide to select the correct diagram output for the audience and delivery format.

---

## 1. The Boundary

Keep these skills separate because they solve different output problems:

* **`architecture-diagram`** (this repository) generates self-contained interactive HTML for presentation, client-facing, and exportable diagrams.
* **`visualize-diagram`** (this repository) generates editable Mermaid and static SVG for Markdown, specs, plans, and READMEs.
* **`diagram-design`** (external, [`cathrynlavery/diagram-design`](https://github.com/cathrynlavery/diagram-design)) generates branded editorial HTML/SVG across 39 visual types. It is not shipped in this repository.

Install the external skill separately when a request needs editorial brand matching:

```bash
npx skills add cathrynlavery/diagram-design --all
```

---

## 2. Comparison Matrix

| Dimension | `architecture-diagram` (In-repo) | `visualize-diagram` (In-repo) | `diagram-design` (External) |
| :--- | :--- | :--- | :--- |
| **Primary Output** | Self-contained HTML (`.html`) with inline themed SVG | Static SVG (`.svg`) or raw Mermaid markup (`.mmd`) | Standalone editorial HTML/SVG with design-system tokens |
| **Interactivity** | **Yes:** client-side theme switcher, high-res canvas rendering, and 1-click downloads | **No:** static vector lines or editable text formats | **Limited:** static by default; optional accessible motion |
| **Dependencies** | **Zero:** no local Python dependencies or headless browser packages needed | **Required:** Python rendering scripts and Node/Mermaid CLIs | Optional Python self-check plus brand-token onboarding |
| **Target Audience** | Users, clients, browsers, dynamic workspace summaries | Markdown files, specs, code repo READMEs | Publication decks, brand-aligned essays, editorial system maps |
| **Design Styles** | Dynamic (Switch between Default, Blueprint, and Notion-Clean via toolbar/keys) | Fixed (Outputs static SVG adhering to one of 7 styles) | Editorial tokens (`paper`, `ink`, `muted`, `accent`, `link`) with 4px grid |

---

## 3. Decision Matrix: Which to Use When

### Use `architecture-diagram` when:
* **The user wants a polished presentation:** "Draw a high-fidelity system map," "Visualize the framework for the client," or "Create an interactive dashboard of our architecture."
* **Multi-format assets are needed:** The user wants to easily download high-res PNG/JPEG/WebP renders of the diagram (rendered at 4× DPI) or copy it directly to their clipboard.
* **Dynamic dark/light mode is required:** The diagram needs to look pristine under both settings and switch instantly without re-generating the file.

### Use `visualize-diagram` when:
* **You are writing project markdown documentation:** "Add a flowchart to design.md," "Document the API sequence inside code-review.md," or "Embed this process flow in our README."
* **Editability is key:** The user wants to copy the Mermaid source code to iterate on it manually later inside another markdown editor.
* **Automated CI/CD validation is running:** You need Python/shell scripts to validate syntax, run regression suites, and test rendering output programmatically.

### Use external `diagram-design` when:
* **The user wants branded editorial output:** "Match our website tokens," "full-editorial architecture," or "publication-quality schematic."
* **The visual type is outside the interactive map set:** flywheel, Wardley map, kanban, story map, polar chart, or another of the 39 editorial grammars.
* **Density and connector discipline are the product:** 4/10 density, orthogonal elbows, one or two accent nodes, and `self_check.py` validation.

---

## 4. How to Invoke Each Skill

### Triggers for `architecture-diagram`
* Trigger keyword phrases: `"interactive architecture"`, `"presentation diagram"`, `"high-fidelity architecture"`, `"exportable system flow"`.
* Output convention: Save to a user-specified directory, or `artifacts/diagrams/`, as a self-contained `.html` file.

### Triggers for `visualize-diagram`
* Trigger keyword phrases: `"mermaid diagram"`, `"embed flowchart in md"`, `"save sequence diagram to specs"`, `"generate static svg"`.
* Output convention: Save to a user-specified directory, or `artifacts/diagrams/`, as `.svg` or `.mmd`.

### Triggers for external `diagram-design`
* Trigger keyword phrases: `"editorial diagram"`, `"branded architecture"`, `"full-editorial"`, `"Wardley map"`, `"flywheel"`, `"match our brand tokens"`.
* Prerequisite: the skill must already be installed from `cathrynlavery/diagram-design`.
* Output convention: Save to a user-specified directory, or `artifacts/diagrams/`, as editorial `.html`.
