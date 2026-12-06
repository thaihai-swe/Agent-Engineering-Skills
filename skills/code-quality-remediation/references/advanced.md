# Advanced methodology — code-quality-remediation

## Decision procedure
Capture exact analyzer version, config, scope, diagnostic identity and baseline test results. Group formatting, type, correctness, security and performance findings separately. Inspect side effects before removal; isolate changes by rule and component.

## Verification and exception handling
Compare diagnostic identities, not counts alone. Require same tool settings, no new skips, no suppressed rules without approval, and unchanged protected files. Restore only the failed batch.

## Worked scenario
A warning disappears after a file is excluded from analysis; reject the apparent improvement.

## Deliverables
Baseline; diagnostic ledger; approved changes; test comparison; remaining findings.

## Completion rule
Record observed/inferred/unknown evidence, source revision, scope, exact checks, authorization and residual risk. Missing required checks block a verified outcome. Never treat a proposed action as executed.
