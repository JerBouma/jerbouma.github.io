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

A model produces a number, a person or a rule takes an action based on that number, and the action has a result. Only the result is measured in money. The model is worth what it adds to that result compared with what would have happened without it. A credit score is a useful example. It is only worth anything to the lender who changes the loan terms because of it, and a score that sits in a dashboard nobody opens adds nothing, however well it predicts defaults.

**A model that does not change a decision has no value, however accurate it is.**

The chain from model to money is short enough to write down before any code exists. The model gives a score or a forecast, someone acts on it or does not, and the outcome of that choice is a gain or a loss. Wherever the chain breaks, the model adds nothing. An accurate model with a broken chain is an easy mistake to make, because the model itself looks like progress while it changes nothing.

## Six Questions in Order

Answering six questions in a fixed order keeps the conversation about money rather than technology. The first question is which decision changes. Name the decision itself, such as which shares go into the fund next month, and not the model that will inform it, because the model is only the means.

The second question is who decides now, on what information, and how well that works today. This is the baseline. A model is always compared with what happens without it, so a portfolio manager who already picks quality shares by hand sets a higher bar than one who buys at random.

The third question is what each outcome costs or earns. A right call and a wrong one rarely weigh the same, and a wrong call on a large position can cost much more than a right call on a small one earns. Price both sides before you estimate anything else.

The fourth question is what perfect would be worth: the most any model of this decision could add, if it always knew the outcome in advance. It is a ceiling, and it tells you whether the question is worth an agent's time at all. The fifth question is how well the model must work before it pays. Below that level, the costs eat the gain. The sixth question is what is left after costs. Running, review and governance often cost more than the build, and unlike the build they recur every month.

Once every outcome has a price, the expected value of the model follows from the performance you can expect. The value of perfect information gives the ceiling, and the point where the expected value reaches zero is the minimum viable performance. Those three numbers are the business case, and they are what you will check the model against once it runs.

## A Worked Example: A Quality Tilt for an Equity Fund

Take an equity fund of EUR 2 billion. A model scores every share on profitability and balance sheet strength, and the portfolio tilts towards the highest scores. A backtest shows the tilt adding 1.0% a year over the benchmark before costs. That number is a starting point and not yet a result, and the rest of this example shows how much of it is worth counting on.

The other prices in the table are assumptions, which you should replace with your own before you trust the outcome:

| Input | Assumption |
|---|---|
| Backtest result | Excess return before costs, 1.0% a year |
| Haircut | Part of the backtest that does not repeat, 50% |
| Trading costs | Extra turnover, 0.15% a year of the fund |
| Running costs | Data, team and governance, EUR 1.5 million a year |

A backtest flatters the model, because the choices behind the score were made on the same history it is tested on. That makes the haircut the assumption to look at first. With a haircut of 50%, the tilt adds 0.5% a year, or 0.35% after trading costs. On EUR 2 billion that is EUR 7.0 million, and EUR 5.5 million after running costs. If the backtest held in full, the net gain would be EUR 15.5 million. If the signal stopped working altogether, trading and running costs alone would take EUR 4.5 million a year out of the fund.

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

At a haircut of 50%, the model is worth EUR 5.5 million a year, against a ceiling of EUR 15.5 million. Below about 22% of the backtest holding, the costs are bigger than the extra return, so that is the minimum viable performance. Put differently, the backtest can lose up to 77% of its result before the tilt stops paying. The gap between EUR 5.5 million and EUR 15.5 million is what a better signal could still win, while the distance between 22% and 50% shows how much room the tilt has before it stops paying. A model with a small edge, low turnover and a modest cost base can be worth more than a flashier forecasting model that trades heavily.

**The part of the backtest that survives out of sample decides the business case.**

## Where the Agent Fits

The agent is useful for the reading and the drafting. It can find the fees and trading costs in your own documents, write the cost table and the code above, and explain what the result means. The prices and the decision stay with you, since they are your fund and your clients. The calculation stays in code, so you can rerun it the day a price changes and see the effect straight away.

The same table also tells you what to measure once the model runs. The haircut matters most there, because a live model is where you find out whether the backtest was too kind. How to build and check the model itself is covered in [Designing Financial Models](/modelling/designing-financial-models).

The next chapters follow the build of a model in the order of a standard {% include tip.html t="crispdm" label="data project" %}, starting with the structure that keeps its calculations apart.

[Structure your Model](/modelling/structure-your-model){: .btn .btn--info .btn--large .align-center}

{% include ft-charts-script.html %}
{% include tips-script.html %}
