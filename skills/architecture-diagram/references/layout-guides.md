# Diagram Layout Guides

This reference guide describes coordinate planning and alignment patterns for each of the 5 supported diagram types.

---

## 1. Architecture Diagram Layout Guide

### 1.1 SVG Construction Order
1. **Identify component types** — frontend, backend, database, cloud/AWS, security, message bus, external.
2. **Group into logical columns/regions** — left-to-right data flow; wrap cloud services in a region boundary.
3. **Draw arrows first**, components second (SVG painter's order).
4. **Use opaque backing rects** (`fill="var(--bg)"`) behind semi-transparent fills to prevent arrow bleed-through.
5. **Maintain 40px min gap** between vertically stacked components.

### 1.2 Spacing & Dimension Rules
* **Standard service component size:** `width="140" height="60"`
* **Text Width Formula (Safeguard):** To prevent labels from overflowing component borders (especially for long or multi-byte names), always calculate component width dynamically:
  $$\text{Component Width} = \max\left(140\text{px},\ (\text{Length of name string} \times 7) + 32\text{px}\right)$$
* **Minimum horizontal gap between stacks:** `100px` to `150px`
* **Minimum vertical gap inside a stack:** `40px`

---

## 2. Workflow Diagram Layout Guide

Use a **swimlane** layout — horizontal bands per participant (lanes), with process nodes progressing left-to-right.

- **Column x positions:** Use sequential points (e.g. `[80, 220, 360, 500, 640, 780]`). Keep gaps consistent (120px-140px).
- **Node styling:** Use frontend style (cyan) for triggers, backend (emerald) for jobs, decision/gate (amber) for conditions, and security (rose) for sign-offs.
- **Edge variants:** 
  - *Standard:* Solid stroke with arrow.
  - *Emphasis:* Thicker stroke (`stroke-width="2.5"`) for the happy path.
  - *Dashed:* Async triggers / optional checks.
- **Cross-lane edges:** Make routing clean — use vertical and horizontal connector segments rather than diagonal lines where possible.

---

## 3. Sequence Diagram Layout Guide

Show **ordered messages between participants** progressing top-to-bottom. Each participant has a vertical lifeline.

- **Lifeline placement:** Lay out participant boxes horizontally across the top (e.g. `x = 100, 300, 500, 700, 900`).
- **Lifelines:** Draw a thin dashed vertical line from each participant box down to the bottom of the diagram (`stroke-dasharray="4,4"`).
- **Activation boxes:** Draw thin rectangles (`width="12"`) centered on the lifeline to represent processing duration.
- **Messages:**
  - *Requests:* Solid horizontal lines with an arrowhead pointing to the receiver.
  - *Responses:* Dashed horizontal lines pointing back to the caller.
  - Position arrows vertically spaced by 40-50px in chronological order.
- **Notes:** Draw small boxes overlapping or adjacent to the lifelines with annotations.

---

## 4. Data Flow Diagram Layout Guide

Show **how data moves and is transformed** left-to-right: Sources → Processing → Storage → Consumers.

- **PII Boundaries:** Wrap variables or channels carrying sensitive data in rose-dashed borders (`stroke-dasharray="4,3" stroke="var(--sec-stroke)"`).
- **Transformation Pipeline:** Stack data extraction, transformation (ETL), and loading stages horizontally.
- **Warehouse/Sync:** Detail data warehouse nodes (database style) syncing with consumer interfaces.
- **Data Attributes:** Add small text annotations directly over or next to connection lines indicating schema types, throughput, or sync latency.

---

## 5. Lifecycle / State Diagram Layout Guide

Show **state machines** — nodes represent system states, and edges represent transitions triggered by events.

| State Type | Visual Representation | Usage |
| :--- | :--- | :--- |
| **Start** | Solid emerald circle with a surrounding ring | Initial entry state (exactly one) |
| **Active** | Cyan component box with solid border | Normal operational states |
| **Waiting** | Amber component box with dashed border | Paused, pending, or retry-delay states |
| **Success** | Emerald box with double border | Terminal success state |
| **Failure** | Rose box with double border | Terminal failure / exception state |

- **Flow Direction:** Left-to-right. Position the initial state on the far left, active states in the center, and terminal states (success/failure) on the far right.
- **Transition Loops:** Draw retry loops as curved paths returning to the preceding active state.
- **Transition Labels:** Place short text labels directly above/below transition lines showing the event name or guard condition.
