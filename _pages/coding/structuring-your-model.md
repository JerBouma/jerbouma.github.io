---
title: Structure your Model
seo_title: "Structure a Python Financial Model with MVC"
excerpt: "How to structure a financial model in Python so an AI agent can work in it: the model-view-controller pattern, how the layers link, which code and test conventions to give your agent and how to review what it writes."
description: "Structure a financial model in Python for AI agents with model, view and controller layers, unit to end-to-end tests and a review checklist for AI-written code."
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

A model is built in the order of the standard {% include tip.html t="crispdm" label="data project process" %}, from the business question to the deployment, and you often have to go back a few steps, for example when the evaluation shows that you asked the wrong question or that the data is not good enough for the decision. This chapter is about the model step, where the agent writes most of its code.

## Separating Orchestration, Logic and Visualisation

If you do not tell an agent where code belongs, it can easily put the data, the calculations and the charts in the same file. I therefore first decide which code orchestrates, which calculates and which draws. Each topic has its own folder with a single controller, which fetches the data and calls the others. The logic sits next to it in model files that are named after what they cover, such as `profitability_model.py` and `solvency_model.py`. That is the {% include tip.html t="mvc" label="Model, View, Controller" %} pattern with one extra rule: higher files may call lower ones, but never the other way around. The [Finance Toolkit](/projects/financetoolkit) is organised this way. A folder that grows is split by subtopic, each with its own controller, and collecting data gets its own files inside the topic, so you do not have to change a ratio when a provider renames a field. Here is the {% include tip.html t="sharemodel" label="share-picking model" %} as one such folder, with three made-up companies. Follow the request through it:

{% include mf-mvc.html %}

A model runs as one flow, from settings to sources to calculation to output. The calculation functions do not know about files, column names or settings. The controller fetches the input, calls them and stores the result, and reading and writing sit behind a fixed interface, so a test can run on data held in memory. Settings are checked when they are loaded, and an unknown one is refused.

Every run records the code version, the input, the valuation date and a run id, and no run overwrites another. I calculate the base first and then variants with one change at a time, so a new weight in the score shows up as a variant next to the base. When an equity figure is missing the score stops with an error, since filling in a zero would give a wrong score.

## Testing and Review

A test runs a part of your model and compares the outcome with the answer you wrote down beforehand. I use [pytest](https://docs.pytest.org){: target="_blank"} for this. An agent can change many files in a minute and you will not read all of them again, but the tests run in seconds and show which number has changed. There are four kinds, from one formula to the whole model:

{% include mf-cards.html cols="2" tone="you" items="calculator~Unit test~This checks one function with figures you can work out by hand. An income of 12 on an average equity of 100 has to give a return of 12%.~On every change|link~Integration test~This checks that the parts work together. The controller reads a small set of saved statements, and each figure has to end up in the right calculation.~On every change|route~End-to-end test~This runs the model the way you do, from the settings to the ranking that the fund receives, and checks that the file is there and complete.~Before a change is accepted|gauge-high~Performance test~This checks how long a run takes, not what the shares return. A score that is quick for three companies also has to finish on time for two thousand.~Before a change is accepted" %}

Most of your tests are unit tests, because they are quick and point at the function that is wrong. The other three find problems that a unit test misses. For example, every formula can be right while the debt of one company is divided by the equity of another. A performance test needs a generous limit, since the same code takes longer on a busy computer. It is quite useful when you work with an agent, because it may well go through the companies one by one. The answer is then right, but on real data it takes far too long.

Next to that, save the results of a run and compare every later run with them, so a change you did not ask for shows up. A saved result only shows that the model still does what it did before, so work out at least one value by hand. When a result changes on purpose, read the difference and make sure you can explain it. Whether the data provider still answers is a separate check on a schedule, because your tests should not fail when a website is down.

A skill tells the agent how to write these tests, and [Setting up your Project](/modelling/setting-up-your-project#skills) shows it. When the agent runs the analysis itself you need an evaluation instead, covered in [Testing an Agent](/modelling/governance#testing-an-agent).

<span id="reviewing-ai-written-code"></span>Tests only find the mistakes you thought of in advance, so you also have to review the code yourself. Take a company that earns 12 and whose equity grew from 80 to 120 over the year. Dividing by the closing equity gives a return of 10%, and dividing by the average of 100 gives 12%. Both versions run, and both pass a test that was written from their own output. You only pick the second one if you know that the income was earned over the whole year.

Ask six questions of every change:

{% include mf-rows.html tone="you" numbered="true" items="Formula~Which earnings does the P/E use, trailing or forward?|Units~Is it 0.05 or 5, and are returns simple or logarithmic?|Periods~252 or 365 days, and are annual and quarterly figures mixed?|Missing data~What happens with a missing quarter or a zero in the denominator?|Hidden numbers~Is a risk-free rate typed into a formula?|Fit~Does the code sit in the right layer, and did it reuse a helper?" %}

When you do not understand a choice, ask the agent to explain it before you accept it. A formatter, a linter and a type checker can enforce the style rules, so that you can focus on the finance. Put most of the explanation in the docstring: what the number measures, the formula, what each term means, how to read it, where it breaks down and the source. A wrong argument should stop with a message that names the valid ones. [Setting up your Project](/modelling/setting-up-your-project#rules) shows where to write these conventions down.

{% include tips-script.html %}
