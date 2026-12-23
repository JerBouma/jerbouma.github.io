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

A test is a question about your model with the answer written down, which the computer asks again after every change. You write it once, and I use [pytest](https://docs.pytest.org){: target="_blank"} to run them. An agent can change many files in a minute and you will not reread them all, but the tests run in seconds and tell you which number moved. Each kind protects you from something else:

{% include mf-cards.html cols="2" tone="you" items="calculator~A wrong formula~A few figures small enough to work out by hand, such as an income of 12 on an average equity of 100, have to give 12%.|clock-rotate-left~A silent change~Results are saved and every later run is compared with them, so a change you did not ask for shows up.|route~A broken chain~Each part can be right while the whole is wrong, so one test runs from saved statements to the finished table.|satellite-dish~A source that changed~A scheduled check asks whether the data provider still answers, apart from the other tests." %}

The first matters most, because a saved result only shows that the model still does what it did before. Tests are also what lets you change things: an agent can rewrite a whole part and you know within a minute whether the answers held. When a result changes on purpose, read the difference and make sure you can explain it.

A skill tells the agent how to write these tests, and [Setting up your Project](/modelling/setting-up-your-project#skills) shows it. When the agent runs the analysis itself you need an evaluation instead, covered in [Testing an Agent](/modelling/governance#testing-an-agent).

<span id="reviewing-ai-written-code"></span>Tests catch what you thought of in advance, and a review catches the rest. Take a company that earns 12 and whose equity grew from 80 to 120 over the year. Dividing by the closing equity gives a return of 10%, and dividing by the average of 100 gives 12%. Both versions run and both pass a test written from their own output, and only a reader who knows that income is earned over a year picks the second.

Ask six questions of every change:

{% include mf-rows.html tone="you" numbered="true" items="Formula~Which earnings does the P/E use, trailing or forward?|Units~Is it 0.05 or 5, and are returns simple or logarithmic?|Periods~252 or 365 days, and are annual and quarterly figures mixed?|Missing data~What happens with a missing quarter or a zero in the denominator?|Hidden numbers~Is a risk-free rate typed into a formula?|Fit~Does the code sit in the right layer, and did it reuse a helper?" %}

When you do not understand a choice, ask the agent to explain it before you accept it. A formatter, a linter and a type checker can enforce the style rules, so your review stays on the finance. The docstring is where most of the knowledge lives: what the number measures, the formula, what each term means, how to read it, where it breaks down and the source. A wrong argument should stop with a message that names the valid ones. [Setting up your Project](/modelling/setting-up-your-project#rules) shows where these conventions live.

{% include tips-script.html %}
