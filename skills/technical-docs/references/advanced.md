# Advanced methodology — technical-docs

## Decision procedure
API: enumerate routes, verbs, auth, request/response shapes, validation, status and pagination. CLI: capture defaults, precedence, exit codes and stderr. Schema: keys, nullability, constraints, lifecycle and migrations. Event: producer, consumer, delivery, ordering, retries, idempotency and version. Flow: preconditions, state transitions, compensation and failure paths.

## Verification and exception handling
Derive examples from sanitized fixtures. Compare documented requiredness to actual validation, and documented errors to handler branches. Label proposed contracts and unknown semantics separately.

## Worked scenario
A route schema permits null but its handler rejects null; record conflict rather than choosing silently.

## Deliverables
Versioned contract matrix; examples; error table; compatibility notes; evidence index.

## Completion rule
Record observed/inferred/unknown evidence, source revision, scope, exact checks, authorization and residual risk. Missing required checks block a verified outcome. Never treat a proposed action as executed.
