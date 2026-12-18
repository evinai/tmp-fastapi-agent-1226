# FastAPI sample project

Standing guidance for any agent working inside `fastapi-sample/`.

## Layout
- `app/main.py`: creates the `FastAPI` app, creates tables at startup, and includes routers.
- `app/database.py`: SQLAlchemy engine, `SessionLocal`, `Base`, and the `get_db` / `DbSession` dependency.
- `app/db_models.py`: SQLAlchemy ORM tables (`<Thing>Record`).
- `app/models.py`: Pydantic request/response schemas.
- `app/routers/`: one module per resource, each exposing an `APIRouter`.
- `tests/`: pytest tests; `conftest.py` provides a `client` fixture backed by in-memory SQLite.

## Conventions
- Python 3.11+, type hints on all function signatures.
- SQLAlchemy 2.0 style (`Mapped`, `mapped_column`, `select()`); no raw SQL strings built by formatting.
- The database URL comes from the `DATABASE_URL` environment variable (default: local SQLite file `app.db`).
- Use Pydantic models for request and response bodies; set `response_model` on every route.
- Raise `HTTPException` for client errors; never return error strings with a 200 status.
- Keep route handlers thin; put non-trivial logic in separate functions.
- Schema changes: there are no migrations yet; tables are created with `Base.metadata.create_all`.

## Commands (run from `fastapi-sample/`)
- Install: `pip install -r requirements.txt`
- Run: `uvicorn app.main:app --reload`
- Test: `python -m pytest`
