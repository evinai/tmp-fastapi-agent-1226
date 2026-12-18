---
name: 'FastAPI tests'
description: 'Use when creating or updating pytest tests for the FastAPI app.'
applyTo: 'fastapi-sample/tests/**/*.py'
---
# FastAPI tests

- Use the `client` fixture from `tests/conftest.py`; it overrides `get_db` with an in-memory SQLite database per test.
- Never touch the real `app.db` file or `DATABASE_URL` in tests.
- Name tests `test_<behavior>_<condition>`, for example `test_get_item_missing_returns_404`.
- Cover the success path, a 404 or 422 error path, and validation limits for each endpoint.
- Run `python -m pytest <test-file>` from `fastapi-sample/` after changing a test.
