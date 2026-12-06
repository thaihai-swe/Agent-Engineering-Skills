# Advanced methodology — documentation-drift

## Decision procedure
Extract atomic claims from current docs; classify as command, contract, architecture, policy or historical. Compare with source at a recorded revision. Distinguish contradicted, verified, stale revision, ambiguous and unverifiable.

## Verification and exception handling
For each claim record doc location, authoritative source, expected/actual, confidence, proposed correction and owner. Keep ADR historical statements intact; add supersession links.

## Worked scenario
A command exists only in an optional build profile; qualify its availability instead of deleting it.

## Deliverables
Claim ledger; prioritized corrections; historical exceptions; residual unknowns.

## Completion rule
Record observed/inferred/unknown evidence, source revision, scope, exact checks, authorization and residual risk. Missing required checks block a verified outcome. Never treat a proposed action as executed.
