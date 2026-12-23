---
title: "How to Check Financial Health with the Altman Z-Score"
seo_title: "Altman Z-Score in Python: Check a Company's Financial Health"
date: 2027-07-20 15:00:00 +0200
last_modified_at: 2027-07-20
permalink: /articles/check-financial-health-altman-z-score
excerpt: "Spirit Airlines' accounts scored like a AA credit in 2014 and like a CCC credit in 2024, the year it filed for bankruptcy. Five worked examples in Python with the Altman Z-Score, its versions and two other distress scores."
description: "Calculate the Altman Z-Score in Python, pick the right version for the company and read the zones, with Intel, Boeing, Spirit Airlines and Apple as examples."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [Fundamental Analysis, Finance How-to]
share: true
standfirst: "Edward Altman's score turns five lines of a company's accounts into one number that says whether it looks like the companies that went bankrupt or the ones that survived. In Python it is one method call, and the harder part is knowing which version to use and when not to trust it."
key_points:
  - "Spirit Airlines slid from the safe zone in 2018 into the distress zone in 2022, two years before it filed for bankruptcy in November 2024."
  - "Delta and United sat in the distress zone in every year from 2014 to 2024, while Delta regained an investment-grade rating, so compare a company with its own industry as well as with the cut-offs."
  - "About 8 of the 10.3 points of Apple's score in 2025 come from its share price. With the book value of its equity instead, Apple lands in the grey zone."
image: /assets/images/articles/check-financial-health-altman-z-score/cover.jpg
cover:
  image: /assets/images/articles/check-financial-health-altman-z-score/cover.jpg
  alt: "A doctor in a powdered wig takes the pulse of a pale young woman in a pink silk dress who sits propped up on a pillow, while her mother, a maid and a boy with a bow and arrows look on."
  credit: "The Doctor's Visit, Elisabeth Geertruida Wassenbergh, 1750 to 1760, Rijksmuseum, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Het_doktersbezoek_Rijksmuseum_SK-A-3740.jpeg"
  position: "50% 35%"
  creator: "Elisabeth Geertruida Wassenbergh"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
In 2014 the accounts of Spirit Airlines scored like those of a company with a AA credit rating, close to the best there is. Ten years later they scored like a CCC credit, near the bottom of the scale, and in November 2024 the airline filed for bankruptcy, after its merger with JetBlue had been called off earlier that year. The same score put Delta and United in the distress zone in every one of those years, and neither of them went bankrupt.

How do you check a company's financial health from its accounts? The best-known way is the Altman Z-Score, which weighs five ratios from the balance sheet and income statement into one number and reads it against two cut-offs: below the first the company looks like the ones that failed, above the second like the ones that survived. With the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, the score, its parts and its zone are one method call for as many companies as you like. Below are five worked examples with fiscal years up to 2025, retrieved on 20 December 2026.

<div class="ca-strip">
  <div><strong>5 ratios</strong><span>weighed into one score</span></div>
  <div><strong>3 zones</strong><span>distress, grey and safe</span></div>
  <div><strong>5</strong><span>worked examples below, with charts</span></div>
  <div><strong>Free</strong><span>open-source code, free data plan to start</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free and open source</p>
  <p>The Finance Toolkit gives you financial statements, 1400+ ratios, models and indicators, and macro data for 60+ countries, each calculated in the open so you can check how a number was made.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit" class="hp-btn hp-btn--primary">Explore the Finance Toolkit <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/docs" class="hp-btn hp-btn--ghost">Documentation</a></p>
</div>

## What You Need

<div class="ca-cards">
  <div><i class="ca-icon fab fa-python" aria-hidden="true"></i><p class="ca-card-title">Python with the Finance Toolkit</p><p>Any recent Python version and one command, <code>pip install financetoolkit</code>. A notebook works well for looking at the tables.</p></div>
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>The statements and share prices behind the score come from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. The free plan (250 requests a day, five years of data, companies listed in the US) covers the last five years of each example; the full ten years need a paid plan.</p></div>
</div>

Without a key, the Toolkit falls back to Yahoo Finance, which has fewer years and fewer line items. Every example below uses the placeholder `FINANCIAL_MODELING_PREP_KEY`, which you replace with your own key. The score is calculated from the income statement and balance sheet, which [the first how-to of this series](/articles/get-company-fundamentals-in-python) shows how to get.

## Getting the Score

The steps are the same for every company:

1. Install the library with `pip install financetoolkit`.
2. Create a `Toolkit` with the tickers, your key and the period you want.
3. Call `get_altman_z_score` from `toolkit.models`, with `zone=True` to get the zone next to the score.
{: .ca-steps}

To create a Toolkit for Coca-Cola, Intel and Boeing from 2015 to the end of 2025:

```python
from financetoolkit import Toolkit

companies = Toolkit(["KO", "INTC", "BA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")
```

To get the score with its zone:

```python
companies.models.get_altman_z_score(zone=True)
```

Which returns, for Intel and the last five years:

| | 2021 | 2022 | 2023 | 2024 | 2025 |
|:--|--:|--:|--:|--:|--:|
| Working Capital to Total Assets | 0.1846 | 0.1002 | 0.0794 | 0.0593 | 0.1519 |
| Retained Earnings to Total Assets | 0.4054 | 0.3866 | 0.3610 | 0.2495 | 0.2317 |
| EBIT to Total Assets | 0.1155 | 0.0128 | 0.0005 | −0.0594 | −0.0105 |
| Market Value to Total Liabilities | 2.8742 | 1.3826 | 2.5936 | 0.9500 | 1.9277 |
| Sales to Total Assets | 0.4692 | 0.3463 | 0.2831 | 0.2703 | 0.2500 |
| Altman Z-Score | 3.3641 | 1.8796 | 2.4415 | 1.0647 | 1.8786 |
| Zone | Safe | Grey | Grey | Distress | Grey |

Every company gets the five ratios, the score and the zone, with a column per fiscal year. The score adds up the five ratios, each times its weight: 1.2 for working capital (short-term assets minus short-term debts), 1.4 for retained earnings (the profits kept in the company over the years), 3.3 for operating profit (EBIT), 0.6 for the market value of the shares and 1.0 for sales. Below 1.81 a company is in the distress zone and from 2.99 in the safe zone, with the grey zone in between.

## What You Can Check

Each example below starts with the question you want answered and the call that answers it. **The code is what you run, the chart is what comes back.** Swap in your own tickers and it works the same way.

<div class="ca-nav">
  <a href="#zones"><i class="fas fa-traffic-light" aria-hidden="true"></i>Safe or in distress</a>
  <a href="#five-parts"><i class="fas fa-layer-group" aria-hidden="true"></i>The five parts</a>
  <a href="#spirit-airlines"><i class="fas fa-plane" aria-hidden="true"></i>Spirit Airlines</a>
  <a href="#other-scores"><i class="fas fa-scale-balanced" aria-hidden="true"></i>Other distress scores</a>
</div>

### Is the company safe or in distress? {#zones}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Give the Altman Z-Score and its zone for Coca-Cola, Intel and Boeing for each fiscal year from 2015 to 2025.<span class="ca-q__tool">Finance Toolkit · distress_models · get_altman_z_score</span></p></div>

Altman built the score in 1968 from 66 US manufacturers, half of which had gone bankrupt, so the original version fits companies that make things. All three of these do. To get it for each of them:

```python
companies.models.get_altman_z_score(zone=True)
```

When plotted:

{% capture code_zones %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

companies = Toolkit(["KO", "INTC", "BA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

altman_z_score = companies.models.get_altman_z_score(zone=True)

score = altman_z_score.xs("Altman Z-Score", level=1)
zone = altman_z_score.xs("Zone", level=1)
```
{% endcapture %}
{% include ft-chart.html id="azhow-zones" src="/assets/data/article-charts.json" label="Altman Z-Score of Coca-Cola, Intel and Boeing" code=code_zones mcp="Give the Altman Z-Score and its zone for Coca-Cola (KO), Intel (INTC) and Boeing (BA) for each fiscal year from 2015 to 2025." %}

Coca-Cola stayed in the safe zone in all eleven years. Boeing was in the safe zone in 2017 and has been in the distress zone since 2020, after its 737 MAX was grounded worldwide in March 2019 following two crashes and the pandemic emptied the skies a year later. Intel took longer. It was safe until 2021, grey for two years and in the distress zone in 2024, the year it made a loss while it spent heavily on new factories. **Boeing has not left the distress zone since 2020, while Intel needed three years to fall from safe to distress.**

<div class="ca-take"><p>Read the score as a trend over several years, and look again when a company crosses into a lower zone.</p></div>

### Which part of the score pulled it down? {#five-parts}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Split Intel's Altman Z-Score into its five weighted parts for each fiscal year from 2015 to 2025.<span class="ca-q__tool">Finance Toolkit · distress_models · get_altman_z_score</span></p></div>

A single number hides what moved it. The five ratios come back with the score, so multiplying each by its weight shows how much every part adds:

```python
intel = Toolkit("INTC", api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

intel.models.get_altman_z_score()
```

When plotted:

{% capture code_parts %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

intel = Toolkit("INTC", api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

altman_z_score = intel.models.get_altman_z_score().loc["INTC"]

# Each ratio times its weight in the original Z-Score: the parts add up to the score
weights = {
    "Working Capital to Total Assets": 1.2,
    "Retained Earnings to Total Assets": 1.4,
    "EBIT to Total Assets": 3.3,
    "Market Value to Total Liabilities": 0.6,
    "Sales to Total Assets": 1.0,
}
parts = altman_z_score.loc[list(weights)].mul(list(weights.values()), axis=0)
```
{% endcapture %}
{% include ft-chart.html id="azhow-intel-parts" src="/assets/data/article-charts.json" label="Intel's Altman Z-Score in five parts" code=code_parts mcp="Give the five ratios of Intel's (INTC) Altman Z-Score for each fiscal year from 2015 to 2025 and multiply each by its weight in the original score: 1.2, 1.4, 3.3, 0.6 and 1.0." %}

Intel's score fell from 4.4 in 2019 to 1.1 in 2024. About two thirds of that fall came from one part, the market value of its shares against its debts, which shrank as the share price fell. The operating profit part went from adding about half a point to taking a little away, and the other three together lost less than half a point. In 2025 the shares recovered and the score went back into the grey zone, while operating profit was still below zero.

That follows from how the original score is built: the market value of the shares is often its largest part, so a falling share price lowers the score before the accounts show much distress, and a rising one lifts it without anything in the business changing. The last section comes back to this with Apple.

<div class="ca-take"><p>Before you act on a change in the score, check which part moved: the share price or the business.</p></div>

### Did the score warn before Spirit Airlines failed? {#spirit-airlines}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Give the non-manufacturing Altman Z-Score, its zone and its rating equivalent for Spirit Airlines, Delta and United for each fiscal year from 2014 to 2024.<span class="ca-q__tool">Finance Toolkit · distress_models · get_altman_z_score</span></p></div>

Airlines don't make things, so the original score is the wrong version for them. Altman and two co-authors built the Z''-Score for companies outside manufacturing in 1995: it leaves out sales, which differ too much between industries, and replaces the market value of the shares with the book value of equity, which is what the balance sheet says belongs to shareholders. It has its own cut-offs, 1.1 and 2.6, and the Toolkit can translate it into the credit rating whose companies scored about the same. To get all three:

```python
airlines = Toolkit(["SAVE", "DAL", "UAL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2024-12-31")

airlines.models.get_altman_z_score(method="non-manufacturing", zone=True, rating=True)
```

When plotted:

{% capture code_airlines %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

airlines = Toolkit(["SAVE", "DAL", "UAL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2024-12-31")

altman_z_score = airlines.models.get_altman_z_score(method="non-manufacturing", zone=True, rating=True)

score = altman_z_score.xs("Altman Z-Score", level=1)
rating_equivalent = altman_z_score.xs("Rating Equivalent", level=1)
```
{% endcapture %}
{% include ft-chart.html id="azhow-airlines" src="/assets/data/article-charts.json" label="Altman Z''-Score of Spirit Airlines, Delta and United" code=code_airlines mcp="Give the non-manufacturing Altman Z-Score with its zone and rating equivalent for Spirit Airlines (SAVE), Delta (DAL) and United (UAL) for each fiscal year from 2014 to 2024." %}

Spirit's score went down in every year. It was in the safe zone until 2018, grey from 2019 and in the distress zone from 2022, two years before it filed. In rating terms it went from AA to CCC over the decade. Most of the slide came from losses: Spirit lost money in every year from 2020, which ate into its retained earnings and its equity until there was hardly any left.

Delta and United were in the distress zone in every year as well, scoring like a B or CCC credit, and neither of them went bankrupt. By the end of 2024 all three large rating agencies rated Delta investment grade (the upper part of the rating scale) again, after S&P [became the last of them to upgrade it](https://news.delta.com/sp-upgrades-deltas-credit-rating-strong-financial-performance-air-travel-demand){:target="_blank"}. Airlines own expensive planes, owe a lot on them and sell tickets before they fly, so their working capital and equity are small by nature. For them the zone says little on its own, and the gap with the rest of the industry says far more: Spirit went from far above both of them in 2014 to below both of them in 2024.

<div class="ca-take"><p>Use the Z''-Score for companies that don't make things, and compare a company with its own industry before you read its zone.</p></div>

### Do the other distress scores agree? {#other-scores}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Give the Ohlson O-Score and the Zmijewski score, each as a probability of bankruptcy, for Spirit Airlines, Delta and United for each fiscal year from 2014 to 2024.<span class="ca-q__tool">Finance Toolkit · distress_models · get_ohlson_o_score, get_zmijewski_score</span></p></div>

The Z-Score isn't the only model of its kind. James Ohlson's O-Score of 1980 uses nine measures of size, debt, the ability to pay short-term bills and profit, and Mark Zmijewski's score of 1984 only three. Both turn the result into a probability of bankruptcy, which makes them easier to compare than a score with cut-offs. They are in the same `models` module:

```python
airlines.models.get_ohlson_o_score()
airlines.models.get_zmijewski_score()
```

When plotted:

{% capture code_other_scores %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

airlines = Toolkit(["SAVE", "DAL", "UAL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2024-12-31")

ohlson_o_score = airlines.models.get_ohlson_o_score()
zmijewski_score = airlines.models.get_zmijewski_score()

ohlson_probability = ohlson_o_score.xs("Ohlson Bankruptcy Probability", level=1)
zmijewski_probability = zmijewski_score.xs("Zmijewski Bankruptcy Probability", level=1)
```
{% endcapture %}
{% include ft-chart.html id="azhow-other-scores" src="/assets/data/article-charts.json" label="Ohlson and Zmijewski probabilities of bankruptcy for Spirit Airlines, Delta and United" code=code_other_scores mcp="Give the Ohlson O-Score and the Zmijewski score with their bankruptcy probabilities for Spirit Airlines (SAVE), Delta (DAL) and United (UAL) for each fiscal year from 2014 to 2024." %}

Both models ranked Spirit the weakest of the three by 2023, a year before the Z''-Score did. Ohlson's model gave Spirit a probability of bankruptcy of about 10% in 2023, against about 2% for Delta and United, which is a far clearer split than the zones gave. Zmijewski's model is much harsher on the whole industry: it put Delta and United at about 50% to 60% in 2024 and Spirit close to certain.

The two models agree on which airline is weakest and disagree a lot on how likely a bankruptcy is. The probabilities come from the samples each model was estimated on, decades ago, so read them as a ranking and a trend. They don't give the chance that a company fails next year.

<div class="ca-take"><p>When several distress scores rank a company last in its industry, the warning is worth more than any single score.</p></div>

## Apple's Score Is Mostly Its Share Price

The original Z-Score uses the market value of the shares, and for a company whose shares are highly valued that one part can be far bigger than the other four. Apple's score was 10.3 in 2025, far above the safe cut-off, and about 8 of those points came from the market value of its shares against its debts. Its retained earnings part has been below zero since 2022, because Apple has spent more on buying back its own shares than it kept as profit. Without the share price, Apple's score would look much more ordinary.

The private-company version of the score, the Z'-Score of 1983, uses the book value of equity instead of the market value and has its own cut-offs. Switching to it takes one argument:

{% capture code_apple %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

apple = Toolkit("AAPL", api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

market_value = apple.models.get_altman_z_score(zone=True)
book_value = apple.models.get_altman_z_score(method="private", zone=True)
```
{% endcapture %}
{% include ft-chart.html id="azhow-apple" src="/assets/data/article-charts.json" label="Apple's Altman Z-Score with market and book value" code=code_apple mcp="Give Apple's (AAPL) Altman Z-Score for each fiscal year from 2015 to 2025, once with the original method and once with the private method, each with its zone." %}

With the book value of its equity, Apple's score in 2025 is 2.3, in the grey zone, and it has been grey in every year since 2015. **The same company lands far in the safe zone or in the grey zone, depending on one input.** Neither says Apple is in trouble, as it earns a large profit on its assets every year. It does show that the safe zone of the original score says as much about how the market values a company as about its accounts. Coca-Cola shows the same thing: safe in every year with its share price, grey in every year with its book equity.

Next to that, none of the versions works for banks and insurers. Debt is the raw material of their business, and working capital and sales mean something else on their balance sheets, so the Toolkit warns when one of the tickers is a bank, insurer or lender.

## Tips for Checking Financial Health

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-industry" aria-hidden="true"></i><p class="ca-card-title">Pick the version</p><p>The original score for listed manufacturers, <code>method="non-manufacturing"</code> for the rest, <code>method="private"</code> when there is no share price or you want to leave it out.</p></div>
  <div><i class="ca-icon fas fa-plane" aria-hidden="true"></i><p class="ca-card-title">Compare within an industry</p><p>Airlines and other companies with expensive assets and thin equity can sit in the distress zone for years. Put a company next to its peers before you read its zone.</p></div>
  <div><i class="ca-icon fas fa-chart-line" aria-hidden="true"></i><p class="ca-card-title">Look at the trend</p><p>A company that drops a zone, and keeps dropping, is a better warning than one low score in a bad year.</p></div>
  <div><i class="ca-icon fas fa-layer-group" aria-hidden="true"></i><p class="ca-card-title">Check the parts</p><p>The five ratios come back with the score. See whether the share price or the business moved it.</p></div>
  <div><i class="ca-icon fas fa-building-columns" aria-hidden="true"></i><p class="ca-card-title">Leave out banks</p><p>Banks, insurers and lenders need their own measures, such as capital ratios. The Toolkit warns when one is among your tickers.</p></div>
  <div><i class="ca-icon fas fa-calendar-days" aria-hidden="true"></i><p class="ca-card-title">End at a full year</p><p>The score is built for yearly accounts. A year that isn't complete yet can come back empty, so end at the last full fiscal year.</p></div>
</div>

## Not a Python User?

The same scores are available without writing code, through the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which connects an AI assistant to the same methods. The MCP question under each chart above returns the same data when you type it into a connected assistant. The guides for each assistant cover the setup:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-grok-to-financial-data"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

To compare the profitability of the companies you check, see [how to compare two companies' margins and returns on capital](/articles/compare-company-profitability). Problems or ideas for the library are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

### Data and method

**Source:** the income statements and balance sheets as the companies file them, and the share prices at each fiscal year end, via Financial Modeling Prep, for the fiscal years 2014 to 2025, retrieved on 20 December 2026. The airlines end in 2024, the year Spirit Airlines filed for bankruptcy.

**How the series is built:** the original Z-Score is 1.2 times working capital, 1.4 times retained earnings and 3.3 times EBIT, each over total assets, plus 0.6 times the market value of the shares over total liabilities and 1.0 times sales over total assets, with zones at 1.81 and 2.99. The Z'-Score uses the book value of equity, with zones at 1.23 and 2.90, and the Z''-Score leaves out sales, with zones at 1.1 and 2.6. The rating equivalent is the S&P rating whose median Z''-Score plus 3.25 is nearest, from Altman's table of 2013. The Ohlson and Zmijewski probabilities come from the logit and probit models of their papers.

**What I did to it:** nothing beyond the Toolkit's own calculations. The five parts of Intel's score are each ratio times its weight. Fiscal years are shown as the calendar year they mostly fall in.

**Limits:** the models were estimated on US companies decades ago, and their cut-offs and probabilities carry over only roughly. Spirit's 2024 accounts were published after it filed. Companies restate earlier years, so the data shows the latest version. Credit ratings mentioned in the text are those of S&P.

**Reproduce it:** every chart is made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Altman Z-Score docs](/projects/financetoolkit/docs/models/altman-z-score)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Edward I. Altman (1968), [Financial Ratios, Discriminant Analysis and the Prediction of Corporate Bankruptcy](https://doi.org/10.1111/j.1540-6261.1968.tb00843.x){:target="_blank"}, The Journal of Finance 23(4), the original score. James A. Ohlson (1980), [Financial Ratios and the Probabilistic Prediction of Bankruptcy](https://doi.org/10.2307/2490395){:target="_blank"}, Journal of Accounting Research 18(1). Mark E. Zmijewski (1984), [Methodological Issues Related to the Estimation of Financial Distress Prediction Models](https://doi.org/10.2307/2490859){:target="_blank"}, Journal of Accounting Research 22.

{% include ft-charts-script.html %}
