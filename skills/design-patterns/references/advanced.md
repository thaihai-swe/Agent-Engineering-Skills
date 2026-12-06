# Advanced methodology — design-patterns

## Decision procedure
Identify change pressure, invariant, coupling and test seams before choosing a pattern. Compare simple function/conditional, composition, Strategy, Adapter, Factory, Decorator, State and Observer where applicable. For enterprise boundaries consider outbox, ports/adapters and transactional consistency.

## Verification and exception handling
Compare alternatives by complexity, dependency direction, failure behavior, migration cost, testability and performance. Show before/after pseudocode and preservation tests; never force abstraction for a single variation.

## Worked scenario
A strategy refactor adds allocations on a hot path; require evidence of benefit and benchmark if relevant.

## Deliverables
Problem statement; alternatives matrix; recommendation; migration steps; tests.

## Completion rule
Record observed/inferred/unknown evidence, source revision, scope, exact checks, authorization and residual risk. Missing required checks block a verified outcome. Never treat a proposed action as executed.
