---
name: 'FastAPI routes'
description: 'Use when creating or editing FastAPI routers and models.'
applyTo: 'fastapi-sample/app/**/*.py'
---
# FastAPI app code

- Declare routes on an `APIRouter` with `prefix` and `tags`; register it in `app/main.py`.
- Always set `response_model` and an explicit `status_code` for non-200 success responses.
- Define request and response shapes in `app/models.py` with Pydantic `Field` constraints.
- Inject the database with the `DbSession` type from `app/database.py`; query with `select()` and `db.get()`.
- Call `db.commit()` and `db.refresh(record)` after writes, and return the ORM record (response models use `from_attributes`).
- Use `HTTPException(status_code=404, ...)` for missing resources.
