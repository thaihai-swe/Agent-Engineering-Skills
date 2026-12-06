# Advanced methodology — architecture-diagram

## Decision procedure
Select context, container, component or deployment view; do not mix abstraction levels without a legend. Model nodes with stable IDs and directed typed edges; include evidence and proposed/observed status. Group by boundary and use layered layout; represent cycles explicitly.

## Verification and exception handling
Render from the graph model with bundled renderer. Check labels, direction, disconnected nodes, cycles, evidence and escaping. Use SVG for editable output and PNG for publication; inspect the exported raster.

## Worked scenario
Two services communicate asynchronously via a broker; distinguish producer-to-broker and broker-to-consumer edges.

## Deliverables
Graph JSON; standalone HTML; SVG/PNG when requested; evidence ledger.

## Completion rule
Record observed/inferred/unknown evidence, source revision, scope, exact checks, authorization and residual risk. Missing required checks block a verified outcome. Never treat a proposed action as executed.
