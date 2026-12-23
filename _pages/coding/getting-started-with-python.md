---
title: Getting Started with Python
seo_title: "Python for Financial Modeling: Get Started"
excerpt: "What agentic development is, why writing every line by hand no longer works for financial models, and what you need to start with Python and an AI agent."
description: "Python for financial modeling with AI agents: what agentic development is, where an agent helps, when plain code should decide and what you need to start."
permalink: /modelling/getting-started
guide_published: 2023-11-30
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

More and more financial models in Python are built with an {% include tip.html t="agent" label="AI agent" %}, and that changes what you need to learn. The short version: the agent writes most of the code, you decide what it should do and check what it did, and anything with one right answer stays in plain code.

## What the Agent Does

In agentic development the agent does the hands-on work. It is an {% include tip.html t="llm" %} in a loop with access to your files and a terminal, so it carries on until the task is done, where an autocomplete suggestion only finishes the line you are typing:

{% include mf-flow.html nodes="you~user~You describe~The task|agent~robot~It reads~Your project|agent~code~It changes~Files|logic~gauge-high~It runs~Tests and checks|you~magnifying-glass~You review~The diff" legend="you~You|agent~AI agent|logic~Plain code" %}

If a test fails, the agent reads the error and tries again before you see the result. For financial modelling this moves your time away from typing and looking up syntax, towards deciding what the model should do. I don't think writing every line of a model yourself is a realistic way to work anymore: a model rests on a long tail of libraries, data providers and conventions, and all of it has to be tested, documented and kept up to date.

How does this differ from {% include tip.html t="vibecoding" label="vibe coding" %}? The agent is the same and the rules you work by differ:

{% include mf-split.html ltitle="Agentic development" lsub="The model has to be right next year too" licon="shield-halved" logic="You keep the architecture|You read every change as a diff|Tests and linters check the result" rtitle="Vibe coding" rsub="Fine for a throwaway script" ricon="clock" rtone="you" agent="Whatever runs is accepted|The code often goes unread|Nobody writes a test" %}

A model builder looks for what is going on in the data, predicts what comes next and prototypes a solution. An agent does all three faster than you can, so your job moves to asking the right statistical question and judging the answer. For the share-picking model it can show which drivers seem to matter for returns in a model you can interpret, propose cases to test with a more flexible one and produce a first version of the calculation in minutes. Whether a driver that matters in the data is one the fund can explain to its clients stays your call.

A demo that works does not mean the model should be built. It has to pass five gates, each with its own owner:

{% include mf-gates.html items="Data~Data owner~Is the data there, clean and allowed to be used?|Technical~Engineering~Can the model be built and run reliably?|Operational~The team~Does it fit how the team works?|Regulatory~Compliance~Is it allowed, and can it be explained?|Strategic~Management~Does it serve what the firm wants to be good at?" %}

For the share-picking model the first gate alone can stop the project, if the fund has no licence for the fundamentals it wants to score.

## AI or Logic

Before choosing any tooling, decide what the agent should do at all.

Ask a language model the same question about a share twice and you can get two different numbers. In December 2026 I asked Claude Sonnet 5.5 questions about funds and shares, 20 times each. Pick one and look at how the answers move from one try to the next:

{% include mf-runs.html %}

**Nothing about the prompt changed between tries, and the answer did.** A language model recalls where it should calculate, and nothing in a single answer tells you that the next one will differ. A share's profitability quoted from memory would look plausible, and a backtest built on such figures would look fine until someone ran it again.

A function returns the same output for the same input every time, and an agent works with probabilities. So **anything that can be solved with logic should be**, and one question sorts most tasks:

{% include mf-tree.html question="Can you write a test for it?" yes_title="Plain code" yes_items="Keep the shares that pass a liquidity filter|Compute the profitability ratio|Check that the weights add up to one|Apply the position limit" no_title="The agent" no_items="Read the annual report of a company that changed its accounting|Decide which measure fits the question|Explain why a score moved|Draft the commentary on this month's ranking" %}

The plain code side of that question is not something you have to write from nothing. In finance much of it exists already, and most questions need two things: which companies, and which numbers. I built two open-source projects for those. The {% include tip.html t="finance-database" %} finds the companies and the {% include tip.html t="finance-toolkit" %} calculates the metrics, both with logic that gives the same answer every time. The agent's side stays what it was: understanding your question, choosing what to call and explaining the result.

The two sides then meet in a single question. Ask to compare the large Dutch banks and it runs like this:

{% include mf-flow.html nodes="you~user~You ask~Compare the large Dutch banks|agent~robot~Agent chooses~Which tools, which measures|data~database~Screen~Finds the banks|logic~calculator~Calculate~Calculates the ratios|agent~robot~Agent explains~What the numbers mean" legend="you~You|agent~AI agent|data~Finance Database|logic~Finance Toolkit" %}

When the agent writes code, tests and your review check it. When it runs the analysis, the numbers come from the tools. Before building any of this, check that the model is worth it, which [Is a Model Worth Building?](/modelling/agentic-financial-models#is-a-model-worth-building) works through.

{% include tips-script.html %}
