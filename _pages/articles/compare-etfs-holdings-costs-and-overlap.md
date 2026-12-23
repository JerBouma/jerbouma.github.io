---
title: "How to Compare ETFs: Holdings, Costs and Overlap"
seo_title: "Compare ETFs in Python: Holdings, Costs and Overlap"
date: 2028-01-04 15:00:00 +0100
last_modified_at: 2028-01-04
permalink: /articles/compare-etfs-holdings-costs-and-overlap
excerpt: "VOO and VTI share 89% of their holdings, and a total market fund of about 3,400 companies is as concentrated as about 59 equally weighted ones. Four worked examples in Python with the costs, holdings, sector weights and overlap of US stock ETFs."
description: "Compare ETFs in Python: expense ratio and tracking difference, the largest holdings, sector weights and the overlap between two funds, for VOO, VTI, QQQ, SPY and SCHD."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [Risk & Derivatives, Finance How-to]
share: true
standfirst: "Two ETFs with different names can hold mostly the same companies, and two that follow the same index can cost different amounts. In Python, what a fund costs, what it holds and how much it shares with another fund are each one method call."
key_points:
  - "Over 2016 to 2025, SPY returned about 0.10% a year less than the S&P 500 with dividends, against 0.03% for IVV and VOO. That gap is close to what each fund charges."
  - "VTI holds about 3,400 companies, but its ten largest make up a third of it, and by weight it is as concentrated as about 59 equally weighted companies."
  - "VOO and VTI share 89% of their holdings, so owning both adds little. SCHD shares less than a tenth with either."
image: /assets/images/articles/compare-etfs-holdings-costs-and-overlap/cover.jpg
cover:
  image: /assets/images/articles/compare-etfs-holdings-costs-and-overlap/cover.jpg
  alt: "A painting of a woven basket full of fruit on a ledge, with an apple, pears, figs and bunches of white and black grapes among green and withered leaves, against a plain pale yellow wall."
  credit: "Basket of Fruit, Caravaggio, c. 1597-1600, Pinacoteca Ambrosiana, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Canestra_di_frutta_(Caravaggio).jpg"
  position: "50% 60%"
  creator: "Caravaggio"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
Vanguard's S&P 500 fund (VOO) and its total US stock market fund (VTI) look like two different choices. One holds about 500 companies and the other about 3,400. Yet 89% of the two portfolios is the same, because the largest companies weigh so much in both that the extra 3,000 small ones hardly change the mix.

How do you compare ETFs before you buy one, or before you add a second? The fund's name and its index say little about what you actually own. With the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, the cost, the holdings, the sector weights and the overlap between funds are each one method call for as many funds as you like. Below are four worked examples for US stock ETFs, followed by a section on where holdings data can give the wrong picture. The holdings are as published in December 2026, and the returns run to 31 December 2025.

<div class="ca-strip">
  <div><strong>7 ETFs</strong><span>SPY, IVV, VOO, VTI, QQQ, VUG and SCHD</span></div>
  <div><strong>4 questions</strong><span>cost, holdings, sectors and overlap</span></div>
  <div><strong>4</strong><span>worked examples below, with charts</span></div>
  <div><strong>Free</strong><span>open-source code, with a data key</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free and open source</p>
  <p>The Finance Toolkit gives you financial statements, 1400+ ratios, models and indicators, and macro data for 60+ countries, each calculated in the open so you can check how a number was made.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit" class="hp-btn hp-btn--primary">Explore the Finance Toolkit <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/docs" class="hp-btn hp-btn--ghost">Documentation</a></p>
</div>

## What You Need

<div class="ca-cards">
  <div><i class="ca-icon fab fa-python" aria-hidden="true"></i><p class="ca-card-title">Python with the Finance Toolkit</p><p>Any recent Python version and one command, <code>pip install financetoolkit</code>. A notebook works well for looking at the tables.</p></div>
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>The holdings and fund profiles come from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. Its pricing page lists which plans include the ETF holdings.</p></div>
</div>

Every example uses the placeholder `FINANCIAL_MODELING_PREP_KEY`, which you replace with your own key. The returns include dividends. A fund's holdings are a snapshot of the latest positions it published, so the same call made on another day can give somewhat different weights.

## Getting the Data

The steps are the same for every fund:

1. Install the library with `pip install financetoolkit`.
2. Create a `Toolkit` object with the tickers of the funds.
3. Call the method you need from `toolkit.etf`, such as `get_profile`.
{: .ca-steps}

The three largest S&P 500 ETFs are SPY from State Street, IVV from iShares and VOO from Vanguard. To create a `Toolkit` for them:

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY", "IVV", "VOO"], api_key="FINANCIAL_MODELING_PREP_KEY")
```

To get the profile of each fund:

```python
toolkit.etf.get_profile()
```

Which returns, among other rows:

| | SPY | IVV | VOO |
|:--|--:|--:|--:|
| Expense Ratio | 0.0009 | 0.0003 | 0.0003 |
| Assets Under Management | 789,448,000,000 | 866,557,804,897 | 1,100,000,000,000 |
| Holdings Count | 504 | 506 | 506 |
| NAV Date | 2026-12-22 | 2026-12-22 | 2026-12-21 |

The expense ratio is what a fund charges every year as a fraction of what you hold in it, so 0.0003 is 0.03%, or $3 a year on $10,000. SPY's is about 0.09%. The profile also gives the issuer, the inception date, the net asset value (what the holdings are worth per share) and how far the market price sits above or below it.

## What You Can Compare

Each example below starts with the question you want answered and the call that answers it. **The code is what you run, the chart is what comes back.** Swap in your own funds and it works the same way.

<div class="ca-nav">
  <a href="#costs"><i class="fas fa-receipt" aria-hidden="true"></i>Costs</a>
  <a href="#holdings"><i class="fas fa-list-ol" aria-hidden="true"></i>Holdings</a>
  <a href="#sectors"><i class="fas fa-chart-pie" aria-hidden="true"></i>Sectors</a>
  <a href="#overlap"><i class="fas fa-object-group" aria-hidden="true"></i>Overlap</a>
</div>

### What does a fund really cost? {#costs}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How much did SPY, IVV and VOO return below the S&P 500 with dividends in every year from 2016 to 2025, and over the ten years together?<span class="ca-q__tool">Finance Toolkit · etf · get_tracking</span></p></div>

The expense ratio is the fee, and the tracking difference shows how the fund actually did: the fund's return minus the return of the index it follows, a year at a time. Trading costs, cash held for dividends and income from lending shares all show up in it too. To measure it against the total return index, which is the S&P 500 with dividends reinvested:

```python
toolkit = Toolkit(["SPY", "IVV", "VOO"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker="^SP500TR", start_date="2016-01-01", end_date="2025-12-31")
toolkit.etf.get_tracking(period="monthly")
```

`yearly=True` gives it per calendar year. All three trailed the index in most years, and SPY by the most:

{% capture code_costs %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["SPY", "IVV", "VOO"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    benchmark_ticker="^SP500TR",
    start_date="2016-01-01",
    end_date="2025-12-31",
)

# The return of each fund minus that of the index, per calendar year
tracking_per_year = toolkit.etf.get_tracking(yearly=True)

# Over the ten years together, on monthly returns
tracking = toolkit.etf.get_tracking(period="monthly")

# The same on daily returns, for the tracking error in the last section
tracking_daily = toolkit.etf.get_tracking()

# The expense ratio of each fund
expense_ratios = toolkit.etf.get_profile().loc["Expense Ratio"]
```
{% endcapture %}
{% include ft-chart.html id="etfhow-costs" src="/assets/data/article-charts.json" label="Return against the index, three S&P 500 ETFs" code=code_costs mcp="How much did SPY, IVV and VOO return below the S&P 500 Total Return index (^SP500TR) in every calendar year from 2016 to 2025, and what was their tracking difference over the ten years together on monthly returns? Give their expense ratios as well." %}

Over the ten years together SPY returned about 0.10% a year less than the index, and IVV and VOO about 0.03%. Those gaps sit close to what each fund charges. SPY is also organised as a unit investment trust, an older structure that keeps the dividends of its holdings in cash until it pays them out, which costs it a little return when the market is rising.

On $10,000 the difference between SPY and VOO is about $7 a year. For a fund you trade every day that hardly matters, while over decades in a retirement account it adds up. SPY trades far more than the other two, which is why traders and option desks still use it.

<div class="ca-take"><p>The expense ratio is the starting point. The tracking difference shows what the fund actually cost you.</p></div>

### What does it actually hold? {#holdings}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What are the ten largest holdings of VOO, VTI and SCHD, with share classes of one company counted together, and how concentrated is each fund?<span class="ca-q__tool">Finance Toolkit · etf · get_holdings, get_concentration</span></p></div>

The holdings are the list of securities in the fund with their weights. With `merge_share_classes=True`, Alphabet's A and C shares count as one company. To get them for the S&P 500 fund, the total market fund and Schwab's dividend fund:

```python
toolkit = Toolkit(["VOO", "VTI", "SCHD"], api_key="FINANCIAL_MODELING_PREP_KEY")
toolkit.etf.get_holdings(merge_share_classes=True)
```

The two Vanguard funds have the same ten companies at the top, and the dividend fund none of them:

{% capture code_holdings %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["VOO", "VTI", "SCHD"], api_key="FINANCIAL_MODELING_PREP_KEY")

holdings = toolkit.etf.get_holdings(merge_share_classes=True).reset_index(level=1, drop=True)

# Leave out futures, cash, collateral, total return swaps and CVRs, which the provider lists as holdings
non_company = ~holdings["Security"].astype(bool) | holdings["Name"].astype(str).str.contains(
    r"^TRS:|Synthetic Cash|(?<=[\s-])CVR\b|CVR$|Dec26|MAR 27|FDec26|^SL[A-Z]{2,}\d{4}$|^MKTLIQ|US Dollar",
    case=False, regex=True)
companies = holdings[~non_company]

# The ten largest holdings of each fund
top_ten = companies.groupby(level=0).apply(lambda fund: fund.nlargest(10, "Weight")).droplevel(0)

# The number of companies, the weight of the ten largest and the effective number of holdings
weights = companies.groupby(level=0)["Weight"]
concentration = pd.DataFrame({
    "Companies": weights.size(),
    "Top 10 weight": weights.apply(lambda w: w.nlargest(10).sum()),
    "Effective number": weights.apply(lambda w: 1 / (w ** 2).sum()),
})
```
{% endcapture %}
{% include ft-chart.html id="etfhow-holdings" src="/assets/data/article-charts.json" label="The ten largest holdings" code=code_holdings mcp="What are the ten largest holdings of VOO, VTI and SCHD by weight, with the share classes of one company (such as GOOGL and GOOG) merged, and what are the number of companies, the weight of the ten largest and the effective number of holdings of each fund, leaving out futures, cash, collateral, total return swaps and CVRs?" %}

VTI holds about 3,400 companies and VOO 500, yet the ten largest make up a third or more of both. Apple alone is 7 to 8% of both. SCHD holds 99 companies in more even weights, led by Texas Instruments and Verizon at 4.3% each.

The concentration call measures the same thing with one number, the effective number of holdings: how many equally weighted companies would give the same concentration. For VTI it is about 59 and for VOO about 46. A fund of thousands of stocks weighted by market value is in practice a fund of its few dozen largest.

<div class="ca-take"><p>The weight of the ten largest holdings says more about how spread out a fund is than the number of holdings.</p></div>

### Where is the money invested? {#sectors}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How are VOO, QQQ and SCHD split across sectors, and which sectors does each fund hold far more or far less of than the others?<span class="ca-q__tool">Finance Toolkit · etf · get_sector_weightings</span></p></div>

The sector weightings add up the holdings of each fund by sector. QQQ follows the Nasdaq-100, the 100 largest companies on the Nasdaq apart from banks and other financial companies. To compare it with the S&P 500 and the dividend fund:

```python
toolkit = Toolkit(["VOO", "QQQ", "SCHD"], api_key="FINANCIAL_MODELING_PREP_KEY")
toolkit.etf.get_sector_weightings()
```

Technology is more than half of QQQ, and SCHD leans the other way:

{% capture code_sectors %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["VOO", "QQQ", "SCHD"], api_key="FINANCIAL_MODELING_PREP_KEY")

sector_weights = toolkit.etf.get_sector_weightings()

# How far each fund is from the S&P 500 fund in every sector
difference_from_voo = sector_weights.sub(sector_weights["VOO"], axis=0)
```
{% endcapture %}
{% include ft-chart.html id="etfhow-sectors" src="/assets/data/article-charts.json" label="Sector weights of three US stock ETFs" code=code_sectors mcp="How are VOO, QQQ and SCHD split across sectors, as a share of each fund, and which sectors does each hold far more or far less of than the others?" %}

QQQ has 56% in technology against 36% for VOO, and almost nothing in financials or energy. SCHD has only 17% in technology. The consumer defensive sector, which includes makers of food and household goods, leads it at 21%, followed by healthcare at 18%, and energy is 14% of the fund against 4% of VOO. Those are the kind of companies that pay steady dividends.

So a dividend fund is also a bet on sectors. Compared with an S&P 500 fund it has more energy and consumer defensive companies and less technology, whether or not you meant to make that choice.

<div class="ca-take"><p>A fund built on one rule, such as dividends or a stock exchange, can end up with sector weights very different from the market.</p></div>

### How much do two funds overlap? {#overlap}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How much of their holdings do VOO, VTI, QQQ, VUG and SCHD share with each other, pair by pair?<span class="ca-q__tool">Finance Toolkit · etf · get_overlap</span></p></div>

The overlap of two funds is the part of their portfolios that is the same: for every company both hold, take the smaller of its two weights, and add those up. An overlap of 0.89 means 89% of the two funds is the same, so the second adds little that the first doesn't already hold. To get it for every pair of five funds, including Vanguard's growth fund VUG:

```python
toolkit = Toolkit(["VOO", "VTI", "QQQ", "VUG", "SCHD"], api_key="FINANCIAL_MODELING_PREP_KEY")
toolkit.etf.get_overlap()
```

The S&P 500 and the total market fund are almost the same portfolio:

{% capture code_overlap %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["VOO", "VTI", "QQQ", "VUG", "SCHD"], api_key="FINANCIAL_MODELING_PREP_KEY")

overlap = toolkit.etf.get_overlap()

# The active share: how much of each fund differs from the other (scaled to add up to one)
active_share = toolkit.etf.get_active_share()
```
{% endcapture %}
{% include ft-chart.html id="etfhow-overlap" src="/assets/data/article-charts.json" label="How much two ETFs hold of the same" code=code_overlap mcp="What is the overlap of the holdings of VOO, VTI, QQQ, VUG and SCHD, for every pair of funds, as the sum over the holdings they share of the smaller of the two weights?" %}

VOO and VTI share 89%. The growth funds share about half with the S&P 500 fund, since the same large technology companies lead all of them, and QQQ and VUG share 57% with each other. SCHD shares less than a tenth with any of the others, and almost nothing with VUG.

That makes overlap the quickest check before adding a fund. A portfolio of VOO, VTI and QQQ looks spread over three funds, but most of it is the same few dozen companies.

<div class="ca-take"><p>Check the overlap before adding a second fund, as funds with different names can hold mostly the same companies.</p></div>

## Where Holdings Data Can Mislead

A table of holdings looks exact, but how the numbers are made can change what they tell you. There are three things to watch.

The holdings are a snapshot. They are the latest positions each issuer published, and the data provider can update them weeks after the positions date, on different days for different funds. In this article the holdings of all three funds were updated on 22 December 2026. Rerun the code on another day and every weight in the last three examples moves a little.

One company can be two holdings. Alphabet has two listed share classes, GOOGL and GOOG, and a fund holds both. Counted separately, VOO's ten largest holdings make up 36.8% of the fund, while merged into one company they are 38.5%, because Alphabet moves up and another company enters the top ten. **The concentration of a fund depends on whether you count securities or companies, so use `merge_share_classes=True` when the question is about companies.**

Next to that, there is the tracking error, which is how far a fund strays from its index from one period to the next. It depends on how often you measure it. On daily returns SPY's was about 1.0% a year over 2016 to 2025, on monthly returns 0.3%. The fund closes at a slightly different moment than the index, and that noise mostly cancels out within a month. The tracking difference in the first example, the gap in return over a whole year, hardly depends on how often you measure.

## Tips for Comparing ETFs

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-globe" aria-hidden="true"></i><p class="ca-card-title">Countries</p><p><code>get_country_weightings</code> splits a fund by country, which matters most for international and world funds.</p></div>
  <div><i class="ca-icon fas fa-scale-unbalanced" aria-hidden="true"></i><p class="ca-card-title">Active share</p><p><code>get_active_share</code> gives the share of a fund that differs from another, the measure used to tell active funds from index funds.</p></div>
  <div><i class="ca-icon fas fa-tags" aria-hidden="true"></i><p class="ca-card-title">Valuation</p><p><code>get_look_through_valuation</code> gives a fund's price-to-earnings and other ratios from the companies it holds.</p></div>
  <div><i class="ca-icon fas fa-arrow-right-arrow-left" aria-hidden="true"></i><p class="ca-card-title">Liquidity</p><p><code>get_liquidity</code> shows how easily a fund trades, from its volume and the spread between buyers and sellers.</p></div>
  <div><i class="ca-icon fas fa-magnifying-glass" aria-hidden="true"></i><p class="ca-card-title">Who holds a stock</p><p><code>get_holders</code> turns the question around: which ETFs hold a given company, starting with the one holding the most shares.</p></div>
  <div><i class="ca-icon fas fa-money-bill-transfer" aria-hidden="true"></i><p class="ca-card-title">Other currencies</p><p><code>currency="EUR"</code> on the Toolkit converts prices and assets, for comparing funds listed in Europe and the US.</p></div>
</div>

## Not a Python User?

The same data is available without writing code, through the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which connects an AI assistant to the same methods. The MCP question under each chart above returns the same data when you type it into a connected assistant. The guides for each assistant cover the setup:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-grok-to-financial-data"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

To find which ETFs exist in a category or from an issuer before comparing them, see [how to find and analyze stocks and ETFs with Claude](/articles/find-stocks-and-etfs-with-claude). Problems or ideas for the library are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

### Data and method

**Source:** fund holdings, profiles and sector weightings via Financial Modeling Prep (sector weightings and profiles with Yahoo Finance as a fallback), as published on 22 December 2026; daily prices of SPY, IVV and VOO and of the S&P 500 Total Return index via Financial Modeling Prep, January 2016 to December 2025, retrieved on 23 December 2026.

**How the series is built:** the tracking difference is the annualized return of each fund, with its distributions, minus that of the S&P 500 Total Return index, over 2016 to 2025 on monthly returns and per calendar year. The tracking error is the annualized standard deviation of the difference in return. The concentration measures and the ten largest holdings merge the share classes of one company using the issuer code in their CUSIP, a US security identifier. The effective number of holdings is one over the sum of the squared weights. The overlap of two funds is the sum, over the holdings they share, of the smaller of the two weights, matched on ISIN, with the weights as listed.

**What I did to it:** nothing beyond the Toolkit's own calculations, other than shortening company names for the chart labels, leaving the cash line out of the sector chart, and leaving futures, cash, collateral, total return swaps and CVRs out of the holdings, the ten largest and the company counts, since the provider lists them as holdings. The weights are the funds' own, not rescaled.

**Limits:** holdings are a snapshot of one day and change as companies grow, shrink and enter or leave an index. Sector labels are the data provider's and can differ from the index provider's own classification. The tracking difference covers ten years of three funds and leaves out taxes and the spread you pay when you trade.

**Reproduce it:** every chart is made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([ETF docs](/projects/financetoolkit/docs/etf)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Richard Roll (1992), [A Mean/Variance Analysis of Tracking Error](https://doi.org/10.3905/jpm.1992.701922){:target="_blank"}, The Journal of Portfolio Management 18(4), on measuring how far a portfolio strays from its benchmark. K. J. Martijn Cremers and Antti Petajisto (2009), [How Active Is Your Fund Manager? A New Measure That Predicts Performance](https://doi.org/10.1093/rfs/hhp057){:target="_blank"}, Review of Financial Studies 22(9), which introduced active share, the measure behind overlap.

{% include ft-charts-script.html %}
