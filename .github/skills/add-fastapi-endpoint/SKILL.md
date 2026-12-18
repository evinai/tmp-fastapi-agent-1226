---
name: add-fastapi-endpoint
description: Add a new REST resource (router, models, tests) to the FastAPI sample app. Use when asked to add an endpoint, route, or resource to fastapi-sample.
argument-hint: [resource name, e.g. orders]
---

# Add a FastAPI endpoint

1. Add the SQLAlchemy table to `fastapi-sample/app/db_models.py` (`<Thing>Record`, 2.0 style with `Mapped` and `mapped_column`).
2. Add Pydantic `<Thing>Create` and `<Thing>` schemas to `fastapi-sample/app/models.py`; the response schema needs `model_config = ConfigDict(from_attributes=True)`.
3. Create `fastapi-sample/app/routers/<resource>.py` using [the router template](./router-template.py).
4. Register the router in `fastapi-sample/app/main.py` with `app.include_router(...)`.
5. Add tests in `fastapi-sample/tests/test_<resource>.py` using [the test template](./test-template.py) and the `client` fixture, covering success, 404, and 422 cases.
6. Run `python -m pytest` from `fastapi-sample/` and report what passed, failed, or was not run.
