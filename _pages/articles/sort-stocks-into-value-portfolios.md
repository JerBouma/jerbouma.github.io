---
title: "How to Sort Stocks into Value Portfolios and Test Them"
seo_title: "Value Portfolio Sorts in Python: Test a P/E Strategy"
date: 2028-02-01 15:00:00 +0100
last_modified_at: 2028-02-01
permalink: /articles/sort-stocks-into-value-portfolios
excerpt: "Sorted on P/E every month from 2016 to 2025, the cheapest fifth of the Dow returned 13.8% a year and the most expensive 13.0%, a gap that could simply be chance. Four worked examples in Python of sorting stocks into portfolios on a ratio, and the traps that can flip the answer."
description: "Sort stocks into quintile portfolios on P/E or P/B in Python, test whether the spread between cheap and expensive is real, and avoid survivorship and look-ahead bias."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [Fundamental Analysis, Finance How-to]
share: true
standfirst: "Do cheap stocks beat expensive ones? The way to find out is to sort a list of stocks into groups on a ratio such as P/E, follow each group's return and check whether the gap could be chance. In Python, each of those steps is one method call."
key_points:
  - "Sorted on P/E every month from 2016 to 2025, the cheapest fifth of the 30 Dow stocks returned 13.8% a year and the most expensive 13.0%, while the middle group did best."
  - "Weighted by market value, sorted once a year or sorted on P/B instead: in every version the gap between cheap and expensive could simply be chance."
  - "Run on the Dow as it stands at the end of 2025 instead of the one you could have picked in 2016, the expensive fifth comes out about 5 points a year ahead, because the list already holds the winners."
image: /assets/images/articles/sort-stocks-into-value-portfolios/cover.jpg
cover:
  image: /assets/images/articles/sort-stocks-into-value-portfolios/cover.jpg
  alt: "A black and white photograph of a young worker in a hat and apron beside a large wooden bin full of oranges, with oranges rolling down a chute from a sorting machine behind him, where more workers sit."
  credit: "Interior of a citrus packing house in Ontario, California, c. 1905, California Historical Society collection at USC Digital Library, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Interior_of_citrus_packing_house,_Ontario,_ca.1905_(CHS-1677).jpg"
  position: "50% 25%"
  creator: "Unknown photographer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
Take the 30 companies of the Dow Jones Industrial Average as it stood at the start of 2016. Sort them every month on their price-to-earnings ratio into five groups of six, and hold each group for a month. Over the next ten years the cheapest group returned 13.8% a year and the most expensive 13.0%. The group in the middle did better than both, at 18.3%.

So did cheap stocks beat expensive ones? Over decades of data and thousands of companies they have, which is the value premium that Eugene Fama and Kenneth French documented. On this list of 30 over ten years the gap was small and could simply be chance. That is what a portfolio sort shows more often than not, which is why it pays to build one carefully before trusting a ratio. With the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, the sort, the test of the gap and a comparison of ratios are each one method call. Below are four worked examples on the Dow 30 with monthly returns from February 2016 to December 2025, and a section on the choices that can turn the answer around.

<div class="ca-strip">
  <div><strong>30 stocks</strong><span>the Dow Jones Industrial Average of January 2016</span></div>
  <div><strong>119 months</strong><span>February 2016 to December 2025</span></div>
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
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>The prices, statements and filing dates come from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. Its pricing page lists which plans include ten years of statements.</p></div>
</div>

Every example uses the placeholder `FINANCIAL_MODELING_PREP_KEY`, which you replace with your own key. The returns include dividends. The first call downloads ten years of prices and statements for every company, which takes a few minutes.

## Getting the Data

The steps are the same for any list of stocks and any ratio:

1. Install the library with `pip install financetoolkit`.
2. Create a `Toolkit` object with the tickers, the period and `point_in_time=True`.
3. Call `toolkit.ratios.get_factor_portfolios` with the ratio to sort on.
{: .ca-steps}

The list is the one an investor could have picked at the start: the Dow as it stood in January 2016, with Exxon Mobil, Pfizer, Intel and General Electric, which have since left the index. United Technologies is in it as RTX, the company it became after its merger with Raytheon in 2020. To create a `Toolkit` for them:

```python
from financetoolkit import Toolkit

DOW_2016 = ["AAPL", "AXP", "BA", "CAT", "CSCO", "CVX", "DD", "DIS", "GE", "GS",
            "HD", "IBM", "INTC", "JNJ", "JPM", "KO", "MCD", "MMM", "MRK", "MSFT",
            "NKE", "PFE", "PG", "TRV", "UNH", "RTX", "V", "VZ", "WMT", "XOM"]

toolkit = Toolkit(DOW_2016, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", point_in_time=True)
```

`point_in_time=True` makes every sort use only the annual statements that had been filed by that date. Without it, a sort at the end of January would already know earnings that a company only publishes in February. To sort on the price-to-earnings ratio:

```python
toolkit.ratios.get_factor_portfolios(metric="get_price_to_earnings_ratio")
```

Which returns, for the last two months:

| | Quantile 1 | Quantile 2 | Quantile 3 | Quantile 4 | Quantile 5 | Top Minus Bottom |
|:--|--:|--:|--:|--:|--:|--:|
| 2025-11 | 0.0535 | 0.0366 | 0.0030 | 0.0388 | -0.0115 | -0.0650 |
| 2025-12 | 0.0297 | 0.0158 | -0.0189 | -0.0015 | 0.0016 | -0.0281 |

Each row is a month and each column the return of one group: Quantile 1 holds the six companies with the lowest P/E, Quantile 5 the six with the highest. Top Minus Bottom is the return of owning the most expensive group and selling the cheapest short, so a negative number is a month in which cheap stocks did better.

## What You Can Test

Each example below starts with the question you want answered and the call that answers it. **The code is what you run, the chart is what comes back.** Swap in your own list of stocks and ratio and it works the same way.

<div class="ca-nav">
  <a href="#groups"><i class="fas fa-layer-group" aria-hidden="true"></i>Groups</a>
  <a href="#years"><i class="fas fa-calendar" aria-hidden="true"></i>Years</a>
  <a href="#chance"><i class="fas fa-dice" aria-hidden="true"></i>Chance</a>
  <a href="#ratios"><i class="fas fa-scale-balanced" aria-hidden="true"></i>Ratios</a>
</div>

### Did the cheapest group return the most? {#groups}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Sort the 30 Dow stocks of January 2016 into five groups on their P/E every month from 2016 to 2025, using only statements filed at the time. What did each group return per year, and how does that change when I sort on P/B?<span class="ca-q__tool">Finance Toolkit · valuation · get_factor_portfolios</span></p></div>

Fama and French showed in 1992 that US companies that were cheap against their book value earned more than expensive ones over the decades before. A sort tests the same idea on your own list. To compound each group's monthly returns into a return per year:

```python
returns = toolkit.ratios.get_factor_portfolios(metric="get_price_to_earnings_ratio")
(1 + returns).prod() ** (12 / len(returns)) - 1
```

The cheapest and the most expensive group ended up close together, and the middle beat both:

{% capture code_groups %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

DOW_2016 = ["AAPL", "AXP", "BA", "CAT", "CSCO", "CVX", "DD", "DIS", "GE", "GS",
            "HD", "IBM", "INTC", "JNJ", "JPM", "KO", "MCD", "MMM", "MRK", "MSFT",
            "NKE", "PFE", "PG", "TRV", "UNH", "RTX", "V", "VZ", "WMT", "XOM"]

toolkit = Toolkit(DOW_2016, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", point_in_time=True)

# The monthly return of five groups sorted on P/E and on P/B, equally weighted
pe_returns = toolkit.ratios.get_factor_portfolios(metric="get_price_to_earnings_ratio")
pb_returns = toolkit.ratios.get_factor_portfolios(metric="get_price_to_book_ratio")

# Compounded to a return per year
pe_per_year = (1 + pe_returns).prod() ** (12 / len(pe_returns)) - 1
pb_per_year = (1 + pb_returns).prod() ** (12 / len(pb_returns)) - 1
```
{% endcapture %}
{% include ft-chart.html id="vsort-groups" src="/assets/data/article-charts.json" label="Return of five groups sorted on a valuation ratio" code=code_groups mcp="Sort the 30 stocks of the Dow Jones Industrial Average of January 2016 (AAPL, AXP, BA, CAT, CSCO, CVX, DD, DIS, GE, GS, HD, IBM, INTC, JNJ, JPM, KO, MCD, MMM, MRK, MSFT, NKE, PFE, PG, TRV, UNH, RTX, V, VZ, WMT, XOM) into five groups on their P/E every month from January 2016 to December 2025, equally weighted and point in time. What did each group return per year, compounded, and what do the same groups give on the price-to-book ratio?" %}

The cheapest fifth by P/E returned 13.8% a year and the most expensive 13.0%. With P/B, the ratio Fama and French used, it was 14.7% against 17.4%, this time in favour of the expensive group. In neither case do the returns climb or fall from one group to the next. The second group on P/B did worst of all and the middle group on P/E best.

With six companies per group, one company with a great or a terrible year moves its group's return by several points, which is why a short list rarely gives a neat staircase.

<div class="ca-take"><p>A value sort works when the returns line up from the cheapest group to the most expensive, and here they don't.</p></div>

### Did it hold every year? {#years}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>In each calendar year from 2016 to 2025, what did the cheapest and the most expensive P/E fifth of the January 2016 Dow return?<span class="ca-q__tool">Finance Toolkit · valuation · get_factor_portfolios</span></p></div>

Ten years together can hide long stretches in which one side won. To compound the monthly returns per calendar year:

```python
(1 + returns).groupby(returns.index.year).prod() - 1
```

The lead went back and forth, with cheap stocks ahead in five of the ten years:

{% capture code_years %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

DOW_2016 = ["AAPL", "AXP", "BA", "CAT", "CSCO", "CVX", "DD", "DIS", "GE", "GS",
            "HD", "IBM", "INTC", "JNJ", "JPM", "KO", "MCD", "MMM", "MRK", "MSFT",
            "NKE", "PFE", "PG", "TRV", "UNH", "RTX", "V", "VZ", "WMT", "XOM"]

toolkit = Toolkit(DOW_2016, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", point_in_time=True)

returns = toolkit.ratios.get_factor_portfolios(metric="get_price_to_earnings_ratio")

# The monthly returns compounded per calendar year
per_calendar_year = (1 + returns).groupby(returns.index.year).prod() - 1
cheapest_and_most_expensive = per_calendar_year[["Quantile 1", "Quantile 5"]]
```
{% endcapture %}
{% include ft-chart.html id="vsort-years" src="/assets/data/article-charts.json" label="Return of the cheapest and the most expensive fifth by P/E" code=code_years mcp="For the 30 Dow stocks of January 2016 (AAPL, AXP, BA, CAT, CSCO, CVX, DD, DIS, GE, GS, HD, IBM, INTC, JNJ, JPM, KO, MCD, MMM, MRK, MSFT, NKE, PFE, PG, TRV, UNH, RTX, V, VZ, WMT, XOM), sorted into five groups on P/E every month and point in time, what did the cheapest and the most expensive group return in each calendar year from 2016 to 2025?" %}

The two years that stand out are 2020 and 2022. In 2020, the year of the pandemic, when technology shares rose and oil companies fell, the expensive group gained 29% and the cheap one 7%. In 2022, when the Federal Reserve raised interest rates at the fastest pace in decades to bring inflation down, it was the other way around: the expensive group lost 21% and the cheap one about nothing. Higher rates hit hardest the shares whose value rests on profits far in the future.

In both years the gap came more from what happened in the economy than from anything the ratio knew about the companies, so a value sort on a handful of stocks is largely a bet on what kind of year it will be.

<div class="ca-take"><p>Look at the gap year by year, because a ten-year average can rest on one or two years with a story of their own.</p></div>

### Could the gap be chance? {#chance}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>For the January 2016 Dow sorted into five P/E groups from 2016 to 2025, is the return of the most expensive group minus the cheapest different from zero? Show it for equal and value weights, for sorting once a year, and for P/B.<span class="ca-q__tool">Finance Toolkit · valuation · get_factor_portfolios</span></p></div>

With `detail="statistics"` the same call gives, per group and for the gap, the average return, how far it lies from zero given how much it moves from month to month, and the turnover, the share of each group that is replaced at a sort. The test allows for months that are related to each other. With `weighting="value"` the groups are weighted by market value, and with `holding_period=12` a sort is held for a year. To get the statistics for each version:

```python
toolkit.ratios.get_factor_portfolios(metric="get_price_to_earnings_ratio", detail="statistics")
toolkit.ratios.get_factor_portfolios(metric="get_price_to_earnings_ratio", weighting="value", detail="statistics")
```

Every version comes out somewhere close to zero, with a wide band around it:

{% capture code_chance %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

DOW_2016 = ["AAPL", "AXP", "BA", "CAT", "CSCO", "CVX", "DD", "DIS", "GE", "GS",
            "HD", "IBM", "INTC", "JNJ", "JPM", "KO", "MCD", "MMM", "MRK", "MSFT",
            "NKE", "PFE", "PG", "TRV", "UNH", "RTX", "V", "VZ", "WMT", "XOM"]

toolkit = Toolkit(DOW_2016, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", point_in_time=True)

# The mean return, Newey-West t-statistic, p-value, Sharpe ratio and turnover of each group and the spread
variants = {
    "P/E, monthly, equal weights": {"metric": "get_price_to_earnings_ratio"},
    "P/E, value weights": {"metric": "get_price_to_earnings_ratio", "weighting": "value"},
    "P/E, held a year": {"metric": "get_price_to_earnings_ratio", "holding_period": 12},
    "P/B, monthly, equal weights": {"metric": "get_price_to_book_ratio"},
}
statistics = {
    name: toolkit.ratios.get_factor_portfolios(detail="statistics", **arguments)
    for name, arguments in variants.items()
}

# Whether the returns rise or fall across all five groups (Patton and Timmermann)
monotonicity = toolkit.ratios.get_factor_portfolios(metric="get_price_to_earnings_ratio", detail="monotonicity")
```
{% endcapture %}
{% include ft-chart.html id="vsort-chance" src="/assets/data/article-charts.json" label="The most expensive minus the cheapest fifth" code=code_chance mcp="For the 30 Dow stocks of January 2016 (AAPL, AXP, BA, CAT, CSCO, CVX, DD, DIS, GE, GS, HD, IBM, INTC, JNJ, JPM, KO, MCD, MMM, MRK, MSFT, NKE, PFE, PG, TRV, UNH, RTX, V, VZ, WMT, XOM), point in time from January 2016 to December 2025: give the statistics of the top minus bottom spread of five P/E groups with equal weights, with value weights and held for 12 months, and of five P/B groups, and test whether the returns rise or fall across the groups." %}

On P/E with equal weights, the average monthly gap works out to 1.8 points a year in favour of the cheapest group, more than the compounded returns above suggest. The band of what the data can't rule out runs from about 12 points a year in favour of cheap stocks to 9 in favour of expensive ones. Weighting by market value or holding the sort for a year moves the estimate by a few points, and with the yearly sort the expensive group comes out slightly ahead, as it does on P/B. None of the four differs from zero by more than chance would easily produce. The test of whether the returns rise or fall steadily from the cheapest group to the most expensive finds no such pattern either.

Holding the sort for a year about halves the turnover, and the gap stays within the same wide band. **Ten years of 30 stocks can't tell a value premium of a few points a year from no premium at all.** Fama and French's result rests on thousands of companies over decades, so this test can't overturn it, and they found the premium itself smaller from 1991 on.

<div class="ca-take"><p>Always test the gap, since an average of a few points a year on a small list is usually within what chance gives.</p></div>

### Which ratio says the most? {#ratios}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Which valuation ratios ranked the return of the next twelve months best for the 30 Dow stocks of January 2016, from 2016 to 2025, point in time?<span class="ca-q__tool">Finance Toolkit · valuation · get_factor_analysis</span></p></div>

A sort tests one ratio at a time. The factor analysis tests many at once with the information coefficient: each month, the rank correlation between a ratio and the return that follows. A rank correlation measures how well the order of the companies on the ratio matches the order of their returns. Above zero means the companies with a high value of the ratio went on to do better, below zero those with a low value. An average of 0.05 is already considered useful in practice. To get it for the valuation ratios:

```python
toolkit.ratios.get_factor_analysis(metrics="valuation")
```

The price multiples hardly ranked the next year's returns at all, while the dividend measures did, but in the opposite direction:

{% capture code_ratios %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

DOW_2016 = ["AAPL", "AXP", "BA", "CAT", "CSCO", "CVX", "DD", "DIS", "GE", "GS",
            "HD", "IBM", "INTC", "JNJ", "JPM", "KO", "MCD", "MMM", "MRK", "MSFT",
            "NKE", "PFE", "PG", "TRV", "UNH", "RTX", "V", "VZ", "WMT", "XOM"]

toolkit = Toolkit(DOW_2016, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", point_in_time=True)

# The mean information coefficient of every valuation ratio, a month, a quarter and a year ahead
factor_analysis = toolkit.ratios.get_factor_analysis(metrics="valuation")
```
{% endcapture %}
{% include ft-chart.html id="vsort-ratios" src="/assets/data/article-charts.json" label="How well each ratio ranked the next year's returns" code=code_ratios mcp="Run a factor analysis of the valuation ratios for the 30 Dow stocks of January 2016 (AAPL, AXP, BA, CAT, CSCO, CVX, DD, DIS, GE, GS, HD, IBM, INTC, JNJ, JPM, KO, MCD, MMM, MRK, MSFT, NKE, PFE, PG, TRV, UNH, RTX, V, VZ, WMT, XOM), monthly and point in time from January 2016 to December 2025. Which ratios had the highest and the lowest mean information coefficient twelve months ahead?" %}

P/E, P/B, price to sales and the rest sit within 0.05 of zero. Their rank told you little about which companies would do well the next year. The dividend yield and the payout ratio stand out at about -0.11 and -0.12, which means the companies that paid out the most went on to do worse, in about seven of every ten months for the yield.

On its face, that is the one result in this article too consistent to be chance. Still, the twelve-month windows overlap, so neighbouring months share most of their returns and the result looks surer than ten years can make it. My reading is that over this decade a high payout often went with a company that had few places to invest its cash, while the market rewarded the ones that did. The data shows the ranking but can't tell me the reason.

<div class="ca-take"><p>Compare ratios before you sort on one, since the factor analysis shows in one table which ratios ranked returns at all.</p></div>

## Where a Sort Can Mislead

A sort looks like a clean experiment, and three choices in how it is set up can change its answer.

The most important of them is the list of stocks. Run the same sort on the Dow as it stands at the end of 2025, and the most expensive fifth returns 22.0% a year against 16.6% for the cheapest, a lead of about 5 points instead of a small deficit. Nvidia, Amazon and Salesforce joined the index during those ten years, after their shares had risen far, and all three sat in the most expensive group in about four of every five months. **A list picked today holds the companies that did well, so sort on the list you could have picked at the start.** This is survivorship bias, and it works for any index or watchlist.

Next to that, a company with a loss has a negative P/E and ends up in the cheapest group. In early 2025 that was Boeing, after the strike and the losses of 2024, and from March Intel as well. Sorted on the earnings yield, earnings divided by price, a loss lands at the expensive end instead, and the cheapest fifth returned 9.7% a year instead of 13.8%. The loss-makers had lifted the cheap group in some years.

The timing of the statements matters less here than you might expect. Without `point_in_time=True`, the sort uses a year's figures from the day the fiscal year ends, weeks before they were published, and the average gap moves from 1.8 to 2.4 points a year in favour of the cheap group. For annual statements and a monthly sort the effect is small, but with quarterly data or a ratio that moves on earnings news it grows, and it always flatters a strategy.

## Tips for Portfolio Sorts

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-users" aria-hidden="true"></i><p class="ca-card-title">More stocks</p><p>The same calls work for hundreds of tickers. A factor analysis needs at least twenty, and more stocks narrow the band around the gap.</p></div>
  <div><i class="ca-icon fas fa-list-check" aria-hidden="true"></i><p class="ca-card-title">Which stocks where</p><p><code>detail="weights"</code> lists every company in every group per month, to check what drives a group's return.</p></div>
  <div><i class="ca-icon fas fa-shuffle" aria-hidden="true"></i><p class="ca-card-title">Turnover</p><p><code>detail="turnover"</code> gives the share of each group that is replaced at every sort, the basis for estimating trading costs.</p></div>
  <div><i class="ca-icon fas fa-industry" aria-hidden="true"></i><p class="ca-card-title">Within sectors</p><p><code>group="sector"</code> with <code>binning="group"</code> in the factor analysis ranks companies within their own sector, so a sort doesn't become a bet on banks against software.</p></div>
  <div><i class="ca-icon fas fa-chart-line" aria-hidden="true"></i><p class="ca-card-title">Other factors</p><p>The same analysis runs on profitability, solvency and the momentum and risk measures, through <code>get_factor_analysis</code> in those modules.</p></div>
  <div><i class="ca-icon fas fa-percent" aria-hidden="true"></i><p class="ca-card-title">Quintiles or deciles</p><p><code>quantiles=10</code> gives ten groups. It needs a list long enough to keep several companies in each.</p></div>
</div>

## Not a Python User?

The same sorts are available without writing code, through the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which connects an AI assistant to the same methods. The MCP question under each chart above returns the same data when you type it into a connected assistant. The guides for each assistant cover the setup:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-grok-to-financial-data"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

To build a longer list of stocks by sector, country or size before sorting it, see [how to find and analyze stocks and ETFs with Claude](/articles/find-stocks-and-etfs-with-claude). Problems or ideas for the library are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

### Data and method

**Source:** daily prices, annual financial statements and their filing dates of the 30 companies via Financial Modeling Prep, January 2016 to December 2025, retrieved on 20 December 2026. The list is the Dow Jones Industrial Average as it stood on 1 January 2016, with United Technologies as RTX; the comparison in the last section uses the index as it stood at the end of 2025.

**How the series is built:** at the end of every month the companies are sorted into five groups at the 20th, 40th, 60th and 80th percentiles of the ratio and held for the next month, equally weighted unless stated otherwise. The ratios use the price at the end of the month and the latest annual statements filed by then (`point_in_time=True`). The return per year compounds the 119 monthly returns. The gap and its 95% interval are the average monthly return of the most expensive group minus the cheapest, times twelve, with Newey-West standard errors over four lags. The information coefficient is the Spearman rank correlation between a ratio at the end of a month and the return over the next twelve months, averaged over 108 months.

**What I did to it:** nothing beyond the Toolkit's own calculations, other than compounding the monthly returns per calendar year and over the whole period, and turning the average monthly gap into a number per year.

**Limits:** six companies per group is a small sample, so single companies move a group's return. The Dow is a price-weighted index of large US companies chosen by a committee, not a broad market. Returns leave out trading costs and taxes. The information coefficient uses overlapping twelve-month windows, which makes its statistical test look stronger than it is.

**Reproduce it:** every chart is made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([ratios docs](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Eugene F. Fama and Kenneth R. French (1992), [The Cross-Section of Expected Stock Returns](https://doi.org/10.1111/j.1540-6261.1992.tb04398.x){:target="_blank"}, The Journal of Finance 47(2), the study behind the value sort. Eugene F. Fama and Kenneth R. French (2021), [The Value Premium](https://doi.org/10.1093/rapstu/raaa021){:target="_blank"}, The Review of Asset Pricing Studies 11(1), on how much weaker it was after 1990. Andrew J. Patton and Allan Timmermann (2010), [Monotonicity in Asset Returns: New Tests with Applications to the Term Structure, the CAPM, and Portfolio Sorts](https://doi.org/10.1016/j.jfineco.2010.06.006){:target="_blank"}, Journal of Financial Economics 98(3), the test of whether returns rise across the groups.

{% include ft-charts-script.html %}
