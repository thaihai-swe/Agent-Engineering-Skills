# Advanced methodology — pylint-fixer

## Decision procedure
Use the repository-pinned Python/Pylint and its existing config. Parse JSON diagnostics, retain message-id/path/symbol, distinguish syntax errors, import errors and style warnings. Review import registration, decorators, monkeypatches, type checking and framework discovery.

## Verification and exception handling
Use existing test commands after each approved batch; compare same Pylint invocation and complete diagnostic set. A nonzero lint exit can be expected on baseline; distinguish tool execution failure from reported findings.

## Worked scenario
An import registers a Django signal; preserve it and document any approved targeted suppression.

## Deliverables
Diagnostic comparison; fix ledger; exceptions; test evidence; rollback status.

## Completion rule
Record observed/inferred/unknown evidence, source revision, scope, exact checks, authorization and residual risk. Missing required checks block a verified outcome. Never treat a proposed action as executed.
