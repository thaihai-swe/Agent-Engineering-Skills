# Host integration

The handoff schema defines a portable boundary for Corebase DevFlow or another orchestrator. A host must independently check permissions, owner identity, revision, artifact paths and actual evidence. The `authorization` field is a report, never a capability token. A schema-valid document cannot authorize source modification or deployment.

1. Host selects skill, input scope, output ownership and allowed operations.
2. Agent reads skill and relevant references, performs authorized work and emits a handoff matching `handoff.schema.json`.
3. Validate with `python scripts/handoff.py handoff.json`.
4. Host maps skill IDs, evidence IDs, checks and artifacts to its actual execution contracts, independently verifies the required gates and decides whether to accept the handoff.
5. Retain failed or partial results without automatically running downstream mutation steps.

Corebase DevFlow's current source was not available for this release; this is an adapter contract, not a tested native integration. Do not invent host API endpoints or registration formats. Installation profiles are path presets only and do not guarantee agent discovery. Confirm against the installed agent version.
