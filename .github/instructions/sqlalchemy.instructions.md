---
name: 'SQLAlchemy database layer'
description: 'Use when editing the SQLAlchemy engine, session, or ORM models.'
applyTo: 'fastapi-sample/app/database.py,fastapi-sample/app/db_models.py'
---
# SQLAlchemy layer

- Use SQLAlchemy 2.0 style: `DeclarativeBase`, `Mapped[...]`, `mapped_column`, and `select()`.
- ORM classes live in `app/db_models.py` and are named `<Thing>Record`; Pydantic schemas stay in `app/models.py`.
- Read the connection string from the `DATABASE_URL` environment variable; never hardcode credentials.
- Obtain sessions only through the `get_db` dependency; do not create global sessions.
- Do not build SQL with string formatting; use bound parameters via the ORM or `text()` with parameters.
