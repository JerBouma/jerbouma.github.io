---
title: The Business Case for a Model
seo_title: "Business Case for a Financial Model"
excerpt: "A model is only worth what it changes in decisions. How to value a model at its accuracy, what a perfect model would be worth, and how accurate it has to be before it pays."
description: "Is a financial model worth building? Find the break-even before you build, with a worked share-picking example for three fund sizes."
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

Price the decision before you build. The number to find is the break-even, the point where what the model adds only just pays for what it costs, and it is also what you check the model against once it runs.

## A Worked Example: Is It Worth Building a Share-Picking Model? {#a-worked-example}

A fund of EUR 2 billion wants to know whether a model can pick better shares than the market, and whether it is worth building. The model gives each company a score for how profitable it is and how much debt it carries, and the fund buys more of the shares that score highest. On past years this would have earned 1.0% a year more than the market. That is a starting point and not yet a result: the model was tuned on those same years, and the future rarely repeats them in full.

The figures in the table are assumptions, so replace them with your own before you trust the outcome:

| Assumption | Value |
|---|---|
| Extra return on past data | 1.0% a year |
| Share of it that repeats | 50% |
| Extra trading costs | 0.15% a year of the fund |
| Running costs, for data, team and review | EUR 1.5 million a year |

Past results flatter a model, so the share that repeats is the assumption to look at first. The grid shows what is left after costs when none, part or all of the 1.0% comes back, for the EUR 2 billion fund and for a smaller and a larger one:

{% include mf-haircut.html %}

For the EUR 2 billion fund the break-even sits at 22.5%, so up to 77.5% of the past result can fail to repeat before the costs win. At EUR 500 million it is 45%, because the running costs do not shrink with the fund. The gap between EUR 5.5 million and EUR 15.5 million is what the doubt about the past result is worth. A model with a small edge, low turnover and a modest cost base can be worth more than a flashier one that trades heavily.

**Most of the business case depends on how much of the past result repeats.**

The agent reads and drafts: it finds the fees and trading costs in your own documents, writes the cost table and the code above and explains the result. The prices and the decision stay with you, and the calculation stays in code so you can rerun it the day a price changes.

The same table says what to measure once the model runs. The share that repeats matters most, because a live model is where you find out whether the past result was too kind. [Governance](/modelling/governance) covers how to check it. Three models built end to end follow in [Agentic Financial Models](/modelling/agentic-financial-models).

The next chapters follow the build of a model in the order of a standard {% include tip.html t="crispdm" label="data project" %}, starting with the structure that keeps its calculations apart.


{% include tips-script.html %}
