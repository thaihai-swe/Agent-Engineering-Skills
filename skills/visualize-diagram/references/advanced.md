# Advanced methodology — visualize-diagram

## Decision procedure
Choose sequence for interactions, state for lifecycle, ER for data, flowchart for decisions and C4-style views for boundaries. Use stable IDs, a legend, explicit arrow semantics and failure paths. Split oversized diagrams by audience.

## Verification and exception handling
Validate node references and cardinality against evidence. Render Mermaid with an already available local renderer if authorized; do not claim rendering succeeded from syntax alone. Use peer architecture renderer for node-edge diagrams when installed.

## Worked scenario
A retry may produce duplicates; distinguish retry and deduplication paths, and label unverified behavior.

## Deliverables
Editable Mermaid; evidence mapping; renderer status; exported artifact if available.

## Completion rule
Record observed/inferred/unknown evidence, source revision, scope, exact checks, authorization and residual risk. Missing required checks block a verified outcome. Never treat a proposed action as executed.
