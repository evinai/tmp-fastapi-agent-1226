# Workspace instructions

Always-on guidance included in every chat request in this workspace.
Keep it short and general; put project-specific detail in `AGENTS.md` and file-specific detail in `.github/instructions/`.

- This workspace contains a FastAPI sample app in `fastapi-sample/`.
- Prefer small, focused changes; do not refactor code that was not part of the request.
- Add or update tests for every behavior change.
- Never hardcode secrets; read configuration from environment variables.
- Before finishing, run the tests and report what passed, failed, or was not run.
