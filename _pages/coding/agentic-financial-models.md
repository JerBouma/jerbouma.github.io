---
title: Agentic Financial Models
seo_title: "Building Financial Models with AI Agents"
excerpt: "Three worked agentic models, a factor model, an interest rate hedge and an ALM scenario analysis: how to approach each one, what the agent does, what stays in code and how it runs on Azure and Databricks."
description: "Building financial models with AI agents: a factor model, an interest rate hedge and an ALM scenario analysis, built in Python on top of tested logic."
permalink: /modelling/agentic-financial-models
redirect_from:
  - /modelling/designing-ai-models
guide_published: 2026-12-20
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

Three models cover most of what an agent has to handle: a factor model that explains where a return comes from, a hedging model that removes a risk, and an ALM scenario analysis that shows what happens to a balance sheet. The split from the earlier chapters holds in each: you set the question and judge the result, the agent finds the data and explains, and code does every calculation. Each model ends with the building blocks you would use on {% include tip.html t="azure" label="Azure" %} and {% include tip.html t="databricks" label="Databricks" %}, or on GitHub if you work on your own.

## How a Language Model Reads Text {#how-a-language-model-works}

A language model turns text into numbers, called {% include tip.html t="embedding" label="embeddings" %}, so that similar meanings end up close together. It writes the answer one likely word at a time, and its context window has a size limit and a cost. It writes the most plausible text, not a verified one, so an agent can sound certain and be wrong, which is why the numbers in this chapter come from code. Reading text has four layers. Start with the first and stop as early as the question allows, because each layer costs more and is harder to check:

{% include mf-ladder.html items="magnifying-glass~Word search~Counts how often words occur~Easiest to check|list-check~Topic modelling~Groups documents by the words they share|sliders~Embeddings~Compares meaning, not words|comments~Generation~Writes an answer in prose~Hardest to check" %}

Models also read charts and tables, but a table is still text to them, so check its figures against the source.

## A Factor Model: Where Does a Return Come From?

A factor model splits the return of a share or fund into exposure to known drivers, such as the market, size and value, and a remainder that none of them explains, the alpha. The question is whether the long record of Berkshire Hathaway is skill or just exposure to factors. The steps:

{% include mf-steps.html items="you~Fix the question~Berkshire Hathaway (BRK-B), 2005 to 2025, with the five Fama and French factors. Fix all three before you ask, or the agent picks its own.|agent~Collect and align the data~Daily returns from the Finance Toolkit and the factor returns of the Kenneth French data library, on the same days, minus the risk-free rate.~~Look at the first and last dates the agent reports. A series that starts a month late changes the result without any error message.|logic~Run the regression~The factors explain 53% of the variation, and a market loading of 0.70 fits a share that moves less than the market. The alpha is annualised and tested with standard errors that allow for autocorrelation, so a lucky stretch is not mistaken for skill.|agent~Write the finding~A note for a portfolio manager, using only the figures the code returned.~~Every number in the text must appear in the output. If one does not, the text is wrong.|you~Judge the conclusion~Repeat the regression with the four factor model of Carhart and see whether the answer changes." %}

The loadings show what the return is made of. Berkshire moves less than the market, leans toward value and away from small and profitable companies:

{% include ft-chart.html id="model-factor" src="/assets/data/modelling-charts.json" label="Factor loadings of Berkshire Hathaway" %}

**A positive alpha only counts when it is large compared with its uncertainty, and here it is not.** The alpha is 4.2% a year, but its own uncertainty is wide enough that the result could simply be chance. The factor set comes from [Fama and French (2015)](https://doi.org/10.1016/j.jfineco.2014.10.010){: target="_blank"} and is one of several that could be used, which is itself a choice to report.

On Azure and Databricks the tables sit in Delta Lake, the regression runs as a scheduled job and MLflow keeps every run. On GitHub the same script runs in GitHub Actions.

## Interest Rate Hedging: How Much Should We Hedge?

A hedging model sizes a position that removes a risk without leaving a new one behind. A bond portfolio of EUR 100 million loses value when rates rise, and a pay-fixed interest rate swap gains in that case:

{% include mf-steps.html items="you~Fix the risk and the target~The risk is the level of interest rates, the instrument a 10 year pay-fixed swap, and the target a portfolio that does not move with rates. Also say what is not covered: the shape of the curve, which one swap cannot remove.|agent~Read the portfolio~Loads positions, coupons, maturities and yields into a table with the weight of each bond.~~The weights add up to 100% and every bond has a yield on the valuation date. A bond that silently drops out changes the hedge unnoticed.|logic~Measure the exposure and size the swap~Repricing each bond one basis point up and down gives the DV01 of the portfolio, the money lost when rates rise by 0.01 point: EUR 56,600. Divided by the swap's DV01 it gives a notional of EUR 68.4 million.~~Reprice in full and not on duration alone. The notional times the swap DV01 must equal the portfolio DV01, and if it does not, the sizing is wrong, whatever the agent says.|logic~Revalue in scenarios~Rates up one point, down one point and a steeper curve. A parallel move leaves the hedged result within EUR 0.05 million of zero. A steeper curve leaves EUR 0.61 million.|agent~Report what is left~Explains in words a treasurer can use why the hedge works for a parallel move and not for a steeper curve." %}

Full repricing gives the result per scenario, and the chart shows where the hedge works and where it does not:

{% include ft-chart.html id="model-hedge" src="/assets/data/modelling-charts.json" label="Result of the hedge by scenario" %}

**A hedge sized on one number only works for the move that number describes.** The EUR 0.61 million left after the steepener is why professionals also hedge key rate durations, the sensitivity to one maturity at a time.

## ALM Scenario Analysis: Can We Meet the Liabilities?

An ALM scenario analysis revalues assets and liabilities together, because the gap between them is what matters. A pension fund has 130 of assets for every 100 of liabilities, a funding ratio of 130%. This is asset-liability management (ALM). How does it move when rates fall and equities drop together?

{% include mf-steps.html items="you~Choose the shocks and the threshold~Rates down one point, rates up one point, equities down 25%, and lower rates together with the equity fall. A failure is a funding ratio below 100%.~~Write the threshold down first, so the result cannot be fitted to it afterwards. It is the step easiest to skip.|agent~Gather the inputs~Reads liabilities and assets from the files, takes the discount curve from the Finance Toolkit and lists what each file contains: assets of 130, liabilities of 100 at 3%, cash flows over 40 years.~~Check the list against the report you already have, not against the model's description.|logic~Value the base case~Discounts the liabilities and prices the bonds on the same curve. The liabilities have a duration of 16 years and the bonds mature in 10, which is the source of the gap.~~The base funding ratio must match the last report, or nothing after it can be trusted.|logic~Revalue every scenario~Each side is revalued in full, not by duration, since a 40 year cash flow is not linear for a one point move. Falling rates raise the liabilities by more than the bonds, so the ratio drops from 130% to 115.5%.|agent~Explain the worst scenario~States which scenario hurts most and why.~How much of the worst outcome comes from the duration gap, and how much from the equity fall?~They are separate causes with separate fixes." %}

The chart shows the scenarios side by side:

{% include ft-chart.html id="model-alm" src="/assets/data/modelling-charts.json" label="Funding ratio by scenario" %}

**The pension fund is exposed to falling rates because its liabilities are longer than its assets.** Falling rates cost 14.5 points of funding ratio, and together with the equity fall the ratio ends close to 107%.

The last step is yours: add duration, hedge or accept the risk. A useful follow-up is the same table after a hedge of 20 in long swaps. A platform helps most here, because the data comes from several systems, every team needs the same scenarios and others check the report:

{% include mf-platform.html stages="database~Inputs~Positions and liabilities from the actuarial and portfolio systems~Delta tables in Unity Catalog, one version per reporting date~Files in the repository for a small fund|bolt~Scenarios~Container Apps or Functions that run the revaluation~Lakeflow jobs that run every scenario in parallel~A script that loops over the scenarios|robot~Review and reporting~Foundry agent that drafts the explanation for the committee~MLflow and dashboards keep each reporting date~An agent that writes the note, which you then read" %}

## What Comes Next

Each model has a test set with known answers, a code check on every figure and a person who signs off. Build the logic first and let the agent read, choose and explain on top of it. [Governance](/modelling/governance) says what to write down before a model of your own goes near a decision.

{% include ft-charts-script.html %}
{% include mf-pick-script.html %}
{% include tips-script.html %}
