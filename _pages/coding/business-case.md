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

A model is an information asset, and information is only worth something when it changes a decision. A model nobody acts on is worth nothing, while a plain one that stops a recurring loss can be worth a lot. So before you ask an agent to build anything, put a number on what the model has to achieve. This is the step people skip most often, and it is also the cheapest one to get right. An agent will build a model for a question nobody needs answered, and it will do a good job of it, which is exactly the problem.

## Value Comes from the Decision

A model produces a number, a person or a rule acts on it, and only the result of that action is measured in money. A credit score is worth something only to the lender who changes the loan terms because of it. The chain is short enough to write down before any code exists:

{% include mf-cards.html cols="3" tone="logic" items="1~The model gives a score or a forecast~|2~Someone acts on it, or does not~|3~The outcome is a gain or a loss~" %}

**A model that does not change a decision has no value, however accurate it is.**

## Six Questions in Order

Six questions, asked in a fixed order, keep the conversation about money and not about technology:

{% include mf-cards.html cols="3" tone="you" items="1~Which decision changes?~Name the decision, such as which shares go into the fund next month, and not the model.|2~Who decides now?~On what information and how well it works today. This is the baseline: a manager who already picks quality shares sets a higher bar than a random buyer.|3~What does each outcome earn or cost?~A wrong call on a large position can cost far more than a right call on a small one earns. Price both sides first.|4~What would perfect be worth?~The most any model could add if it always knew the outcome. It is a ceiling.|5~How well must it work to pay?~Below that level the costs eat the gain.|6~What is left after costs?~Running, review and governance often cost more than the build, and they recur every month." %}

With every outcome priced, the expected value follows from the performance you can expect. The ceiling and the point where the expected value reaches zero, the minimum viable performance, are the three numbers of the business case, and you check the model against them once it runs.

## A Worked Example: A Quality Tilt for an Equity Fund

Take an equity fund of EUR 2 billion. A model scores every share on profitability and balance sheet strength, and the portfolio tilts towards the highest scores. A backtest shows the tilt adding 1.0% a year over the benchmark before costs. That number is a starting point and not yet a result, and the rest of this example shows how much of it is worth counting on.

The other prices in the table are assumptions, which you should replace with your own before you trust the outcome:

| Input | Assumption |
|---|---|
| Backtest result | Excess return before costs, 1.0% a year |
| Haircut | Part of the backtest that does not repeat, 50% |
| Trading costs | Extra turnover, 0.15% a year of the fund |
| Running costs | Data, team and governance, EUR 1.5 million a year |

A backtest flatters the model, because the score was chosen on the same history it is tested on, so the haircut is the assumption to look at first. The three cases on EUR 2 billion:

{% include mf-cards.html cols="3" tone="data" items="chart-line~Expected: haircut 50%~The tilt adds 0.5% a year, 0.35% after trading costs: EUR 7.0 million, and EUR 5.5 million after running costs.~EUR 5.5 million|star~Ceiling: the backtest holds in full~The best case for this tilt.~EUR 15.5 million|clock~Floor: the signal stops working~Trading and running costs alone take this out of the fund each year.~-EUR 4.5 million" %}

This is the calculation, which an agent can write and you should check:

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

The chart shows the net gain in each case, and how it grows with the share of the backtest that holds:

{% include ft-chart.html id="model-business" src="/assets/data/modelling-charts.json" label="Value of a quality tilt for an equity fund" %}

Below about 22% of the backtest holding, the costs are bigger than the extra return, so that is the minimum viable performance: the backtest can lose up to 77% of its result before the tilt stops paying. The gap between EUR 5.5 million and EUR 15.5 million is what a better signal could still win. A model with a small edge, low turnover and a modest cost base can be worth more than a flashier one that trades heavily.

**The part of the backtest that survives out of sample decides the business case.**

## Where the Agent Fits

The agent reads and drafts: it finds the fees and trading costs in your own documents, writes the cost table and the code above and explains the result. The prices and the decision stay with you, and the calculation stays in code so you can rerun it the day a price changes.

The same table says what to measure once the model runs. The haircut matters most, because a live model is where you find out whether the backtest was too kind. Building and checking the model is covered in [Designing Financial Models](/modelling/designing-financial-models).

The next chapters follow the build of a model in the order of a standard {% include tip.html t="crispdm" label="data project" %}, starting with the structure that keeps its calculations apart.

[Structure your Model](/modelling/structure-your-model){: .btn .btn--info .btn--large .align-center}

{% include ft-charts-script.html %}
{% include tips-script.html %}
