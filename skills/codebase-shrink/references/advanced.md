# Advanced methodology — codebase-shrink

## Decision procedure
Use existing scan/plan/apply/verify/report/rollback procedure. Measure tracked-file bytes separately from build artifacts; identify generated outputs and dynamic references. For each candidate inspect public exports, runtime discovery, migrations and operational scripts.

## Verification and exception handling
Require preimage, exact approval, baseline identity, unchanged protected paths and equivalent test selection. Compare measured bytes or artifact sizes under identical build conditions; do not infer token savings.

## Worked scenario
A private-looking handler is invoked by reflection from configuration; defer until usage is established.

## Deliverables
Candidate ledger; before/after metrics; regression evidence; restoration record.

## Completion rule
Record observed/inferred/unknown evidence, source revision, scope, exact checks, authorization and residual risk. Missing required checks block a verified outcome. Never treat a proposed action as executed.
