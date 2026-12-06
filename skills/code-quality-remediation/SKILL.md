---
name: code-quality-remediation
description: Analyze and remediate lint and static analysis findings incrementally. Use when the user requests this capability; default to read-only assessment unless changes are explicitly authorized.
metadata:
  version: "3.0.0"
---
# Code Quality Remediation

## Scope and activation
Use for: analyze and remediate lint and static analysis findings incrementally. Do not activate for unrelated requests. Modes: scan, plan, apply, verify. Default to the first mode. An explicit request to create a named report authorizes that report only, not edits to source or configuration.

## Inputs
- Target repository or bounded component; requested mode and output location.
- Relevant evidence: analyzer configuration, baseline report, tests, source diagnostics.
- Existing instructions, protected paths, approval boundaries and available tools.

## Workflow
1. Read applicable repository instructions. Establish scope, revision if available, and current changes; do not reset user work.
2. Follow [the playbook](references/playbook.md) for domain-specific analysis.
3. Record findings with file/symbol or command-result references and distinguish observed, inferred and unknown facts.
4. Before source changes, obtain or identify explicit authorization for the scope, capture baseline checks, and plan reversible changes. Stop if baseline is unavailable or failing unless separately authorized to investigate it.
5. Verify the result using the gate below. Use [the report template](assets/report.md). Report missing evidence and checks honestly.

## Outputs
Baseline, finding ledger, approved patch plan, verification report. Default to a response or a new scoped artifact; never overwrite an existing artifact without authorization.

## Verification gate
No disabling rules or deleting tests to achieve a clean report; no new findings; failed checks block completion.

## Handoff and failure
State scope, changes, verification commands and results, blockers, residual risks and next owner. Do not claim success when required checks are missing. Optional peer skills may be used if installed; otherwise complete the bounded task independently. No external uploads, deployment, dependency installation or destructive commands without explicit permission.

## Advanced execution reference
Load [advanced methodology](references/advanced.md) for nontrivial work and [evidence contract](assets/evidence-contract.md) before handoff. These supplement, not replace, the existing workflow and authorization gates.

For language-specific discovery and verification, load [ecosystem adapters](references/ecosystems.md).
