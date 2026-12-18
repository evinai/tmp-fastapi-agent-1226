# FastAPI sample

Minimal in-memory items API used to practice Copilot customization.

## Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Data is stored with SQLAlchemy. By default it uses a local SQLite file (`app.db`); set `DATABASE_URL` to use another database, for example `postgresql+psycopg://user:pass@localhost/db` (install the matching driver).

Interactive docs: http://127.0.0.1:8000/docs

## Test

```bash
python -m pytest
```

Tests use an in-memory SQLite database and never touch `app.db`.

## Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/health` | Health check |
| GET | `/items` | List items |
| POST | `/items` | Create an item (201) |
| GET | `/items/{item_id}` | Get an item (404 if missing) |
