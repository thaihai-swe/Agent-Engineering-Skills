# Composable workflows

- Onboarding: coding-rules-generator (draft) → codebase-documenter → visualize-diagram → documentation-drift.
- Contract change: technical-docs → api-contract-analysis → architecture-conformance → approved implementation → verification.
- Maintenance: codebase-health-assessment → dependency-analysis / technical-debt-analysis → codebase-shrink or code-quality-remediation → documentation-drift.
- Architecture review: codebase-documenter → design-patterns → architecture-conformance → architecture-diagram.
- Python cleanup: pylint-fixer is a specialist alternative to code-quality-remediation, not a mandatory second pass.

Each transition passes scope, revision, evidence, authorization, findings, verification status and open risks. A report does not grant permission for implementation. Missing optional skills do not block independent use.
