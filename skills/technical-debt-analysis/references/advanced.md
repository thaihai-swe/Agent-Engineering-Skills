# Advanced methodology — technical-debt-analysis

## Decision procedure
Separate intentional tradeoffs, defects, missing evidence and debt. Record observable consequences and affected paths. Estimate impact and effort as ranges with assumptions; rank by urgency, exposure and reversibility.

## Verification and exception handling
For each item provide do-nothing option, containment, incremental fix and replacement only if justified. Avoid invented savings; identify dependencies and owner, define measurable exit criteria.

## Worked scenario
A complex module rarely changes and has strong tests; do not rank it high on complexity alone.

## Deliverables
Debt register; prioritization rationale; options; owners; exit criteria.

## Completion rule
Record observed/inferred/unknown evidence, source revision, scope, exact checks, authorization and residual risk. Missing required checks block a verified outcome. Never treat a proposed action as executed.
