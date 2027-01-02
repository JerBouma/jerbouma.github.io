# Financial Model: Agent Instructions

<!--
Part of the Financial Model Starter by Jeroen Bouma: https://www.jeroenbouma.com/modelling/introduction.
Replace everything in <angle brackets> with the details of your own project, delete what does
not apply, and keep this file short: it is read at the start of every session.
-->

<Project name> is a Python model that <one sentence on what the model calculates, for whom>.

The people working on this model care most about three things: every number can be traced back
to a documented formula, the structure stays predictable, and no result changes without someone
noticing. Optimize for that over cleverness or brevity.

## Commands

- Install: `uv sync`
- Run the model on the sample: `uv run run.py`
- Run all tests: `uv run pytest`
- Run the performance tests only: `uv run pytest -m performance`
- Run one test file: `uv run pytest tests/<topic>/test_<topic>_model.py`
- Lint and format: `uv run ruff check --fix && uv run ruff format`
- Types: `uv run mypy`
- Vulnerable packages: `uv run pip-audit`

Run the tests and the linters before you consider a task done.

## Structure

`model/score/` is a working example of a topic: it ranks companies on return on equity and debt.
Copy it for a new one and delete it once the first real topic works.

The model follows a Model-View-Controller structure. Put code in the right layer:

- `model/<topic>/*_model.py`, one per subject: calculations only. Pure functions that take
  `pd.Series`, `pd.DataFrame` or floats and return the same. No data loading, no plotting,
  no printing, no knowledge of column names.
- `model/<topic>/<topic>_view.py`: plots and tables. Takes results, returns figures.
- `model/<topic>/<topic>_controller.py`: selects the right data, calls model
  functions and helpers, and returns the result. No calculations in the controller.
- `model/<topic>/statements.py`: collects the figures. The only file that knows the data provider.
- A topic that grows is split into sub-folders, each with its own controller, models and view.
- `model/model_controller.py` is the entry point that hands out the topics.
- `model/helpers.py`: shared utilities (growth, data reading, error handling). Reuse these
  instead of writing a new version.
- `tests/` mirrors `model/`, sub-folders included: one `test_<module>.py` for each model,
  controller and view. Saved input lives in `tests/datasets/`.
  Model and view tests are unit tests, controller tests are integration tests. `tests/end_to_end/`
  runs the whole model and `tests/performance/` checks how long it takes on a lot of data.

If you are unsure where something belongs, ask before writing it.

## Conventions

- Never take a formula or a figure from memory. Call a function in this project or in the
  Finance Toolkit (its MCP server is connected in `.mcp.json`), and say which one you used.
- PEP 8, enforced by the linters. Line length 100.
- Type hints on every function signature.
- Google-style docstrings. For a calculation, the docstring states the formula and, for
  non-standard definitions, the source.
- Descriptive names: `gross_margin`, not `gm`; `calculate_` or `get_` for functions.
- No magic numbers. A risk-free rate, tax rate or number of trading days is a parameter with a
  documented default or a named constant.
- Percentages are stored as fractions (0.25, not 25).
- <Add your own domain rules, e.g. "returns are simple returns unless stated", "annualize with
  252 trading days", "statements are in reported currency".>

## Financial choices

These change results. Never decide them silently; state the choice, and ask when it is not
obvious from this file or the existing code:

- Which definition of a metric is used (many ratios have several accepted definitions).
- Units, signs and conventions (fractions vs percentages, cost signs, simple vs log returns).
- Periods and alignment (annual vs quarterly, lags, annualization factor).
- How missing data is handled. Let `NaN` propagate; never fill or drop silently.
- Which data source is used.

## Tests

- Every new or changed function gets a test with small, hand-checkable inputs.
- Expected results are recorded with the `recorder` fixture in `tests/conftest.py`.
- When the output of a run changes, update the end-to-end test.
- Never raise the time limit of a performance test to make it pass.
- For a new calculation, verify at least one expected value by hand and show it in your summary.
- Never rerun tests with `--rewrite-expected` to make a failing test pass. Show the difference
  between the expected and the actual values and explain why the result changed instead.

## Skills

Step-by-step instructions for recurring tasks live in `.claude/skills/<name>/SKILL.md`. Your tool
may load them automatically; if it does not, read the matching file before starting the task:

- `add-metric`: adding a ratio, indicator or model.
- `write-model-tests`: writing or updating tests for model functions.
- `review-model-change`: reviewing a change before it is committed.
- `set-up-model-project`: setting up a new project with this structure.

## Working style

- Prefer small, focused changes. Ask for a plan to be approved before larger changes.
- Work on a branch; never commit directly to `main`.
- End every task with a short summary: what changed, which financial choices were made, and how
  the result was checked.
