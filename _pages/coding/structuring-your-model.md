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

A model is built in the order of the standard {% include tip.html t="crispdm" label="data project process" %}, from the business question to the deployment, and work flows back when an evaluation shows that the question was wrong or the data does not hold what the decision needs. This chapter is about the model step, where the agent writes most of its code.

{% include mf-flow.html nodes="you~coins~Question~Business case|data~database~Data~What there is|logic~sitemap~Model~This chapter|test~list-check~Evaluation~Does it work?|agent~gauge-high~Deployment~In use" %}

## The Folder Structure

An agent writes whatever the project allows, so the first decision is the frame its code has to fit in. I keep one folder per topic. Each folder has a single controller and, next to it, the model files it uses, named after what they cover: `profitability_model.py`, `solvency_model.py`. That is the {% include tip.html t="mvc" label="Model, View, Controller" %} pattern with one rule on top: higher files may call lower ones and never the other way round. The [Finance Toolkit](/projects/financetoolkit) is organised this way. A folder that grows is split by subtopic, each with its own controller, and collecting data gets its own files inside the topic, so a provider that renames a field never touches a ratio. Pick a part to see what it does:

{% include mf-mvc.html %}

A request for the gross margin of a company runs through it in one direction. The controller picks revenue and cost of revenue, the model subtracts one from the other and divides by revenue, and a view draws the result if a table is not enough. When a margin looks wrong you know where to look, and you can change a chart without touching a formula.

From there the model runs as one flow, from settings to sources to calculation to output. Calculation functions know no files, column names or settings. The controller fetches the input, calls them and stores the result, and reading and writing sit behind a fixed interface, so a test can run on data held in memory. Settings are checked when they are loaded, and an unknown one is refused.

Every run records the code version, the input, the valuation date and a run id, and no run overwrites another. I calculate the base first and then variants with one change at a time, so a new weight in the quality score shows up as a variant next to the base. When an equity figure is missing the score stops and does not fill in a zero.

## Testing and Review

The tests follow the same folders, with one test file for each model file and one for the controller. They answer two questions. Recorded results show whether any number has changed since last time. Whether it was right in the first place is checked against a value you worked out independently, such as a hand calculation, an annual report, a textbook or a second library, because a test that records whatever the function returns only shows that the code agrees with itself. Never let an agent rewrite recorded results to make a test pass. When the agent runs the analysis itself you need an evaluation instead, covered in [Testing an Agent](/modelling/governance#testing-an-agent).

<span id="reviewing-ai-written-code"></span>Tests catch what you thought of in advance, and a review catches the rest. Take a company that earns 12 and whose equity grew from 80 to 120 over the year. Dividing by the closing equity gives a return of 10%, and dividing by the average of 100 gives 12%. Both versions run and both pass a test written from their own output, and only a reader who knows that income is earned over a year picks the second.

Ask six questions of every change:

{% include mf-rows.html tone="you" numbered="true" items="Formula~Which earnings does the P/E use, trailing or forward?|Units~Is it 0.05 or 5, and are returns simple or logarithmic?|Periods~252 or 365 days, and are annual and quarterly figures mixed?|Missing data~What happens with a missing quarter or a zero in the denominator?|Hidden numbers~Is a risk-free rate typed into a formula?|Fit~Does the code sit in the right layer, and did it reuse a helper?" %}

When you do not understand a choice, ask the agent to explain it before you accept it. A formatter, a linter and a type checker can enforce the style rules, so your review stays on the finance. The docstring is where most of the knowledge lives: what the number measures, the formula, what each term means, how to read it, where it breaks down and the source. A wrong argument should stop with a message that names the valid ones. [Setting up your Project](/modelling/setting-up-your-project#rules) shows where these conventions live.

{% include tips-script.html %}
