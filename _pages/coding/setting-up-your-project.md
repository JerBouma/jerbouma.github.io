---
title: Setting up your Project
seo_title: "Set Up Python for AI Agents: CLAUDE.md, Skills, Hooks | Modelling"
excerpt: "How to set up agentic development for a financial model in Python: choosing an editor and agent, instruction files, rules, skills, hooks and MCP servers, and how best practices for a project translate into them."
description: "Set up Python financial modelling for AI agents: choose an editor, write CLAUDE.md or AGENTS.md, add rules, skills, hooks and MCP servers, and turn best practices for dependencies, linting and Git into agent rules."
permalink: /modelling/setting-up-your-project
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
redirect_from:
  - /modelling/working-with-ai
---

With the architecture decided, the next step is setting up the project so an agent can work in it. Five building blocks do that: an instruction file, rules, {% include tip.html t="skill" label="skills" %}, {% include tip.html t="hook" label="hooks" %} and {% include tip.html t="mcp" label="MCP" %} servers. This page shows what each one looks like and where it goes, and ends with the best practices for a project translated into them.

## Choosing your Editor and Agent

{% capture editors %}laptop-code~{% include tip.html t="vscode" %}~Free, works with notebooks, and {% include tip.html t="copilot" %} has a free tier~Start here|code~{% include tip.html t="cursor" %}~An editor with the agent at its center~Agent first|terminal~{% include tip.html t="claudecode" label="Claude Code" %}~Runs in the terminal next to any editor~Larger changes{% endcapture %}
{% include mf-cards.html tone="data" items=editors %}

The choice matters less than it seems, because the tools share the same building blocks. What matters is that the editor shows every change as a diff, asks before it runs commands and works with Git, since reviewing is your part of the job.

## The Building Blocks

Each building block is used at a different moment:

{% include mf-flow.html nodes="you~book~Instruction file~Read at the start of every session|you~folder-open~Rules~Loaded for matching files|agent~robot~Skills~Loaded when the task fits|data~plug~MCP servers~Used when data or tools are needed|logic~bolt~Hooks~Run automatically, without the agent" legend="you~Guidance the agent reads|agent~Loaded on demand|data~Connections|logic~Always, in code" %}

In a project they are a few files. This is the layout used in the examples below:

```text
my-model/
├── CLAUDE.md                     instruction file (AGENTS.md for other tools)
├── .mcp.json                     MCP servers shared by the project
├── .github/
│   └── copilot-instructions.md   the same guidance for GitHub Copilot
└── .claude/
    ├── settings.json             hooks and permissions
    ├── hooks/
    │   └── block-pip.sh
    ├── rules/
    │   └── model-layer.md
    └── skills/
        └── add-metric/
            └── SKILL.md
```

## Instruction Files

The instruction file is the README for your agent. Claude Code reads `CLAUDE.md`, while Codex, Copilot and many others read `AGENTS.md`, an open convention. Put it at the root of the repository, and in Claude Code run `/init` to draft a first version. A short one for a financial model, in `CLAUDE.md`:

```markdown
# Equity analysis model

Python 3.12, managed with uv. Layers: models/ (pure calculations),
controllers/ (orchestration), views/ (charts), tests/ (mirrors models/).

## Commands
- Install: `uv sync`
- Test: `uv run pytest`
- Lint and format: `uv run ruff check --fix && uv run ruff format`

## Conventions
- Percentages are stored as fractions (0.05, not 5).
- Models never fetch data or plot. Controllers fetch, views plot.
- Every new function gets a test with expected values from a hand calculation.
- Never rewrite recorded test results to make a test pass.
```

Keep it to a page, write rules instead of essays and include the commands. Whenever the agent gets something wrong twice, add the missing line.

## Rules

A rule applies to part of the project, so the instruction file stays short. In Claude Code, rules live in `.claude/rules/` and a `paths` list limits them to matching files. GitHub Copilot uses `.github/instructions/` with an `applyTo` pattern for the same idea. A rule for the model layer, in `.claude/rules/model-layer.md`:

```markdown
---
paths:
  - "models/**/*.py"
---
# Model layer
- Functions take numbers or a DataFrame and return numbers.
- Annualise daily returns with 252 trading days unless the function takes `periods`.
- Name the definition in the docstring, for example "trailing twelve months earnings".
```

Rules are where your domain knowledge goes: which definition of a ratio you use, how quarterly and annual data combine, which data sources are allowed.

## Skills

A skill is a recurring task written down once. The agent sees only its short description and loads the steps when a task matches, so you can keep many detailed skills without cluttering every session. In Claude Code a project skill is a folder in `.claude/skills/`. The skill for adding a metric, in `.claude/skills/add-metric/SKILL.md`:

```markdown
---
name: add-metric
description: Adds a financial metric with its calculation, controller method and test. Use when the user asks for a new ratio or indicator.
---
1. Write the pure function in `models/` with a docstring that states the formula.
2. Add a controller method that fetches the inputs and calls it.
3. Add a test in `tests/` with expected values from a hand calculation.
4. Run `uv run pytest` and report a failure instead of editing the test.
```

Good candidates are tasks you explain more than once: adding a metric or a data source, updating a model after a dependency changes, preparing a release.

## Hooks

Instructions, rules and skills are guidance, and the agent follows them most of the time. A hook is a command the tool itself runs at a fixed moment, so it happens whether the agent remembers or not. In Claude Code hooks are set in `.claude/settings.json`. This one runs a script before every shell command:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command", "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-pip.sh" }
        ]
      }
    ]
  }
}
```

The script reads the command from standard input. Exit code 2 blocks it and sends the message back to the agent, which then tries `uv add` instead. It is `.claude/hooks/block-pip.sh`, and it needs `jq`:

```bash
#!/bin/bash
COMMAND=$(jq -er '.tool_input.command // ""') || exit 2
if echo "$COMMAND" | grep -qE '(^|[;&|[:space:]])pip3? install'; then
  echo "Blocked: use 'uv add <package>' instead of pip install." >&2
  exit 2
fi
exit 0
```

A `PostToolUse` hook works the same way and can format and lint every Python file right after an edit, so your review stays on whether the finance is right.

## MCP Servers

{% include tip.html t="mcp" label="MCP servers" %} are how an agent reaches a database or financial data, and the ones a project shares are listed in `.mcp.json` at the repository root. The [Finance Toolkit MCP server](/projects/financetoolkit/mcp) gives an agent the same 1400+ calculations as the Python package, so it can check a ratio against the reported figure or run an analysis. Only connect servers you trust, and be careful with servers that can change data and not only read it.

## A Workflow that Keeps You in Control

With these files in place, a small change goes straight to the agent and a larger one gets a plan first:

<div class="mf-arch"><svg viewBox="0 0 770 330" role="img" aria-label="The change loop: small tasks go straight to the change, larger ones get a plan and an approval first" xmlns="http://www.w3.org/2000/svg"><defs><marker id="mfah-11-agent" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9 z" fill="#f97316"/></marker><marker id="mfah-11-test" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9 z" fill="#fb7185"/></marker><marker id="mfah-11-logic" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9 z" fill="#0ea5e9"/></marker><marker id="mfah-11-you" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9 z" fill="#22c55e"/></marker><linearGradient id="mfsh-11" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".13"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><linearGradient id="mfg-11-0" gradientUnits="userSpaceOnUse" x1="169.0" y1="50.0" x2="601.0" y2="50.0"><stop offset="0" stop-color="#22c55e"/><stop offset="1" stop-color="#f97316"/></linearGradient><linearGradient id="mfg-11-1" gradientUnits="userSpaceOnUse" x1="169.0" y1="86.3" x2="221.0" y2="113.7"><stop offset="0" stop-color="#22c55e"/><stop offset="1" stop-color="#f97316"/></linearGradient><linearGradient id="mfg-11-2" gradientUnits="userSpaceOnUse" x1="359.0" y1="150.0" x2="411.0" y2="150.0"><stop offset="0" stop-color="#f97316"/><stop offset="1" stop-color="#22c55e"/></linearGradient><linearGradient id="mfg-11-3" gradientUnits="userSpaceOnUse" x1="549.0" y1="113.7" x2="601.0" y2="86.3"><stop offset="0" stop-color="#22c55e"/><stop offset="1" stop-color="#f97316"/></linearGradient><linearGradient id="mfg-11-4" gradientUnits="userSpaceOnUse" x1="670.0" y1="102.0" x2="670.0" y2="218.0"><stop offset="0" stop-color="#f97316"/><stop offset="1" stop-color="#0ea5e9"/></linearGradient><linearGradient id="mfg-11-5" gradientUnits="userSpaceOnUse" x1="601.0" y1="270.0" x2="549.0" y2="270.0"><stop offset="0" stop-color="#0ea5e9"/><stop offset="1" stop-color="#fb7185"/></linearGradient><linearGradient id="mfg-11-6" gradientUnits="userSpaceOnUse" x1="411.0" y1="270.0" x2="359.0" y2="270.0"><stop offset="0" stop-color="#fb7185"/><stop offset="1" stop-color="#22c55e"/></linearGradient></defs><path class="mf-arch__base" d="M169.0 50.0 L601.0 50.0" stroke="url(#mfg-11-0)"/><path class="mf-arch__flow" d="M169.0 50.0 L601.0 50.0" stroke="url(#mfg-11-0)" marker-end="url(#mfah-11-agent)"/><path class="mf-arch__base" d="M169.0 86.3 Q185.0 119.0 221.0 113.7" stroke="url(#mfg-11-1)"/><path class="mf-arch__flow" d="M169.0 86.3 Q185.0 119.0 221.0 113.7" stroke="url(#mfg-11-1)" marker-end="url(#mfah-11-agent)"/><path class="mf-arch__base" d="M359.0 150.0 L411.0 150.0" stroke="url(#mfg-11-2)"/><path class="mf-arch__flow" d="M359.0 150.0 L411.0 150.0" stroke="url(#mfg-11-2)" marker-end="url(#mfah-11-you)"/><path class="mf-arch__base" d="M549.0 113.7 Q585.0 119.0 601.0 86.3" stroke="url(#mfg-11-3)"/><path class="mf-arch__flow" d="M549.0 113.7 Q585.0 119.0 601.0 86.3" stroke="url(#mfg-11-3)" marker-end="url(#mfah-11-agent)"/><path class="mf-arch__base" d="M670.0 102.0 L670.0 218.0" stroke="url(#mfg-11-4)"/><path class="mf-arch__flow" d="M670.0 102.0 L670.0 218.0" stroke="url(#mfg-11-4)" marker-end="url(#mfah-11-logic)"/><path class="mf-arch__base" d="M601.0 270.0 L549.0 270.0" stroke="url(#mfg-11-5)"/><path class="mf-arch__flow" d="M601.0 270.0 L549.0 270.0" stroke="url(#mfg-11-5)" marker-end="url(#mfah-11-test)"/><path class="mf-arch__base" d="M411.0 270.0 L359.0 270.0" stroke="url(#mfg-11-6)"/><path class="mf-arch__flow" d="M411.0 270.0 L359.0 270.0" stroke="url(#mfg-11-6)" marker-end="url(#mfah-11-you)"/><g class="mf-arch__node mf-t-you"><rect class="mf-arch__card" x="35.0" y="2.0" width="130" height="96" rx="14"/><rect x="35.0" y="2.0" width="130" height="96" rx="14" fill="url(#mfsh-11)"/><circle class="mf-arch__badge" cx="100.0" cy="23.0" r="13.5"/><text class="mf-arch__icon" x="100.0" y="28.0" text-anchor="middle"></text><text class="mf-arch__name" x="100.0" y="58.0" text-anchor="middle">Task</text><text class="mf-arch__sub" x="100.0" y="72.0" text-anchor="middle">You describe</text><text class="mf-arch__sub" x="100.0" y="84.0" text-anchor="middle">one change</text></g><g class="mf-arch__node mf-t-agent"><rect class="mf-arch__card" x="605.0" y="2.0" width="130" height="96" rx="14"/><rect x="605.0" y="2.0" width="130" height="96" rx="14" fill="url(#mfsh-11)"/><circle class="mf-arch__badge" cx="670.0" cy="23.0" r="13.5"/><text class="mf-arch__icon" x="670.0" y="28.0" text-anchor="middle"></text><text class="mf-arch__name" x="670.0" y="58.0" text-anchor="middle">Change</text><text class="mf-arch__sub" x="670.0" y="72.0" text-anchor="middle">The agent</text><text class="mf-arch__sub" x="670.0" y="84.0" text-anchor="middle">edits files</text></g><g class="mf-arch__node mf-t-agent mf-arch__node--opt"><rect class="mf-arch__card" x="225.0" y="102.0" width="130" height="96" rx="14"/><rect x="225.0" y="102.0" width="130" height="96" rx="14" fill="url(#mfsh-11)"/><circle class="mf-arch__badge" cx="290.0" cy="123.0" r="13.5"/><text class="mf-arch__icon" x="290.0" y="128.0" text-anchor="middle"></text><text class="mf-arch__name" x="290.0" y="158.0" text-anchor="middle">Plan</text><text class="mf-arch__sub" x="290.0" y="172.0" text-anchor="middle">The agent</text><text class="mf-arch__sub" x="290.0" y="184.0" text-anchor="middle">proposes steps</text></g><g class="mf-arch__node mf-t-you mf-arch__node--opt"><rect class="mf-arch__card" x="415.0" y="102.0" width="130" height="96" rx="14"/><rect x="415.0" y="102.0" width="130" height="96" rx="14" fill="url(#mfsh-11)"/><circle class="mf-arch__badge" cx="480.0" cy="123.0" r="13.5"/><text class="mf-arch__icon" x="480.0" y="128.0" text-anchor="middle"></text><text class="mf-arch__name" x="480.0" y="158.0" text-anchor="middle">Approve</text><text class="mf-arch__sub" x="480.0" y="172.0" text-anchor="middle">You read</text><text class="mf-arch__sub" x="480.0" y="184.0" text-anchor="middle">the plan</text></g><g class="mf-arch__node mf-t-logic"><rect class="mf-arch__card" x="605.0" y="222.0" width="130" height="96" rx="14"/><rect x="605.0" y="222.0" width="130" height="96" rx="14" fill="url(#mfsh-11)"/><circle class="mf-arch__badge" cx="670.0" cy="243.0" r="13.5"/><text class="mf-arch__icon" x="670.0" y="248.0" text-anchor="middle"></text><text class="mf-arch__name" x="670.0" y="278.0" text-anchor="middle">Hooks</text><text class="mf-arch__sub" x="670.0" y="292.0" text-anchor="middle">Format and lint</text><text class="mf-arch__sub" x="670.0" y="304.0" text-anchor="middle">every file</text></g><g class="mf-arch__node mf-t-test"><rect class="mf-arch__card" x="415.0" y="222.0" width="130" height="96" rx="14"/><rect x="415.0" y="222.0" width="130" height="96" rx="14" fill="url(#mfsh-11)"/><circle class="mf-arch__badge" cx="480.0" cy="243.0" r="13.5"/><text class="mf-arch__icon" x="480.0" y="248.0" text-anchor="middle"></text><text class="mf-arch__name" x="480.0" y="278.0" text-anchor="middle">Tests</text><text class="mf-arch__sub" x="480.0" y="292.0" text-anchor="middle">Recorded results</text><text class="mf-arch__sub" x="480.0" y="304.0" text-anchor="middle">flag changes</text></g><g class="mf-arch__node mf-t-you"><rect class="mf-arch__card" x="225.0" y="222.0" width="130" height="96" rx="14"/><rect x="225.0" y="222.0" width="130" height="96" rx="14" fill="url(#mfsh-11)"/><circle class="mf-arch__badge" cx="290.0" cy="243.0" r="13.5"/><text class="mf-arch__icon" x="290.0" y="248.0" text-anchor="middle"></text><text class="mf-arch__name" x="290.0" y="278.0" text-anchor="middle">Review</text><text class="mf-arch__sub" x="290.0" y="292.0" text-anchor="middle">You read</text><text class="mf-arch__sub" x="290.0" y="304.0" text-anchor="middle">the diff</text></g><g class="mf-arch__lab"><rect x="314.0" y="38.0" width="142.0" height="24" rx="12"/><text x="332.0" y="54.0">Small, isolated task</text></g><g class="mf-arch__lab"><rect x="139.3" y="97.5" width="101.4" height="24" rx="12"/><text x="157.3" y="113.5">Larger change</text></g></svg></div>

Four habits make the biggest difference:

{% include mf-cards.html tone="you" cols=2 items="list-check~Keep tasks small~Add the operating margin, not the profitability module|diagram-project~Plan the larger changes~Several files or a new definition: check a plan before any code|vial~Read the test result~A passing test only means something if the expected values are right|file-lines~Turn corrections into files~Corrected twice means a line in the instruction file, a rule or a skill" %}

After each change, review the diff with the [checklist](/modelling/structure-your-model#reviewing-ai-written-code).

## Best Practices as Rules, Hooks and Skills

A project that lasts rests on a few well-known practices. Your agent knows most of them in general. What it does not know is how you want them applied here, and what it must never do. This table maps each practice to the building block that holds it:

| Practice | Pointer | Where it goes |
|:--|:--|:--|
| **Folder structure** | Mirror the architecture: one folder per layer, a `tests` folder that follows the same layout | **Instruction file** (the layout) and a **rule** for model files |
| **Dependencies** | One manager, such as {% include tip.html t="uv" %}, with minimum versions in `pyproject.toml`; review every package it adds | **Rule** ("add packages with `uv add`") and a **hook** that blocks `pip install` |
| **Style and quality** | A formatter and linters such as {% include tip.html t="ruff" %} and {% include tip.html t="black" %}, also checked before every commit | **Hook** after every edit, plus pre-commit for what slips through |
| **Git workflow** | Short branches, small commits, a pull request for every change, never a direct push to the main branch | **Rule** for the workflow, a **hook** that blocks pushes to main and a **skill** that opens the pull request |
| **Secrets and ignored files** | Keys in environment variables, a `.gitignore` for `.env`, caches and virtual environments | **Hook** that blocks edits to `.env` and a rule that says where keys live |
| **Tests** | A test for every function, recorded results, run on every change | **Hook** that runs the tests of the touched module and a **skill** for adding a metric with its test |
| **Documentation** | Docstrings in one format, documentation built from them | **Rule** for the docstring format and a **skill** to update the docs |

A rule tells the agent what you want, a hook makes sure it happens, and a skill packages a task you repeat. If a practice must never be skipped, make it a hook. If it needs judgment, write a rule and review the result.

[Designing Financial Models](/modelling/designing-financial-models){: .btn .btn--info .btn--large .align-center}
{% include tips-script.html %}
