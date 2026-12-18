---
name: 'Python style'
description: 'Use when writing or editing any Python file.'
applyTo: '**/*.py'
---
# Python style

- Target Python 3.11+; use built-in generics (`list[int]`, `dict[str, str]`) and `X | None`.
- Add type hints to all function parameters and return values.
- Use `snake_case` for functions and variables, `PascalCase` for classes.
- Prefer early returns over deeply nested conditionals.
