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

<p class="mi-lead">AI coding agents can write much of the code in a financial model. They cannot decide what a good model looks like, and this guide covers that part. It explains what each piece of a model does and why it is there, and how you steer an agent to build it the way you would.</p>

I have spent thousands of hours building financial models in Python, at financial institutions and in open-source projects like the [Finance Toolkit](/projects/financetoolkit). The structure, the conventions and the testing approach in this guide come from that work, including the mistakes I learned the most from. Each chapter goes deep on one component and shows how to work on it with an agent.

The guide follows one example from start to finish. A fund manager runs an equity fund of EUR 2 billion and wonders whether a simple model can pick better shares. The model gives every company a score for how profitable it is and how much debt it carries, and the fund buys more of the companies that score well and less of those that score badly. Tested on past years, this would have earned 1.0% a year more than the market, before costs. The fund and its figures are an illustration. Whether the model is worth building depends on how much of that 1.0% survives the costs and the real world, and the guide returns to this question at every step.

When an agent writes the code, three things stay with you:

{% include mf-cards.html cols="3" tone="you" items="sitemap~The architecture~Where each calculation lives, and how a change is checked before it reaches the fund.|robot~The agent's brief~Which tasks it gets, with which data, and which parts of the model it never touches.|graduation-cap~The financial theory~Whether the number answers what the fund needs to know. An agent can write a scoring function in an afternoon, but not tell you whether profitability and debt are the right things to score, or whether a 1.0% backtest is a fair guide." %}

## Four Ways to Automate a Decision

What separates the four stages of decision automation is who writes the rules. Each step up finds more in the data and is harder to explain:

{% include mi-stages.html %}

The biggest step is from the second stage to the third. For the share-picking model, a learned score might find weights that fit the years it was built on very well, and that is the risk of {% include tip.html t="overfitting" label="overfitting" %}: its error on the build data keeps falling as it gets more flexible, while its error on new data starts to rise. Only data it has not seen tells you how good it is. Agents make it cheap to try many specifications, and with enough variants one of them looks good by chance.

{% include mi-fit.html %}

## The Journey of a Model

The chapters follow the share-picking model from idea to production: whether it is worth building, how the code is structured and set up, what the models look like and who signs off. One rule runs through all of them: what has one right answer goes into Python code, which returns the same number every time, and the agent gets the rest, such as reading filings, choosing a method and explaining a result.

Start at the beginning, or jump to the question you have right now.

<ol class="mi-journey">
  <li class="mi-end mi-end--start"><span class="mi-end__label">The idea</span> Buy more of the profitable companies with little debt. On past years that earned 1.0% a year extra, before costs.</li>
  <li class="mi-stop">
    <a href="/modelling/getting-started">
      <span class="mi-stop__num" aria-hidden="true">1</span>
      <span class="mi-stop__q">Where do I begin?</span>
      <strong class="mi-stop__title">Getting Started <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">Where an agent helps, and the gates a model has to pass before you build it.</span>
      <span class="mi-stop__tilt"><b>In the example</b> Is there a licence for the company figures the fund wants to score? Without it the project stops here.</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/business-case">
      <span class="mi-stop__num" aria-hidden="true">2</span>
      <span class="mi-stop__q">Is the model worth building?</span>
      <strong class="mi-stop__title">The Business Case <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">What the model is worth at its actual accuracy, and how accurate it has to be to pay off.</span>
      <span class="mi-stop__tilt"><b>In the example</b> If half of the backtest repeats, the model is worth EUR 5.5 million a year after all costs.</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/structure-your-model">
      <span class="mi-stop__num" aria-hidden="true">3</span>
      <span class="mi-stop__q">How should a model be designed?</span>
      <strong class="mi-stop__title">Structure your Model <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">Data, calculations and checks each get their own place, so you can review what the agent writes.</span>
      <span class="mi-stop__tilt"><b>In the example</b> Adding return on equity to the score changes a few named files, in a set order.</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/setting-up-your-project">
      <span class="mi-stop__num" aria-hidden="true">4</span>
      <span class="mi-stop__q">How do I set up the agent?</span>
      <strong class="mi-stop__title">Setting up your Project <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">Instruction files, rules, skills, hooks and MCP servers.</span>
      <span class="mi-stop__tilt"><b>In the example</b> A written rule fixes the definition of return on equity, so the score does not move with the agent's habits.</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/designing-financial-models">
      <span class="mi-stop__num" aria-hidden="true">5</span>
      <span class="mi-stop__q">How do I program the theory?</span>
      <strong class="mi-stop__title">Designing Financial Models <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">The questions an analyst or PM asks, answered with tested code and an agent on top.</span>
      <span class="mi-stop__tilt"><b>In the example</b> Which shares are in the universe, which numbers feed the score, and how far can the 1.0% be trusted?</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/agentic-financial-models">
      <span class="mi-stop__num" aria-hidden="true">6</span>
      <span class="mi-stop__q">How does it work end to end?</span>
      <strong class="mi-stop__title">Agentic Financial Models <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">A factor model, an interest rate hedge and an ALM scenario analysis, built step by step.</span>
      <span class="mi-stop__tilt"><b>In the example</b> A factor model shows how much of a return was already market, size or value.</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/governance">
      <span class="mi-stop__num" aria-hidden="true">7</span>
      <span class="mi-stop__q">What gets it into production?</span>
      <strong class="mi-stop__title">Governance <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">Who signs off, what goes on the model card and what you monitor.</span>
      <span class="mi-stop__tilt"><b>In the example</b> Month by month, the scores show sooner than the return whether the model still works.</span>
    </a>
  </li>
  <li class="mi-end mi-end--finish"><span class="mi-end__label">In production</span> Signed off, monitored and with a plan for when the signal fades.</li>
</ol>

{% include tips-script.html %}
