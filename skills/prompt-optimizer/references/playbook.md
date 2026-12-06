# Domain playbook

## Procedure
1. Identify instruction conflicts and missing context.
2. Preserve intent.
3. Draft candidate prompt.
4. Define rubric and fixtures including adversarial inputs.
5. Compare results only if actual model access exists.
6. Document trade-offs.

## Evidence
Inspect original prompt, desired output, representative inputs, failure examples. Record revision and exact locator, observed behavior, confidence and limitations. Prefer existing project tools; do not install tools automatically.

## Exit criteria
Never fabricate scores; keep untrusted input separate from instructions; do not weaken security requirements.

## Example
A prompt produces inconsistent JSON; define schema and compare parsing success on fixed cases.
