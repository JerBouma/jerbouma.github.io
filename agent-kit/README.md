# Financial Model Starter

A small, working financial model in Python to build your own on, together with an AI coding
agent. The calculations come from the [Finance Toolkit](https://www.jeroenbouma.com/projects/financetoolkit),
my open-source package with 1400+ financial metrics, and the structure is the one from my guide
[Financial Modelling with Python](https://www.jeroenbouma.com/modelling/introduction).

Made by [Jeroen Bouma](https://www.jeroenbouma.com).

## Run the example

The example is the share-picking model from the guide. It scores companies on how profitable they
are and takes something off for the debt they carry. Unzip the project into an empty folder,
[install uv](https://docs.astral.sh/uv/) and run:

```bash
git init
uv sync
uv run run.py
```

It starts with three made-up companies, so you don't need a key:

```
   Company     Return on equity  Debt to equity   Score
1  A                        12%             0.4     4.0
2  C                         5%             0.1     3.0
3  B                        30%             1.5     0.0
```

B earns the most and still ends last, because its debt takes all of it away.

## Three things to try

**1. Use real companies.** Copy `.env.example` to `.env`, fill in your key from
[FinancialModelingPrep](https://www.jeroenbouma.com/fmp) (affiliate link) and name the companies:

```bash
uv run --env-file .env run.py AAPL MSFT KO
```

**2. Ask your agent a question.** Open the folder in Claude Code, Codex or another agent. The
Finance Toolkit MCP server is connected in `.mcp.json`, so the agent can calculate instead of
guessing:

> Compare the return on equity of Apple, Microsoft and Coca-Cola over the last five years with the
> Finance Toolkit. Which of them owes it to debt?

**3. Let the agent change the model.** Ask for a small change whose answer you can check by hand:

> Add the operating margin to the score with a weight of 0.1. Use the function from the Finance
> Toolkit, write the tests and show me one score worked out by hand.

## Make it your own

1. Open `AGENTS.md` and replace every `<placeholder>` with the details of your project.
2. Copy `model/score/` and `tests/score/` for your own topic, and delete the example once yours works.
3. Run `uv run pytest`. The tests need no connection.

Adding it to an existing project instead? Copy the hidden folders and `AGENTS.md`, and merge
files that already exist.

## What is in it

| File | What it does |
|:--|:--|
| `model/score/` | The example: a controller, three calculations, a view and the file that collects the statements |
| `tests/` | The same folders again, plus an end-to-end and a performance test |
| `run.py` | Runs the model and saves the ranking in `results/` |
| `AGENTS.md` | All instructions for the agent. The files for Claude Code, Gemini, GitHub Copilot and Cursor point to it, so there is one set of rules |
| `.claude/skills/` | Steps for recurring jobs: add a metric, write tests, review a change and set up a project |
| `.claude/rules/`, `.claude/hooks/` | Rules for the calculation files, and hooks that block `pip install` and format every edit |
| `.mcp.json` | The connection to the Finance Toolkit MCP server |
| `.github/workflows/` | Checks every pull request, and runs the model on a schedule |

## Learn more

- [The guide](https://www.jeroenbouma.com/modelling/introduction) explains why the project looks like this
- [Finance Toolkit documentation](https://www.jeroenbouma.com/projects/financetoolkit/docs), with the formula of every metric
- [Finance Toolkit MCP server](https://www.jeroenbouma.com/projects/financetoolkit/mcp), for the same calculations in a chat

MIT licensed, so you can use, adapt and share it. The figures are examples and not investment advice.
