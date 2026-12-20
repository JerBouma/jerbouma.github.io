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

More and more financial models in Python are built with an {% include tip.html t="agent" label="AI agent" %}, and that changes what you need to learn. This page explains what agentic development is, why I think it is the realistic way to build a model, what you need to start, and where the agent should step aside for plain code.

## What Is Agentic Development?

Agentic development means building software with an AI agent that does the hands-on work. You describe a task, and the agent reads your project, writes or changes files, runs commands and tests, looks at the result and tries again until the task is done. The agent is an {% include tip.html t="llm" %} in a loop, with access to your files and a terminal. An autocomplete suggestion only completes the line you are typing. The agent carries on until the task is finished.

For financial modelling in Python this changes where your time goes. You spend less of it typing and looking up syntax, and more of it deciding what the model should do and checking that it does it. I don't think writing every line of a model yourself is a realistic way to work anymore. A financial model rests on a long tail of libraries, data providers and conventions, and it has to be tested, documented and kept up to date. An agent handles that tail well, and anyone doing it by hand will fall behind. Writing code by hand still builds understanding, so the basics below stay in this guide. You learn them to judge what the agent writes.

How does this differ from {% include tip.html t="vibecoding" label="vibe coding" %}? The agent is the same. What changes is the set of rules you work by. Vibe coding accepts whatever runs, often with code nobody reads and no tests beyond a glance, which is fine for a throwaway script. Agentic development keeps the architecture in your hands, reads every change as a diff and lets tests and linters check the result, so the model is built to be right and to last. For the quality tilt that difference matters the first time someone else has to change the scoring rule and needs to know what the old one did.

## Where an Agent Helps

A model builder does three things: perceive what is going on in the data, predict what comes next and prototype a solution. An agent can do all three faster than you, so your job moves to asking the right statistical question and judging the answer. For the quality tilt, the agent can look at which drivers seem to matter for returns, using a model you can interpret. It can propose which cases to test next with a more flexible model, and it can produce a first version of the calculation or the report in minutes. The judgement stays with you, for example on whether a driver that matters in the data is one the fund can explain to its clients.

A demo that works does not mean the model should be built. Five gates decide whether a model can go live, and each has its own owner. The idea starts with you or your firm, and then it has to pass the data gate, which asks whether the data is there, clean and allowed to be used. The data owner answers that one. The technical gate asks whether the model can be built and run reliably, which is for engineering. The operational gate asks whether it fits how the team works, the regulatory gate whether it is allowed and can be explained, which is compliance's question, and the strategic gate whether it serves what the firm wants to be good at, which management answers. For the quality tilt, the data gate alone can stop the project if the fund has no licence for the fundamentals it wants to score.

A useful way to work with an agent is to treat it as a colleague. You and the agent each judge the whole problem on your own and then compare notes, so the agent does not simply confirm your view. Keep doing the hard parts yourself now and then as well, because reviewing an agent's work is a skill you only build by doing that work.

## Quick Start

Every setup needs the same three things. You need {% include tip.html t="python" %} with {% include tip.html t="uv" %} to run the model, a {% include tip.html t="github" label="Git repository" %} that records every change, and an agent such as {% include tip.html t="claudecode" label="Claude Code" %}, {% include tip.html t="codex" label="Codex" %} or {% include tip.html t="copilot" label="GitHub Copilot" %} that writes the code. The agent can run in a terminal, in an editor such as {% include tip.html t="vscode" %} or {% include tip.html t="cursor" %}, or next to your repository on GitHub. Use whatever suits you.

The working rhythm matters most: you describe the task, the agent proposes a change, and you review it before it lands. Choose an agent that shows every change as a diff, asks before it runs commands and works with Git, because reviewing is your part of the job. A good first task for the quality tilt is one small function that ranks shares on profitability, with a test that checks the ranking on five made-up companies. [Setting up your Project](/modelling/setting-up-your-project) shows how to configure the agent so that it follows this rhythm every time.

Beyond the tools, you need enough Python to follow what the agent writes. You also need the finance knowledge to tell whether a result is plausible, and the judgement to decide what the agent gets to do.

{: .notice--info}
**New to Python?** A few hours on the free Kaggle courses [Intro to Programming](https://www.kaggle.com/learn/intro-to-programming){: target="_blank"}, [Python](https://www.kaggle.com/learn/python){: target="_blank"} and [Pandas](https://www.kaggle.com/learn/pandas){: target="_blank"} is enough to follow what an agent writes. You can skip certificates and syntax books, because you learn to build models by building them.

## AI or Logic

One question comes before any tooling: what should the agent do at all? A short test shows why that matters.

### Noise from Free Thinking

I asked a current language model five questions, 20 times each, on its own and with the Finance Toolkit connected: the return of an energy fund, the volatility of Nvidia, the beta of Tesla, the Value at Risk of the Nasdaq-100 fund and the Sharpe ratio of gold. With the tools, every answer was identical. On its own, the answers moved from run to run and were wrong in a consistent direction. The tabs show every run:

{% include ft-chart.html id="noise-xle" src="/assets/data/modelling-charts.json" label="Answers to five questions in 20 runs each, with and without the Finance Toolkit" %}

**On its own the model never matched the exact figure for the energy fund, Nvidia or Tesla, and only in 5 of 20 runs for the Nasdaq-100 fund and 1 of 20 for gold.** The language model does not calculate. It recalls, so the noise shows up where its memory is blurry, and nothing in the answer says so. That matters for the quality tilt. Asked for the profitability of a share, a model can produce a plausible figure from memory, and a backtest built on such figures would look fine until someone checked it. The figure has to come from a calculation that returns the same result on every run.

### Logic and Agents Apart

An agent works with probabilities, so the same question can come back with a different answer. A function returns the same output for the same input, every time. That is why the two have to stay separate, and why **whatever can be solved with logic should be solved with logic**. Every step you give an agent, rather than code, adds variation and waiting time, and leaves a result you have to check again.

A simple test sorts most tasks. Could you write a test for it? If yes, use logic. If no, use the agent. For the fund, selecting the shares that pass a liquidity filter, computing the profitability ratio, checking that the weights add up to one and applying the position limit are all logic, because each has one right answer that a test can check. Reading the annual report of a company that changed its accounting, deciding which measure fits the question and explaining why a score moved are agent work, because the answer depends on judgement that a test cannot fully capture.

The [Finance Database](/projects/financedatabase) selects the companies and the [Finance Toolkit](/projects/financetoolkit) calculates the metrics, so the agent calls them instead of recalling companies or doing arithmetic. A question about the large Dutch banks then flows like this:

{% include mf-flow.html nodes="you~user~You ask~Compare the large Dutch banks|agent~robot~Agent chooses~Which tools, which measures|data~database~Screen~Finds the banks|logic~calculator~Calculate~Calculates the ratios|agent~robot~Agent explains~What the numbers mean" legend="you~You|agent~AI agent|data~Finance Database|logic~Finance Toolkit" %}

When the agent writes code, tests and your review protect you. When it runs the analysis, the tools protect you, because they return the numbers rather than the agent producing them.

Logic needs somewhere to live before an agent can use it. The next page shows how to give a model a short, predictable structure.

[Structure your Model](/modelling/structure-your-model){: .btn .btn--info .btn--large .align-center}

{% include ft-charts-script.html %}
{% include tips-script.html %}
