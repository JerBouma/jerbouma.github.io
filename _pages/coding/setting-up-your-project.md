---
title: Setting up your Project
seo_title: "Set Up Python for AI Agents: Rules, Hooks"
excerpt: "How to set up agentic development for a financial model in Python: instruction files, rules, skills, hooks and MCP servers, and how the practices of a lasting project become part of them."
description: "Set up a financial modeling project for AI agents with instruction files, rules, skills, hooks and MCP servers, and turn best practices into agent rules."
permalink: /modelling/setting-up-your-project
guide_published: 2023-11-30
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
redirect_from:
  - /modelling/working-with-ai
---

{% include tip.html t="skill" label="Skills" %} and other instructions only help when there is a project for them to sit in, so start from an empty one. It has the folders, the test setup and the agent's instructions already in place, which saves the agent from inventing its own layout on every task:

<a class="mf-host" href="/assets/files/financial-modelling-agent-kit.zip" download><i class="fas fa-download" aria-hidden="true"></i><span><strong>Download the empty project</strong>Folders, tests, instructions, rules, skills, hooks and MCP, ready for your model</span><em>Zip <i class="fas fa-download" aria-hidden="true"></i></em></a>

It is made of four parts:

{% include mf-cards.html cols="2" items="diagram-project~The model~One folder per topic, each with a controller, a model and a view, and sub-folders when a topic grows.|vial~The tests~The same folders again, so every part of the model has its test in the matching place. A run of the whole model and its speed are tested as well.|robot~The agent's instructions~What it reads before writing: an instruction file, rules, skills, hooks and the MCP connection.|shield-halved~The checks~What runs without you: the tests and checks on every change, and the model on a schedule." %}

Unzip it, run `git init`, `uv sync` and `uv run pytest`, and fill in the name of your model in `AGENTS.md`. The rest of this chapter goes through the parts.

Every setup needs something to run the code (Python, with [uv](https://docs.astral.sh/uv/){: target="_blank"} to manage the packages), something that remembers every change (a Git repository) and something that writes (Claude Code, Codex or GitHub Copilot). Whichever agent you choose, pick one that shows every change as a diff and asks before it runs commands. A good first task for the share-picking model is small: one function that ranks companies on return on equity, with a test on five made-up companies whose answers you worked out by hand. To follow what the agent writes, a few hours on the free Kaggle courses [Python](https://www.kaggle.com/learn/python){: target="_blank"} and [Pandas](https://www.kaggle.com/learn/pandas){: target="_blank"} is enough.

An agent needs to know the layout, the commands and the habits of your project without being told again in every prompt. Ask one to add a factor to the score without that, and it can easily put the data download inside the scoring function, because that is the shortest route to a number. Besides the folders, five building blocks stop it: an instruction file, rules, {% include tip.html t="skill" label="skills" %}, {% include tip.html t="hook" label="hooks" %} and {% include tip.html t="mcp" label="MCP" %} servers.

This is where they come in during a single task:

{% include mf-lanes.html %}

Let the agent explain its design choices in the pull request, and keep merging and releasing to yourself. The same discipline applies to the project around the code: a lock file for the packages, the same checks on your machine and on every pull request, and as few core dependencies as you can manage.

## Instruction Files

The instruction file is the README for your agent. Codex, GitHub Copilot and many other agents read `AGENTS.md`, an open convention, from the root of the repository, and Claude Code reads it too when the project has no `CLAUDE.md` of its own. Every line costs attention in every task, so it holds only what is always true:

```markdown
# Equity analysis model

Python 3.12, managed with uv. One folder per topic, each with one controller,
its model files (profitability_model.py, solvency_model.py) and helpers.py.
tests/ mirrors those folders.

## Commands
- Install: `uv sync`
- Test: `uv run pytest`
- Lint and format: `uv run ruff check --fix && uv run ruff format`

## Conventions
- Percentages are stored as fractions (0.05, not 5).
- A controller calls models and views, a view may call a model, a model calls neither.
- Every new function gets a test with expected values from a hand calculation.
- Never rewrite recorded test results to make a test pass.
- Add packages with `uv add`, never `pip install`, and say why a new package is needed.
- Work on a branch and open a pull request. Never push to main.
- Keys live in environment variables, never in files.
```

Each line is a decision the agent would otherwise guess. The commands let it check its own work, and the conventions carry the finance: if one function writes a 5% return as 5 and another as 0.05, nothing crashes and the backtest reports a number a hundred times too large.

Keep the file short, well under the 200 lines that [Claude Code advises](https://code.claude.com/docs/en/memory){: target="_blank"} as a ceiling. Add a line when the agent gets something wrong twice, and remove one that no longer matches how the team works, because a stale instruction does more harm than a missing one.

## Rules

A rule applies to part of the project. It loads only while the agent works on a matching file, so a rule for the model files costs nothing while the agent edits a chart and can be far more specific than the instruction file. In Claude Code, rules live in `.claude/rules/` with a `paths` list, and GitHub Copilot does the same in `.github/instructions/` with `applyTo`. This one is `.claude/rules/model-layer.md`:

```markdown
---
paths:
  - "**/*_model.py"
---
# Model files
- Functions take plain series or numbers, not a table with particular columns.
- Annualise daily returns with 252 trading days unless the function takes `periods`.
- Name the definition in the docstring, for example "trailing twelve months earnings".
```

This is where your domain knowledge goes. Without the last line, an agent asked for a return on equity uses whichever definition it saw most often, and the score moves because the definition moved. If a mistake only happens in one part of the project, write a rule for those files; if it happens everywhere, add a line to the instruction file.

## Skills

A rule says what is true, and a skill says how to do a job, step by step. The agent sees only its short description until a task matches, so describe what it does and when, in the words you would use to ask for it. In Claude Code a skill is a folder in `.claude/skills/`, and the skeleton has a fuller version of this one in `add-metric/SKILL.md`:

```markdown
---
name: add-metric
description: Adds a financial metric with its calculation, controller method and test. Use when the user asks for a new ratio or indicator.
---
1. Write the function in the topic's `_model.py` file with a docstring that states the formula.
2. Add a method to the controller that gets the inputs and calls it.
3. Add a test in `tests/` with expected values from a hand calculation.
4. Run `uv run pytest` and report a failure instead of editing the test.
```

Writing tests is such a job too. This skill keeps the agent from changing a recorded result to make a test pass:

```markdown
---
name: write-model-tests
description: Write or update tests for model functions. Use when adding tests,
  when a function has none, or when a test fails after a change.
---

1. Mirror the folders: `model/<topic>/x.py` is tested in `tests/<topic>/test_x.py`.
2. Use small inputs, with a zero or a missing value where it matters.
3. Work out one value by hand and assert it.
4. Record the full result with the `recorder` fixture.
5. When a recorded test fails, report the old and new value and why.
   Never rewrite a recording to make a test pass.
6. When the way the parts connect changes, update the integration test, and
   the end-to-end test in `tests/end_to_end/` when the output of a run changes.
7. When a function has to handle much more data, add a limit in
   `tests/performance/`. Never raise a limit to make a test pass.
8. Run the changed test file, then the whole suite.
```

Each step names a place and a check, so the agent cannot stop after writing the function. The step about a failing test matters most, because an agent told to make tests pass will edit the tests if that is the quickest way. Good candidates are the tasks you explain more than once. To write one, do the task with the agent, correct it until it is right and ask the agent to write down what it did.

## Hooks

The other blocks are advice. A hook is enforced:

{% include mf-split.html ltitle="Hook" lsub="The tool runs it, every time" licon="shield-halved" logic="Blocks pip install, so packages go through uv|Blocks edits to .env|Blocks pushes to the main branch|Formats and lints after every edit" rtitle="Instruction, rule or skill" rsub="The agent follows it most of the time" ricon="book" agent="Which definition of profitability to use|How quarterly and annual figures combine|How to add a factor to the score|When a new package is justified" %}

A hook is a command the tool runs by itself at a fixed moment, whether or not the agent remembers. It is also a script that runs with your permissions, so read every hook before you add it and keep each one small. In Claude Code, hooks are set in `.claude/settings.json`. This one runs a script before every shell command:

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

The script reads the command from standard input. Exit code 2 blocks it and sends the message back to the agent, which then tries `uv add` instead. It is `.claude/hooks/block-pip.sh`, it uses Python to read that input and it has to be executable (`chmod +x`):

```bash
#!/bin/bash
COMMAND=$(python3 -c 'import json, sys; print(json.load(sys.stdin)["tool_input"]["command"])') || exit 2
if echo "$COMMAND" | grep -qE '(^|[;&|[:space:]])pip3?[[:space:]]+install'; then
  echo "Blocked: use 'uv add <package>' instead of pip install." >&2
  exit 2
fi
exit 0
```

A check like this stops the obvious cases and is no security boundary. A `PostToolUse` hook works the same way and can format and lint each Python file after an edit, for which {% include tip.html t="ruff" %} does both. A hook that blocks too much pushes the agent into workarounds, so start with one practice you have seen broken.

## MCP Servers

An agent knows what its model was trained on, which is neither your data nor today's. An MCP server gives it a tool to call, so it gets the figure where it would otherwise recall it. The [Finance Toolkit MCP server](/projects/financetoolkit/mcp) gives an agent the same 1400+ calculations as the Python package.

Connecting one takes a single command in Claude Code, and `--scope project` shares it with everyone who clones the repository:

```bash
claude mcp add --transport http --scope project finance-toolkit https://financetoolkit.jeroenbouma.com/mcp
```

It ends up in `.mcp.json` at the root of the project, which you can also write by hand:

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

A server does not have to run on your machine, and you do not even need a project to use one. The Finance Toolkit is hosted and listed in Claude's connector directory, where connecting it is a click:

<a class="mf-host" href="https://claude.ai/directory/financetoolkit" target="_blank" rel="noopener"><i class="fas fa-plug" aria-hidden="true"></i><span><strong>Finance Toolkit on Claude</strong>1400+ financial metrics in an ordinary chat</span><em>Connect <i class="fas fa-arrow-up-right-from-square" aria-hidden="true"></i></em></a>

It is one of many. There are hosted servers for documents, databases, project tools and market data, and when the one you need does not exist you can turn your own Python package into a server, which is how the Finance Toolkit became one. An analyst who has never opened a terminal can then use the same tested calculations as the model does.

Keys never go in this file, because it is committed with the project. Where a server needs one, the tool asks you to sign in or reads it from an environment variable. Only connect servers you trust, and be careful with servers that can change data as well as read it, because an agent that can write to a data source can also write the wrong figure into it.

After each change, review the diff with the [checklist](/modelling/structure-your-model#reviewing-ai-written-code). The next chapter puts the project to work on [three agentic financial models](/modelling/agentic-financial-models).

{% include tips-script.html %}
