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

{% include mf-cards.html tone="you" items="1~Which decision changes?~Name the decision, not the model|2~Who decides now?~On what information, and how well it works|3~What does each error cost?~A miss and a false alarm rarely cost the same|4~What would perfect be worth?~The ceiling for any model of this decision|5~How accurate must it be?~Below that level the model loses money|6~What is left after costs?~Running, review and governance usually cost more than the build" %}

The answers come from a {% include tip.html t="confusion" label="confusion matrix" %} with a price on every cell: a right alarm, a false alarm, a missed event and a quiet day. The first gives the {% include tip.html t="evai" label="expected value of the model" %} at its accuracy, the second the {% include tip.html t="evpi" label="value of perfect information" %}, and where the first reaches zero lies the minimum viable accuracy.

## A Worked Example: Settlement Failures

Take an operations team that settles 100,000 trades a year, of which 2% fail. A model scores each trade and the team reviews the ones it flags. The prices of the four outcomes are assumptions that you replace with your own:

{% include mf-cards.html tone="data" cols="2" items="check~Failure caught~Costs EUR 200 to fix in time|xmark~Failure missed~Costs EUR 800 in penalties and rework|triangle-exclamation~False alarm~Costs EUR 25 of review time|sun~Quiet day~Costs nothing" %}

Without a model every failure is missed, which costs EUR 1.6 million a year. A model that catches 80% of failures and flags 5% of the other trades brings that to EUR 762,500. Perfect foresight would leave EUR 400,000, the cost of fixing 2,000 failures in time. This is the calculation, which an agent can write and you should check:

```python
trades, failure_rate = 100_000, 0.02
failures = trades * failure_rate
cost = {"caught": 200, "missed": 800, "false_alarm": 25}

def yearly_cost(catch_rate, false_alarm_rate):
    caught = catch_rate * failures
    missed = failures - caught
    false_alarms = false_alarm_rate * (trades - failures)
    return (caught * cost["caught"] + missed * cost["missed"]
            + false_alarms * cost["false_alarm"])

no_model = yearly_cost(0, 0)
model = yearly_cost(0.8, 0.05)
perfect = yearly_cost(1, 0)
print(no_model - model, no_model - perfect)  # 837,500 and 1,200,000
```

The chart shows the cost in each case and how the gain grows with the share of failures caught:

{% include ft-chart.html id="model-business" src="/assets/data/modelling-charts.json" label="Value of a settlement failure model" %}

The model is worth EUR 837,500 a year at this accuracy, against a ceiling of EUR 1.2 million. Below a detection rate of about 10% the false alarms cost more than the failures it catches, so that is the minimum viable accuracy. If running the model, the reviews and the governance cost EUR 300,000 a year, the net value is EUR 537,500.

**A high volume, routine process with a clear price per error often has more to gain than an exciting forecasting model.**

## Where the Agent Fits

The agent helps with the parts that need reading and drafting: finding the cost of an error in your own process documents, writing the cost table and the code above, and explaining the result. The prices and the decision stay with you, because they are your business, and the calculation stays in code. The same table also tells you what to measure once the model runs, which is where [Designing Financial Models](/modelling/designing-financial-models) continues.

The next chapters follow the build of a model in the order of a standard {% include tip.html t="crispdm" label="data project" %}, starting with the structure that keeps its calculations apart.

[Structure your Model](/modelling/structure-your-model){: .btn .btn--info .btn--large .align-center}

{% include ft-charts-script.html %}
{% include tips-script.html %}
