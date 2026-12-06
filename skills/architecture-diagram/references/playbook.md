# Domain playbook

## Procedure
1. Define audience and boundary.
2. Create nodes and directed edges with evidence.
3. Label synchronous and asynchronous relationships.
4. Distinguish deployed and proposed elements.
5. Use the bundled renderer for a self-contained html map.

## Evidence
Inspect source map, architecture decisions, deployment manifests, interfaces. Record revision and exact locator, observed behavior, confidence and limitations. Prefer existing project tools; do not install tools automatically.

## Exit criteria
Node identifiers unique; edges resolve; labels escaped; no remote assets; uncertainty visible.

## Example
A service publishes to a queue; show producer and consumer separately and do not invent broker topology.

## Rendering
Use the graph example in `assets/graph-example.json`. Run `python scripts/render.py graph.json map.html` (or `.svg`, `.png`, `.dot`). Graphviz `dot` must already be installed for HTML/SVG/PNG. Optional `group` creates cluster boundaries. The renderer uses layered layout, including cycles, and refuses to overwrite existing output. HTML includes searchable evidence and theme switching. Inspect dense layouts and raster exports visually. DOT export works without Graphviz. No external assets or network calls.
