---
title: Financial Modelling with Python
seo_title: Financial Modelling with Python and AI Agents | Modelling
excerpt: "How financial models are built today with agentic development: what you own, when plain code should decide instead of the AI agent, how to structure and set up a Python model, and the financial models of asset management."
description: "A guide to financial modelling in Python with AI agents (agentic development): what an LLM should and should not do, how to structure, set up and test a model, and the models of asset management, ALM and treasury."
permalink: /modelling/introduction
classes: wide-sidebar modelling-intro
redirect_from:
  - /modelling
author_profile: false
sidebar:
  nav: "modelling"
---

<p class="mi-lead">AI coding agents now write most of the code in a financial model. What they can't do for you is decide what a good model looks like. This guide is about exactly that: what every part of a model does, why it is there, and how you steer an agent to build it the way you would. That is agentic development applied to financial modelling in Python.</p>

I have spent thousands of hours building financial models in Python, at financial institutions and in open-source projects like the [Finance Toolkit](/projects/financetoolkit). The structure, the conventions and the testing approach in this guide come from that work, including the mistakes I learned the most from. Each chapter explains one component in depth, and how you work on it together with an agent.

## What You Own

When an agent writes the code, three things stay with you:

{% include mf-cards.html tone="you" items="sitemap~Architecture~Where every calculation lives and how a change gets checked|robot~AI decisions~Which tasks an agent gets, with which data, and what it never touches|graduation-cap~Financial theory~Whether the number in front of you answers the question" %}

## Four Ways to Automate a Decision

Decision automation has gone through four stages, and they differ in who writes the rules:

{% include mf-cards.html tone="logic" cols="2" items="1~Rules on paper~A person writes the rules and applies them by hand|2~Expert systems~The same rules in software, as a hand-coded decision tree|3~Machine learning~The rules are learned from data by minimising an error|4~Deep learning~Neural networks with many layers, the basis of language models" %}

The shift that matters is from the second stage to the third: parameters are inferred from data instead of written down. A learned model comes with an error rate, and with the risk of {% include tip.html t="overfitting" label="overfitting" %}: its error on the data it was built on keeps falling, while its error on new data turns up again. Only data it has not seen tells you how good it is. Agents make it cheap to try a specification, which raises the need to judge the results statistically instead of lowering it.

## AI and Logic

In a model built today the pieces fit together like this:

{% include mf-flow.html nodes="you~graduation-cap~Financial theory~You decide what a number means|logic~code~Logic base~Tested code: data, calculations and checks|agent~robot~Agent~Reads, judges, chooses, explains|you~user~Review~You check what reaches a decision" legend="you~You|logic~Code|agent~AI agent" %}


An {% include tip.html t="agent" label="AI agent" %} works with probabilities, because it is built on a {% include tip.html t="llm" label="large language model" %}. Python code returns the same number every time. Logic should do whatever has one right answer, and the agent handles the rest. [Getting Started](/modelling/getting-started#ai-or-logic) shows how much that matters.

## The Journey of a Model

Each chapter builds on the previous one. Start at the beginning, or jump to the question you have right now.

<div class="mi-path">
  {%- assign steps = "getting-started|Getting Started|Where do I begin?|Where an agent helps, which feasibility gates a model has to pass, what you need to start and where AI ends and logic begins.|fa-graduation-cap;business-case|The Business Case|Is the model worth building?|Value at the model's accuracy, what a perfect model would be worth and the accuracy it needs to pay.|fa-coins;structure-your-model|Structure your Model|How should a model be designed?|A short model-view-controller structure, how the layers link, the tests you give an agent and how to review its code.|fa-sitemap;setting-up-your-project|Setting up your Project|How do I set up the agent?|Instruction files, rules, skills, hooks and MCP servers, and how best practices become rules, hooks and skills.|fa-folder-open;designing-financial-models|Designing Financial Models|How do I program the theory?|Questions an analyst or PM would ask, answered by tested logic with an agent on top, honest evaluation, and platforms like Azure and Databricks.|fa-chart-line;governance|Governance|What gets it into production?|A nine-item checklist, nine risks with an owner, guardrails and how to treat a language model like a fallible employee.|fa-scale-balanced;agentic-financial-models|Agentic Financial Models|How does it work end to end?|How a language model works, then a factor model, an interest rate hedge and an ALM scenario analysis, built step by step.|fa-robot" | split: ";" %}
  {%- for s in steps %}{% assign f = s | split: "|" %}
  <a class="mi-step" href="/modelling/{{ f[0] }}">
    <span class="mi-step__top"><i class="fas {{ f[4] }}" aria-hidden="true"></i><span class="mi-step__num">{{ forloop.index }}</span></span>
    <span class="mi-step__q">{{ f[2] }}</span>
    <strong class="mi-step__title">{{ f[1] }}</strong>
    <span class="mi-step__text">{{ f[3] }}</span>
    <span class="mi-step__more">Read chapter <i class="fas fa-arrow-right" aria-hidden="true"></i></span>
  </a>
  {%- endfor %}
</div>
{% include tips-script.html %}
