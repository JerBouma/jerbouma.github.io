---
title: Getting Started with Python
seo_title: "Python for Financial Modeling: Get Started"
excerpt: "What agentic development is, why writing every line by hand no longer works for financial models, and what you need to start with Python and an AI agent."
description: "Python for financial modeling with AI agents: what agentic development is, where an agent helps, when plain code should decide and what you need to start."
permalink: /modelling/getting-started
guide_published: 2023-11-30
classes: wide-sidebar modelling-intro
author_profile: false
sidebar:
  nav: "modelling"
---

More and more financial models in Python are built with an {% include tip.html t="agent" label="AI agent" %}. The agent writes most of the code, while you decide what it should do and check what it did. Anything with one right answer stays in plain code.

## Four Ways to Automate a Decision

Not every model needs AI. You can automate a decision in four ways, and the main difference is who writes the rules. With each step the model finds more in the data, but it also becomes harder to explain:

{% include mi-stages.html %}

The {% include tip.html t="sharemodel" label="share-picking model" %} is of the second kind. The fund writes down how the score is calculated, and the code applies it to every company. The agent helps you to write and use that code, but it does not decide which shares score well.

## Building with AI or AI in the Model

You can use AI to build a model, and you can use AI as a part of the model. These are two different choices. In agentic development the agent writes the code, and the finished model runs without it. The share-picking model in this guide is built that way, so it gives the same score every time. It is different when the score itself comes from AI, for example from a language model that reads the annual reports. That AI then runs every time you use the model, and its mistakes end up in the score:

{% include mf-split.html ltitle="AI builds the model" lsub="Agentic development" licon="robot" logic="The agent writes the code and the tests|The finished model runs without it|You review the code when it changes" rtitle="AI is in the model" rsub="Machine learning or a language model" ricon="brain" agent="It gives part of the answer in every run|A language model can answer differently the next time|You keep testing the answers while the model is in use" %}

You can do one without the other. An agent can build a model that has no AI in it, and you can write a machine learning model by hand. Most of this guide is about the first kind. An agent can also run a finished model for you and explain what comes out. The calculation then stays in the code, but you still have to check the explanation, and [Governance](/modelling/governance#testing-an-agent) shows how to test that.

## What the Agent Does

In agentic development the agent does the hands-on work. It is an {% include tip.html t="llm" %} in a loop with access to your files and a terminal, so it carries on until the task is done, where an autocomplete suggestion only finishes the line you are typing:

{% include mf-flow.html nodes="you~user~You describe~The task|agent~robot~It reads~Your project|agent~code~It changes~Files|logic~gauge-high~It runs~Tests and checks|you~magnifying-glass~You review~The diff" legend="you~You|agent~AI agent|logic~Plain code" %}

If a test fails, the agent reads the error and tries again before you see the result. For financial modelling this means that you spend less time on typing and looking up syntax, and more on what the model should do. I don't think it is realistic anymore to write every line of a model yourself. You need quite a lot of libraries, data providers and conventions, and all of it has to be tested, documented and kept up to date.

This is different from {% include tip.html t="vibecoding" label="vibe coding" %}. You may well use the same agent for both, but you work with stricter rules:

{% include mf-split.html ltitle="Agentic development" lsub="The model has to be right next year too" licon="shield-halved" logic="You keep the architecture|You read every change as a diff|Tests and linters check the result" rtitle="Vibe coding" rsub="Fine for a throwaway script" ricon="clock" rtone="you" agent="Whatever runs is accepted|The code often goes unread|Nobody writes a test" %}

An agent can explore the data, make a prediction and build a first version a lot faster than you can. Your own work is then mostly about asking the right statistical question and judging the answer. For the {% include tip.html t="sharemodel" label="share-picking model" %} it can show which drivers seem to matter for returns in a model you can interpret, propose cases to test with a more flexible one and produce a first version of the calculation in minutes. You still have to decide whether the fund can explain such a driver to its clients.

Getting a demo to work is quite easy with an agent, so first check whether the model should be built at all. It has to pass five gates, each with its own owner:

{% include mf-gates.html items="Data~Data owner~Is the data there, clean and allowed to be used?|Technical~Engineering~Can the model be built and run reliably?|Operational~The team~Does it fit how the team works?|Regulatory~Compliance~Is it allowed, and can it be explained?|Strategic~Management~Does it serve what the firm wants to be good at?" %}

The share-picking model can already fail at the first gate, if the fund has no licence for the fundamentals it wants to score.

## AI or Logic

Before you choose any tools, decide what the agent should do and what it should not do.

Ask a language model the same question about a share twice and you can get two different numbers. In December 2026 I asked Claude Sonnet 5.5 questions about funds and shares, 20 times each. Pick one and look at how the answers move from one try to the next:

{% include mf-runs.html %}

**Nothing about the prompt changed between tries, but the answer did.** A language model answers such a question from memory while it should calculate, and from a single answer you cannot tell that the next one will be different. If it quotes the profitability of a company from memory, the figure will look plausible. The same goes for a backtest that is built on such figures, until someone runs it again.

A function always returns the same output for the same input, while an agent works with probabilities. **If you can solve something with logic, use logic.** For most tasks one question is enough to decide:

{% include mf-tree.html question="Can you write a test for it?" yes_title="Plain code" yes_items="Keep the shares that pass a liquidity filter|Compute the profitability ratio|Check that the weights add up to one|Apply the position limit" no_title="The agent" no_items="Read the annual report of a company that changed its accounting|Decide which measure fits the question|Explain why a score moved|Draft the commentary on this month's ranking" %}

You do not have to write all of that plain code yourself, since in finance much of it exists already. Most questions are about which companies to look at and which numbers to calculate, and I built two open-source projects for this. The {% include tip.html t="finance-database" %} finds the companies and the {% include tip.html t="finance-toolkit" %} calculates the metrics, both with logic that gives the same answer every time. The agent still has to understand your question, choose what to call and explain the result.

For example, this is what happens when you ask it to compare the large Dutch banks:

{% include mf-flow.html nodes="you~user~You ask~Compare the large Dutch banks|agent~robot~Agent chooses~Which tools, which measures|data~database~Screen~Finds the banks|logic~calculator~Calculate~Calculates the ratios|agent~robot~Agent explains~What the numbers mean" legend="you~You|agent~AI agent|data~Finance Database|logic~Finance Toolkit" %}

The code that the agent writes is checked by the tests and by your own review, and when it runs an analysis the numbers come from the tools. Before you build any of this, check that the model is worth it. The [business case](/modelling/agentic-financial-models#is-a-model-worth-building) of the {% include tip.html t="sharemodel" label="share-picking model" %} shows how to do that.

{% include tips-script.html %}
