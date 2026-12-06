# Advanced methodology — api-contract-analysis

## Decision procedure
Compare producer and consumer versions by operation/event identity. Check required fields, types, enum expansion, nullability, defaults, response status, auth scope, pagination, ordering, idempotency and semantic invariants. Treat request and response compatibility separately.

## Verification and exception handling
Classify breaking, additive, conditional or unknown per consumer; closed enum readers and strict deserializers can break on additive fields. Propose expand/contract and consumer-driven checks.

## Worked scenario
Adding a response enum value breaks a consumer with exhaustive matching; mark conditional/breaking for that consumer.

## Deliverables
Contract diff; consumer matrix; migration strategy; tests; unresolved consumers.

## Completion rule
Record observed/inferred/unknown evidence, source revision, scope, exact checks, authorization and residual risk. Missing required checks block a verified outcome. Never treat a proposed action as executed.
