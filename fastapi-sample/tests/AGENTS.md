# Test folder instructions

Nested `AGENTS.md`: applies only to work on files under `fastapi-sample/tests/`, in addition to the parent `AGENTS.md`.

- Every test file is named `test_<resource>.py` and mirrors a module in `app/routers/`.
- Tests must not depend on execution order; each test gets a fresh in-memory database from the `client` fixture in `conftest.py`.
- Do not mock `fastapi` or SQLAlchemy; call the app through the `client` fixture.
