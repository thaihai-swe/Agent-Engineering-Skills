# Domain playbook

## Procedure
1. Identify contract surface and version.
2. Trace validation, authentication, errors and side effects.
3. Distinguish as-is from proposed behavior.
4. Include examples derived from fixtures.
5. Flag compatibility changes.

## Evidence
Inspect routes, schemas, serializers, migrations, handlers, integration tests. Record revision and exact locator, observed behavior, confidence and limitations. Prefer existing project tools; do not install tools automatically.

## Exit criteria
Each field and error maps to implementation or approved requirement; examples contain no secrets; speculative contracts labeled.

## Example
An endpoint returns 409 on duplicate input; document actual behavior rather than assuming 400.
