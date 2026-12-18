# When to use what: Copilot customization guideline

Copilot offers several customization mechanisms: instructions, skills, custom agents, MCP servers, and hooks. They overlap a little, so this guide answers one question: **which one should I use for this need?**

These features are new and best practices are still evolving. Treat this as a practical starting point, not a rulebook. For file layout and creation order, see [customization-setup-guide.md](./customization-setup-guide.md).

## The one-sentence summary

| Mechanism | One-sentence role |
|---|---|
| Custom instructions | The **rules** Copilot should remember. |
| Skill | The **recipe** for a specific, repeatable job. |
| Custom agent | The **worker** with its own role, tools, and context. |
| MCP server | The **tools** that reach outside Copilot (live systems). |
| Hook | The **guarantee** that something always (or never) happens. |

Analogy: the custom agent is the worker, the MCP server gives it tools, the skill gives it the exact steps, and the instructions keep the house rules for everyone.

## Quick decision flow

Ask these questions in order and stop at the first "yes":

1. **Is it a one-time requirement?** Put it in your prompt. Do not create a file.
2. **Must it happen deterministically, every time, no exceptions?** (format on save, block dangerous commands) Use a **hook**.
3. **Does Copilot need to read or act on something outside the workspace?** (database, GitHub issues, browser, Slack) Use an **MCP server**.
4. **Does the task need a separate role, restricted tools, or isolated context?** (security auditor, read-only reviewer, planner) Use a **custom agent**.
5. **Is it a multi-step workflow you repeat, possibly with templates or scripts?** Use a **skill**.
6. **Is it a rule that applies to everything, or to certain files or folders?** Use **instructions**.

## 1. Custom instructions

**Use when** Copilot should remember something for *every* prompt (or every prompt touching certain files): coding rules, naming conventions, tech stack, build and test commands.

**Where it lives**

| Scope | File |
|---|---|
| Whole repo, always on | `.github/copilot-instructions.md` or `AGENTS.md` |
| One folder | nested `AGENTS.md` |
| Certain file types or paths | `.github/instructions/*.instructions.md` with `applyTo` |

**Good examples**
- "Python 3.11+, type hints on all function signatures."
- "Run tests with `python -m pytest`."
- "Routers live in `app/routers/`, one module per resource."

**Tips**
- Keep it **short**. Instructions are loaded into every conversation, and that costs tokens.
- Be specific: name the command, folder, or example file to follow.
- Do not restate what linters and formatters already enforce.
- Do not duplicate the same rule in several files; there is no guaranteed precedence.

**Not for**: long step-by-step procedures (use a skill) or guarantees (use a hook). Instructions guide the model but cannot force compliance.

## 2. Skills

**Use when** you repeat the same multi-step workflow again and again. Instructions hold the rules; a skill teaches Copilot how to do one specific job.

**What it is**: a folder with a `SKILL.md` plus optional templates, reference files, or scripts. Only its name and description are always visible; the body is loaded **only when needed** (invoked with `/skill-name` or matched by description), so skills are cheap compared with instructions.

**Good examples**
- Adding a new REST endpoint (router, models, tests) from templates.
- Creating a new React component the way your team does it.
- Formatting a bug report.
- Running the relevant tests and reporting results.

**Tips**
- Write the `description` as *what it does + when to use it*; this is how Copilot decides to load it.
- `name` is lowercase-with-hyphens and matches the folder name.
- Put templates and scripts in the skill folder and link to them from `SKILL.md`.
- Use a script when the result must be exact (counting, parsing); use prose when judgement is needed.

**Not for**: rules that apply to every request (instructions) or something that needs its own tool limits (agent).

## 3. Custom agents

**Use when** a task needs its own role: a specialized persona such as a security auditor, code reviewer, planner, or documentation writer.

A custom agent is **more than a persona**. It can have:
- its own **instructions**,
- its own **tool limits** (for example read-only tools so it cannot change code),
- its own **isolated context** when Copilot delegates to it as a sub-agent.

**Good examples**
- *Reviewer*: tools limited to read and search; reports findings with file and line, never edits.
- *Planner*: explores the code and produces a plan, changes nothing.
- *Security auditor*: focused checklist, read-only.

**Tips**
- Restrict `tools` in the frontmatter. "Do not edit files" in the prose alone is not enforcement.
- Keep one clear responsibility per agent.
- Use agents to keep large exploration out of your main conversation's context.

**Not for**: a plain repeatable procedure with no need for a different role or tool set (skill).

## 4. MCP servers

**Use when** Copilot needs something **outside its reach**: a live database, your project's GitHub issues and pull requests, a Playwright browser, a Slack conversation, a cloud API.

**The simple rule**
- Copilot only needs to *follow instructions* → you do **not** need MCP.
- Copilot needs to *do something live or in an external system* → you need MCP.

**Good examples**
- Query a development database to inspect real data.
- Read and comment on GitHub issues and pull requests.
- Drive a browser to test a UI.

**Tips**
- Enable only the servers a task needs; every tool definition adds context.
- Grant least privilege (read-only credentials where possible).
- Never hardcode secrets in config; read them from environment variables or secure inputs.
- Only install servers from sources you trust, since they run code and see your data.
- Pair MCP with a skill or agent that explains *when and how* to use the tools.

**Not for**: static knowledge that fits in a file (instructions or skill).

## 5. Hooks

**Use when** something must happen **deterministically**, regardless of what the model decides.

**Good examples**
- Always run a formatter after files are edited.
- Block commands such as `rm -rf` or edits to protected files.
- Log or audit tool usage.

**Rule of thumb**: if you wrote "always" or "never" in an instruction and it still gets ignored, it belongs in a hook.

**Not for**: guidance that needs judgement (instructions or skill).

## Side-by-side comparison

| | Instructions | Skill | Custom agent | MCP server | Hook |
|---|---|---|---|---|---|
| Purpose | Rules and context | Repeatable workflow | Role + tools + context | External capabilities | Guaranteed actions |
| Loaded | Every request (or matching files) | On demand | When selected or delegated | When tools are used | On lifecycle events |
| Token cost | Constant | Low until used | Own context | Tool definitions | None for the model |
| Enforced? | No (guidance) | No (guidance) | Tool limits are | Tool permissions are | Yes |
| Typical size | Short | Medium, with resources | Short | Config only | Small script |

## Combining them

You do not have to choose only one; they work best together. Example: "review a pull request".

| Piece | Contribution |
|---|---|
| Instructions | Code style and team conventions applied to all work. |
| Custom agent (Reviewer) | Read-only role, so it can never modify code. |
| Skill (review checklist) | The exact steps and report format to follow. |
| MCP (GitHub) | Fetches the PR diff and posts comments. |
| Hook | Runs the linter or blocks unsafe commands every time. |

## Common mistakes

| Mistake | Better approach |
|---|---|
| Huge always-on instructions file | Keep it short; move procedures to skills and file-specific rules to `applyTo` files. |
| Same rule in instructions, skill, and agent | State it once in the most appropriate place. |
| Using instructions to force behavior | Use a hook or restrict agent tools. |
| Using MCP for static knowledge | Put it in a file instead. |
| One do-everything agent | Several focused agents with limited tools. |
| Creating many files up front | Start with one instructions file; add a piece each time Copilot repeatedly gets something wrong. |

## Maintenance checklist

- Review customization files in source control like code.
- Verify each addition in a **new chat** (check the response References or the Agent Debug Log).
- Remove rules that are no longer needed or are already enforced by tooling.
- Revisit this guide as the features mature.
