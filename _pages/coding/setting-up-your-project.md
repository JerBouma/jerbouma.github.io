---
title: Setting up your Project
seo_title: "Set Up Python for AI Agents: Rules, Hooks"
excerpt: "How to set up a financial model in Python so the AI agent calculates and collects data with code: tools and MCP servers, instruction files, rules, skills and hooks."
description: "Set up a financial modeling project where the AI agent calculates with code: Python tools and MCP servers, instruction files, rules, skills and hooks."
permalink: /modelling/setting-up-your-project
guide_published: 2023-11-30
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
redirect_from:
  - /modelling/working-with-ai
---

A language model recalls formulas and figures from memory, and the answer can differ from one try to the next. That is why [Getting Started](/modelling/getting-started#ai-or-logic) separates the agent from the logic. In your project you give the agent that logic as tools. It then works out a formula with a function and collects the data with code, and it explains what comes back.

I made a starter project, so that the agent does not have to come up with its own layout for every task. It runs right after you unzip it, on the three made-up companies from the previous chapter, and with a key you can use it on real ones. The ratios come from the Finance Toolkit, and its MCP server is already connected:

<a class="mf-host" href="/assets/files/financial-model-starter.zip" download><i class="fas fa-download" aria-hidden="true"></i><span><strong>Financial Model Starter</strong>The share-picking model as a working example, with the Finance Toolkit built in</span><em>Zip <i class="fas fa-download" aria-hidden="true"></i></em></a>

It is made of four parts:

{% include mf-cards.html cols="2" items="calculator~The formulas~Each topic has its own folder with the calculations as Python functions. The tests sit in the same folders again, so every formula gets checked.|database~The figures~The controllers collect the data in code. The Finance Toolkit server is connected too, so the agent can look up a ratio while it works.|robot~The agent's instructions~An instruction file, rules and skills tell the agent which tools there are and how you want them used.|shield-halved~The checks~Hooks and tests run on every change without you, and the model itself runs on a schedule." %}

The README in the download shows how to run it and gives two questions to try with your agent. You also need a coding agent, such as Claude Code, Codex or GitHub Copilot. Pick one that shows you every change and asks before it runs a command, and start with a small task whose answer you can check by hand.

Without tools an agent will often rely on its memory. If you ask it to add debt to equity to the score of the {% include tip.html t="sharemodel" label="share-picking model" %}, it can write down the formula it remembers, with a definition your fund does not use. Connecting a tool does not fully solve this, because the agent can still answer without calling it. The project therefore has four other building blocks: an instruction file and rules that say what to use, {% include tip.html t="skill" label="skills" %} for the steps of a job and {% include tip.html t="hook" label="hooks" %} for what always has to happen.

This is where they come in during a single task:

{% include mf-lanes.html %}

Let the agent explain its design choices in the pull request, but do the merging and releasing yourself. Next to that, use a lock file for the packages, run the same checks on your machine and on every pull request, and keep the number of core dependencies low.

## Tools and MCP Servers

The language model behind an agent was trained on older data, so it does not know your own figures or those of today. With a tool it can look them up or calculate them. The {% include tip.html t="finance-toolkit" %} is such a set of tools, with 1400+ calculations and the data collection behind them, and both your model and the agent can use it directly:

{% include mf-cards.html cols="3" items="calculator~In the model~The code imports the Python package and calls the calculations itself. It runs on a schedule, without an agent or a chat window.|code~While the agent builds~The coding agent in your project calls the same calculations through an MCP server, for example to compare the outcome of your function with another source.|robot~An agent inside the model~Some models have an agent as one of their steps, for example to explain why a score moved. It connects to the same server and gets its figures there." %}

In the {% include tip.html t="sharemodel" label="share-picking model" %}, the controller passes on which companies and years it needs. The Finance Toolkit collects the financial statements and returns the return on equity and the debt to equity of each company, year by year. The model only has to combine the two into a score. You do not have to copy any figure by hand, and when new statements come out you run the same steps again.

For the agent, the same calculations sit behind the [Finance Toolkit MCP server](/projects/financetoolkit/mcp). The starter project has the connection in `.mcp.json`. In a project of your own it takes a single command in Claude Code, and `--scope project` shares it with everyone who clones the repository:

```bash
claude mcp add --transport http --scope project finance-toolkit https://financetoolkit.jeroenbouma.com/mcp
```

There are also servers for documents, databases, project tools and market data. If the one you need does not exist, you can turn your own Python package into a server, which is what I did with the Finance Toolkit. Colleagues who never use a terminal can then do the same calculations from a chat. It is also a quick way to try a question before you build it into the model:

<a class="mf-host" href="https://claude.ai/directory/financetoolkit" target="_blank" rel="noopener"><i class="fas fa-plug" aria-hidden="true"></i><span><strong>Finance Toolkit on Claude</strong>The same calculations in a chat, to try a question first</span><em>Connect <i class="fas fa-arrow-up-right-from-square" aria-hidden="true"></i></em></a>

Keys never go in the code or in `.mcp.json`, because both are committed with the project. Where a server needs one, the tool asks you to sign in or reads it from an environment variable. Only connect servers you trust, and be careful with servers that can change data as well as read it, because an agent that can write to a data source can also write the wrong figure into it.

## Instruction Files

The instruction file explains your project to the agent, much like a README does for a colleague. Codex, GitHub Copilot and many other agents read `AGENTS.md`, an open convention, from the root of the repository, and Claude Code reads it too when the project has no `CLAUDE.md` of its own. The agent reads the whole file for every task, so only put in what always applies:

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
- Never take a formula or a figure from memory. Call a function in this project
  or in the Finance Toolkit, and say which one you used.
- Percentages are stored as fractions (0.05, not 5).
- A controller calls models and views, a view may call a model, a model calls neither.
- Every new function gets a test with expected values from a hand calculation.
- Never rewrite recorded test results to make a test pass.
- Add packages with `uv add`, never `pip install`, and say why a new package is needed.
- Work on a branch and open a pull request. Never push to main.
- Keys live in environment variables, never in files.
```

Without these lines the agent would have to guess. The first convention tells it to use the tools, and with the commands it can check its own work. The one about percentages prevents a mistake that is easy to miss. If one function writes a 5% return as 5 and another as 0.05, nothing crashes, but the backtest reports a number that is a hundred times too large.

Keep the file short, well under the 200 lines that [Claude Code advises](https://code.claude.com/docs/en/memory){: target="_blank"} as a ceiling. Add a line when the agent gets something wrong twice, and remove one that no longer matches how the team works, because the agent will keep following an outdated instruction.

## Rules

A rule applies to part of the project. It is only loaded when the agent works on a matching file, so it can be far more specific than the instruction file. In Claude Code, rules live in `.claude/rules/` with a `paths` list, and GitHub Copilot does the same in `.github/instructions/` with `applyTo`. This one is `.claude/rules/model-layer.md`:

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

Rules are a good place for what you know about finance. Without the last line, an agent that has to add a return on equity uses the definition it has seen most often, and your score changes because of that. If a mistake only happens in one part of the project, write a rule for those files. If it happens everywhere, add a line to the instruction file.

## Skills

A skill describes how to do a job, step by step. The agent sees only its short description until a task matches, so describe what it does and when, in the words you would use to ask for it. In Claude Code a skill is a folder in `.claude/skills/`, and the starter project has a fuller version of this one in `add-metric/SKILL.md`:

```markdown
---
name: add-metric
description: Adds a financial metric with its calculation, controller method and test. Use when the user asks for a new ratio or indicator.
---
1. Look for an existing function first, in this project and in the Finance Toolkit.
2. If there is none, write it in the topic's `_model.py` file with a docstring that states
   the formula and its source.
3. Add a method to the controller that gets the inputs and calls it.
4. Add a test in `tests/` with expected values from a hand calculation.
5. Run `uv run pytest` and report a failure instead of editing the test.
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

The steps make sure that the agent does not stop after writing the function. I find the one about a failing test the most important, because an agent that has to make the tests pass may well change the tests if that is the quickest way. Skills are most useful for tasks you have to explain more than once. To write one, do the task with the agent, correct it until it is right and ask the agent to write down what it did.

## Hooks

The agent can still ignore an instruction, a rule or a skill, but a hook always runs:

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

This stops the obvious cases, but do not rely on it for security. A `PostToolUse` hook works the same way and can format and lint each Python file after an edit, for which {% include tip.html t="ruff" %} does both. If your hooks block too much the agent will look for ways around them, so start with one thing that went wrong before.

After each change, review the diff with the [checklist](/modelling/structure-your-model#reviewing-ai-written-code). The next chapter puts the project to work on [three agentic financial models](/modelling/agentic-financial-models).

{% include tips-script.html %}
