# Advanced methodology — architecture-conformance

## Decision procedure
Extract rule IDs, scope, allowed direction, exceptions and expiry from approved ADRs. Build static import and separately runtime wiring graphs. Match only explicit rules; handle generated files, test boundaries and dynamic imports.

## Verification and exception handling
For each violation provide rule locator, source and target symbol, dependency type, exception status, impact and suggested fix. Distinguish missing rule from violation.

## Worked scenario
A test-only import crosses a production boundary; check whether the approved rule covers tests.

## Deliverables
Rule catalog; violation ledger; exceptions; graph gaps; remediation plan.

## Completion rule
Record observed/inferred/unknown evidence, source revision, scope, exact checks, authorization and residual risk. Missing required checks block a verified outcome. Never treat a proposed action as executed.
