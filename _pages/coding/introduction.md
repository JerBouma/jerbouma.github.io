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

<p class="mi-lead">AI coding agents can write much of the code in a financial model. You still have to know what a good model looks like, and that is what this guide is about. It explains what each piece of a model does and why it is there, and how to work with an agent so that it builds the model the way you want it.</p>

I have spent thousands of hours building financial models in Python, at financial institutions and in open-source projects like the {% include tip.html t="finance-toolkit" %}. The structure, the conventions and the testing approach in this guide come from that work, and also from the mistakes I made along the way. Each chapter covers one component and shows how to work on it with an agent.

The guide follows one example from start to finish. A fund manager runs an equity fund of EUR 2 billion and wonders whether a simple model can pick better shares. The model gives every company a score for how profitable it is and how much debt it carries, and the fund buys more of the companies that score well and less of those that score badly. Tested on past years, this would have earned 1.0% a year more than the market, before costs. The fund and its figures are an illustration. How much of that 1.0% is left after costs, and whether it comes back in later years, decides if the model is worth building. You will see this question return in most of the chapters.

When an agent writes the code, there are three things you still decide yourself:

{% include mf-cards.html cols="3" tone="you" items="sitemap~The architecture~Where each calculation lives, and how a change is checked before it reaches the fund.|robot~The agent's brief~Which tasks it gets, with which data, and which parts of the model it never touches.|graduation-cap~The financial theory~Which measures belong in the score, and whether the result answers the fund's question." %}

## Four Ways to Automate a Decision

The main difference between the four is who writes the rules. With each step the model finds more in the data, but it also becomes harder to explain:

{% include mi-stages.html %}

The biggest step is from the second stage to the third. For the share-picking model, a learned score might fit the years it was built on very well and still do badly afterwards. This is called {% include tip.html t="overfitting" label="overfitting" %}: as the model gets more flexible, its error on the build data keeps falling while its error on new data starts to rise. You therefore have to test it on data it has not seen. With an agent it is also very easy to try a lot of variants, and if you try enough of them, one will look good by chance.

{% include mi-fit.html %}

## The Journey of a Model

The chapters follow the share-picking model from idea to production: how the code is structured and set up, whether a model is worth building, what the models look like, what they need in production and who signs off. I follow the same rule in all of them. Anything with one right answer goes into Python code, which returns the same number every time, and the agent does the rest, such as reading filings, choosing a method and explaining a result.

You can read them in order, or go straight to the question you have:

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
    <a href="/modelling/structure-your-model">
      <span class="mi-stop__num" aria-hidden="true">2</span>
      <span class="mi-stop__q">How should a model be designed?</span>
      <strong class="mi-stop__title">Structure your Model <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">Data, calculations and checks each get their own place, so you can review what the agent writes.</span>
      <span class="mi-stop__tilt"><b>In the example</b> Adding return on equity to the score changes a few named files, in a set order.</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/setting-up-your-project">
      <span class="mi-stop__num" aria-hidden="true">3</span>
      <span class="mi-stop__q">How do I set up the agent?</span>
      <strong class="mi-stop__title">Setting up your Project <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">The agent gets tools for formulas and data, and the instructions to use them.</span>
      <span class="mi-stop__tilt"><b>In the example</b> A written rule fixes the definition of return on equity, so the score is calculated the same way every time.</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/agentic-financial-models">
      <span class="mi-stop__num" aria-hidden="true">4</span>
      <span class="mi-stop__q">How does it work end to end?</span>
      <strong class="mi-stop__title">Agentic Financial Models <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">Whether a model is worth building, then a factor model, an interest rate hedge and an ALM scenario analysis.</span>
      <span class="mi-stop__tilt"><b>In the example</b> If half of the backtest repeats, the model is worth EUR 5.5 million a year after all costs.</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/production">
      <span class="mi-stop__num" aria-hidden="true">5</span>
      <span class="mi-stop__q">What does it take to run it for others?</span>
      <strong class="mi-stop__title">From Project to Production <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">Access, data, CI/CD, scheduled runs, agents and apps, and monitoring.</span>
      <span class="mi-stop__tilt"><b>In the example</b> The score runs as a job, and the app shows which run a ranking came from.</span>
    </a>
  </li>
  <li class="mi-stop">
    <a href="/modelling/governance">
      <span class="mi-stop__num" aria-hidden="true">6</span>
      <span class="mi-stop__q">What has to be signed off?</span>
      <strong class="mi-stop__title">Governance <i class="fas fa-arrow-right" aria-hidden="true"></i></strong>
      <span class="mi-stop__text">Who signs off, what goes on the model card and what you monitor.</span>
      <span class="mi-stop__tilt"><b>In the example</b> Month by month, the scores show sooner than the return whether the model still works.</span>
    </a>
  </li>
  <li class="mi-end mi-end--finish"><span class="mi-end__label">In production</span> Signed off, monitored and with a plan for when the signal fades.</li>
</ol>

{% include tips-script.html %}
