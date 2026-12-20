---
title: Structure your Model
seo_title: "Structure a Financial Model in Python with AI Agents | Modelling"
excerpt: "How to structure a financial model in Python so an AI agent can work in it: the model-view-controller pattern, how the layers link, which code and test conventions to give your agent and how to review what it writes."
description: "Structure a Python financial model for AI agents: a short model-view-controller pattern, how the layers link, coding and testing conventions for agents and a review checklist for AI-written code."
permalink: /modelling/structure-your-model
redirect_from:
  - /modelling/build-your-model
  - /modelling/test-your-model
classes: wide-sidebar
author_profile: false
sidebar:
    nav: "modelling"
---

## The Build Lifecycle

A model is built in the order of the standard {% include tip.html t="crispdm" label="data project process" %}, and the chapters from here follow that order. It runs from the business question through the data and the model itself to the evaluation and the deployment. The arrows point back as well. An evaluation often shows that the question was wrong, or that the data does not hold what the decision needs, and then you return to the step where the problem started. This chapter and the next one cover the model step, which is where the agent writes most of its code.

## Deciding on the Architecture

An agent writes whatever the project allows, so the first decision is the frame its code has to fit in, and that comes before any code exists. I use the {% include tip.html t="mvc" label="Model, View, Controller" %}, or MVC, pattern for this. The model holds the calculations, the view presents results as charts or tables, and the controller decides what happens: it selects the data, passes it to the model and hands the result on.

Take a user who asks for the gross margin of a company. The controller picks the revenue and the cost of revenue for that company and period, and calls the profitability model with those numbers. The model divides one by the other and returns a single number, without knowing where the numbers came from. The view could then draw the gross margin over the last eight quarters, or the controller could return the number as it is, which is enough for a simple question.

Because the calculation knows nothing about data or charts, you can test it on its own, reuse it, and change a plot without touching a formula. The same split tells you where to look when a result is wrong. A wrong gross margin points to the model, while wrong revenue points to the controller or to the data behind it. The view is optional, and I would leave it out whenever a table says the same thing.

## The Layers

A real project adds a place for collecting data, and a few shared helpers, to the same frame. Here is the layout I would give an agent for a quality tilt, the same equity fund as in the business case. The folder names are rules in themselves, so the agent can tell from a name where a new file belongs:

```text
quality-tilt/
├── AGENTS.md                  Layout, commands and conventions, read every session
├── pyproject.toml             Python version, dependencies, linter and test settings
├── .claude/
│   └── rules/
│       └── model-layer.md     Extra rules for models/, loaded only for those files
├── data/
│   ├── statements.py          Collects and cleans income and balance sheet items
│   └── prices.py              Collects and cleans share prices and benchmark returns
├── models/
│   ├── profitability.py       Gross margin, return on equity and the other profit measures
│   ├── balance_sheet.py       Debt to equity, current ratio and the other solidity measures
│   └── quality_score.py       Ranks the shares on the two scores
├── controllers/
│   ├── tilt.py                Builds the portfolio from the scores and the fund's rules
│   └── backtest.py            Runs the tilt over history and measures the excess return
├── views/
│   └── charts.py              Plots the backtest and the net gain
└── tests/
    ├── test_profitability.py  Mirrors models/, expected values from a hand calculation
    ├── test_balance_sheet.py
    ├── test_quality_score.py
    └── test_backtest.py
```

The data folder sits apart because collecting data changes for reasons the models never see. A provider renames a field, a ticker is delisted, or a price series gets a gap, and none of that should touch a ratio. The Finance Toolkit keeps its data collection in separate files in the same way, so a change in how prices are collected never reaches the calculations. The two controllers exist because the tilt and the backtest ask different questions of the same scores. The tilt picks shares for today, and the backtest replays the same rule over history. Both use the same models, which is the point of the split.

Follow one change through the project to see why each file sits where it does. Say the fund wants return on equity added to the quality score. The agent starts from `AGENTS.md`, which says where calculations go, and adds the measure to `models/profitability.py`, with a docstring that gives the formula and the units. The inputs are already collected in `data/statements.py`, so the data layer stays untouched. The new test goes into `tests/test_profitability.py`, with a value worked out by hand. `models/quality_score.py` gets the new weight, and the controllers need no edits, because they only pass the scores along. Once the change is in, the backtest runs again, and the new number is the one the business case has to be updated with. One change touches four files, and each of them has only one reason to change.

## Testing on Top of the Frame

The frame makes testing cheap, because each layer can be tested in its own way. A model takes numbers in and returns a number, so you check it against a value you worked out independently. A controller gets a small set of data, and the test checks that the right model is called with it, which is easy to do with a stand-in for the model. A view is looked at rather than tested line by line, and you can leave it out when a table is enough.

Have the agent write the tests alongside every function it adds, and put that rule in your instruction file. Two things stay with you. The expected values must come from somewhere independent, such as a hand calculation, an annual report or a textbook example. A test that records whatever the function returns only shows that the code agrees with itself. Also, never let an agent rewrite recorded results to make a test pass, because a failing test is the information you need.

When an agent runs the analysis itself, you cannot test it like a function. That calls for an evaluation, covered in [Testing an Agent](/modelling/governance#testing-an-agent).

## Reviewing AI-Written Code

Tests catch what you thought of in advance, and a review catches the rest. Most of what goes wrong in a financial calculation sits in the choices behind the code, and those rarely show in the syntax. A return on equity that divides by year-end equity instead of the average looks perfectly fine on the screen. Before you accept a change, ask six questions of it.

The first question is about the formula: which earnings does the P/E use, trailing or forward? The second is about units. Is it 0.05 or 5, and are the returns simple or logarithmic? The third is about periods: is it 252 or 365 days, and are annual figures mixed with quarterly ones? The fourth is about missing data. What happens with a missing quarter, or with a zero in the denominator? The fifth is about hidden numbers. Is the risk-free rate typed into a formula, where nobody will find it when it changes? The last is about fit. Does the code sit in the right layer, and did the agent reuse an existing helper instead of writing a second one?

Most of the time you will agree with the choices the agent made. You can only do that if you understand each of these topics, because agreeing with a choice you do not understand is the same as not reviewing it.

## Standards that Keep it Readable

The last layer is the one Python already gives you. Point your agent at the style guidelines, and let a linter and a type checker enforce them, so your review can stay on the finance. Three of them matter most for a model. The {% include tip.html t="pep8" %} guideline asks for descriptive names, and a name such as `gross_margin` tells the reviewer far more than `gm`. The {% include tip.html t="pep257" %} guideline asks for a docstring in each function, and in a financial model that docstring should carry the formula and the units. The {% include tip.html t="pep484" %} guideline asks for type hints on every function, so the reviewer can see at a glance what goes in and what comes out. [Setting up your Project](/modelling/setting-up-your-project#rules) shows where that rule lives.

The next page shows where to write these conventions down, so the agent follows them in every task.

[Setting up your Project](/modelling/setting-up-your-project){: .btn .btn--info .btn--large .align-center}
{% include tips-script.html %}
