---
name: run-fastapi-tests
description: Run the relevant pytest tests for a change in fastapi-sample and report results. Use when validating a code change to the FastAPI app.
---

# Run FastAPI tests

1. Identify the test files covering the changed code under `fastapi-sample/tests/`.
2. From `fastapi-sample/`, run `python -m pytest <test-file>`; run the full suite with `python -m pytest` if the change is broad.
3. Report what passed, what failed (with the assertion message), and any checks you could not run.
