# Diagram Selection Guide: `architecture-diagram` vs. `visualize-diagram`

Use this guide to select the correct diagram output for the audience and delivery format.

---

## 1. The Boundary

Keep these skills separate because they solve different output problems:

* **`architecture-diagram`** generates self-contained interactive HTML for presentation, client-facing, and exportable diagrams.
* **`visualize-diagram`** generates editable Mermaid and static SVG for Markdown, specs, plans, and READMEs.

---

## 2. Comparison Matrix

| Dimension | `architecture-diagram` (Our Skill) | `visualize-diagram` (Our Skill) |
| :--- | :--- | :--- |
| **Primary Output** | Self-contained HTML (`.html`) with inline themed SVG | Static SVG (`.svg`) or raw Mermaid markup (`.mmd`) |
| **Interactivity** | **Yes:** client-side theme switcher, high-res canvas rendering, and 1-click downloads | **No:** static vector lines or editable text formats |
| **Dependencies** | **Zero:** no local Python dependencies or headless browser packages needed | **Required:** Python rendering scripts and Node/Mermaid CLIs |
| **Target Audience** | Users, clients, browsers, dynamic workspace summaries | Markdown files, specs, code repo READMEs |
| **Design Styles** | Dynamic (Switch between Default, Blueprint, and Notion-Clean via toolbar/keys) | Fixed (Outputs static SVG adhering to one of 7 styles) |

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

---

## 4. How to Invoke Each Skill

### Triggers for `architecture-diagram`
* Trigger keyword phrases: `"interactive architecture"`, `"presentation diagram"`, `"high-fidelity architecture"`, `"exportable system flow"`.
* Output convention: Save to a user-specified directory, or `artifacts/diagrams/`, as a self-contained `.html` file.

### Triggers for `visualize-diagram`
* Trigger keyword phrases: `"mermaid diagram"`, `"embed flowchart in md"`, `"save sequence diagram to specs"`, `"generate static svg"`.
* Output convention: Save to a user-specified directory, or `artifacts/diagrams/`, as `.svg` or `.mmd`.
