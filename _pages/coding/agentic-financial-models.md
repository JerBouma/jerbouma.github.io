---
title: Agentic Financial Models
seo_title: "Building Financial Models with AI Agents"
excerpt: "Three worked agentic models, a factor model, an interest rate hedge and an ALM scenario analysis: how to approach each one, what the agent does, what stays in code and where Azure, Databricks or GitHub come in."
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

Three models cover most of what an agent has to handle: a factor model that explains where a return comes from, a hedging model that removes a risk, and an ALM scenario analysis that shows what happens to a balance sheet.

## How a Language Model Reads Text {#how-a-language-model-works}

A language model turns text into numbers, called {% include tip.html t="embedding" label="embeddings" %}, so that similar meanings end up close together. It writes the answer one likely word at a time, and its context window has a size limit and a cost. It writes the most plausible text, not a verified one, so an agent can sound certain and be wrong, which is why the numbers in this chapter come from code. Reading text has four layers. Start with the first and stop as early as the question allows, because each layer costs more and is harder to check:

{% include mf-ladder.html items="magnifying-glass~Word search~Counts how often words occur~Easiest to check|list-check~Topic modelling~Groups documents by the words they share|sliders~Embeddings~Compares meaning, not words|comments~Generation~Writes an answer in prose~Hardest to check" %}

Models also read charts and tables, but a table is still text to them, so check its figures against the source.

## A Factor Model: Where Does a Return Come From?

A factor model splits the return of a share or fund into exposure to known drivers, such as the market, size and value, and a remainder that none of them explains, the alpha. The question is whether the long record of Berkshire Hathaway is skill or just exposure to factors. The steps:

{% include mf-steps.html items="you~Fix the question~Berkshire Hathaway (BRK-B), 2005 to 2025, with the five Fama and French factors. Fix all three before you ask, or the agent picks its own.|agent~Collect and align the data~Daily returns from the Finance Toolkit and the factor returns of the Kenneth French data library, on the same days, minus the risk-free rate.~~Look at the first and last dates the agent reports. A series that starts a month late changes the result without any error message.|logic~Run the regression~The factors explain 53% of the variation, and a market loading of 0.70 fits a share that moves less than the market. The alpha is annualised and tested with standard errors that allow for days that depend on the days before, so a lucky stretch is not mistaken for skill.|agent~Write the finding~A note for a portfolio manager, using only the figures the code returned.~~Every number in the text must appear in the output. If one does not, the text is wrong.|you~Judge the conclusion~Repeat the regression with Carhart's four factors, which include momentum, and see whether the answer changes." %}

The loadings show what the return is made of. Berkshire moves less than the market, leans toward value and away from small and profitable companies:

{% include ft-chart.html id="model-factor" src="/assets/data/modelling-charts.json" label="Factor loadings of Berkshire Hathaway" %}

<details class="mf-code" markdown="1">
<summary>The regression in Python</summary>

```python
import io, zipfile, urllib.request
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Toolkit

# Factors: Kenneth French data library, daily, in percent
URL = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_5_Factors_2x3_daily_CSV.zip"
archive = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(URL).read()))
raw = archive.read(archive.namelist()[0]).decode()
rows = [l.split(",") for l in raw.splitlines() if l[:8].isdigit()]
factors = pd.DataFrame([[float(x) for x in r[1:7]] for r in rows], columns=["Mkt-RF", "SMB", "HML", "RMW", "CMA", "RF"],
                       index=pd.to_datetime([r[0] for r in rows], format="%Y%m%d"))

# Prices: Finance Toolkit (replace the placeholder with your FinancialModelingPrep key)
toolkit = Toolkit(["BRK-B"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-12-01", end_date="2025-12-31")
prices = toolkit.get_historical_data(period="daily")[("Adj Close", "BRK-B")]
prices.index = prices.index.to_timestamp()

# Daily excess returns in percent, aligned on the same days
data = pd.concat([prices.pct_change() * 100, factors], axis=1, join="inner").dropna().loc["2005":"2025"]
y = data.iloc[:, 0] - data["RF"]
X = sm.add_constant(data[["Mkt-RF", "SMB", "HML", "RMW", "CMA"]])
model = sm.OLS(y, X).fit(cov_type="HAC", cov_kwds={"maxlags": 5})

print(model.params.round(3).to_string())
print("alpha per year (%):", round(model.params["const"] * 252, 2), " t:", round(model.tvalues["const"], 2))
print("R2:", round(model.rsquared, 3))
```

</details>

**A positive alpha only counts when it is large compared with its uncertainty, and here it is not.** The alpha is 4.2% a year with a 95% range from -1.7% to 10.0%, so the result could simply be chance. With Carhart's four factors it is 3.3% and the answer is the same. The factor set comes from [Fama and French (2015)](https://doi.org/10.1016/j.jfineco.2014.10.010){: target="_blank"} and is one of several that could be used, which is itself a choice to report.

Step four, the note, is where a language model writes freely. I gave Claude Sonnet the figures of the regression in December 2026, and this is the note it wrote, word for word:

> BRK-B daily excess returns, 2005 to 2025, show market exposure of 0.70 (95% range 0.63 to 0.76). The stock tilts towards large companies (size -0.18, -0.28 to -0.08) and value (0.44, 0.35 to 0.53), with negative profitability exposure (-0.22, -0.32 to -0.12). Investment exposure (0.04, -0.10 to 0.17) is indistinguishable from zero. Alpha is 4.2% a year, but its range (-1.7% to 10.0%) includes zero. The five Fama and French factors explain 53% of return variation.

Every figure in it can be found in the input, which is the check to run before anyone else reads it.

<details class="mf-code" markdown="1">
<summary>The prompt</summary>

```text
Write a note for a portfolio manager of at most 90 words about this regression, using only the figures below. Do not add any figure or fact that is not in them.

Berkshire Hathaway B shares (BRK-B), daily excess returns 2005 to 2025 on the five Fama and French factors:
market 0.70 (95% range 0.63 to 0.76)
size -0.18 (-0.28 to -0.08)
value 0.44 (0.35 to 0.53)
profitability -0.22 (-0.32 to -0.12)
investment 0.04 (-0.10 to 0.17)
alpha 4.2% a year (95% range -1.7% to 10.0%)
R squared 0.53
```

</details>

On Azure and Databricks the tables sit in Delta Lake, the regression runs as a scheduled job and MLflow keeps every run. On GitHub the same script runs in GitHub Actions.

## Interest Rate Hedging: How Much Should We Hedge?

A hedging model sizes a position that removes a risk without leaving a new one behind. A bond portfolio of EUR 100 million loses value when rates rise, and a pay-fixed interest rate swap gains in that case:

{% include mf-steps.html items="you~Fix the risk and the target~The risk is the level of interest rates, the instrument a 10 year pay-fixed swap, and the target a portfolio that does not move with rates. Also say what is not covered: the shape of the curve, which one swap cannot remove.|agent~Read the portfolio~Loads positions, coupons, maturities and yields into a table with the weight of each bond.~~The weights add up to 100% and every bond has a yield on the valuation date. A bond that silently drops out changes the hedge unnoticed.|logic~Measure the exposure and size the swap~Repricing each bond one basis point up and down gives the DV01 of the portfolio, the money lost when rates rise by 0.01 point: EUR 56,600. Divided by the swap's DV01 it gives a notional of EUR 68.4 million.~~Reprice in full and not on duration alone. The notional times the swap DV01 must equal the portfolio DV01, and if it does not, the sizing is wrong, whatever the agent says.|logic~Revalue in scenarios~Rates up one point, down one point and a steeper curve. A parallel move leaves the hedged result within EUR 0.05 million of zero. A steeper curve leaves EUR 0.61 million.|agent~Report what is left~Explains in words a treasurer can use why the hedge works for a parallel move and not for a steeper curve." %}

Full repricing gives the result per scenario, and the chart shows where the hedge works and where it does not:

{% include ft-chart.html id="model-hedge" src="/assets/data/modelling-charts.json" label="Result of the hedge by scenario" %}

<details class="mf-code" markdown="1">
<summary>The hedge in Python</summary>

```python
# EUR million bonds: (face, maturity, coupon, yield), hedged with a 10-year pay-fixed swap at 3.6%
bonds = [(40, 3, 0.025, 0.030), (35, 7, 0.035, 0.035), (25, 12, 0.040, 0.038)]

def portfolio(shift=lambda n: 0.0):  # shift(maturity) is the yield change for each bond
    total = 0.0
    for face, n, coupon, y in bonds:
        cash = [face * coupon + (face if t == n else 0) for t in range(1, n + 1)]
        total += sum(c / (1 + y + shift(n)) ** t for t, c in enumerate(cash, 1))
    return total

def payer_swap(shift=0.0, rate=0.036, years=10):  # value to the payer of fixed, per unit of notional
    y = rate + shift
    return 1 - (sum(rate / (1 + y) ** t for t in range(1, years + 1)) + 1 / (1 + y) ** years)

dv01 = (portfolio(lambda n: -0.0001) - portfolio(lambda n: 0.0001)) / 2 * 1e6  # EUR per basis point
swap_dv01 = (payer_swap(-0.0001) - payer_swap(0.0001)) / 2
notional = dv01 / abs(swap_dv01) / 1e6  # EUR million
print(f"DV01 EUR {dv01:,.0f}, swap notional EUR {notional:.1f} million")

def scenario(name, shift):
    unhedged = portfolio(shift) - portfolio()
    swap = notional * (payer_swap(shift(10)) - payer_swap())  # the payer gains when rates rise
    print(f"{name:14} unhedged {unhedged:+.2f}  swap {swap:+.2f}  hedged {unhedged + swap:+.2f}")

scenario("Rates up 1", lambda n: 0.01)
scenario("Rates down 1", lambda n: -0.01)
# Steepener: +0.25 at 1 year and below, rising in a straight line to +1.00 at 12 years
scenario("Steeper", lambda n: (0.25 + 0.75 * min(max((n - 1) / 11, 0), 1)) / 100)
```

</details>

**A hedge sized on one number only works for the move that number describes.** The EUR 0.61 million left after the steepener is why professionals also hedge key rate durations, the sensitivity to one maturity at a time.

## ALM Scenario Analysis: Can We Meet the Liabilities?

An ALM scenario analysis revalues assets and liabilities together, because the gap between them is what matters. A pension fund has 130 of assets for every 100 of liabilities, a funding ratio of 130%. This is asset-liability management (ALM). How does it move when rates fall and equities drop together?

{% include mf-steps.html items="you~Choose the shocks and the threshold~Rates down one point, rates up one point, equities down 25%, and lower rates together with the equity fall. A failure is a funding ratio below 100%.~~Write the threshold down first, so the result cannot be fitted to it afterwards. It is the step easiest to skip.|agent~Gather the inputs~Reads liabilities and assets from the files, takes the discount curve from the Finance Toolkit and lists what each file contains: assets of 130, liabilities of 100 at 3%, cash flows over 40 years.~~Check the list against the report you already have, not against the model's description.|logic~Value the base case~Discounts the liabilities and prices the bonds on the same curve. The liabilities have a modified duration of 16 years and the bonds mature in 10, which is the source of the gap.~~The base funding ratio must match the last report, or nothing after it can be trusted.|logic~Revalue every scenario~Each side is revalued in full, not by duration, since a 40 year cash flow is not linear for a one point move. Falling rates raise the liabilities by more than the bonds, so the ratio drops from 130% to 115.5%.|agent~Explain the worst scenario~States which scenario hurts most and why.~How much of the worst outcome comes from the duration gap, and how much from the equity fall?~They are separate causes with separate fixes." %}

The chart shows the scenarios side by side:

{% include ft-chart.html id="model-alm" src="/assets/data/modelling-charts.json" label="Funding ratio by scenario" %}

<details class="mf-code" markdown="1">
<summary>The scenarios in Python</summary>

```python
# Pension fund: liabilities of 5 a year for 40 years at 3%, scaled to 100; assets 130
def liabilities(rate):
    pv = sum(5 / (1 + rate) ** t for t in range(1, 41))
    return pv * 100 / sum(5 / 1.03 ** t for t in range(1, 41))


def bonds(rate):  # 75 in 10-year bonds with a 3% annual coupon, priced as par at 3%
    return 75 * sum((0.03 + (1 if t == 10 else 0)) / (1 + rate) ** t for t in range(1, 11))


def funding_ratio(rate_shift=0.0, equity_shock=0.0):
    rate = 0.03 + rate_shift
    assets = bonds(rate) + 40 * (1 + equity_shock) + 15  # equities and other assets: 15 held flat
    return assets / liabilities(rate)


scenarios = {"Today": (0, 0), "Rates down 1": (-0.01, 0), "Rates up 1": (0.01, 0),
             "Equities down 25%": (0, -0.25), "Both": (-0.01, -0.25)}
for name, (dr, eq) in scenarios.items():
    print(f"{name:18} funding ratio {funding_ratio(dr, eq) * 100:.1f}%")
```

</details>

**The pension fund is exposed to falling rates because its liabilities are longer than its assets.** Falling rates cost 14.5 points of funding ratio, and together with the equity fall the ratio ends close to 107%. It still takes a much larger shock to fail: with rates down one point, equities would have to fall 46% before the ratio drops below 100%.

The last step is yours: add duration, hedge or accept the risk. A useful follow-up is the same chart after a hedge of 20 in long swaps. A platform helps most here, because the data comes from several systems, every team needs the same scenarios and others check the report. The [Azure and Databricks building blocks](/modelling/designing-financial-models#azure-and-databricks-as-building-blocks) from the previous chapter cover each stage.

## What Comes Next

Each model has a test set with known answers, a code check on every figure and a person who signs off. [Governance](/modelling/governance) says what to write down before a model of your own goes near a decision.

{% include ft-charts-script.html %}
{% include mf-pick-script.html %}
{% include tips-script.html %}
