---
title: Financial Modelling with Python
seo_title: "Financial Modeling with Python and AI Agents"
excerpt: "How financial models are built today with agentic development: what you own, when plain code should decide instead of the AI agent, how to structure and set up a Python model, and the financial models of asset management."
description: "A guide to financial modeling in Python with AI agents: what the agent should build, how to structure, set up and test the model, and where plain code decides."
permalink: /modelling/introduction
guide_published: 2023-11-30
classes: wide-sidebar modelling-intro
redirect_from:
  - /modelling
author_profile: false
sidebar:
  nav: "modelling"
---

<p class="mi-lead">AI coding agents can write much of the code in a financial model, but they can't decide what a good model looks like. This guide covers that part. It explains what each piece of a model does and why it is there, and how you steer an agent to build it the way you would. The result is agentic development applied to financial modelling in Python.</p>

I have spent thousands of hours building financial models in Python, at financial institutions and in open-source projects like the [Finance Toolkit](/projects/financetoolkit). The structure, the conventions and the testing approach in this guide come from that work, including the mistakes I learned the most from. Each chapter goes deep on one component and shows how to work on it with an agent.

The guide follows one example from start to finish. A fund manager runs an equity fund of EUR 2 billion and wants to try a quality tilt. A model scores each share on profitability and balance sheet strength, and the portfolio leans toward the shares with the best scores. A backtest of that idea returns 1.0% a year before costs. The fund and its figures are an illustration. Whether the fund should build the model at all depends on what survives the costs, the doubts about the backtest and the real world, and the guide returns to these numbers at every step.

## What You Own

When an agent writes the code, three things stay with you:

{% include mf-cards.html cols="3" tone="you" items="sitemap~The architecture~Where each calculation lives, and how a change is checked before it reaches the fund.|robot~The agent's brief~Which tasks it gets, with which data, and which parts of the model it never touches.|graduation-cap~The financial theory~Whether the number answers what the fund needs to know. An agent can write a scoring function in an afternoon, but not tell you whether profitability and balance sheet strength are the right things to score, or whether a 1.0% backtest is a fair guide." %}

## Four Ways to Automate a Decision

What separates the four stages of decision automation is who writes the rules:

{% include mf-cards.html cols="2" tone="logic" items="1~Rules on paper~A person reads a policy and applies it by hand, the way a clerk once worked through a credit manual.|2~Hand-coded rules~The same rules in software as a decision tree, so the checklist runs without the clerk.|3~Machine learning~Nobody writes the rules. The model learns its parameters from data by minimising an error, so the data decides how much each signal counts.|4~Deep learning~Neural networks with many layers, the technique behind the language models you will meet in this guide." %}

The move that matters most is from the second stage to the third. For the quality tilt, a learned scoring model might find weights that fit the years it was built on very well, and that is the risk of {% include tip.html t="overfitting" label="overfitting" %}: its error on the build data keeps falling as it gets more flexible, while its error on new data starts to rise. Only data it has not seen tells you how good it is. Agents make it cheap to try many specifications, so try enough variants and one will look good by chance.

## AI and Logic

The line between the agent and the code is the last thing to settle before the chapters begin. An {% include tip.html t="agent" label="AI agent" %} works with probabilities, because it is built on a {% include tip.html t="llm" label="large language model" %}. Python code returns the same number every time. So the logic should do whatever has one right answer, such as a ratio, a return or the check that the weights add up to one, and the agent handles the rest: reading the filings, choosing the method and explaining what the result means. [Getting Started](/modelling/getting-started#ai-or-logic) puts that line to a test, and the chapters after it keep returning to it.

## The Journey of a Model

The chapters follow the quality tilt from idea to production. The Business Case shows EUR 5.5 million net a year at a 50% haircut on the backtest, with a break-even when 22.5% of it holds, and the later chapters build, set up, check and govern the model that earns it.

Start at the beginning, or jump to the question you have right now.

<div class="mi-path">
  {%- assign steps = "getting-started|Getting Started|Where do I begin?|Where an agent helps, which feasibility gates a model has to pass, what you need to start and where AI ends and logic begins.|fa-graduation-cap;business-case|The Business Case|Is the model worth building?|What the model is worth at its actual accuracy, what a perfect model would be worth, and how accurate it has to be to pay off.|fa-coins;structure-your-model|Structure your Model|How should a model be designed?|A short model-view-controller structure, how the layers connect, the tests you give an agent, and how to review its code.|fa-sitemap;setting-up-your-project|Setting up your Project|How do I set up the agent?|The instruction files, rules, skills, hooks and MCP servers, and how to turn a best practice into a rule, hook or skill.|fa-folder-open;designing-financial-models|Designing Financial Models|How do I program the theory?|The questions an analyst or PM asks, answered with tested logic and an agent on top. It covers an honest evaluation and platforms such as Azure and Databricks.|fa-chart-line;agentic-financial-models|Agentic Financial Models|How does it work end to end?|How a language model works, then a factor model, an interest rate hedge and an ALM scenario analysis, built step by step.|fa-robot;governance|Governance|What gets it into production?|Who signs off, the model card, monitoring, and what happens when the signal fades.|fa-scale-balanced" | split: ";" %}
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

The first chapter, Getting Started, is the place to go next, because it sets the ground rules for everything the agent will write.
{% include tips-script.html %}
