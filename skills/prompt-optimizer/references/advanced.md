# Advanced methodology — prompt-optimizer

## Decision procedure
Capture original prompt, intended task, constraints and known failure cases. Separate trusted instructions from untrusted data, define output schema and tool boundaries, then propose the smallest change. Freeze representative, edge, conflict and injection cases.

## Verification and exception handling
Run paired evaluations only with authorized model access; record model/version, settings, input revision, raw outcome and criterion-level judgments. Compare pass rates and token counts only when measured under equivalent conditions.

## Worked scenario
A candidate prompt passes JSON parsing but drops a mandatory refusal boundary; reject it.

## Deliverables
Prompt versions; evaluation dataset; rubric; measured comparison or not-run status.

## Completion rule
Record observed/inferred/unknown evidence, source revision, scope, exact checks, authorization and residual risk. Missing required checks block a verified outcome. Never treat a proposed action as executed.
