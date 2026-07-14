# Multi-Format Output Reference

Implemented in this repo:
- **SVG** — polished visual for presentation / README / docs
- **Mermaid** — embeddable text format for GitHub markdown, Notion, Obsidian

Default: emit SVG. Add Mermaid when diagram type is supported.

---

## Mermaid Syntax by Diagram Type

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Step One]
    B --> C{Decision?}
    C -- yes --> D[Path A]
    C -- no --> E[Path B]
    D --> F([End])
    E --> F
```

**Shapes:** `([text])` stadium (start/end), `[text]` rect, `{text}` diamond, `[(text)]` cylinder

### Sequence Diagram

```mermaid
sequenceDiagram
    autonumber
    participant U as User
    participant A as Agent
    participant L as LLM

    U->>A: query
    A->>L: prompt + context
    L-->>A: response
    A-->>U: answer
```

### Architecture (C4)

```mermaid
C4Context
    title System Context

    Person(user, "Developer", "Uses AI agent")
    System(corezero, "AI Agents Dev Kit", "Skill-driven workflow")
    System_Ext(llm, "LLM", "Executes skill instructions")

    Rel(user, corezero, "Runs commands")
    Rel(corezero, llm, "Delegates tasks")
```

### State Machine

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Review: submit()
    Review --> Approved: approve()
    Review --> Draft: changes()
```

### ER Diagram

```mermaid
erDiagram
    FEATURE {
        string slug PK
        string title
    }
    TASK {
        string id PK
        string slug FK
        boolean done
    }

    FEATURE ||--o{ TASK : "has"
```

---

## Output Rules

1. **SVG** — always (main output)
2. **Mermaid** — when type supported; unsupported types (Timeline, Network Topology) → SVG only

### File Naming
```
my-diagram.svg    # SVG (always)
my-diagram.mmd    # Mermaid (when applicable)
```