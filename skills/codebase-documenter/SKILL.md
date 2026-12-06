---
name: codebase-documenter
description: Document repository architecture, onboarding and implementation flows. Use when the user requests this capability; default to read-only assessment unless changes are explicitly authorized.
metadata:
  version: "3.0.0"
---
# Codebase Documenter

## Scope and activation
Use for: document repository architecture, onboarding and implementation flows. Do not activate for unrelated requests. Modes: quick, standard, deep. Default to the first mode. An explicit request to create a named report authorizes that report only, not edits to source or configuration.

## Inputs
- Target repository or bounded component; requested mode and output location.
- Relevant evidence: manifests, entry points, module boundaries, tests, deployment configuration.
- Existing instructions, protected paths, approval boundaries and available tools.

## Workflow
1. Read applicable repository instructions. Establish scope, revision if available, and current changes; do not reset user work.
2. Follow [the playbook](references/playbook.md) for domain-specific analysis.
3. Record findings with file/symbol or command-result references and distinguish observed, inferred and unknown facts.
4. Before source changes, obtain or identify explicit authorization for the scope, capture baseline checks, and plan reversible changes. Stop if baseline is unavailable or failing unless separately authorized to investigate it.
5. Verify the result using the gate below. Use [the report template](assets/report.md). Report missing evidence and checks honestly.

## Outputs
README draft, component catalog, architecture overview, source map, onboarding checklist. Default to a response or a new scoped artifact; never overwrite an existing artifact without authorization.

## Verification gate
Every component and command has a source locator; unexecuted commands are labeled; no inferred service is presented as deployed.

## Handoff and failure
State scope, changes, verification commands and results, blockers, residual risks and next owner. Do not claim success when required checks are missing. Optional peer skills may be used if installed; otherwise complete the bounded task independently. No external uploads, deployment, dependency installation or destructive commands without explicit permission.

## Advanced execution reference
Load [advanced methodology](references/advanced.md) for nontrivial work and [evidence contract](assets/evidence-contract.md) before handoff. These supplement, not replace, the existing workflow and authorization gates.

For language-specific discovery and verification, load [ecosystem adapters](references/ecosystems.md).
