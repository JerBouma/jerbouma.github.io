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

## The Build Lifecycle

A model is built in the order of the standard {% include tip.html t="crispdm" label="data project process" %}, from the business question to the deployment:

{% include mf-flow.html nodes="you~coins~Question~Business case|data~database~Data~What there is|logic~sitemap~Model~This chapter|test~list-check~Evaluation~Does it work?|agent~gauge-high~Deployment~In use" %}

Work also flows back. An evaluation often shows that the question was wrong, or that the data does not hold what the decision needs, and then you return to the step where the problem started. This chapter and the next cover the model step, where the agent writes most of its code.

## Deciding on the Architecture

An agent writes whatever the project allows, so the first decision is the frame its code has to fit in. I use the {% include tip.html t="mvc" label="Model, View, Controller" %}, or MVC, pattern. A request for the gross margin of a company shows the three parts at work:

{% include mf-flow.html nodes="you~user~Request~Gross margin of a company|controller~sliders~Controller~Picks revenue and cost of revenue|model~calculator~Model~Subtracts cost from revenue and divides by revenue|view~chart-line~View~Draws it, if a table is not enough" %}

The model returns a number without knowing where its inputs came from, so you can test it alone, reuse it and change a plot without touching a formula. The split also tells you where to look when a result is wrong: a wrong margin points to the model, and wrong revenue points to the controller or the data behind it.

## The Layers

A real project adds a place for collecting data. These are the layers and what may import what:

{% include mf-layers.html %}

The data folder sits apart because collecting data changes for reasons the models never see. A provider renames a field, a ticker is delisted or a price series gets a gap, and none of that should touch a ratio. The Finance Toolkit keeps its data collection in separate files in the same way.

Here is the layout I would give an agent for the quality tilt. Say the fund wants return on equity added to the score. The numbers show the files that change:

{% include mf-files.html lines="0~quality-tilt/~~|1~AGENTS.md~Layout, commands and conventions~|1~pyproject.toml~Dependencies, linter and test settings~|1~data/~~|2~statements.py~Already holds the inputs, so it stays as it is~|2~prices.py~Share prices and benchmark returns~|1~models/~~|2~profitability.py~Gets return on equity, with its formula and units in the docstring~1|2~balance_sheet.py~Debt to equity, current ratio~|2~quality_score.py~Gets the new weight~3|1~controllers/~~|2~tilt.py~Passes the scores along, no edit~|2~backtest.py~Runs again, and the business case gets the new number~4|1~views/~~|2~charts.py~Plots~|1~tests/~~|2~test_profitability.py~Gets a value worked out by hand~2|2~test_quality_score.py~~|2~test_backtest.py~~" %}

Four steps, and each file that changes has only one reason to change.

## Testing on Top of the Frame

The frame makes testing cheap, because each layer is checked in its own way:

{% include mf-rows.html tone="logic" items="Model~The model takes numbers in and returns a number, which is checked against a value you worked out independently|Controller~A small set of data checks that the right model is called with it|View~The view is looked at rather than tested line by line" %}

Have the agent write a test with every function it adds, and put that rule in the instruction file. Two things stay with you. The expected values must come from somewhere independent, such as a hand calculation, an annual report or a textbook, because a test that records whatever the function returns only shows that the code agrees with itself. And never let an agent rewrite recorded results to make a test pass. When the agent runs the analysis itself you need an evaluation instead, covered in [Testing an Agent](/modelling/governance#testing-an-agent).

## Reviewing AI-Written Code

Tests catch what you thought of in advance, and a review catches the rest. Most of what goes wrong sits in a choice that looks fine on screen. Take a company that earns 12 and whose equity grew from 80 to 120 over the year:

```diff
  def return_on_equity(net_income, equity_start, equity_end):
-     return net_income / equity_end                          # 12 / 120 = 10%
+     return net_income / ((equity_start + equity_end) / 2)   # 12 / 100 = 12%
```

Both lines run and both pass a test written from their own output. Only a reader who knows that income is earned over a year, against equity held over that year, picks the second. Ask six questions of every change:

{% include mf-rows.html tone="you" numbered="true" items="Formula~Which earnings does the P/E use, trailing or forward?|Units~Is it 0.05 or 5, and are returns simple or logarithmic?|Periods~252 or 365 days, and are annual and quarterly figures mixed?|Missing data~What happens with a missing quarter or a zero in the denominator?|Hidden numbers~Is a risk-free rate typed into a formula?|Fit~Does the code sit in the right layer, and did it reuse a helper?" %}

When you do not understand a choice, ask the agent to explain it before you accept it.

## Standards that Keep it Readable

Let a linter and a type checker enforce the Python style guidelines, so your review can stay on the finance:

{% include mf-rows.html tone="data" items="Names~<code>gross_margin</code> tells a reviewer far more than <code>gm</code>~PEP 8|Docstrings~Each function states its formula and units~PEP 257|Type hints~Each function shows what goes in and what comes out~PEP 484" %}

[Setting up your Project](/modelling/setting-up-your-project#rules) shows where these conventions live, so the agent follows them in every task.

{% include tips-script.html %}
