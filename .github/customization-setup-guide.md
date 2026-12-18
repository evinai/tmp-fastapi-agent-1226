# Setting up Copilot customization from scratch

There is no required creation order; nothing breaks if you create files in a different sequence. The order below is the recommended one because each step builds on what you learn in the previous one. It is not the order in which Copilot reads files at runtime (see the last section).

## Recommended order

| Step | Create | Why at this point |
|---|---|---|
| 0 | Working project: code, `requirements.txt`, tests, README with run and test commands | Instructions should describe commands and conventions that really work. |
| 1 | `AGENTS.md` at the project root (or `.github/copilot-instructions.md`) | Smallest useful customization: layout, conventions, build/test commands. |
| 2 | Verify it in a new chat | Confirm the file is discovered and the agent follows it before adding more. |
| 3 | `.github/instructions/*.instructions.md` | Add only when a rule applies to certain files (`applyTo`) and does not belong in the root file. |
| 4 | Nested `AGENTS.md` in subfolders | Add only when a folder has different rules (for example `tests/`). |
| 5 | `.github/skills/<name>/SKILL.md` | Add when you repeat the same multi-step task; include templates or scripts. |
| 6 | `.github/agents/*.agent.md` | Add when you want a distinct role with its own tool limits (reviewer, planner). |
| 7 | Hooks, MCP servers, plugins | Optional. Add when you need deterministic actions or external tools. |

Rule of thumb: start with step 1 only, then add a file each time the agent repeatedly gets something wrong.

## Decision guide

| The guidance is... | Put it in |
|---|---|
| Needed in every request in the repo | `AGENTS.md` or `.github/copilot-instructions.md` |
| Needed only in one folder | Nested `AGENTS.md` in that folder |
| Needed only for certain file types or paths | `*.instructions.md` with `applyTo` |
| A repeatable task with steps, templates, or scripts | Skill |
| A role with its own instructions and tool limits | Custom agent |
| A one-time requirement | Your prompt |

Use `AGENTS.md` or `copilot-instructions.md` for the project-wide file, not both with duplicated content. Pick one as the main file; this sample uses `AGENTS.md` for the project and a short `copilot-instructions.md` for workspace-wide habits.

## Folder structure

```
repo-root/
├── .github/
│   ├── copilot-instructions.md              # always-on, short and general
│   ├── instructions/
│   │   ├── python-style.instructions.md     # applyTo: '**/*.py'
│   │   ├── fastapi-routes.instructions.md   # applyTo: 'app/**/*.py'
│   │   └── fastapi-tests.instructions.md    # applyTo: 'tests/**/*.py'
│   ├── skills/
│   │   └── add-endpoint/
│   │       ├── SKILL.md                     # name must match the folder name
│   │       ├── router-template.py           # supporting resources
│   │       └── test-template.py
│   └── agents/
│       ├── reviewer.agent.md                # read-only tools
│       └── planner.agent.md
├── AGENTS.md                                # project guidance
├── app/
├── tests/
│   └── AGENTS.md                            # nested, tests only
├── requirements.txt
└── README.md
```

Personal (not shared) equivalents live in your home folder, for example `~/.copilot/skills/` and `~/.copilot/copilot-instructions.md`.

In this workspace the same layout is applied with a `fastapi-sample/` prefix, because `.github/` sits at the workspace root and the project is one folder below it.

## What goes in each file

### `AGENTS.md` (no frontmatter)

```markdown
# Project instructions

## Layout
- `app/main.py`: app entry point
- `app/routers/`: one module per resource

## Conventions
- Python 3.11+, type hints on all signatures

## Commands
- Install: `pip install -r requirements.txt`
- Test: `python -m pytest`
```

### `*.instructions.md`

```markdown
---
name: 'FastAPI tests'
description: 'Use when creating or updating pytest tests.'
applyTo: 'tests/**/*.py'
---
- Name tests `test_<behavior>_<condition>`.
```

`applyTo` patterns are relative to the workspace root, not to the instruction file. Use commas for several patterns.

### `SKILL.md`

```markdown
---
name: add-endpoint
description: Add a REST resource (router, models, tests). Use when asked to add an endpoint.
---
1. Add the model.
2. Create the router using [the template](./router-template.py).
3. Add tests and run them.
```

The `description` is what lets Copilot decide to load the skill, so state both what it does and when to use it. `name` must be lowercase with hyphens and match the folder name.

### `*.agent.md`

```markdown
---
name: Reviewer
description: Review code without editing files
tools: ['read', 'search']
---
Report actionable findings with file and line. Do not edit files.
```

Restrict `tools` rather than relying on "do not edit" wording alone.

## Verify each step

1. Run Chat: Open Customizations and confirm the file is listed (this checks discovery only).
2. Start a new chat and ask for a small task without repeating the rules.
3. Check the response References, or the Agent Debug Log, to see what was included.
4. Check the result and tool activity; instructions guide the model but do not guarantee compliance.

## Maintenance tips

- Keep rules short and specific; name the command, folder, or example to follow.
- Do not duplicate a rule across `AGENTS.md`, instructions, skills, and agents; there is no guaranteed precedence between them.
- Do not repeat what linters and formatters already enforce.
- Review customization files in source control like code.
- Use a hook, not an instruction, when something must always happen (for example, running a formatter).

## How they are used at runtime (not creation order)

1. The harness discovers applicable instructions: project-wide files, nested `AGENTS.md` along the paths being worked on, and `applyTo` matches. Their content is included in the request.
2. The selected custom agent, if any, adds its own instructions and tool limits.
3. Skills are listed by name and description only. A skill body is loaded when you invoke it (`/add-endpoint`) or when the description matches the task.
4. Files inside a skill folder (templates, scripts) are read only when the skill instructions refer to them.
5. Your prompt and any attached context are added for that request.

Prompt files (`.prompt.md`) only work in the deprecated Local harness, so prefer skills for reusable workflows.
