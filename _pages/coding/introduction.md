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

{% include mi-banner.html %}

<p class="mi-lead">A financial model takes data and assumptions and turns them into a number that you can use in a decision, such as what a company is worth or how much interest rate risk to hedge. This guide explains how to build such a model in Python together with an AI agent, from the first idea until other people work with it.</p>

An agent can write much of the code these days, but you still have to know what a good model looks like. Each chapter therefore explains what a part of the model does and why it is there, and then how you work on it with an agent. The structure, the conventions and the testing approach come from the thousands of hours I have spent building financial models in Python, at financial institutions and in open-source projects like the {% include tip.html t="finance-toolkit" %}, and also from the mistakes I made along the way.

Words with a dotted line under them have a short explanation, which you see when you point at them or tap them. You do not need any experience with AI agents to follow along:

{% include mf-cards.html cols="3" tone="you" items="users~Who it is for~Anyone who builds or uses financial models, for example as an analyst, portfolio manager, risk manager or developer.|laptop-code~What you need~Some Python, so that you can read what the agent writes, and the basics of finance. You choose a coding agent in chapter 3.|flag-checkered~What you get~An empty project to start your own model in, three models worked out from question to answer, and the steps to bring a model into use." %}

I use the same example throughout the guide. The manager of an equity fund of EUR 2 billion wonders whether a simple model can pick better shares. The model gives each company a score for how profitable it is and how much debt it carries, and the fund buys more of the companies that score well. On past years this would have earned 1.0% a year more than the market, before costs. The fund and its figures are made up, but you will get the same questions with a model of your own, such as how much of that 1.0% is left after costs.

I also follow the same rule in all chapters. Anything with one right answer goes into Python code, which returns the same number every time, and the agent does the rest, such as reading filings, choosing a method and explaining a result.

You can read the chapters in order, or go straight to the one you need.

{% include tips-script.html %}
