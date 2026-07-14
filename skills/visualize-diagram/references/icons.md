# Icon Reference

**Renderer compatibility:** Never use `@import url()` for icon fonts. Always use inline SVG paths, circles, rects, text. Font fallback: system fonts only.

---

## Generic Semantic Shapes

### Database / Vector Store (cylinder)

```xml
<!-- Typical: w=80, h=70 -->
<ellipse cx="cx" cy="top" rx="w/2" ry="w/6" fill="fill" stroke="stroke" stroke-width="1.5"/>
<rect x="cx-w/2" y="top" width="w" height="h" fill="fill" stroke="none"/>
<line x1="cx-w/2" y1="top" x2="cx-w/2" y2="top+h" stroke="stroke" stroke-width="1.5"/>
<line x1="cx+w/2" y1="top" x2="cx+w/2" y2="top+h" stroke="stroke" stroke-width="1.5"/>
```

### LLM / Model Node (double-border)

```xml
<rect x="x" y="y" width="w" height="h" rx="10" fill="fill" stroke="stroke" stroke-width="2.5"/>
<rect x="x+3" y="y+3" width="w-6" height="h-6" rx="8" fill="none" stroke="stroke" stroke-width="0.8"/>
<text x="cx" y="cy+10" text-anchor="middle" fill="text" font-size="13" font-weight="600">LLM</text>
```

### Agent / Orchestrator (hexagon)

```xml
<!-- r=36, points at 36,0 18,31.2 -18,31.2 -36,0 -18,-31.2 18,-31.2 -->
<polygon points="cx,cy-r  cx+r*0.866,cy-r*0.5  cx+r*0.866,cy+r*0.5  cx,cy+r  cx-r*0.866,cy+r*0.5  cx-r*0.866,cy-r*0.5" fill="fill" stroke="stroke" stroke-width="1.5"/>
<text x="cx" y="cy+5" text-anchor="middle" fill="text" font-size="12" font-weight="600">Agent</text>
```

### Memory Node (dashed border)

```xml
<rect x="x" y="y" width="w" height="h" rx="8" fill="fill" stroke="stroke" stroke-width="1.5" stroke-dasharray="6,3"/>
<text x="cx" y="cy+8" text-anchor="middle" fill="text" font-size="13">Memory</text>
```

### Tool / Function Call

```xml
<rect x="x" y="y" width="w" height="h" rx="6" fill="fill" stroke="stroke" stroke-width="1.5"/>
<text x="cx" y="cy+12" text-anchor="middle" fill="text" font-size="12">Tool</text>
```

### User / Human Actor

```xml
<circle cx="cx" cy="cy-18" r="10" fill="fill" stroke="stroke" stroke-width="1.2"/>
<path d="M cx-14,cy+16 Q cx-14,cy-4 cx,cy-4 Q cx+14,cy-4 cx+14,cy+16" fill="fill" stroke="stroke" stroke-width="1.2"/>
<text x="cx" y="cy+30" text-anchor="middle" fill="text" font-size="12">User</text>
```

### Decision Diamond

```xml
<!-- w=half-width, h=half-height -->
<polygon points="cx,cy-h  cx+w,cy  cx,cy+h  cx-w,cy" fill="fill" stroke="stroke" stroke-width="1.5"/>
<text x="cx" y="cy+5" text-anchor="middle" fill="text" font-size="12">Decision?</text>
```

---

## Product Icons (Text-Based)

Use a rounded rect with the product's brand color as background and a short text label. Text-only approach guarantees renderer compatibility.

**Essential icons only:** OpenAI (#10a37f), Claude (#d4956a), PostgreSQL (#336791), Redis (#dc382d), Kafka (#000000).

```xml
<rect x="x" y="y" width="w" height="h" rx="8"
      fill="#BRAND-COLOR" stroke="#DARKER" stroke-width="1.5"/>
<text x="cx" y="cy+5" text-anchor="middle"
      fill="#ffffff" font-size="13" font-weight="600">Label</text>
```

For other products, use the same pattern with their brand colors or look them up in the style files.