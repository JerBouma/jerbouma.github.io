---
title: Agentic Financial Models
seo_title: "Building Financial Models with AI Agents"
excerpt: "Whether a model is worth building, then three worked agentic models, a factor model, an interest rate hedge and an ALM scenario analysis: how to approach each one, what the agent does, what stays in code and where Azure, Databricks or GitHub come in."
description: "Building financial models with AI agents: a factor model, an interest rate hedge and an ALM scenario analysis, built in Python on top of tested logic."
permalink: /modelling/agentic-financial-models
redirect_from:
  - /modelling/designing-ai-models
  - /modelling/designing-financial-models
  - /modelling/financial-models
  - /modelling/business-case
guide_published: 2026-12-20
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

This chapter first asks what a model has to achieve to be worth building, and then works through three of them: a factor model that explains where a return comes from, a hedging model that removes a risk, and an ALM scenario analysis that shows what happens to a balance sheet. Each of the three is plain code for the numbers, with an agent on top that calls the code and explains the result. The agent never calculates.

An answer from any of them is judged on three properties:

{% include mf-cards.html cols="3" tone="agent" items="check~Correct~The number matches theory or a reported figure.|fingerprint~Consistent~The same question gives the same numbers, because they come from code and not from a fresh guess.|shield-halved~Reliable~The system flags what does not fit and asks, instead of filling the gap with a plausible value." %}

## How a Language Model Reads Text {#how-a-language-model-works}

A language model works on text that has been turned into {% include tip.html t="embedding" label="embeddings" %}, and it writes its answer one likely word at a time. Its context window has a size limit and a cost. It writes the most plausible text, not a verified one, so an agent can sound certain and be wrong, which is why the numbers in this chapter come from code. Reading text has four layers. Start with the first and stop as early as the question allows, because each layer costs more and is harder to check:

{% include mf-ladder.html items="magnifying-glass~Word search~Counts how often words occur~Easiest to check|list-check~Topic modelling~Groups documents by the words they share|sliders~Embeddings~Compares meaning, not words|comments~Generation~Writes an answer in prose~Hardest to check" %}

Models also read charts and tables, but a table is still text to them, so check its figures against the source.

## Is a Model Worth Building? {#is-a-model-worth-building}

A model is worth what it changes in a decision. A model that nobody acts on is worth nothing, while a plain one that stops a recurring loss can be worth a lot. So before you ask an agent to build anything, put a number on what the model has to achieve. Teams often skip this step, although it is the cheapest one to get right, and an agent will just as readily build a model for a question nobody needs answered.

A model produces a number, a person or a rule acts on it, and only the result of that action is measured in money. A credit score is worth something only to the lender who changes the loan terms because of it. The chain is short enough to write down before any code exists:

{% include mf-cards.html cols="3" tone="logic" items="1~The model gives a score or a forecast~|2~Someone acts on it, or does not~|3~The outcome is a gain or a loss~" %}

Price the decision before you build. The number to find is the break-even, the point where what the model adds only just pays for what it costs, and it is also what you check the model against once it runs.

Take the share-picking model that this guide follows. A fund of EUR 2 billion wants to know whether a model can pick better shares than the market, and whether it is worth building. The model gives each company a score for how profitable it is and how much debt it carries, and the fund buys more of the shares that score highest. On past years this would have earned 1.0% a year more than the market. That is a starting point and not yet a result: the model was tuned on those same years, and the future rarely repeats them in full.

The figures in the table are assumptions, so replace them with your own before you trust the outcome:

| Assumption | Value |
|---|---|
| Extra return on past data | 1.0% a year |
| Share of it that repeats | 50% |
| Extra trading costs | 0.15% a year of the fund |
| Running costs, for data, team and review | EUR 1.5 million a year |

Past results flatter a model, so the share that repeats is the assumption to look at first. The grid shows what is left after costs when none, part or all of the 1.0% comes back, for the EUR 2 billion fund and for a smaller and a larger one:

{% include mf-haircut.html %}

For the EUR 2 billion fund the break-even sits at 22.5%, so up to 77.5% of the past result can fail to repeat before the costs win. At EUR 500 million it is 45%, because the running costs do not shrink with the fund. The gap between EUR 5.5 million and EUR 15.5 million is what the doubt about the past result is worth. A model with a small edge, low turnover and a modest cost base can be worth more than a flashier one that trades heavily.

**Most of the business case depends on how much of the past result repeats.**

The agent reads and drafts: it finds the fees and trading costs in your own documents, writes the cost table and its code and explains the result. The prices and the decision stay with you, and the calculation stays in code so you can rerun it the day a price changes.

The same table says what to measure once the model runs: the share that repeats, because a live model is where you find out whether the past result was too kind. [Governance](/modelling/governance) covers how to check it. A backtest also leaves a second question open, which is how much of the extra return comes from drivers that are already known. The factor model below answers that one.

## A Factor Model: Where Does a Return Come From?

A {% include tip.html t="factormodel" label="factor model" %} measures how much of a return comes from known drivers, such as the market, size and value, and what it leaves over is the {% include tip.html t="alpha" label="alpha" %}. The question is whether the long record of Berkshire Hathaway is skill or just exposure to factors:

{% include mf-steps.html items="you~What I ask~I name the share, the period and the factors. Leave the factors open and the model guesses which ones to use.~I want to know whether the record of Berkshire Hathaway is skill or factor exposure. Take the B shares from 2005 to 2025 and the five Fama and French factors: market, size, value, profitability and investment. Give me each loading and the alpha with its range, and do not add factors I did not ask for.|logic~The code does the calculation~The Finance Toolkit loads the daily returns of the share and the factor returns of the Kenneth French data library, puts them on the same days, subtracts the risk-free rate and runs one regression.~~I look at the first and last dates of the result. A series that starts a month late changes the answer without any error message.|agent~The agent writes it up~It turns the figures the code returned into a note a portfolio manager can read.~Write a note of at most 90 words, using only these figures.~Every number in the note has to appear in the output.|you~I challenge the answer~Momentum is the obvious factor I left out, so I ask for it.~Does the conclusion change if momentum is added as a fourth factor, as Carhart does?" %}

The loadings show what the return is made of. Berkshire moves less than the market, leans toward value and away from small and profitable companies:

{% capture code_factor %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BRK-B"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31")

# The Toolkit loads the Fama and French factors and runs the regression
toolkit.performance.get_fama_and_french_model(period="all", show_full_results=True)
```
{% endcapture %}
{% include ft-chart.html id="model-factor" src="/assets/data/modelling-charts.json" label="Factor loadings of Berkshire Hathaway" code=code_factor mcp="Run the Fama and French five factor model on Berkshire Hathaway B shares (BRK-B) from 2005 to 2025 as one period, with the standard errors." %}

**A positive alpha only counts when it is large compared with its uncertainty, and here it is not.** The alpha is 4.2% a year with a 95% range from -2.0% to 10.4%, so the result could simply be chance. With Carhart's four factors it is 3.3% and the answer is the same. The factor set comes from [Fama and French (2015)](https://doi.org/10.1016/j.jfineco.2014.10.010){: target="_blank"} and is one of several that could be used, which is itself a choice to report.

Step three, the note, is where a language model writes freely. I gave Claude Sonnet the figures of the regression in December 2026, and this is the note it wrote, word for word:

> BRK-B daily excess returns, 2005 to 2025, on the Fama and French five factors: market 0.70 (95% range 0.67 to 0.72), size -0.18 (-0.22 to -0.14), value 0.44 (0.41 to 0.48), profitability -0.22 (-0.28 to -0.16). The shares leaned towards large and value companies and away from highly profitable ones. Investment, 0.04 (-0.03 to 0.11), is indistinguishable from zero. Alpha was 4.2% a year, but its range of -2.0% to 10.4% includes zero. R squared: 0.53.

On Azure and Databricks the tables sit in Delta Lake, the regression runs as a scheduled job and MLflow keeps every run. On GitHub the same script runs in GitHub Actions.

## Interest Rate Hedging: How Much Should We Hedge?

A hedging model sizes a position that removes a risk without leaving a new one behind. The portfolio here is a book of EUR 500 million in twelve government and corporate bonds with 2 to 30 years to run. Rising rates lower its value, and a swap on which you pay a fixed rate gains when that happens:

{% include mf-steps.html items="you~What I ask~The request names the risk, the instruments I allow and every move of the curve I want to see.~Hedge the interest rate risk of our EUR 500 million bond book. Compare one 10-year swap with four swaps of 2, 5, 10 and 30 years. Show me parallel moves of up to 2 points, a steeper and a flatter curve, moves at only the short end, only the long end and around 7 years, and wider credit spreads. Tell me which risks stay open.|logic~The code reads the book and the curve~It loads the twelve bonds and takes the euro area curve of the European Central Bank at 31 December 2025 from the Finance Toolkit. Each payment is discounted at its own point on the curve plus the spread of its bond.~~The book is worth EUR 498.5 million here, which has to match the report, with all twelve bonds in it.|logic~The code sizes the swaps~The book loses EUR 342,000 when the whole curve rises by one basis point, its DV01. One 10-year swap needs a notional of EUR 407 million to offset that. With four swaps each covers its own part of the curve, with EUR 113, 186, 191 and 43 million.~~After the hedge the DV01 adds up to zero, and with four swaps it is zero at every maturity too.|agent~The agent explains what is left~It says in words a treasurer can use where each hedge fails.~Which risks are still open after each hedge, and what would it take to close them?" %}

Full repricing gives the result of every scenario. One swap deals with parallel moves and little else, while four swaps follow the shape of the curve:

{% capture code_hedge %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import FixedIncome
from financetoolkit.fixedincome.bonds import bond_model

# Euro area zero-coupon curve of the ECB on 31 December 2025
fixedincome = FixedIncome(start_date="2025-12-01", end_date="2025-12-31")
data = fixedincome.get_government_bond_yield_curve("Euro Area").iloc[-1]["Euro Area"]
curve = data.rename(index=lambda m: int(m[:-1]) / (12 if m.endswith("M") else 1)).sort_index()

# (EUR million, years, coupon, spread over the curve, corporate)
bonds = [
    (40, 2, 0.0225, 0.0020, False), (55, 5, 0.0275, 0.0020, False), (45, 7, 0.0300, 0.0025, False),
    (70, 10, 0.0350, 0.0030, False), (35, 15, 0.0400, 0.0035, False), (30, 20, 0.0425, 0.0040, False),
    (25, 30, 0.0425, 0.0040, False), (45, 3, 0.0325, 0.0090, True), (40, 4, 0.0350, 0.0100, True),
    (45, 6, 0.0375, 0.0110, True), (40, 8, 0.0400, 0.0120, True), (30, 12, 0.0450, 0.0130, True),
]
flat = curve * 0  # a shift of zero, in the shape of the curve


def price(face, coupon, years, rates):
    return bond_model.get_bond_price_from_curve(face, coupon, years, rates, frequency=1)


def book(shift=flat, credit=0.0):
    return sum(price(f, c, n, curve + shift + s + credit * corp) for f, n, c, s, corp in bonds)


def par_rate(years):
    discount = [(1 + np.interp(t, curve.index, curve)) ** -t for t in range(1, years + 1)]
    return (1 - discount[-1]) / sum(discount)


def payer_swap(years, shift=flat):  # value per unit of notional to the payer of the fixed rate
    return 1 - price(1, par_rate(years), years, curve + shift)


def move(maturities, shifts):  # a change of the curve in percentage points
    return flat + np.interp(curve.index, maturities, shifts) / 100


# Key rates: a bump of one basis point around each swap maturity
keys = [2, 5, 10, 30]
bumps = [move(keys, [0.01 if k == key else 0 for k in keys]) for key in keys]
book_dv01 = np.array([book() - book(bump) for bump in bumps])  # EUR million per basis point
swap_dv01 = np.array([[payer_swap(n, bump) - payer_swap(n) for n in keys] for bump in bumps])

parallel = move([1], [0.01])
one_swap = {10: (book() - book(parallel)) / (payer_swap(10, parallel) - payer_swap(10))}
four_swaps = dict(zip(keys, np.linalg.solve(swap_dv01, book_dv01)))


def result(hedge, shift=flat, credit=0.0):
    swaps = sum(n * (payer_swap(years, shift) - payer_swap(years)) for years, n in hedge.items())
    return book(shift, credit) - book() + swaps


scenarios = {
    "Rates -200bp": move([1], [-2]), "Rates -100bp": move([1], [-1]), "Rates -50bp": move([1], [-0.5]),
    "Rates +50bp": move([1], [0.5]), "Rates +100bp": move([1], [1]), "Rates +200bp": move([1], [2]),
    "Steeper": move([1, 30], [0.25, 1]), "Flatter": move([1, 30], [1, 0.25]),
    "Short end +100bp": move([2, 10], [1, 0]), "Long end +100bp": move([10, 30], [0, 1]),
    "7 year +100bp": move([2, 7, 15], [0, 1, 0]),
}
for name, shift in scenarios.items():
    print(f"{name:18} {result({}, shift):8.2f} {result(one_swap, shift):8.2f} {result(four_swaps, shift):8.2f}")
credit = [result(h, credit=0.01) for h in ({}, one_swap, four_swaps)]
print(f"{'Spreads +100bp':18} {credit[0]:8.2f} {credit[1]:8.2f} {credit[2]:8.2f}")

# Where on the curve the risk sits: one point of the curve at a time, in EUR thousand per basis point
years = [1, 2, 3, 5, 7, 10, 15, 20, 30]
exposure = []
for year in years:
    bump = move(years, [0.01 if y == year else 0 for y in years])
    loss = book() - book(bump)
    swaps = [{}, one_swap, four_swaps]
    exposure.append([1000 * (loss - sum(n * (payer_swap(m, bump) - payer_swap(m)) for m, n in h.items())) for h in swaps])
```
{% endcapture %}
{% include ft-chart.html id="model-hedge" src="/assets/data/modelling-charts.json" label="Result of the hedge in twelve scenarios" code=code_hedge %}

With one swap, a rise at only the short end still costs EUR 6.6 million and a rise around 7 years gains 6.2 million. Four swaps keep every rate scenario within EUR 0.7 million. Neither helps against wider credit spreads, which cost 10 million either way.

Across parallel moves both hedges stay close to zero. Bumping one point of the curve at a time shows where positions are still open:

{% include ft-chart.html id="model-hedge-keys" src="/assets/data/modelling-charts.json" label="Sensitivity of the book per point of the curve" code=code_hedge %}

One swap turns the exposure at 10 years into a large opposite position and leaves 2 to 7 and 15 to 30 years much as they were. Four swaps cancel out around each of their own maturities, but single points in between stay open in opposite directions, so a kink in the curve would still be felt.

**A hedge covers only the moves it was sized on, so the list of scenarios is part of the request.**

## ALM Scenario Analysis: Can We Meet the Liabilities?

An ALM scenario analysis revalues assets and liabilities together, because the gap between them is what matters. The pension fund here owes pensions worth EUR 1,000 million over the next 60 years. Against them it holds EUR 1,310 million: 600 in bonds, 450 in equities, 180 in property and 80 in cash, a funding ratio of 131.0%. That is a question of {% include tip.html t="alm" label="asset-liability management" %}:

{% include mf-steps.html items="you~What I ask~I write the scenarios down, and what counts as failing, before anything runs. Otherwise the line moves to fit the result.~Show me whether our pension fund can still pay its pensions when rates fall by 1 or 2 points, when equities fall 25% or property 20%, when inflation raises the pensions by 10%, and in a recession, a stagflation and a deflation. We fail below a funding ratio of 100%. Then show me the same with three quarters of the interest rate gap hedged.|logic~The code builds the balance sheet~It lays out the pensions year by year, prices the bonds and discounts both on the euro area curve from the Finance Toolkit.~~The starting funding ratio has to match the last report, or nothing after it can be trusted.|logic~The code revalues every scenario~Each side is revalued in full, since pensions that run for 60 years do not move in a straight line with rates. A receive-fixed swap of EUR 778 million closes three quarters of the gap.|agent~The agent explains the weak spot~It names the scenarios the fund does not survive and what drives each of them.~Which scenarios take us below 100%, and how much of the worst one comes from rates and how much from equities and property?~Rates and markets are separate causes with separate fixes." %}

The scenarios side by side, with and without the hedge:

{% capture code_alm %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import FixedIncome
from financetoolkit.fixedincome.bonds import bond_model

# Euro area zero-coupon curve of the ECB on 31 December 2025
fixedincome = FixedIncome(start_date="2025-12-01", end_date="2025-12-31")
data = fixedincome.get_government_bond_yield_curve("Euro Area").iloc[-1]["Euro Area"]
curve = data.rename(index=lambda m: int(m[:-1]) / (12 if m.endswith("M") else 1)).sort_index()

# Pensions to be paid in each of the next 60 years, EUR million: rising for 20 years, then fading
years = np.arange(1, 61)
pensions = pd.Series((years / 20) * np.exp(1 - years / 20), index=years)
pensions *= 1000 / sum(p / (1 + np.interp(t, curve.index, curve)) ** t for t, p in pensions.items())

# Assets, EUR million: (amount, years, coupon) for bonds, and the holdings that do not move with rates
# A ladder: a little matures every year for 30 years, worth EUR 600 million today
ladder = [(1 - n / 45, n, 0.025 + 0.0005 * n) for n in range(1, 31)]
scale = 600 / sum(bond_model.get_bond_price_from_curve(f, c, n, curve, frequency=1) for f, n, c in ladder)
bonds = [(f * scale, n, c) for f, n, c in ladder]
equities, real_estate, cash = 450, 180, 80


def move(basis_points):
    return curve + basis_points / 10_000


def liabilities(rates):
    return sum(p / (1 + np.interp(t, rates.index, rates)) ** t for t, p in pensions.items())


def bond_value(rates):
    return sum(bond_model.get_bond_price_from_curve(f, c, n, rates, frequency=1) for f, n, c in bonds)


def swap_value(rates):  # receive fixed for 20 years, per unit of notional
    discount = [(1 + np.interp(t, curve.index, curve)) ** -t for t in range(1, 21)]
    fixed = (1 - discount[-1]) / sum(discount)
    return bond_model.get_bond_price_from_curve(1, fixed, 20, rates, frequency=1) - 1


# the swaps that close a given share of the gap in interest rate sensitivity
gap = (liabilities(curve) - liabilities(move(1))) - (bond_value(curve) - bond_value(move(1)))
per_unit = swap_value(curve) - swap_value(move(1))


def funding_ratio(rate=0, equity=0.0, property_=0.0, inflation=0.0, hedge=0.0, shift=None):
    rates = move(rate) if shift is None else curve + shift
    swaps = hedge * gap / per_unit * swap_value(rates)
    assets = bond_value(rates) + equities * (1 + equity) + real_estate * (1 + property_) + cash + swaps
    owed = liabilities(rates) * (1 + inflation)
    return assets / owed


scenarios = {
    "Today": {}, "Rates -100bp": {"rate": -100}, "Rates -200bp": {"rate": -200}, "Rates +100bp": {"rate": 100},
    "Equities -25%": {"equity": -0.25}, "Property -20%": {"property_": -0.20},
    "Inflation +10%": {"inflation": 0.10},
    "Recession": {"rate": -100, "equity": -0.30, "property_": -0.15},
    "Stagflation": {"rate": 150, "equity": -0.20, "inflation": 0.10},
    "Deflation": {"rate": -150, "equity": -0.40, "property_": -0.25},
}
for name, shock in scenarios.items():
    print(f"{name:16} no hedge {funding_ratio(**shock):6.1%}  75% hedged {funding_ratio(**shock, hedge=0.75):6.1%}")
```
{% endcapture %}
{% include ft-chart.html id="model-alm" src="/assets/data/modelling-charts.json" label="Funding ratio per scenario" code=code_alm %}

Without a hedge the fund fails in three cases: rates down 2 points (93.4%), a recession (98.3%) and a deflation (85.9%). The hedge lifts the first two above 100% and takes the deflation to 99.2%. It has a price: when rates rise by 1 point the ratio reaches 140% where it would have been 152%.

How far equities can fall depends on where rates are:

{% include ft-chart.html id="model-alm-equity" src="/assets/data/modelling-charts.json" label="Funding ratio by move of rates and fall in equities" %}

The hedge level sets how much of the rate risk remains:

{% include ft-chart.html id="model-alm-hedge" src="/assets/data/modelling-charts.json" label="Funding ratio by share of the rate gap hedged" %}

The reason for all of this is in the payments, since the bonds mature a little every year for 30 years and the pensions run for 60:

{% include ft-chart.html id="model-alm-cash" src="/assets/data/modelling-charts.json" label="Pensions and bond payments per year" %}

**The weakest case is falling rates together with falling markets, and a rate hedge only removes the first.** The last step is yours: hedge more, hold fewer equities or accept the risk. A platform helps most here, because the data comes from several systems, every team needs the same scenarios and others check the report. The [Azure and Databricks building blocks](#azure-and-databricks-as-building-blocks) below cover each stage.

## Azure and Databricks as Building Blocks

In an institution the data sits in a governed platform, the code runs in a controlled environment and the language model sits behind the company's access rules. For many asset managers, insurers and banks those platforms are {% include tip.html t="azure" label="Microsoft Azure" %} and {% include tip.html t="databricks" %}, so an agentic model is designed around them. On your own, GitHub covers much of the same ground, so each stage sets the building blocks next to what you would use without them:

{% include mf-platform.html stages="code~Code and release~Azure DevOps or GitHub Actions run the tests and linters on every change~Git folders linked to Azure DevOps or GitHub~GitHub, with GitHub Actions running the tests and linters on every pull request|database~Data~Azure Data Lake Storage holds the raw, cleaned and ready layers~Delta Lake tables governed in Unity Catalog, with a version history~Files in the repository or a local database, kept apart from the calculations|bolt~Running the logic~Azure Functions or Container Apps~Lakeflow Jobs on a schedule~A scheduled GitHub Actions workflow, or a script on your own machine|robot~Language models and agents~Microsoft Foundry, behind your own tenant~Agent Bricks, with your own data rules~Claude Code, Codex or GitHub Copilot, with their own subscription or API|key~Secrets and access~Azure Key Vault and Microsoft Entra ID~Access to data set in Unity Catalog~GitHub secrets and environment variables, never in the code|gauge~Evaluation and monitoring~Azure Monitor logs the calls the agent sends it~MLflow tracks the evaluation set on every change~The evaluation set in the repository, run by GitHub Actions, with MLflow if you want to track runs" loop="Every change goes around again: the tests, the data, the run, the agent, the access and the evaluation are checked before the next release." %}

The data itself has three layers: raw, cleaned and ready for use. Raw data never changes, so everything after it can be rebuilt. Columns, types and limits are checked on the way in and on the way out, and a manual correction is a row of data with a reason and an owner. For the share-picking model the raw statements stay as they arrived, whatever is later corrected in them.

## What Comes Next

Each model has a test set with known answers, a code check on every figure and a person who signs off. [Governance](/modelling/governance) says what to write down before a model of your own goes near a decision.

{% include ft-charts-script.html %}
{% include tips-script.html %}
