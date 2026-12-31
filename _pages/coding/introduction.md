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

## About This Guide

You do not need any experience with AI agents to follow along:

{% include mf-cards.html cols="3" tone="you" items="users~Who it is for~Anyone who builds or uses financial models, for example as an analyst, portfolio manager, risk manager or developer.|laptop-code~What you need~Some Python, so that you can read what the agent writes, and the basics of finance. You choose a coding agent in chapter 3.|flag-checkered~What you get~An empty project to start your own model in, three models worked out from question to answer, and the steps to bring a model into use." %}

Words with a dotted line under them have a short explanation, which you see when you point at them or tap them.

## The Example We Follow

A fund manager runs an equity fund of EUR 2 billion and wonders whether a simple model can pick better shares. The model gives every company a score for how profitable it is and how much debt it carries. The fund then buys more of the companies that score well and less of those that score badly. Tested on past years, this would have earned 1.0% a year more than the market, before costs.

This share-picking model returns in every chapter, from the first check on the data to the approval at the end. The fund and its figures are made up, but the questions are the ones you will get with a model of your own. How much of that 1.0% is left after costs, for example, and will it come back in later years?

## Four Ways to Automate a Decision

Not every model needs AI. You can automate a decision in four ways, and the main difference is who writes the rules. With each step the model finds more in the data, but it also becomes harder to explain:

{% include mi-stages.html %}

The share-picking model is of the second kind. The fund writes down how the score is calculated, and the code applies it to every company. The agent helps you to write and use that code, but it does not decide which shares score well.

## What Each Chapter Covers

I follow the same rule in all chapters. Anything with one right answer goes into Python code, which returns the same number every time, and the agent does the rest, such as reading filings, choosing a method and explaining a result.

You can read the chapters in order, or go straight to the one you need:

<ol class="mi-journey">
  <li class="mi-head" aria-hidden="true"><span>Chapter</span><span>In the example</span></li>
  <li class="mi-stop">
    <a href="/modelling/getting-started">
      <span class="mi-stop__num" aria-hidden="true">1</span>
      <strong class="mi-stop__title">Getting Started <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">What an agent does, when plain code is the better choice and when a model should not be built at all.</span>
      <span class="mi-stop__tilt"><b>In the example</b> Is there a licence for the company figures the fund wants to score? Without it the project stops here.</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/structure-your-model">
      <span class="mi-stop__num" aria-hidden="true">2</span>
      <strong class="mi-stop__title">Structure your Model <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">How to divide a model into data, calculations and charts, and how to test and review it.</span>
      <span class="mi-stop__tilt"><b>In the example</b> Adding return on equity to the score changes a few named files, in a set order.</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/setting-up-your-project">
      <span class="mi-stop__num" aria-hidden="true">3</span>
      <strong class="mi-stop__title">Setting up your Project <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">The empty project, with the tools, instructions, rules, skills and hooks that the agent works with.</span>
      <span class="mi-stop__tilt"><b>In the example</b> A written rule fixes the definition of return on equity, so the score is calculated the same way every time.</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/agentic-financial-models">
      <span class="mi-stop__num" aria-hidden="true">4</span>
      <strong class="mi-stop__title">Agentic Financial Models <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">Whether a model is worth building, and then a factor model, an interest rate hedge and a pension fund.</span>
      <span class="mi-stop__tilt"><b>In the example</b> If half of the backtest repeats, the model is worth EUR 5.5 million a year after all costs.</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/production">
      <span class="mi-stop__num" aria-hidden="true">5</span>
      <strong class="mi-stop__title">From Project to Production <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">What it takes to run a model for other people: access, data, releases, scheduled runs and monitoring.</span>
      <span class="mi-stop__tilt"><b>In the example</b> The score runs as a job, and the app shows which run a ranking came from.</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/governance">
      <span class="mi-stop__num" aria-hidden="true">6</span>
      <strong class="mi-stop__title">Governance <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">Who reviews a model, how it is approved and what you keep checking afterwards.</span>
      <span class="mi-stop__tilt"><b>In the example</b> Month by month, the scores show sooner than the return whether the model still works.</span>
    </a>
  </li>
</ol>

{% include tips-script.html %}
