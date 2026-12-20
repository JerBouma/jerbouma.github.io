---
title: Setting up your Project
seo_title: "Set Up Python for AI Agents: Rules, Skills, Hooks | Modelling"
excerpt: "How to set up agentic development for a financial model in Python: instruction files, rules, skills, hooks and MCP servers, and how the practices of a lasting project become part of them."
description: "Set up Python financial modelling for AI agents: write an AGENTS.md instruction file, add rules, skills, hooks and MCP servers, and turn practices for dependencies, linting, tests and Git into agent rules."
permalink: /modelling/setting-up-your-project
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
redirect_from:
  - /modelling/working-with-ai
---

The structure chapter settled which folders hold the models, the controllers and the views. Before an agent can work in that layout, it needs to know the layout, the commands and the habits of the project, and it needs them without being told again in every prompt. Take the equity fund from the introduction, a EUR 2 billion portfolio that tilts toward quality. Its repository has a `models` folder with the scoring functions, a `controllers` folder that fetches the statements and a `views` folder for the charts. An agent asked to add one more factor will happily put the data download inside the scoring function, because that is the shortest route to a number. Five building blocks stop that from happening: an instruction file, rules, {% include tip.html t="skill" label="skills" %}, {% include tip.html t="hook" label="hooks" %} and {% include tip.html t="mcp" label="MCP" %} servers. This page shows what each one looks like, where it goes and what goes wrong without it.

## The Building Blocks

Each building block is read at a different moment, and that decides what belongs in it. The instruction file is read at the start of every session. A rule loads only when the agent touches a file it matches, a skill loads when a task fits its description, and an MCP server is called when the agent needs data or a tool it does not have. Hooks work differently: nothing reads them, because the tool runs them itself at a fixed moment, such as before a shell command or after an edit, whether or not the agent remembers the practice.

These building blocks are not tied to one tool. Most agents, such as Claude Code, Codex and GitHub Copilot, offer the same ideas under their own names, and you can use whichever you prefer. The examples use Claude Code's file formats for rules, skills and hooks, so check your tool's documentation for its equivalent. In a project they come down to a few files, laid out like this:

```text
my-model/
├── AGENTS.md                     instruction file, read by most agents
├── .mcp.json                     MCP servers shared by the project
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

The instruction file is the README for your agent. Most agents, including Claude Code, Codex and GitHub Copilot, read `AGENTS.md`, an open convention, from the root of the repository, and many can draft a first version for you. It is the one file the agent reads at the start of every session, so every line in it costs attention in every task. That makes it the place for what is always true: the layout of the project, the commands to install, test and lint, and the conventions each change must follow. Long background on finance, or the steps for one kind of task, belong in rules and skills. A short one for a financial model, in `AGENTS.md`:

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
- Add packages with `uv add`, never `pip install`, and say why a new package is needed.
- Work on a branch and open a pull request. Never push to main.
- Keys live in environment variables, never in files.
```

Read the file as a list of decisions the agent would otherwise have to guess. The layout line tells it where a new function belongs. The commands let it run the tests itself, so it checks its own work instead of reporting that the work probably runs. The conventions carry the finance choices. Storing percentages as fractions is a good example: if the agent writes a 5% return as 5 in one function and 0.05 in another, nothing crashes, and the backtest quietly reports a number that is a hundred times too large. The practices of a lasting project start here as well: one dependency manager, a pull request for every change, keys in the environment and a `tests` folder that mirrors the layout.

Keep the file to a page and write short statements instead of essays. Treat it as a living file. When the agent gets something wrong twice, add the missing line, and when a line no longer matches how the team works, remove it, because a stale instruction does more harm than a missing one. When the file keeps growing, move the specifics into rules.

## Rules

A rule applies to part of the project, which lets the instruction file stay short. In Claude Code, rules live in `.claude/rules/`, and a `paths` list limits each one to matching files. GitHub Copilot uses `.github/instructions/` with an `applyTo` pattern for the same idea. The difference lies in when the file is read. A rule loads only while the agent works on a matching file, so a rule for the model layer costs nothing while the agent edits a chart, and it can be far more specific than the instruction file could be. For the quality fund, the rules that matter most describe the definition of profitability and balance sheet strength the score uses, how quarterly and annual statements combine, and which data sources are allowed. Write a rule the way you would brief a colleague who is about to touch those files. A rule for the model layer, in `.claude/rules/model-layer.md`:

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

This is where your domain knowledge goes. Without the last line, an agent asked for a return on equity will use whichever definition it saw most often, and the score will move because the definition moved, not because the company did. A useful test is where the mistake happens. If it only happens in one part of the project, write a rule for those files. If it happens everywhere, it is a line in the instruction file.

## Skills

A skill is a recurring task written down once. The agent sees only its short description until a task matches, and then it loads the steps, so you can keep many detailed skills without cluttering every session. A rule says what is true, while a skill says how to do a job, step by step. The description does most of the work, because it is the only part the agent reads until a task matches. It should say what the skill does and when to use it, in the words you would use when asking for the task. In Claude Code a project skill is a folder in `.claude/skills/`, and it can hold a template or a script next to its instructions. Adding a factor to the quality score is a good candidate, because it touches the model, the controller and the tests in a fixed order. The skill for that, in `.claude/skills/add-metric/SKILL.md`:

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

Each step names a place in the layout and a check, so the agent cannot finish after writing the function and stop there. The last step matters most. An agent told to make tests pass will edit the tests if that is the quickest way, so the skill tells it to report the failure instead. Good candidates are the tasks you explain more than once: adding a data source, updating the model after a dependency changes, preparing a release, opening a pull request and updating the documentation after a change. The easiest way to write one is to do the task with the agent once, correct the result until it is right, and then ask the agent to write down what it did.

## Hooks

Instructions, rules and skills are guidance, and the agent follows them most of the time. A hook is a command the tool runs by itself at a fixed moment, so it happens whether or not the agent remembers. That makes hooks the place for what must never go wrong: blocking a command, protecting a file, running the formatter. For the quality fund that means blocking `pip install`, so every package goes through uv and into the lock file, blocking edits to `.env` and blocking pushes to the main branch, and running {% include tip.html t="ruff" %} and {% include tip.html t="black" %} after every edit. If a practice must never be skipped, make it a hook. If it needs judgement, write a rule and review the result. Hooks are also the most powerful building block, because a hook is a script that runs with your permissions. Read every hook before you add it and keep each one small. In Claude Code, hooks are set in `.claude/settings.json`. This one runs a script before every shell command:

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

A `PostToolUse` hook works the same way and can format and lint every Python file right after an edit, so your review stays on whether the finance is right. Use hooks sparingly. A hook that blocks too much pushes the agent into workarounds, and a slow one runs on every action, so start with one practice you have actually seen broken.

## MCP Servers

An agent knows what its model was trained on, which is neither your data nor today's. {% include tip.html t="mcp" label="MCP servers" %} give it a tool for that. Instead of recalling a price or doing the arithmetic from memory, the agent calls a function and gets the number back. This is the logic side of the split from the first chapter, in a form the agent can use. For the quality fund it means checking a score against the figures a company reported, not against what the agent remembers of them. The [Finance Toolkit MCP server](/projects/financetoolkit/mcp) gives an agent the same 1400+ calculations as the Python package, so it can check a ratio against the reported figure or run an analysis of its own.

The servers a project shares are listed in a file at the root of the repository, so everyone who clones it gets the same connections. In `.mcp.json`:

```json
{
  "mcpServers": {
    "finance-toolkit": {
      "type": "http",
      "url": "https://financetoolkit.jeroenbouma.com/mcp"
    }
  }
}
```

Keys never go in this file, because it is committed with the project. Where a server needs one, the tool asks you to sign in or reads it from an environment variable. Only connect servers you trust, and be careful with servers that can change data as well as read it, because an agent that can write to a data source can also write the wrong figure into it.

## A Workflow that Keeps You in Control

With these files in place, a small change goes straight to the agent and a larger one gets a plan first:

<div class="mf-arch"><svg viewBox="0 0 770 330" role="img" aria-label="The change loop: small tasks go straight to the change, larger ones get a plan and an approval first" xmlns="http://www.w3.org/2000/svg"><defs><marker id="mfah-11-agent" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9 z" fill="#f97316"/></marker><marker id="mfah-11-test" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9 z" fill="#fb7185"/></marker><marker id="mfah-11-logic" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9 z" fill="#0ea5e9"/></marker><marker id="mfah-11-you" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9 z" fill="#22c55e"/></marker><linearGradient id="mfsh-11" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".13"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><linearGradient id="mfg-11-0" gradientUnits="userSpaceOnUse" x1="169.0" y1="50.0" x2="601.0" y2="50.0"><stop offset="0" stop-color="#22c55e"/><stop offset="1" stop-color="#f97316"/></linearGradient><linearGradient id="mfg-11-1" gradientUnits="userSpaceOnUse" x1="169.0" y1="86.3" x2="221.0" y2="113.7"><stop offset="0" stop-color="#22c55e"/><stop offset="1" stop-color="#f97316"/></linearGradient><linearGradient id="mfg-11-2" gradientUnits="userSpaceOnUse" x1="359.0" y1="150.0" x2="411.0" y2="150.0"><stop offset="0" stop-color="#f97316"/><stop offset="1" stop-color="#22c55e"/></linearGradient><linearGradient id="mfg-11-3" gradientUnits="userSpaceOnUse" x1="549.0" y1="113.7" x2="601.0" y2="86.3"><stop offset="0" stop-color="#22c55e"/><stop offset="1" stop-color="#f97316"/></linearGradient><linearGradient id="mfg-11-4" gradientUnits="userSpaceOnUse" x1="670.0" y1="102.0" x2="670.0" y2="218.0"><stop offset="0" stop-color="#f97316"/><stop offset="1" stop-color="#0ea5e9"/></linearGradient><linearGradient id="mfg-11-5" gradientUnits="userSpaceOnUse" x1="601.0" y1="270.0" x2="549.0" y2="270.0"><stop offset="0" stop-color="#0ea5e9"/><stop offset="1" stop-color="#fb7185"/></linearGradient><linearGradient id="mfg-11-6" gradientUnits="userSpaceOnUse" x1="411.0" y1="270.0" x2="359.0" y2="270.0"><stop offset="0" stop-color="#fb7185"/><stop offset="1" stop-color="#22c55e"/></linearGradient></defs><path class="mf-arch__base" d="M169.0 50.0 L601.0 50.0" stroke="url(#mfg-11-0)"/><path class="mf-arch__flow" d="M169.0 50.0 L601.0 50.0" stroke="url(#mfg-11-0)" marker-end="url(#mfah-11-agent)"/><path class="mf-arch__base" d="M169.0 86.3 Q185.0 119.0 221.0 113.7" stroke="url(#mfg-11-1)"/><path class="mf-arch__flow" d="M169.0 86.3 Q185.0 119.0 221.0 113.7" stroke="url(#mfg-11-1)" marker-end="url(#mfah-11-agent)"/><path class="mf-arch__base" d="M359.0 150.0 L411.0 150.0" stroke="url(#mfg-11-2)"/><path class="mf-arch__flow" d="M359.0 150.0 L411.0 150.0" stroke="url(#mfg-11-2)" marker-end="url(#mfah-11-you)"/><path class="mf-arch__base" d="M549.0 113.7 Q585.0 119.0 601.0 86.3" stroke="url(#mfg-11-3)"/><path class="mf-arch__flow" d="M549.0 113.7 Q585.0 119.0 601.0 86.3" stroke="url(#mfg-11-3)" marker-end="url(#mfah-11-agent)"/><path class="mf-arch__base" d="M670.0 102.0 L670.0 218.0" stroke="url(#mfg-11-4)"/><path class="mf-arch__flow" d="M670.0 102.0 L670.0 218.0" stroke="url(#mfg-11-4)" marker-end="url(#mfah-11-logic)"/><path class="mf-arch__base" d="M601.0 270.0 L549.0 270.0" stroke="url(#mfg-11-5)"/><path class="mf-arch__flow" d="M601.0 270.0 L549.0 270.0" stroke="url(#mfg-11-5)" marker-end="url(#mfah-11-test)"/><path class="mf-arch__base" d="M411.0 270.0 L359.0 270.0" stroke="url(#mfg-11-6)"/><path class="mf-arch__flow" d="M411.0 270.0 L359.0 270.0" stroke="url(#mfg-11-6)" marker-end="url(#mfah-11-you)"/><g class="mf-arch__node mf-t-you"><rect class="mf-arch__card" x="35.0" y="2.0" width="130" height="96" rx="14"/><rect x="35.0" y="2.0" width="130" height="96" rx="14" fill="url(#mfsh-11)"/><circle class="mf-arch__badge" cx="100.0" cy="23.0" r="13.5"/><text class="mf-arch__icon" x="100.0" y="28.0" text-anchor="middle"></text><text class="mf-arch__name" x="100.0" y="58.0" text-anchor="middle">Task</text><text class="mf-arch__sub" x="100.0" y="72.0" text-anchor="middle">You describe</text><text class="mf-arch__sub" x="100.0" y="84.0" text-anchor="middle">one change</text></g><g class="mf-arch__node mf-t-agent"><rect class="mf-arch__card" x="605.0" y="2.0" width="130" height="96" rx="14"/><rect x="605.0" y="2.0" width="130" height="96" rx="14" fill="url(#mfsh-11)"/><circle class="mf-arch__badge" cx="670.0" cy="23.0" r="13.5"/><text class="mf-arch__icon" x="670.0" y="28.0" text-anchor="middle"></text><text class="mf-arch__name" x="670.0" y="58.0" text-anchor="middle">Change</text><text class="mf-arch__sub" x="670.0" y="72.0" text-anchor="middle">The agent</text><text class="mf-arch__sub" x="670.0" y="84.0" text-anchor="middle">edits files</text></g><g class="mf-arch__node mf-t-agent mf-arch__node--opt"><rect class="mf-arch__card" x="225.0" y="102.0" width="130" height="96" rx="14"/><rect x="225.0" y="102.0" width="130" height="96" rx="14" fill="url(#mfsh-11)"/><circle class="mf-arch__badge" cx="290.0" cy="123.0" r="13.5"/><text class="mf-arch__icon" x="290.0" y="128.0" text-anchor="middle"></text><text class="mf-arch__name" x="290.0" y="158.0" text-anchor="middle">Plan</text><text class="mf-arch__sub" x="290.0" y="172.0" text-anchor="middle">The agent</text><text class="mf-arch__sub" x="290.0" y="184.0" text-anchor="middle">proposes steps</text></g><g class="mf-arch__node mf-t-you mf-arch__node--opt"><rect class="mf-arch__card" x="415.0" y="102.0" width="130" height="96" rx="14"/><rect x="415.0" y="102.0" width="130" height="96" rx="14" fill="url(#mfsh-11)"/><circle class="mf-arch__badge" cx="480.0" cy="123.0" r="13.5"/><text class="mf-arch__icon" x="480.0" y="128.0" text-anchor="middle"></text><text class="mf-arch__name" x="480.0" y="158.0" text-anchor="middle">Approve</text><text class="mf-arch__sub" x="480.0" y="172.0" text-anchor="middle">You read</text><text class="mf-arch__sub" x="480.0" y="184.0" text-anchor="middle">the plan</text></g><g class="mf-arch__node mf-t-logic"><rect class="mf-arch__card" x="605.0" y="222.0" width="130" height="96" rx="14"/><rect x="605.0" y="222.0" width="130" height="96" rx="14" fill="url(#mfsh-11)"/><circle class="mf-arch__badge" cx="670.0" cy="243.0" r="13.5"/><text class="mf-arch__icon" x="670.0" y="248.0" text-anchor="middle"></text><text class="mf-arch__name" x="670.0" y="278.0" text-anchor="middle">Hooks</text><text class="mf-arch__sub" x="670.0" y="292.0" text-anchor="middle">Format and lint</text><text class="mf-arch__sub" x="670.0" y="304.0" text-anchor="middle">every file</text></g><g class="mf-arch__node mf-t-test"><rect class="mf-arch__card" x="415.0" y="222.0" width="130" height="96" rx="14"/><rect x="415.0" y="222.0" width="130" height="96" rx="14" fill="url(#mfsh-11)"/><circle class="mf-arch__badge" cx="480.0" cy="243.0" r="13.5"/><text class="mf-arch__icon" x="480.0" y="248.0" text-anchor="middle"></text><text class="mf-arch__name" x="480.0" y="278.0" text-anchor="middle">Tests</text><text class="mf-arch__sub" x="480.0" y="292.0" text-anchor="middle">Recorded results</text><text class="mf-arch__sub" x="480.0" y="304.0" text-anchor="middle">flag changes</text></g><g class="mf-arch__node mf-t-you"><rect class="mf-arch__card" x="225.0" y="222.0" width="130" height="96" rx="14"/><rect x="225.0" y="222.0" width="130" height="96" rx="14" fill="url(#mfsh-11)"/><circle class="mf-arch__badge" cx="290.0" cy="243.0" r="13.5"/><text class="mf-arch__icon" x="290.0" y="248.0" text-anchor="middle"></text><text class="mf-arch__name" x="290.0" y="278.0" text-anchor="middle">Review</text><text class="mf-arch__sub" x="290.0" y="292.0" text-anchor="middle">You read</text><text class="mf-arch__sub" x="290.0" y="304.0" text-anchor="middle">the diff</text></g><g class="mf-arch__lab"><rect x="314.0" y="38.0" width="142.0" height="24" rx="12"/><text x="332.0" y="54.0">Small, isolated task</text></g><g class="mf-arch__lab"><rect x="139.3" y="97.5" width="101.4" height="24" rx="12"/><text x="157.3" y="113.5">Larger change</text></g></svg></div>

Four habits make the biggest difference. Keep tasks small: asking for the operating margin is something the agent can finish and you can review, while asking for the whole profitability module hides its mistakes in a large diff. Plan the larger changes, meaning anything that touches several files or introduces a new definition, and check the plan before any code is written. Read the test result with some suspicion, because a passing test only means something if its expected values were worked out by hand and not copied from the output. And turn corrections into files. When you correct the same thing twice, it belongs in the instruction file, a rule or a skill, not in the next prompt.

After each change, review the diff with the [checklist](/modelling/structure-your-model#reviewing-ai-written-code). The next page takes the same project into the models themselves, with the questions each asset class asks and how tested code answers them.

[Designing Financial Models](/modelling/designing-financial-models){: .btn .btn--info .btn--large .align-center}
{% include tips-script.html %}
