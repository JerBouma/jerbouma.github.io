---
title: Getting Started with Python
seo_title: "Getting Started with Python and Agentic Development | Modelling"
excerpt: "What agentic development is, why writing every line by hand no longer works for financial models, and what you need to start with Python and an AI agent."
description: "Getting started with Python and agentic development for finance: what AI agents (LLMs) change, AI versus logic, and what you need to begin."
permalink: /modelling/getting-started
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

More and more financial models in Python are built with an {% include tip.html t="agent" label="AI agent" %}, and that changes what you need to learn. This page explains what agentic development is and why I think it is the realistic way to build a model. It then covers what you need to start, and where the agent should step aside for plain code.

## What Is Agentic Development?

Agentic development means building software with an AI agent that does the hands-on work. You describe a task, and the agent reads your project, writes or changes files, runs commands and tests, looks at the result and tries again until the task is done. The agent is an {% include tip.html t="llm" %} in a loop, with access to your files and a terminal. An autocomplete suggestion only finishes the line you are typing; the agent keeps going until the task is done.

For financial modelling in Python this changes where your time goes. You spend less of it typing and looking up syntax, and more of it deciding what the model should do and checking that it does it. I don't think writing every line of a model yourself is a realistic way to work anymore. A financial model rests on a long tail of libraries, data providers and conventions, and it has to be tested, documented and kept up to date. An agent handles that tail well, and anyone doing it by hand will fall behind. Manual work still gives you understanding, which is why the basics below stay part of this guide: you learn them to judge what the agent writes.

How does this differ from {% include tip.html t="vibecoding" label="vibe coding" %}? The agent is the same, the rules are not:

{% include mf-split.html ltitle="Vibe coding" lsub="Prompt until it works" licon="comments" ltone="agent" rtitle="Agentic development" rsub="You own the result" ricon="sitemap" rtone="you" logic="Accept whatever runs|Code you never read|No tests, checked by eye|Fine for a throwaway script" agent="You own the architecture|Every change is a diff you read|Tests and linters check it|Built to be right and to last" %}

## Where an Agent Helps

A model builder does three things: perceive what is going on in the data, predict what comes next and prototype a solution. An agent can do all three faster than you, so your job moves to asking the right statistical question and judging the answer:

{% include mf-cards.html tone="agent" items="magnifying-glass~Perceive~Which drivers matter, with a model you can interpret|chart-line~Predict~Which cases come next, with a more flexible model|wrench~Prototype~A first version of the calculation or the report, in minutes" %}

Not every idea that works in a demo should be built. Five gates decide whether a model can go live, and each has a different owner:

{% include mf-cards.html tone="you" items="database~Data~Is the data there, clean and allowed to be used?~Data owner|wrench~Technical~Can it be built and run reliably?~Engineering|route~Operational~Does it fit how the team works?~Operations|scale-balanced~Regulatory~Is it allowed, and can it be explained?~Compliance|sitemap~Strategic~Does it serve what the firm wants to be good at?~Management" %}

A useful way to work with an agent is as a colleague, not an oracle. You and the agent each judge the whole problem independently and then compare, so the agent does not just confirm your own view. It also pays to keep doing the hard parts yourself now and then, because the skill to review an agent's work comes from doing that work.

## Quick Start

Every setup needs the same three components:

{% capture parts %}code~{% include tip.html t="python" %} and {% include tip.html t="uv" %}~Python runs the model, and uv manages its version and packages|folder-open~A {% include tip.html t="github" label="GitHub" %} repository~Keeps every change the agent makes, so you can review and undo it|robot~An agent~{% include tip.html t="claudecode" label="Claude Code" %}, {% include tip.html t="codex" label="Codex" %} or {% include tip.html t="copilot" label="GitHub Copilot" %}, which writes the code{% endcapture %}
{% include mf-cards.html tone="data" items=parts %}

The lightest setup is an agent connected to a repository on GitHub, without an editor:

{% include mf-cards.html tone="logic" items="1~Create the repository~An empty GitHub repository for the model|2~Connect the agent~Claude Code or Codex, linked to that repository|3~Describe the task~The agent proposes the change and you review it on GitHub before it lands" %}

The other setup is an editor with the agent as an extension:

{% capture editor %}1~Install {% include tip.html t="vscode" %}~Open your repository in it|2~Add an agent extension~GitHub Copilot, Claude Code or Codex|3~Ask in the chat panel~Describe the task and read the changes the agent made{% endcapture %}
{% include mf-cards.html tone="logic" items=editor %}

These are two good starting points, not the only ones. There are more solutions, such as {% include tip.html t="cursor" %}, and you are entirely free to use whatever works for you. Whatever you pick, the agent should show every change as a diff, ask before it runs commands and work with Git, since reviewing is your part of the job. [Setting up your Project](/modelling/setting-up-your-project) shows how to configure your agent.

Beyond the tools, you need enough Python to follow what the agent writes, the finance knowledge to tell whether a result is plausible, and the judgement to decide what the agent should and should not do.

{: .notice--info}
**New to Python?** A few hours on the free Kaggle courses [Intro to Programming](https://www.kaggle.com/learn/intro-to-programming){: target="_blank"}, [Python](https://www.kaggle.com/learn/python){: target="_blank"} and [Pandas](https://www.kaggle.com/learn/pandas){: target="_blank"} is enough to follow what an agent writes. Skip certifications and books on syntax: you learn to build models by building them.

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
