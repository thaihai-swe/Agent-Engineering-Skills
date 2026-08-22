# Pylint Message Fix Guide

Apply a real source fix for every finding. Use this guide as the default playbook, then re-scan.

## Fatal

| Symbol | Typical fix |
| --- | --- |
| `parse-error` | Restore valid Python syntax first. Do not continue other fixes in that file until it parses. |
| `astroid-error` | Reduce the construct Pylint cannot parse, or isolate third-party magic behind a typed wrapper. |

## Error

| Symbol | Typical fix |
| --- | --- |
| `undefined-variable` | Import the name, define it, or correct the typo. |
| `no-member` | Use the real attribute, add a typed helper, or fix the inferred type. Do not silence it unless the attribute is dynamically attached and proven to exist. |
| `import-error` | Correct the module path or package layout. Do not add fake `sys.path` hacks when a package import already works. |
| `no-value-for-parameter` | Pass the missing argument or fix the function signature and every caller. |
| `too-many-function-args` | Remove the extra argument or update the definition. |
| `unsubscriptable-object` | Guard the type, fix annotations, or index a real sequence/mapping. |
| `not-callable` | Call the actual function or remove the call. |
| `assignment-from-no-return` | Stop assigning, or make the function return the documented value. |
| `used-before-assignment` | Initialize the name on every branch. |
| `return-outside-function` / `yield-outside-function` | Move the statement into a function or delete it. |

## Warning

| Symbol | Typical fix |
| --- | --- |
| `unused-import` | Remove the import. Keep `typing`/`TYPE_CHECKING` imports that annotations still need. |
| `unused-variable` | Remove it, or rename to `_` / `_name` when the unpack is required. |
| `unused-argument` | Prefix a required callback argument with `_`, or remove it from the signature and callers. |
| `redefined-outer-name` | Rename the inner name. Do not reuse `id`, `type`, `list`, or imported names. |
| `redefined-builtin` | Rename the local symbol. |
| `bare-except` | Catch a specific exception. If the original swallowed everything, log and re-raise or catch `Exception` with an explicit reason. |
| `broad-exception-caught` | Narrow the type, or keep `Exception` only at a boundary that logs and translates the error. |
| `raise-missing-from` | Use `raise NewError(...) from exc`. |
| `unused-wildcard-import` / `wildcard-import` | Replace `from x import *` with explicit names. |
| `global-statement` | Pass state in, or confine the mutation to a documented module-level register. |
| `unspecified-encoding` | Add `encoding="utf-8"` unless another encoding is already proven. |
| `f-string-without-interpolation` | Convert to a regular string. |
| `logging-fstring-interpolation` | Use lazy logging: `logger.info("id=%s", value)`. |
| `pointless-statement` | Remove it or use the value. |
| `unnecessary-pass` | Remove `pass` when the suite already has a statement or docstring. |
| `unreachable` | Delete the dead code or repair the control flow. |
| `duplicate-key` | Keep one mapping key and merge the intended value. |
| `dangerous-default-value` | Replace `def f(items=[])` with `items: list \| None = None` and create the list inside. |
| `unused-format-string-argument` | Fix the format string or remove the extra argument. |

## Convention

| Symbol | Typical fix |
| --- | --- |
| `missing-module-docstring` | Add a one-line module docstring that states purpose. |
| `missing-class-docstring` | Add a class docstring. |
| `missing-function-docstring` | Add a docstring on public functions. Private helpers can stay undocumented only when the project config already exempts them. |
| `invalid-name` | Rename to `snake_case` functions/variables, `PascalCase` classes, `UPPER_SNAKE` constants. Update every reference. |
| `line-too-long` | Wrap, extract a variable, or break a long string. Do not shorten by deleting meaning. |
| `trailing-whitespace` | Strip it. |
| `missing-final-newline` | End the file with one newline. |
| `multiple-statements` | Split into one statement per line. |
| `bad-indentation` / `mixed-indentation` | Use the project's indent width consistently. |
| `wrong-import-order` | Group stdlib, third-party, then first-party. Keep the project's isort/ruff layout when one exists. |
| `wrong-import-position` | Move imports to the top unless a documented lazy import is required. |
| `ungrouped-imports` | Keep imports from the same module together. |
| `reimported` | Import the name once. |
| `consider-using-f-string` | Prefer f-strings unless logging lazy interpolation applies. |
| `consider-iterating-dictionary` | Iterate the dict directly when only keys are used. |
| `consider-using-dict-items` | Iterate `.items()` when both key and value are used. |
| `singleton-comparison` | Use `is` / `is not` for `None`, `True`, and `False` identity checks. |
| `trailing-newlines` | Leave a single trailing newline. |

## Refactor

| Symbol | Typical fix |
| --- | --- |
| `no-else-return` | Return from the `if` branch and unindent the rest. |
| `no-else-raise` | Same pattern for `raise`. |
| `inconsistent-return-statements` | Return `None` explicitly or return a value on every branch. |
| `consider-using-with` | Wrap the resource in `with`. |
| `consider-using-enumerate` | Use `enumerate(items)` instead of `range(len(items))`. |
| `consider-using-in` | Replace chained equality with `value in {a, b}`. |
| `consider-using-get` | Use `mapping.get(key, default)`. |
| `consider-using-dict-comprehension` / `consider-using-set-comprehension` | Use the comprehension when it stays readable. |
| `unnecessary-comprehension` | Use `list(iterable)` / `set(iterable)` instead of a no-op comprehension. |
| `too-many-locals` | Extract a helper for a coherent cluster of locals. |
| `too-many-arguments` | Group related arguments into a dataclass or object already used by the project. |
| `too-many-branches` / `too-many-statements` / `too-many-return-statements` | Extract branch clusters into named helpers. Preserve behavior. |
| `too-many-nested-blocks` | Invert conditions, return early, and extract helpers. |
| `too-many-instance-attributes` | Group related attributes into a value object and keep the original public surface when needed. |
| `too-few-public-methods` | Convert a data-only class to a dataclass/NamedTuple, or move the logic next to its collaborator. |
| `duplicate-code` | Extract the shared helper. Do not create a premature abstraction if the copies only look similar. |

## Generated And Third-Party Code

If a finding lives in generated or vendored code that was accidentally included:

1. Exclude it from the scan when the user did not ask to lint it.
2. If it must stay in scope, add the narrowest justified disable and explain why in the report.

## After Every Fix Batch

1. Re-collect Pylint on the touched files.
2. Confirm the targeted symbols are gone.
3. Confirm no new symbols appeared.
4. Continue until the full target is clean.