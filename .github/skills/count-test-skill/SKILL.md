---
name: count-test-skill
description: Use this skill when the user asks to count tests, summarize the tests, or wants to know how many tests exist in this project.
---

# Count tests

1. Run the [script](./scripts/count_tests.py) from the workspace root with `python3 .github/skills/count-test-skill/scripts/count_tests.py` to count the pytest test files and cases. Do not count tests manually.
2. Parse the JSON printed by the script: `total_files`, `total_cases`, `e2e_files`, `e2e_cases`.
3. Respond using the [template](./TEMPLATE.md), replacing each placeholder with the matching value.

## Notes

- Test files are `test_*.py` or `*_test.py`; cases are functions named `test*` (including class methods).
- End-to-end tests are files under a path containing `e2e`, `end_to_end`, or `end-to-end`. This project currently has none, so those values are `0`.
- Pass a directory as an optional argument to count tests somewhere other than the workspace root.
