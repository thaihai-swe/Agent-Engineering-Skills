# Reusable SVG Markup Patterns

This file contains standard, copy-pasteable SVG code blocks conforming to the design system.

---

## 1. Region Boundary (Container Box)

Use for wrapping AWS regions, logical layers, security groups, or workspaces.

```svg
<!-- Region Container -->
<rect x="50" y="40" width="500" height="620" rx="12"
      fill="var(--cloud-region-fill)" stroke="var(--cloud-stroke)" stroke-width="1" stroke-dasharray="8,4"/>
<!-- Region Title -->
<text x="300" y="62" fill="var(--cloud-stroke)" font-size="10" text-anchor="middle"
      font-family="'JetBrains Mono', monospace" letter-spacing="1">AWS Region</text>
```

---

## 2. Dynamic Connector Arrows

Ensure arrow path definitions are rendered **before** component boxes in the SVG source code.

```svg
<!-- Standard Data / Control Flow -->
<line x1="260" y1="120" x2="360" y2="120" stroke="var(--arrow-color)" stroke-width="1.5" marker-end="url(#arrowhead)"/>

<!-- Auth / Security / Policy Flow (Dashed Rose) -->
<line x1="260" y1="200" x2="360" y2="200" stroke="var(--arrow-rose)" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arrowhead-rose)"/>
```

---

## 3. Component Box Pattern (Double Layer Mask)

Every transparent component box MUST be preceded by an opaque background mask in `var(--bg)` to prevent underlying connector arrows from bleeding through.

```svg
<g id="api-server">
  <!-- Opaque mask to block arrow bleed-through -->
  <rect x="100" y="100" width="140" height="60" rx="6" fill="var(--bg)"/>
  
  <!-- Styled color layer (example uses Backend emerald variables) -->
  <rect x="100" y="100" width="140" height="60" rx="6"
        fill="var(--be-fill)" stroke="var(--be-stroke)" stroke-width="1.5"/>
        
  <!-- Main Name label (matches stroke color for readability) -->
  <text x="170" y="126" fill="var(--be-stroke)" font-size="12" font-weight="600"
        text-anchor="middle" font-family="'JetBrains Mono', monospace">API Server</text>
        
  <!-- Sublabel -->
  <text x="170" y="142" fill="var(--text-secondary)" font-size="9"
        text-anchor="middle" font-family="'JetBrains Mono', monospace">Node.js / Express</text>
</g>
```

---

## 4. AI & Agent Semantic Shapes (Upgraded)

Use these specialized shapes when detailing agentic workflows or cognitive loop systems:

### 4.1 AI Agent / Orchestrator Node (Hexagon)
```svg
<g id="orchestrator-agent">
  <!-- Opaque mask -->
  <polygon points="170,100 230,115 230,165 170,180 110,165 110,115" fill="var(--bg)"/>
  
  <!-- Hexagon border -->
  <polygon points="170,100 230,115 230,165 170,180 110,165 110,115"
           fill="var(--fe-fill)" stroke="var(--fe-stroke)" stroke-width="1.5"/>
           
  <!-- Agent Label -->
  <text x="170" y="144" fill="var(--fe-stroke)" font-size="12" font-weight="600"
        text-anchor="middle" font-family="'JetBrains Mono', monospace">🤖 Agent</text>
</g>
```

### 4.2 Large Language Model Node (Double Border Rect)
```svg
<g id="llm-node">
  <!-- Outer boundary -->
  <rect x="100" y="100" width="140" height="60" rx="6" fill="var(--bg)"/>
  <rect x="100" y="100" width="140" height="60" rx="6" fill="var(--fe-fill)" stroke="var(--fe-stroke)" stroke-width="1.5"/>
  
  <!-- Inner border offset by 3px -->
  <rect x="103" y="103" width="134" height="54" rx="4" fill="none" stroke="var(--fe-stroke)" stroke-width="0.75" stroke-dasharray="3,2"/>
  
  <text x="170" y="136" fill="var(--fe-stroke)" font-size="11" font-weight="600"
        text-anchor="middle" font-family="'JetBrains Mono', monospace">Claude 3.5 Sonnet</text>
</g>
```

### 4.3 Vector Store Node (Ringed Database Cylinder)
```svg
<g id="vector-db">
  <!-- Vector Store Cylinder -->
  <path d="M 100 120 A 40 12 0 0 0 180 120 M 100 120 L 100 160 A 40 12 0 0 0 180 160 L 180 120"
        fill="var(--db-fill)" stroke="var(--db-stroke)" stroke-width="1.5"/>
  <ellipse cx="140" cy="120" rx="40" ry="12" fill="var(--bg)" stroke="var(--db-stroke)" stroke-width="1.5"/>
  
  <!-- Floating rings indicating vector dimension segments -->
  <ellipse cx="140" cy="128" rx="40" ry="8" fill="none" stroke="var(--db-stroke)" stroke-width="0.75" stroke-dasharray="2,2"/>
  <ellipse cx="140" cy="136" rx="40" ry="8" fill="none" stroke="var(--db-stroke)" stroke-width="0.75" stroke-dasharray="2,2"/>

  <text x="140" y="152" fill="var(--db-stroke)" font-size="11" font-weight="600"
        text-anchor="middle" font-family="'JetBrains Mono', monospace">Vector DB</text>
</g>
```
