---
title: Agentic Financial Models
seo_title: "Agentic Financial Models: Three Worked Examples | Modelling"
excerpt: "Three worked agentic models, a factor model, an interest rate hedge and an ALM scenario analysis: how to approach each one, what the agent does, what stays in code and how it runs on Azure and Databricks."
description: "Agentic financial models in Python: a factor model, an interest rate hedging model and an ALM scenario analysis, built step by step with an AI agent on top of tested logic."
permalink: /modelling/agentic-financial-models
redirect_from:
  - /modelling/designing-ai-models
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

Three models cover most of what an agent has to handle in practice: a factor model that explains where a return comes from, a hedging model that removes a risk, and an ALM scenario analysis that shows what happens to a balance sheet. Each one follows the same path. You start with a question that has a period, an instrument or a balance sheet attached to it, then the agent gathers the data and drafts the code, the code does the calculation, and you check the result before anyone reads it. Each model ends with the building blocks you would use on {% include tip.html t="azure" label="Azure" %} and {% include tip.html t="databricks" label="Databricks" %}, or on GitHub if you work on your own.

The split from the earlier chapters still holds. You set the question and judge the result, the agent finds the data and explains, and code does every calculation. If you keep that split in mind, the three models below will look familiar, even though the subjects are different.

## How a Language Model Works

An agent is only as dependable as you understand its parts. A language model turns text into numbers, called embeddings, so that similar meanings end up close together. It then weighs every word in its context against all the others, which is what attention means here, and it writes the answer one word at a time, each time picking a likely next word. The context window has a size limit and a cost, so a long document is not read the way a person reads it.

Because the model writes the most plausible text and not a verified one, an agent can sound certain and be wrong. That is why the numbers in this chapter come from code and not from the model. For reading text there is a ladder of four layers: search on word frequency, topic modelling, {% include tip.html t="embedding" label="embeddings" %} and generation. Start at the bottom and stop as early as the question allows, because each layer costs more and is harder to check. Many current models also read charts and tables, but to the model a table is still text, so check its figures against the source.

## A Factor Model: Where Does a Return Come From?

A factor model splits the return of a share or fund into exposure to known drivers, such as the market, size and value, and a remainder that none of them explains. That remainder is the alpha. The question here is whether the long record of Berkshire Hathaway is skill or just exposure to factors. Before you ask the agent for anything, fix the period, 2005 to 2025, the share, BRK-B, and the factor set, the five Fama and French factors. Without them the agent will pick its own, and the answer will depend on the choice.

The agent then collects the data. It asks the Finance Toolkit for the daily returns of the share, and for the factor returns of the Kenneth French data library, and it aligns the two so that both series cover the same days. The risk-free rate is subtracted from the share return, so the regression explains the excess return and not the return on cash. You should look at the first and last dates the agent reports, since a series that starts a month late is the most common source of a quiet error here.

Code runs the regression of the excess return on the five factors and returns the loadings, the alpha and the share of the variation the factors explain. The factors explain 53% of the daily variation, and a market loading of 0.70 matches a share that moves less than the market. The alpha is annualised, and it is tested with standard errors that allow for autocorrelation, so that a lucky stretch is not mistaken for skill. The agent then writes the finding for a portfolio manager, using only the figures the code returned. Every number in the text should appear in the output, and if one does not, the text is wrong, not the model.

The loadings show what the return is made of. Berkshire moves less than the market, leans toward value and away from small and profitable companies:

{% include ft-chart.html id="model-factor" src="/assets/data/modelling-charts.json" label="Factor loadings of Berkshire Hathaway" %}

**A positive alpha only counts when it is large compared with its uncertainty, and here it is not.** The alpha is 4.2% a year, but its own uncertainty is wide enough that the result could simply be chance. The last step is yours: decide whether the conclusion is fair, and repeat the regression with the four factor model of Carhart to see whether the answer changes. The factor set comes from [Fama and French (2015)](https://doi.org/10.1016/j.jfineco.2014.10.010){: target="_blank"}, and it is one of several sets that could be used, which is itself a choice to report.

On Azure and Databricks the factor and return tables sit in Delta Lake, the regression runs as a scheduled job, and MLflow keeps every run so that a result can be compared with the last one. The same script can run on GitHub Actions if the model lives in a repository on its own.

## Interest Rate Hedging: How Much Should We Hedge?

A hedging model answers a practical question: how large a position removes the risk without leaving a new one behind. Here a bond portfolio of EUR 100 million loses value when rates rise, and a pay-fixed interest rate swap gains value in that case. The model sizes the swap and then tests the result in several rate scenarios. The risk is a change in the level of interest rates, the instrument is a 10 year pay-fixed swap, and the target is a portfolio that does not move when rates move. Say in the question what the hedge is not meant to cover too. Here it is the shape of the curve, which a single swap cannot remove.

The agent reads the portfolio. It loads the positions, the coupons, the maturities and the yields from the portfolio file and sets them out as a table with the weight of each bond. The check at this point is simple: the weights add up to 100%, every bond has a yield on the valuation date, and the agent says what is missing if something is. A bond that silently drops out of the file is an easy error to make, and it would change the hedge without anyone noticing, so the table is where you catch it.

Code then measures the exposure. It reprices each bond at a yield one basis point higher and lower, which gives the DV01 of the portfolio, EUR 56,600 for each basis point. A good habit is to reprice the portfolio in full and not trust duration alone, and to compare the two. The swap has its own DV01, so dividing the portfolio DV01 by the swap DV01 gives a notional of EUR 68.4 million. Reprice the swap one basis point up and down and confirm that the notional times its DV01 equals the portfolio DV01. If that identity fails, the sizing is wrong, whatever the agent says about it.

Code then revalues the portfolio and the swap when rates move up one point, when they move down one point and when the curve steepens. In a parallel move the hedged result is within EUR 0.05 million of zero. A steeper curve leaves EUR 0.61 million. The agent reports what is left, in words a treasurer can use, and it should explain why the hedge works for a parallel move and not for a steeper curve, naming the curve risk the numbers show. Full repricing of every position gives the result per scenario, and the chart shows where the hedge does its work and where it does not:

{% include ft-chart.html id="model-hedge" src="/assets/data/modelling-charts.json" label="Result of the hedge by scenario" %}

**A hedge sized on one number only works for the move that number describes.** The EUR 0.61 million that remains after the steepener is the reason professionals also hedge key rate durations, one maturity at a time. Someone at the desk still has to decide whether that remainder is acceptable, and the model cannot make that call for them.

## ALM Scenario Analysis: Can We Meet the Liabilities?

An ALM scenario analysis revalues assets and liabilities together under scenarios, because what matters is the gap between them. The example is a pension fund with 130 of assets against liabilities worth 100, so a funding ratio of 130%. The question is how that ratio moves when interest rates fall and equities drop at the same time.

Before anything runs, you choose the shocks and the threshold. Rates down one point, rates up one point, equities down 25% and the last two together are the four scenarios. A failure is a funding ratio below 100%. Write the threshold down first, so that the result cannot be fitted to it afterwards. This is the step that is easiest to skip, and it is the one that makes the rest of the analysis mean anything.

The agent gathers the inputs. It reads the liability cash flows and the asset positions from the files, takes the discount curve from the Finance Toolkit and lists what each file contains. Here the assets add up to 130, the liabilities to 100 at a rate of 3%, and the cash flows run for 40 years. A list of contents is what you check against the report you already have, not the model's own description of the data.

Code discounts the liability cash flows and prices the bonds on the same curve. The liabilities have a duration of 16 years and the bonds mature in 10, which is the source of the gap. The funding ratio of the base case should match the figure in the last report, and if it does not, nothing after it can be trusted. Code then revalues both sides in each scenario. A fall in rates raises the liabilities by more than the bonds, so the ratio drops from 130% to 115%. Each side is revalued in full rather than by duration, because a 40 year cash flow is not linear for a one point move.

The agent states which scenario hurts most and why, from the revalued figures. The useful question to put to it is how much of the worst outcome comes from the duration gap between assets and liabilities, and how much from the equity fall, since those are separate causes with separate fixes. The chart shows the scenarios side by side:

{% include ft-chart.html id="model-alm" src="/assets/data/modelling-charts.json" label="Funding ratio by scenario" %}

**The pension fund is exposed to falling rates because its liabilities are longer than its assets.** Falling rates cost 14.5 points of funding ratio, and together with the equity fall the ratio ends close to 107%. An asset mix that looks safe on its own can still leave the whole balance sheet open to one move.

The last step is a decision and belongs to you. You decide what the finding means for the portfolio: add duration, hedge, or accept the risk. A useful follow-up is to ask for the same table after a hedge of 20 in long swaps, to see whether the weakest scenario improves and by how much.

An institution gains the most from a platform here, because the assets and liabilities come from several systems, the scenarios must be the same for every team and the results go into a report that others check:

{% include mf-platform.html stages="database~Inputs~Positions and liabilities from the actuarial and portfolio systems~Delta tables in Unity Catalog, one version per reporting date~Files in the repository for a small fund|bolt~Scenarios~Container Apps or Functions that run the revaluation~Lakeflow jobs that run every scenario in parallel~A script that loops over the scenarios|robot~Review and reporting~Foundry agent that drafts the explanation for the committee~MLflow and dashboards keep each reporting date~An agent that writes the note, which you then read" %}

## What Comes Next

Each of the three models used the checks from the [Governance](/modelling/governance) chapter: a test set with known answers, a code check on every figure and a person who signs off. Start from the question and the value of the answer, build the logic first, and let the agent read, choose and explain on top of it. The next step is to apply the same routine to a model of your own, and the [Governance](/modelling/governance) chapter says what to write down before that model goes anywhere near a decision.

{% include tips-script.html %}
