# Domain playbook

## Procedure
1. Select notation for question.
2. Model entities and relationships.
3. Include failure paths and cardinality when relevant.
4. Write mermaid source.
5. Validate syntax with available renderer.
6. Record unsupported rendering.

## Evidence
Inspect verified flows, schemas, contracts, component relationships. Record revision and exact locator, observed behavior, confidence and limitations. Prefer existing project tools; do not install tools automatically.

## Exit criteria
No invented edges; identifiers consistent; rendering status explicit; diagram agrees with source.

## Example
Document payment retry sequence with timeout and duplicate handling only where implemented.
