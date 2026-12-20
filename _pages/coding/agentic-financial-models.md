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

Three models cover most of what an agent has to handle in practice: a factor model that explains where a return comes from, a hedging model that removes a risk, and an ALM scenario analysis that shows what happens to a balance sheet. This chapter works each of them out in the order you would build them: the question you start with, the prompt that gets the agent going, the code that calculates and the check that tells you the result is right. Each one ends with the building blocks you would use on {% include tip.html t="azure" label="Azure" %} and {% include tip.html t="databricks" label="Databricks" %}, or on GitHub if you work on your own.

The steps follow the same split as before. You set the question and judge the result, the agent finds the data and explains, and code does every calculation. The colour of a step shows who does it:

{% include mf-legend.html %}

## How a Language Model Works

An agent is only as dependable as you understand its parts. A language model turns text into numbers, looks at how the words relate to each other and then writes the most likely next word, over and over:

{% include mf-cards.html tone="agent" items="1~Embeddings~Text becomes a list of numbers, and similar meanings end up close together|2~Attention~Every word is weighed against all the others in the context window, which has a size limit and a cost|3~Next word~The answer is built one word at a time, so it is probabilistic and depends on the path it took" %}

Because it writes the most plausible text and not a verified one, an agent can sound certain and be wrong, which is why the numbers come from code. For reading text there is a ladder of four layers: search on word frequency, topic modelling, {% include tip.html t="embedding" label="embeddings" %} and generation. Start at the bottom and stop as early as the question allows, because each layer costs more and is harder to check. The same model can read charts and tables as well as text, since they are mapped into the same space.

## A Factor Model: Where Does a Return Come From?

A factor model splits the return of a share or fund into exposure to known drivers, such as the market, size and value, and a remainder that none of them explains. That remainder is the alpha. Here the question is whether the long record of Berkshire Hathaway is skill or just exposure to factors.

{% include mf-steps.html items="you~Write down the question~Does Berkshire Hathaway earn a return that the market, size, value, profitability and investment factors do not explain? Fix the period, 2005 to 2025, and the factor set before you look at any result.~Is the return of BRK-B from 2005 to 2025 explained by the five Fama and French factors?~The question names a period, a share and a model. Without them the agent will pick its own.|agent~Collect the data~The agent asks the Finance Toolkit for daily returns and for the factor returns of the Kenneth French data library, and aligns the dates.~Get the daily returns of BRK-B and the five Fama and French factors for 2005 to 2025 and show me the first and last dates.~Both series cover the same days and the risk-free rate is subtracted from the share return.|logic~Run the regression~Code regresses the excess return on the five factors and returns the loadings, the alpha and the share of variation explained.~~The factors explain 53% of the daily variation, and the market loading of 0.70 matches a share that moves less than the market.|logic~Test the alpha~Code annualises the alpha and tests it with standard errors that allow for autocorrelation, so a lucky stretch is not mistaken for skill.~~The alpha is 4.2% a year, but it is small next to its own uncertainty, so it could simply be chance.|agent~Explain the result~The agent writes the finding in plain words from the numbers the code returned.~Explain the loadings and the alpha for a portfolio manager, using only the numbers from the regression.~Every figure in the text appears in the code output.|you~Judge it~You decide whether the conclusion is fair: the alpha cannot be separated from chance, and the factor set is only one of several that could be used.~~Repeat the regression with the four factor model of Carhart and see whether the answer changes." %}

The loadings show what the return is made of. Berkshire moves less than the market, leans toward value and away from small and profitable companies:

{% include ft-chart.html id="model-factor" src="/assets/data/modelling-charts.json" label="Factor loadings of Berkshire Hathaway" %}

**A positive alpha only counts when it is large compared with its uncertainty, and here it is not.** The factor set comes from [Fama and French (2015)](https://doi.org/10.1016/j.jfineco.2014.10.010){: target="_blank"}.

On Azure and Databricks the same model has a home for each part. The factor and return tables sit in Delta Lake, the regression runs as a scheduled job and MLflow keeps every run so a result can be compared with the last one:

{% include mf-platform.html stages="database~Data~Factor and return data in a governed storage account~Delta Lake tables in Unity Catalog, versioned~The factor library and returns as files in the repository|bolt~Calculation~A function in Azure Functions that runs the tested code~A Lakeflow job that runs the regression every month~The same script, run by a scheduled GitHub Actions workflow|robot~Agent and tracking~Microsoft Foundry agent that calls the function as a tool~MLflow keeps each regression with its inputs and loadings~Claude Code or Codex asks the Finance Toolkit MCP server" %}

## Interest Rate Hedging: How Much Should We Hedge?

A hedging model answers a practical question: how large a position removes the risk without leaving a new one behind. Here a bond portfolio of EUR 100 million loses value when rates rise, and a pay-fixed interest rate swap gains value in that case. The model sizes the swap and then tests the result in several rate scenarios.

{% include mf-steps.html items="you~Set the risk and the instrument~The risk is a change in the level of interest rates. The instrument is a 10 year pay-fixed swap. The target is a portfolio that does not move when rates move.~Hedge a EUR 100 million bond portfolio against rising rates with a 10 year pay-fixed swap.~Say what the hedge is not meant to cover. Here it is the shape of the curve.|agent~Read the portfolio~The agent loads the positions, the coupons, the maturities and the yields from the portfolio file and sets them out as a table.~List the three bonds with coupon, maturity, yield and weight, and say what is missing.~The weights add up to 100% and every bond has a yield on the valuation date.|logic~Measure the exposure~Code reprices each bond at a yield one basis point higher and lower. The result is the DV01 of the portfolio, EUR 56,600 for each basis point.~~Reprice the portfolio in full rather than trusting duration alone, and compare the two.|logic~Size the hedge~The swap has its own DV01. Dividing the portfolio DV01 by the swap DV01 gives a notional of EUR 68.4 million.~~Reprice the swap one basis point up and down and confirm that notional times DV01 equals the portfolio DV01.|logic~Test the scenarios~Code revalues portfolio and swap when rates move up one point, down one point and when the curve steepens.~~In a parallel move the hedged result is within EUR 0.05 million of zero. A steeper curve leaves EUR 0.61 million.|agent~Explain what is left~The agent reports the hedge result and what remains open, in words a treasurer can use.~Explain why the hedge works for a parallel move and not for a steeper curve.~The explanation names the curve risk that the numbers show." %}

Full repricing of every position gives the result per scenario. In a parallel move the hedge removes almost all of the change, and in a steeper curve a small amount is left:

{% include ft-chart.html id="model-hedge" src="/assets/data/modelling-charts.json" label="Result of the hedge by scenario" %}

**A hedge sized on one number only works for the move that number describes.** The EUR 0.61 million that remains after the steepener is the reason professionals also hedge key rate durations, one maturity at a time.

In an institution this model usually runs where the positions already live. The portfolio is read from governed tables, the repricing runs as a job and every sized hedge is stored with its inputs, so a risk manager can reproduce it later. On your own, the same model fits in a repository with the portfolio as a file:

{% include mf-platform.html stages="database~Positions~Portfolio and curve data from the risk platform~Delta tables with the positions and the curve~A CSV with the portfolio, kept next to the code|bolt~Sizing and scenarios~Container Apps running the tested pricing code~A Lakeflow job that sizes the hedge each morning~Python run from the command line or GitHub Actions|robot~Agent and records~Foundry agent explains the result to the desk~MLflow stores each hedge ratio and scenario result~An agent reads the output and writes the note" %}

## ALM Scenario Analysis: Can We Meet the Liabilities?

An ALM scenario analysis revalues assets and liabilities together under scenarios, because what matters is the gap between them. The example is a pension fund with 130 of assets against liabilities worth 100, so a funding ratio of 130%. The question is how that ratio moves when interest rates fall and equities drop at the same time.

{% include mf-steps.html items="you~Define the scenarios~Choose the shocks before running anything: rates down one point, rates up one point, equities down 25% and the last two together. Agree on what counts as a failure, for example a funding ratio below 100%.~Show the funding ratio of the pension fund under four scenarios.~Write the threshold down first so the result cannot be fitted to it.|agent~Gather the inputs~The agent reads the liability cash flows and the asset positions from the files, and the discount curve from the Finance Toolkit.~Load the liability cash flows, the asset mix and the discount curve, and list what each file contains.~Assets add up to 130, liabilities to 100 at a rate of 3%, and the cash flows run for 40 years.|logic~Revalue the base case~Code discounts the liability cash flows and prices the bonds at the same curve. The liabilities have a duration of 16 years, the bonds mature in 10 years.~~The funding ratio of the base case matches the figure in the last report.|logic~Apply the scenarios~Code revalues both sides in each scenario. A fall in rates raises the liabilities by more than the bonds, so the ratio drops from 130% to 115%.~~Each side is revalued in full, not by duration, because a 40 year cash flow is not linear for a one point move.|agent~Explain the drivers~The agent states which scenario hurts and why, from the revalued figures.~Which scenario is worst, and how much of it comes from the duration gap between assets and liabilities?~The explanation names the gap in duration and the equity fall as separate causes.|you~Decide the response~You decide what the finding means for the portfolio: add duration, hedge, or accept the risk. This is a decision, not a calculation.~~Ask for the same table after a hedge of EUR 20 in long swaps and see whether the weakest scenario improves." %}

The scenario results show which risk matters most. Falling rates cost 14.5 points of funding ratio, and together with the equity fall the ratio ends close to 107%:

{% include ft-chart.html id="model-alm" src="/assets/data/modelling-charts.json" label="Funding ratio by scenario" %}

**The pension fund is exposed to falling rates because its liabilities are longer than its assets.** An asset mix that looks safe on its own can still leave the whole balance sheet open to one move.

This is the model where an institution gains the most from a platform. The assets and liabilities come from several systems, the scenarios must be the same for every team and the results go into a report that others check:

{% include mf-platform.html stages="database~Inputs~Positions and liabilities from the actuarial and portfolio systems~Delta tables in Unity Catalog, one version per reporting date~Files in the repository for a small fund|bolt~Scenarios~Container Apps or Functions that run the revaluation~Lakeflow jobs that run every scenario in parallel~A script that loops over the scenarios|robot~Review and reporting~Foundry agent that drafts the explanation for the committee~MLflow and dashboards keep each reporting date~An agent that writes the note, which you then read" %}

## What Comes Next

Each of the three models used the checks of the [Governance](/modelling/governance) chapter: a test set with known answers, a code check on every figure and a person who signs off. Start from the question and the value of the answer, build the logic first and let the agent read, choose and explain on top of it.

{% include tips-script.html %}
