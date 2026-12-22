---
title: The Business Case for a Model
seo_title: "Business Case for a Financial Model"
excerpt: "A model is only worth what it changes in decisions. How to value a model at its accuracy, what a perfect model would be worth, and how accurate it has to be before it pays."
description: "Is a financial model worth building? Price the decision, the perfect answer and the break-even, with a worked share-picking example and a slider to try."
permalink: /modelling/business-case
guide_published: 2026-12-20
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

A model is worth what it changes in a decision. A model that nobody acts on is worth nothing, while a plain one that stops a recurring loss can be worth a lot. So before you ask an agent to build anything, put a number on what the model has to achieve. Teams often skip this step, although it is the cheapest one to get right, and an agent will just as readily build a model for a question nobody needs answered.

A model produces a number, a person or a rule acts on it, and only the result of that action is measured in money. A credit score is worth something only to the lender who changes the loan terms because of it. The chain is short enough to write down before any code exists:

{% include mf-cards.html cols="3" tone="logic" items="1~The model gives a score or a forecast~|2~Someone acts on it, or does not~|3~The outcome is a gain or a loss~" %}

## Six Questions in Order

Six questions, asked in a fixed order, keep the conversation about money and not about technology. They form a cycle, because what the model turns out to earn changes the answers next time. Pick a step:

{% include mf-circle.html center="You" tone="you" items="Which decision?~Which decision changes?~Name the decision, such as which shares go into the fund next month, and not the model.|How good is today?~Who decides now?~On what information and how well it works today. A manager who already picks quality shares sets a higher bar than a random buyer.|Price right and wrong~What does each outcome earn or cost?~A wrong call on a large position can cost far more than a right call on a small one earns. Price both sides first.|The most it can earn~What would it be worth to always be right?~No model can be worth more than knowing the outcome every time, and that ceiling is usually far above anything a backtest shows.|How good must it be?~How well must it work to pay?~Below that level the costs eat the gain.|What is left?~What is left after costs?~Running, review and governance often cost more than the build, and they recur every month." %}

With every outcome priced, the expected value follows from the performance you can expect. The expected value and the break-even, where the expected value reaches zero, are what you check the model against once it runs.

## A Worked Example: Is It Worth Building a Share-Picking Model? {#a-worked-example}

A fund of EUR 2 billion wants to know whether a model can pick better shares than the market, and whether it is worth building. The model gives each company a score for how profitable it is and how safe its finances are, and the fund buys more of the shares that score highest. On past years this would have earned 1.0% a year more than the market. That is a starting point and not yet a result: the model was tuned on those same years, and the future rarely repeats them in full.

The figures in the table are assumptions, so replace them with your own before you trust the outcome:

| Assumption | Value |
|---|---|
| Extra return on past data | 1.0% a year |
| Share of it that repeats | 50% |
| Extra trading costs | 0.15% a year of the fund |
| Running costs, for data, team and review | EUR 1.5 million a year |

Past results flatter a model, so the share that repeats is the assumption to look at first. The three cases on EUR 2 billion:

{% include mf-cards.html style="figure" cols="3" tone="data" items="chart-line~Expected: half of it repeats~The model adds 0.5% a year, or 0.35% after trading costs. That is EUR 7.0 million a year, and EUR 5.5 million after running costs.~EUR 5.5 million|star~Best case: all of it repeats~This is what the fund earns if the whole backtest repeats.~EUR 15.5 million|clock~Worst case: none of it repeats~Trading and running costs alone take this out of the fund each year.~-EUR 4.5 million" %}

<details class="mf-code" markdown="1">
<summary>The calculation behind the three cases</summary>

```python
aum = 2_000_000_000
backtest, trading, running = 0.010, 0.0015, 1_500_000

def net_gain(share_that_holds):
    excess = backtest * share_that_holds
    return aum * (excess - trading) - running

expected = net_gain(0.5)
best = net_gain(1.0)
worst = net_gain(0.0)
print(expected / 1e6, best / 1e6, worst / 1e6)  # 5.5 15.5 -4.5
```

</details>

Change the two sliders to see where the model stops paying for itself:

{% include mf-haircut.html %}

For the EUR 2 billion fund the break-even sits at 22.5%, so up to 77.5% of the past result can fail to repeat before the costs win. At EUR 500 million it is 45%, because the running costs do not shrink with the fund. The gap between EUR 5.5 million and EUR 15.5 million is what the doubt about the past result is worth. A model with a small edge, low turnover and a modest cost base can be worth more than a flashier one that trades heavily.

**Most of the business case depends on how much of the past result repeats.**

The agent reads and drafts: it finds the fees and trading costs in your own documents, writes the cost table and the code above and explains the result. The prices and the decision stay with you, and the calculation stays in code so you can rerun it the day a price changes.

The same table says what to measure once the model runs. The share that repeats matters most, because a live model is where you find out whether the past result was too kind. [Governance](/modelling/governance) covers how to check it. Building and checking the model is covered in [Designing Financial Models](/modelling/designing-financial-models).

The next chapters follow the build of a model in the order of a standard {% include tip.html t="crispdm" label="data project" %}, starting with the structure that keeps its calculations apart.


{% include mf-lab-script.html %}
{% include tips-script.html %}
