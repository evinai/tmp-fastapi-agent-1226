# Copilot customization reference

Learning map for the files in this folder.

| File | Type | How it is used |
|---|---|---|
| `copilot-instructions.md` | Always-on instructions | Included in every request in this workspace |
| `instructions/python-style.instructions.md` | Conditional instructions | Applies to any `*.py` file (`applyTo: '**/*.py'`) |
| `instructions/fastapi-routes.instructions.md` | Conditional instructions | Applies to `fastapi-sample/app/**/*.py` |
| `instructions/fastapi-tests.instructions.md` | Conditional instructions | Applies to `fastapi-sample/tests/**/*.py` |
| `instructions/sqlalchemy.instructions.md` | Conditional instructions | Applies to `app/database.py` and `app/db_models.py` (comma-separated `applyTo`) |
| `agents/fastapi-reviewer.agent.md` | Custom agent | Select from the Agent dropdown; read-only tools |
| `agents/fastapi-planner.agent.md` | Custom agent | Select from the Agent dropdown; produces a plan only |
| `skills/add-fastapi-endpoint/` | Skill | Loaded on `/add-fastapi-endpoint` or when the description matches |
| `skills/run-fastapi-tests/` | Skill | Loaded on `/run-fastapi-tests` or when the description matches |

Outside this folder:

- `fastapi-sample/AGENTS.md`: project-wide guidance for the sample app.
- `fastapi-sample/tests/AGENTS.md`: nested guidance for the tests folder only.

## Choosing where guidance goes

- Applies to every request: `copilot-instructions.md`.
- Applies to one project or folder: `AGENTS.md` (nest it for subfolders).
- Applies to certain file types: `*.instructions.md` with `applyTo`.
- A repeatable multi-step workflow with templates: a skill.
- A distinct role with its own tool limits: a custom agent.

Avoid repeating the same rule across these files; contradictions have no guaranteed precedence.

For the full guideline, including MCP servers and hooks, see [when-to-use-what.md](./when-to-use-what.md).

## Verify

Run Chat: Open Customizations to confirm each file is discovered, then start a new chat and check the response References.
