# Financial Model Skeleton

An empty project for a financial model: folders, tests, instructions, rules, skills and hooks,
so an AI coding agent builds on them instead of inventing them again. It follows the [Financial Modelling with Python](https://www.jeroenbouma.com/modelling/introduction)
guide.

## Getting started

1. Unzip into an empty folder, run `git init` and then `uv sync`.
2. Run `uv run pytest`. The example topic comes with its tests, and they all pass.
3. Open `AGENTS.md` and replace every `<placeholder>` with your own project's details.
4. Ask your agent for the first calculation of your model.

Adding it to an existing project instead? Copy the hidden folders and `AGENTS.md`, and merge
files that already exist.

## What is in it

`AGENTS.md` holds all instructions. Every other file points to it, so you only maintain one set
of rules.

| File | Used by |
|:--|:--|
| `AGENTS.md` | The instructions themselves. Read natively by Codex, Cursor, GitHub Copilot, Windsurf, Zed, Jules, Aider and many other agents |
| `CLAUDE.md` | Claude Code (imports `AGENTS.md`) |
| `GEMINI.md` | Gemini CLI (points to `AGENTS.md`) |
| `.github/copilot-instructions.md` | GitHub Copilot in VS Code, JetBrains and on github.com |
| `.github/instructions/model-layer.instructions.md` | GitHub Copilot, for `*_model.py` files only |
| `.cursor/rules/project.mdc` | Cursor, always on |
| `.cursor/rules/model-layer.mdc` | Cursor, for `*_model.py` files only |
| `.claude/skills/*/SKILL.md` | Agent Skills: loaded automatically by tools that support them (such as Claude Code and GitHub Copilot); `AGENTS.md` tells other agents where to find them |
| `.claude/rules/model-layer.md` | Claude Code, for `*_model.py` files only |
| `.claude/settings.json`, `.claude/hooks/` | Claude Code hooks: block `pip install`, format and lint every edit |
| `.mcp.json` | Connects the Finance Toolkit MCP server |
| `model/`, `tests/` | One example topic with a controller, model, view and sub-folder, and the same tree in tests, plus an end-to-end and a performance test |
| `run.py`, `.github/workflows/` | Runs the model on a schedule, and checks every pull request for secrets, lint, format, types, tests and vulnerable packages |

## Skills

| Skill | What it does |
|:--|:--|
| `add-metric` | Adds a ratio, indicator or model: definition, model function, controller method, test and documentation |
| `write-model-tests` | Writes tests that mirror the model and record expected outputs, verified by hand |
| `review-model-change` | Reviews a change on formula, units, periods, missing data, hidden assumptions, structure and tests |
| `set-up-model-project` | Sets up a new project with the structure, uv, linters, tests and these instructions |

## Keep in mind

Tools and their file conventions change quickly; check the documentation of the agent you use.
The instructions are a starting point: the more of your own model's rules you add, the better
an agent follows them. Read the guide for the reasoning behind every rule.

MIT licensed. Use, adapt and share freely.
