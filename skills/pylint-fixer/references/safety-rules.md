# Pylint Fix Safety Rules

Fix the source. Do not hide the finding.

## Always Allowed

- Remove unused imports and truly unused local variables.
- Add missing module, class, and public-function docstrings.
- Wrap long lines, fix indentation, add a trailing newline, and strip trailing whitespace.
- Sort and group imports to match the project's existing style and Pylint's import-order rules.
- Replace `== None` / `!= None` with `is None` / `is not None`.
- Replace f-strings that have no interpolation with regular strings.
- Add an explicit `encoding=` on file opens.
- Replace a bare `except:` with a specific exception, or `except Exception` plus logging/re-raise when the original swallowed errors.
- Use `with` for files, locks, and other context managers.
- Extract helpers to clear `too-many-*` and nested-block findings when behavior stays the same.

## Allowed With Extra Care

- Rename a symbol flagged `invalid-name` only after updating every in-repo reference, import, test, and string that is a real identifier.
- Change a public function signature only when every caller is updated and tests still describe the same contract.
- Split a class or module for `too-many-instance-attributes` / `too-many-public-methods` without changing the public import path, or re-export the old names.
- Deduplicate code only when both copies are truly identical in behavior.

## Never Do

- Add a file-wide or repo-wide `# pylint: disable` to make the score look clean.
- Disable a symbol without naming it and writing a one-line reason.
- Delete a fixture, route handler, plugin hook, `__all__` export, or public API because it looks unused.
- Swallow exceptions, return fake values, or weaken tests.
- Reformat files that have no Pylint findings.
- Edit generated protobuf, migration, or vendored files.
- Change production behavior to satisfy a style finding.
- Install packages globally or invent a new Pylint config that disables the noisy messages.

## Disable Comments

Use a disable comment only when:

1. The finding is a proven false positive, or the file is generated and still in scope, and
2. The comment names the exact symbol, and
3. The same line or the immediately preceding line states why.

```python
# Pylint cannot see the dynamically attached command handler.
setattr(module, name, handler)  # pylint: disable=no-member
```

## Rename Checklist

Before renaming:

1. Search the repository for the old identifier.
2. Update definitions, imports, tests, and docs that refer to the code symbol.
3. Leave user-facing strings, serialized JSON keys, and database columns unchanged unless they are the same Python identifier and tests prove they can move.
4. Re-collect Pylint on every touched file.

## Batching

- Fix one file, or one tightly coupled module plus its tests, per batch.
- Re-collect after each batch.
- If a batch introduces new findings, revert or continue immediately until that file is no worse than before.