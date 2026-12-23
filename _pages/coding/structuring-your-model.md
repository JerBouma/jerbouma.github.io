---
title: Structure your Model
seo_title: "Structure a Python Financial Model with MVC"
excerpt: "How to structure a financial model in Python so an AI agent can work in it: the model-view-controller pattern, how the layers link, which code and test conventions to give your agent and how to review what it writes."
description: "Structure a financial model in Python for AI agents with model, view and controller layers, tests on top and a review checklist for AI-written code."
permalink: /modelling/structure-your-model
redirect_from:
  - /modelling/build-your-model
  - /modelling/test-your-model
guide_published: 2023-11-30
classes: wide-sidebar
author_profile: false
sidebar:
    nav: "modelling"
---

A model is built in the order of the standard {% include tip.html t="crispdm" label="data project process" %}, from the business question to the deployment, and work flows back when an evaluation shows that the question was wrong or the data does not hold what the decision needs. This chapter is about the model step, where the agent writes most of its code.

## Separating Orchestration, Logic and Visualisation

An agent writes whatever the project allows, so the first decision is which code orchestrates, which calculates and which draws. I keep one folder per topic. A single controller orchestrates: it fetches the data and calls the others. The logic sits next to it in model files, named after what they cover: `profitability_model.py`, `solvency_model.py`. That is the {% include tip.html t="mvc" label="Model, View, Controller" %} pattern with one rule on top: higher files may call lower ones and never the other way round. The [Finance Toolkit](/projects/financetoolkit) is organised this way. A folder that grows is split by subtopic, each with its own controller, and collecting data gets its own files inside the topic, so a provider that renames a field never touches a ratio. Here is the share-picking model as one such folder, with three made-up companies. Follow the request through it:

{% include mf-mvc.html %}

A model runs as one flow, from settings to sources to calculation to output. Calculation functions know no files, column names or settings. The controller fetches the input, calls them and stores the result, and reading and writing sit behind a fixed interface, so a test can run on data held in memory. Settings are checked when they are loaded, and an unknown one is refused.

Every run records the code version, the input, the valuation date and a run id, and no run overwrites another. I calculate the base first and then variants with one change at a time, so a new weight in the score shows up as a variant next to the base. When an equity figure is missing the score stops and does not fill in a zero.

## Testing and Review

I use [pytest](https://docs.pytest.org){: target="_blank"}, set up the way the Finance Toolkit does it. The tests follow the same folders, with one test file for each model file and one for the controller:

{% include mf-files.html lines="0~tests/~~|1~conftest.py~Shared setup: no network, and the recorder|1~datasets/~Saved statements, a fixed input for the controller tests|1~score/~~|2~test_profitability_model.py~One per model file|2~test_score_controller.py~The whole flow on the saved statements|2~csv/~The recorded results, committed with the code" %}

Two things are set up once, in `conftest.py`. Every test runs offline, so a provider that is down or has restated a figure cannot change the outcome. And a `recorder` fixture writes a result to a CSV file and compares every later run with it:

```python
import socket

import pandas as pd
import pytest


def pytest_addoption(parser):
    parser.addoption("--rewrite-expected", action="store_true")


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def refuse(*args, **kwargs):
        raise RuntimeError("Tests run offline, on saved data")

    monkeypatch.setattr(socket.socket, "connect", refuse)


@pytest.fixture
def recorder(request):
    folder = request.path.parent / "csv" / request.path.stem
    path = folder / f"{request.node.name}.csv"

    def check(result):
        if request.config.getoption("--rewrite-expected"):
            folder.mkdir(parents=True, exist_ok=True)
            result.to_csv(path)

        recorded = pd.read_csv(path, index_col=0).squeeze("columns")
        pd.testing.assert_series_equal(result, recorded, check_names=False)

    return check
```

Each function then gets two kinds of test. A recorded one shows whether any number has changed. A second one, on a few numbers small enough to work out by hand, shows whether the number is right:

```python
import pandas as pd
import pytest

from score import profitability_model


def test_get_return_on_equity(recorder):
    # Has any number changed since it was recorded?
    recorder(
        profitability_model.get_return_on_equity(
            net_income=pd.Series({"A": 12, "B": 30, "C": 5}),
            opening_equity=pd.Series({"A": 80, "B": 90, "C": 100}),
            closing_equity=pd.Series({"A": 120, "B": 110, "C": 100}),
        )
    )


def test_return_on_equity_uses_average_equity():
    # Is it right? Worked out by hand: 12 / ((80 + 120) / 2)
    result = profitability_model.get_return_on_equity(12, 80, 120)

    assert result == pytest.approx(0.12)
```

The second one is what catches a wrong formula, because a recording only shows that the code agrees with itself. Check the value against a hand calculation, an annual report or a second library before you record it, and check that a new test fails without your change.

```bash
uv run pytest                                   # after every change
uv run pytest -n auto --timeout=60              # on every pull request (pytest-xdist, pytest-timeout)
uv run pytest -k return_on_equity --rewrite-expected   # only when that result is meant to change
```

After a rewrite, read the diff of the CSV files and make sure you can explain every changed line. A column that was filled and is now empty is a real warning. Never let an agent rewrite recorded results to make a test pass. The data provider gets its own live tests on a schedule, apart from these, so an outage there does not fail your change. When the agent runs the analysis itself you need an evaluation instead, covered in [Testing an Agent](/modelling/governance#testing-an-agent).

<span id="reviewing-ai-written-code"></span>Tests catch what you thought of in advance, and a review catches the rest. Take a company that earns 12 and whose equity grew from 80 to 120 over the year. Dividing by the closing equity gives a return of 10%, and dividing by the average of 100 gives 12%. Both versions run and both pass a test written from their own output, and only a reader who knows that income is earned over a year picks the second.

Ask six questions of every change:

{% include mf-rows.html tone="you" numbered="true" items="Formula~Which earnings does the P/E use, trailing or forward?|Units~Is it 0.05 or 5, and are returns simple or logarithmic?|Periods~252 or 365 days, and are annual and quarterly figures mixed?|Missing data~What happens with a missing quarter or a zero in the denominator?|Hidden numbers~Is a risk-free rate typed into a formula?|Fit~Does the code sit in the right layer, and did it reuse a helper?" %}

When you do not understand a choice, ask the agent to explain it before you accept it. A formatter, a linter and a type checker can enforce the style rules, so your review stays on the finance. The docstring is where most of the knowledge lives: what the number measures, the formula, what each term means, how to read it, where it breaks down and the source. A wrong argument should stop with a message that names the valid ones. [Setting up your Project](/modelling/setting-up-your-project#rules) shows where these conventions live.

{% include tips-script.html %}
