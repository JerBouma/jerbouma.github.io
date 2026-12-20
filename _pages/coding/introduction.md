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

## AI and Logic

The pieces fit together like this:

{% include mf-flow.html nodes="you~graduation-cap~Financial theory~You decide what a number means|logic~code~Logic base~Tested code: data, calculations and checks|agent~robot~Agent~Reads, judges, chooses, explains|you~user~Review~You check what reaches a decision" legend="you~You|logic~Code|agent~AI agent" %}


An {% include tip.html t="agent" label="AI agent" %} works with probabilities, because it is built on a {% include tip.html t="llm" label="large language model" %}. Python code returns the same number every time. Logic should do whatever has one right answer, and the agent handles the rest. [Getting Started](/modelling/getting-started#ai-or-logic) shows how much that matters.

## The Journey of a Model

Each chapter builds on the previous one. Start at the beginning, or jump to the question you have right now.

<div class="mi-path">
  {%- assign steps = "getting-started|Getting Started|Where do I begin?|What agentic development is, its advantages and risks, what you need to start and where AI ends and logic begins.|fa-graduation-cap;structure-your-model|Structure your Model|How should a model be designed?|A short model-view-controller structure, how the layers link, the conventions and tests you give an agent and how to review its code.|fa-sitemap;setting-up-your-project|Setting up your Project|How do I set up the agent?|Your editor and agent, instruction files, rules, skills, hooks and MCP servers, and how best practices become rules, hooks and skills.|fa-folder-open;designing-financial-models|Designing Financial Models|How do I program the theory?|Questions an analyst or PM would ask, answered by tested logic with an agent on top: every asset class, SAA, TAA, ALM and treasury, on platforms like Azure and Databricks.|fa-chart-line;agentic-financial-models|Agentic Financial Models|What does the agent do on top?|The principles behind those flows: where the line between agent and logic goes, workflow or agent, and how to measure reliability and accuracy.|fa-robot" | split: ";" %}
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
