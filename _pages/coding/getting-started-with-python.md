---
title: Getting Started with Python
seo_title: "Getting Started with Python and Agentic Development | Modelling"
excerpt: "What agentic development is, its advantages and risks, why writing every line by hand no longer works for financial models, and what you need to start with Python and an AI agent."
description: "Getting started with Python and agentic development for finance: what AI agents (LLMs) change, the advantages and risks, AI versus logic, and what you need to begin."
permalink: /modelling/getting-started
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

More and more financial models in Python are built with an {% include tip.html t="agent" label="AI agent" %}, and that changes what you need to learn. This page explains what agentic development is, what it brings and what it risks, and why I no longer think writing every line by hand is a realistic way to build a model. It then covers what you need to start, and where the agent should step aside for plain code.

## What Is Agentic Development?

Agentic development means building software with an AI agent that does the hands-on work. You describe a task, and the agent reads your project, writes or changes files, runs commands and tests, looks at the result and tries again until the task is done. The agent is an {% include tip.html t="llm" %} in a loop, with access to your files and a terminal. An autocomplete suggestion only finishes the line you are typing; the agent keeps going until the task is done.

For financial modelling in Python this changes where your time goes. You spend less of it typing and looking up syntax, and more of it deciding what the model should do and checking that it does it.

How does this differ from {% include tip.html t="vibecoding" label="vibe coding" %}? The agent is the same, the rules are not:

{% include mf-split.html ltitle="Vibe coding" lsub="Prompt until it works" licon="comments" ltone="agent" rtitle="Agentic development" rsub="You own the result" ricon="sitemap" rtone="you" logic="Accept whatever runs|Code you never read|No tests, checked by eye|Fine for a throwaway script" agent="You own the architecture|Every change is a diff you read|Tests and linters check it|Built to be right and to last" %}

## Advantages

{% include mf-cards.html tone="you" cols=2 items="bolt~Speed~A first version, its tests and its docstring in minutes|graduation-cap~A lower barrier~A working analysis before you are fluent in Pandas|layer-group~Consistency~The same naming, typing and tests in every file|scale-balanced~Room to compare~A second approach or data source costs a prompt, not a day" %}

## Risks

{% include mf-cards.html tone="agent" items="triangle-exclamation~Plausible but wrong~Tidy code that runs and still uses net sales for revenue|magnifying-glass~Hidden assumptions~Small choices the agent never mentions|brain~A model you cannot explain~Accepting everything makes you responsible for it|wave-square~Noise in numbers~A calculation done by the agent differs from run to run|key~Access~Keep keys out of the project and read every permission it asks for" %}

## Why Manual Programming Is No Longer Feasible

I don't think writing every line of a model yourself is a realistic way to work anymore. Typing code is no longer the scarce part. What is scarce is knowing what the model should do and whether the result is right, and that is where people who work with an agent spend their time.

There is also a practical side. A financial model rests on a long tail of libraries, data providers and conventions, and it has to be tested, documented and kept up to date. An agent handles that tail well, and anyone doing it by hand will fall behind colleagues and open-source projects that don't. Manual work still gives you understanding, which is why the basics below stay part of this guide. You learn them to judge what the agent writes, since you will not out-type it.

## What You Need

Three skills matter more than any tool:

{% include mf-cards.html tone="data" items="1~Reading code~Enough Python to follow what the agent wrote|2~Finance knowledge~Knowing what a return, a ratio or a covariance should look like|3~Judgement~Spotting an implausible result and deciding what the agent should and should not do" %}

{: .notice--info}
**New to Python?** A few hours on the free Kaggle courses [Intro to Programming](https://www.kaggle.com/learn/intro-to-programming){: target="_blank"}, [Python](https://www.kaggle.com/learn/python){: target="_blank"} and [Pandas](https://www.kaggle.com/learn/pandas){: target="_blank"} is enough to follow what an agent writes. Skip certifications and books on syntax: you learn to build models by building them.

## Setting Up

You need {% include tip.html t="python" %}, an editor and an agent. The usual choice is {% include tip.html t="vscode" %} with {% include tip.html t="copilot" %} or {% include tip.html t="claudecode" %}, with {% include tip.html t="uv" %} to manage Python and its packages. [Setting up your Project](/modelling/setting-up-your-project) compares the options and shows how to configure your agent.

A {% include tip.html t="jupyter" %} is a good place to try an analysis. Describe the analysis, not the code ("calculate the 30-day rolling volatility of Apple and Microsoft and plot both"), then read what the agent built and ask why it chose that approach.

## AI or Logic

One question comes before any tooling: what should the agent do at all? A short test shows why it matters.

### Noise from Free Thinking

I asked a current model five questions, 20 times each, on its own and with the Finance Toolkit connected: the return of an energy fund, the volatility of Nvidia, the beta of Tesla, the Value at Risk of the Nasdaq-100 fund and the Sharpe ratio of gold. With the tools every answer was identical. On its own, the answers moved from run to run and were wrong in a consistent direction. The tabs show every run:

{% include ft-chart.html id="noise-xle" src="/assets/data/modelling-charts.json" label="Answers to five questions in 20 runs each, with and without the Finance Toolkit" %}

**On its own the model never matched the exact figure for the energy fund, Nvidia or Tesla, and only in 5 of 20 runs for the Nasdaq-100 fund and 1 of 20 for gold.** The model does not calculate, it recalls, so the noise appears where its memory is blurry and nothing in the answer says so.

### Logic and Agents Apart

An agent works with probabilities, so the same question can come back with a different answer. A function returns the same output for the same input, every time. That is why the two have to stay separate: **whatever can be solved with logic should be solved with logic**, because every step you hand to an agent instead of code adds variation, waiting time and a result you have to check again.

The two sides divide the work like this:

{% include mf-split.html logic="Select instruments with a filter|Calculate ratios, returns, risk and prices|Check identities, totals and tolerances|Apply limits, bands and policy|Fetch and clean data in a fixed sequence|Repeat itself exactly, every run" agent="Read reports, filings and news|Interpret the question and pick the method|Choose which tool to call next|Explain what a result means|Draft the write-up with its sources|Flag what looks odd for your review" rule_test="Could you write a test for it?" rule_logic="Yes: use logic" rule_agent="No: use the agent" %}

The [Finance Database](/projects/financedatabase) selects the companies and the [Finance Toolkit](/projects/financetoolkit) calculates the metrics, so the agent calls them instead of recalling companies or doing arithmetic. A question about the large Dutch banks then flows like this:

{% include mf-flow.html nodes="you~user~You ask~Compare the large Dutch banks|agent~robot~Agent chooses~Which tools, which measures|data~database~Screen~Finds the banks|logic~calculator~Calculate~Calculates the ratios|agent~robot~Agent explains~What the numbers mean" legend="you~You|agent~AI agent|data~Finance Database|logic~Finance Toolkit" %}

When the agent writes code, tests and your review protect you. When it runs the analysis, tools protect you, because they return the numbers instead of the agent producing them.

Logic needs somewhere to live before an agent can use it. The next page shows how to give a model a short, predictable structure.

[Structure your Model](/modelling/structure-your-model){: .btn .btn--info .btn--large .align-center}

{% include ft-charts-script.html %}
{% include tips-script.html %}
