---
title: The Business Case for a Model
seo_title: "Business Case for a Financial Model: Value of AI | Modelling"
excerpt: "A model is only worth what it changes in decisions. How to value a model at its accuracy, what a perfect model would be worth, and how accurate it has to be before it pays."
description: "How to build the business case for a financial model or AI agent: expected value at the model's accuracy, the value of perfect information, minimum viable accuracy and running costs, with a worked Python example."
permalink: /modelling/business-case
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

A model is an information asset, and information only has value when it changes a decision. A beautiful model that nobody acts on is worth nothing, and a plain one that stops a recurring loss can be worth a lot. Before you ask an agent to build anything, put a number on what the model has to achieve.

## Value Comes from the Decision

A model produces a number, a person or process takes a decision and the decision has an outcome. Only the last step is measured in money:

{% include mf-flow.html nodes="logic~calculator~Model~Produces a score or a forecast|you~user~Decision~Someone acts on it, or does not|data~coins~Outcome~Money gained or lost" legend="logic~Model|you~Decision|data~Outcome" %}

**A model that does not change a decision has no value, however accurate it is.**

## Six Questions in Order

Answering them in this order keeps the discussion about money and not about technology:

{% include mf-rows.html tone="you" numbered="true" items="Which decision changes?~Name the decision, not the model|Who decides now?~On what information, and how well it works|What does each outcome cost or earn?~A good signal, trading it and a bad signal rarely weigh the same|What would perfect be worth?~The ceiling for any model of this decision|How well must it work?~Below that level the model loses money|What is left after costs?~Running, review and governance usually cost more than the build" %}

The answers come from putting a price on every outcome of the decision. The first gives the {% include tip.html t="evai" label="expected value of the model" %} at the performance you can expect, the second the {% include tip.html t="evpi" label="value of perfect information" %}, and where the first reaches zero lies the minimum viable performance.

## A Worked Example: A Quality Tilt for an Equity Fund

Take an equity fund of EUR 2 billion. A model scores every share on profitability and balance sheet strength, and the portfolio tilts towards the best ones. A backtest says the tilt adds 1.0% a year over the benchmark before costs. The other prices are assumptions that you replace with your own:

{% include mf-rows.html tone="data" items="Backtest result~Excess return before costs, 1.0% a year|Haircut~Part of the backtest that does not repeat, 50%|Trading costs~Extra turnover, 0.15% a year of the fund|Running costs~Data, team and governance, EUR 1.5 million a year" %}

A backtest flatters the model, because it was fitted on the same history it is tested on, so the haircut is the assumption to look at first. At a haircut of 50% the tilt adds 0.5% a year, 0.35% after trading costs, which is EUR 7.0 million on EUR 2 billion and EUR 5.5 million after running costs. If the backtest held in full the net gain would be EUR 15.5 million, and if the signal stopped working the fund would lose EUR 4.5 million in costs. This is the calculation, which an agent can write and you should check:

```python
aum = 2_000_000_000
backtest, trading, running = 0.010, 0.0015, 1_500_000

def net_gain(share_that_holds):
    excess = backtest * share_that_holds
    return aum * (excess - trading) - running

expected = net_gain(0.5)
ceiling = net_gain(1.0)
floor = net_gain(0.0)
print(expected, ceiling, floor)  # 5.5m, 15.5m and -4.5m
```

The chart shows the net gain in each case and how it grows with the share of the backtest that holds:

{% include ft-chart.html id="model-business" src="/assets/data/modelling-charts.json" label="Value of a quality tilt for an equity fund" %}

At a haircut of 50% the model is worth EUR 5.5 million a year, against a ceiling of EUR 15.5 million. Below about 22% of the backtest holding, the costs are larger than the extra return, so that is the minimum viable performance, and the backtest can lose up to 77% of its result before the tilt stops paying. A model with a small edge, a low turnover and a modest cost base can be worth more than an exciting forecasting model that trades heavily.

**What decides the business case is the part of the backtest that survives out of sample, not the backtest itself.**

## Where the Agent Fits

The agent helps with the parts that need reading and drafting: finding the fees and trading costs in your own documents, writing the cost table and the code above, and explaining the result. The prices and the decision stay with you, because they are your business, and the calculation stays in code. The same table also tells you what to measure once the model runs, which is where [Designing Financial Models](/modelling/designing-financial-models) continues.

The next chapters follow the build of a model in the order of a standard {% include tip.html t="crispdm" label="data project" %}, starting with the structure that keeps its calculations apart.

[Structure your Model](/modelling/structure-your-model){: .btn .btn--info .btn--large .align-center}

{% include ft-charts-script.html %}
{% include tips-script.html %}
