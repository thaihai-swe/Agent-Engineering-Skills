# Advanced methodology — codebase-documenter

## Decision procedure
Quick: catalog root manifests, entry points and setup commands. Standard: add component ownership, dependency edges, configuration and deployment boundaries. Deep: trace success and failure paths through handlers, storage and external services; map tests to flows and document gaps.

## Verification and exception handling
Build a component matrix with path, responsibility, interface, owner (unknown if absent), dependencies and revision. Trace a request with file/symbol locators at every transition. Separate checked-in deployment intent from observed runtime.

## Worked scenario
A worker is configured in source but absent from deployment manifests; label deployment unknown.

## Deliverables
README; component catalog; flow trace; evidence index; onboarding commands with execution status.

## Completion rule
Record observed/inferred/unknown evidence, source revision, scope, exact checks, authorization and residual risk. Missing required checks block a verified outcome. Never treat a proposed action as executed.
