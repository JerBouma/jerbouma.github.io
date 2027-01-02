---
title: "Stock Market Concentration: Do the Giants Fall Behind?"
seo_title: "Stock Market Concentration: The Ten Largest US Stocks Tested"
date: 2038-11-23 15:00:00 +0100
last_modified_at: 2038-11-23
permalink: /articles/stock-market-concentration
excerpt: "At the end of 2025 the ten largest US companies were worth 38% of the whole US stock market, up from 16% at the end of 2010. After the last peak they fell behind the rest for twelve years, then led for thirteen, and over 25 years the gap could simply be chance."
description: "Stock market concentration tested: the ten largest US companies reached 38% of the market by 2025. Did the giants lag the rest, from 2000 to 2025 and since 1926?"
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A market where ten companies weigh as much as thousands of others looks fragile, and a well-known argument says the largest companies tend to disappoint. I tested whether the giants at the top of the US market went on to lag the rest."
key_points:
  - "The ten largest US companies were worth 38% of the whole US stock market at the end of 2025, against about 16% at the end of 2010 and 19% at the end of 2000."
  - "Held for a year after each year-end, the ten largest returned 9.7% a year from 2001 to 2025 and the rest of the market 8.7%, a gap that could simply be chance: they lagged by more than 3 points a year until 2012 and led by more than 5 points from 2013."
  - "The risk that did change is diversification: at the end of 2025 the market was as concentrated as a portfolio of 50 equal-sized companies, against about 190 at the end of 2000, and the ten largest made up about half of the market's return in 2022, 2024 and 2025."
cover:
  image: /assets/images/articles/stock-market-concentration/cover.jpg
  alt: "A dark painting of a naked giant with raised fists striding through clouds above a landscape, seen from behind and turned to the left."
  credit: "The Colossus, attributed to Francisco de Goya, Museo del Prado, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:El_coloso.jpg"
  position: "50% 30%"
  creator: "Attributed to Francisco de Goya"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of 2025 the ten largest US companies were worth about 38% of the whole US stock market. Nvidia alone, the largest, was worth about 7%. Fifteen years earlier, at the end of 2010, the ten largest made up about 16%, and even at the end of 2000, after the rise of the technology stocks of the late 1990s, about 19%.

Do companies that grow this large go on to lag the rest of the market? Over the 25 years I could test, they did not, at least not in a way the data can tell apart from chance. After the end of 2000 the ten largest fell behind for twelve years, and from 2013 they pulled ahead for thirteen. Whatever they returned, a market this concentrated is less diversified: it rests on fewer companies, so a setback at a few of them moves the whole market. This test covers what the largest companies returned, which is a separate question from that risk. It uses the members of the S&P 500 at every year-end from 2000 to 2025, Kenneth French's data on all US stocks, and his portfolios of the largest US companies from 1926 as a longer check.

## Top Dogs Should Fall Behind

A market-weighted index holds each company in proportion to its market value. In William Sharpe's capital asset pricing model that is simply the market, the portfolio all investors hold together, and the size of a company says nothing about its expected return. A company is large because investors expect a lot from it, and the price already reflects that.

Robert Arnott and Lillian Wu argued in 2012 that the largest companies, the "top dogs", tend to disappoint those expectations.[^arnott] They found that the largest company of each sector tended to earn less than both its sector and the market as a whole. Their explanation is that the company at the top has everyone against it: competitors, resentful customers and governments. Hendrik Bessembinder showed a related fact in 2018: most of the wealth the US stock market created since 1926 came from a small number of companies.[^bessembinder] A market that rests on a few giants therefore matters for every index investor.

The single largest US company is a clear example. From every year-end from 2000 to 2011, the largest company of the moment (General Electric, Microsoft or ExxonMobil) earned less than the US market over the next ten years. ExxonMobil, the largest at the end of 2011, earned less than 1% a year over the next decade, against about 17% for the market. Apple broke the pattern: the largest company from the end of 2012, it beat the market over each of the following ten-year spans in the data. That is only four companies, in ten-year spans that overlap, so I take it as an illustration of the idea rather than a test.

## The Ten Largest Rose to 38% of the Market

I measure concentration as the market value of the ten largest US companies as a share of the market value of all US common stocks. Each company counts once, so Alphabet's two share classes are one company. The share fell in the 2000s and rose steeply after the mid-2010s:

{% capture code_share %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Discovery, Toolkit

discovery = Discovery(api_key="FINANCIAL_MODELING_PREP_KEY")
members = {year: discovery.get_index_constituents("S&P 500", date=f"{year}-12-31") for year in range(2000, 2026)}
tickers = sorted(set().union(*[set(m.index) for m in members.values()]) | {"BRK-B"})

toolkit = Toolkit(tickers, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker=None)
market_cap = toolkit.ratios.get_market_cap(show_daily=True, diluted=False)
year_end = market_cap.groupby(market_cap.index.year).last()

# Kenneth French's portfolios formed on size: the number of firms and their average market value (millions of dollars)
firms = toolkit.performance.get_fama_and_french_portfolios(portfolios="size_10", statistic="number_of_firms", period="monthly")
size = toolkit.performance.get_fama_and_french_portfolios(portfolios="size_10", statistic="average_firm_size", period="monthly")
whole_market = (firms * size).sum(axis=1) * 1_000_000  # each month holds the values of the end of the month before

share, effective = {}, {}
for year, table in members.items():
    listed = [t for t in list(table.index) + ["BRK-B"] if t in year_end.columns]
    values = year_end.loc[year, listed].dropna()
    company = table["CIK"].reindex(values.index).fillna("BRK-B")  # one line per company: GOOGL and GOOG are Alphabet
    values = values.groupby(company).max().sort_values(ascending=False)
    total = whole_market.loc[f"{year + 1}-01"]
    share[year] = values.iloc[:10].sum() / total
    effective[year] = 1 / ((values / total) ** 2).sum()

concentration = pd.DataFrame({"Ten largest": share, "Effective number of companies": effective})
```
{% endcapture %}
{% include ft-chart.html id="mcn-share" src="/assets/data/article-charts.json" label="Share of the ten largest US companies in the US stock market and in the S&P 500, and the effective number of companies, at each year-end from 2000 to 2025" code=code_share mcp="What was the market capitalization with basic shares of NVDA, AAPL, GOOGL, MSFT, AMZN, META, AVGO, TSLA, BRK-B and LLY on 31 December 2025, and their total, as a share of the total market value of all US stocks in Kenneth French's portfolios formed on size at the end of December 2025?" %}

**The ten largest US companies were worth 38% of the US stock market at the end of 2025, more than twice the 16% of the end of 2010.**

Most of the rise came after 2019, through the pandemic and the boom in spending on artificial intelligence that followed it. The ten largest at the end of 2025 were Nvidia, Apple, Alphabet, Microsoft, Amazon, Meta, Broadcom, Tesla, Berkshire Hathaway and Eli Lilly. Of the ten largest at the end of 2000, only Microsoft was still among them. Within the S&P 500 alone, the ten largest came to 41% at the end of 2025.

The third tab puts the same change in terms of diversification. The effective number of companies is the number of equal-sized companies that would be as concentrated as the market. At the end of 2025 the US market was as concentrated as a portfolio of 50 equal-sized companies, against about 190 at the end of 2000 and 200 at the end of 2014, even though it held thousands of companies each time.

## The Giants Lagged for Twelve Years, Then Led

The test follows the ten largest companies of each year-end through the next calendar year, with dividends, at the weights they had at the start. The rest of the market is every other US stock. If top dogs disappoint, the ten largest should mostly earn less than the rest:

{% capture code_after %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# the ten largest at the end of 2024, with their market values in billions of dollars (from the first chart)
top_ten = pd.Series({"AAPL": 3842, "NVDA": 3297, "MSFT": 3132, "GOOG": 2346, "AMZN": 2298,
                     "META": 1484, "TSLA": 1291, "AVGO": 1072, "BRK-B": 978, "WMT": 727})
share_at_start = 0.358  # their share of the whole US market at the end of 2024

toolkit = Toolkit(list(top_ten.index), api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2024-12-01", end_date="2025-12-31", benchmark_ticker=None)
prices = toolkit.get_historical_data(period="monthly", enforce_source="YahooFinance")["Adj Close"]
year_return = prices.loc["2025-12"] / prices.loc["2024-12"] - 1
ten_largest = (top_ten / top_ten.sum() * year_return).sum()

# Kenneth French's market return: every US common stock, with dividends
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
market = (1 + factors["Mkt-RF"] + factors["RF"]).loc["2025-01":"2025-12"].prod() - 1
rest_of_market = (market - share_at_start * ten_largest) / (1 - share_at_start)
```
{% endcapture %}
{% include ft-chart.html id="mcn-after" src="/assets/data/article-charts.json" label="Return of the ten largest US companies minus the rest of the market in the year after each year-end, and the value of $1 in both, 2001 to 2025" code=code_after mcp="Using Kenneth French's US market return, what was the 2025 total return with dividends of AAPL, NVDA, MSFT, GOOG, AMZN, META, TSLA, AVGO, BRK-B and WMT, weighted by their market capitalization on 31 December 2024, against the market return for 2025?" %}

**From 2001 to 2025 the ten largest returned 9.7% a year and the rest of the market 8.7%, a difference that could simply be chance.**

The ten largest were ahead in 14 of the 25 years, about as often as a coin toss would give. The average conceals two different periods. From 2001 to 2012 the ten largest returned about 0.6% a year, against 4.0% for the rest, and they lagged in eight of those twelve years. Those were the years after the dot-com bubble burst in 2000, when the companies that led at its peak, General Electric, Cisco, Pfizer and Citigroup among them, fell far behind. From 2013 to 2025 the ten largest returned about 18.8% a year, against 13.2% for the rest, and led in ten of thirteen years.

Arnott and Wu's study was published at the point where the pattern turned. Measured to 2012, their argument fitted the US data well. From 2013 the opposite held. A high share also did not warn of a weak year: the years that began with the ten largest at a higher share were, if anything, slightly better years for them, a link too loose to be more than chance.

## Ten Companies Made Half of the Market's Move

Whatever the giants returned, a larger weight means that more of the market's move comes from a handful of companies. Each year's market return splits into the part that came from the ten largest and the part from all others:

{% capture code_move %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2024-12-01", end_date="2025-12-31", benchmark_ticker=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
market = (1 + factors["Mkt-RF"] + factors["RF"]).loc["2025-01":"2025-12"].prod() - 1

# the ten largest at the end of 2024: their share of the market and their return in 2025 (second chart)
share_at_start, ten_largest = 0.358, 0.241

from_ten_largest = share_at_start * ten_largest
from_the_others = market - from_ten_largest
part_of_the_move = from_ten_largest / market
```
{% endcapture %}
{% include ft-chart.html id="mcn-move" src="/assets/data/article-charts.json" label="Return of the US stock market split into the part from the ten largest companies and the part from all others, 2001 to 2025" code=code_move mcp="What was the yearly return of the US market in Kenneth French's factors (Mkt-RF plus RF) from 2001 to 2025?" %}

**In 2022, 2024 and 2025 about half of the US market's return came from ten companies.**

In 2024 the market returned about 25%, and about 14 percentage points of that came from the ten largest. In 2022, when interest rates rose quickly and technology shares fell, they made up about half of a fall of 20%. Before about 2017 their part was usually a fifth of the market's move or less.

This is the part of the worry about concentration that the data does confirm. An index fund still holds every company, but its result depends more and more on a few of them. The [diversification that protects a portfolio](/articles/diversification-in-a-crash) comes from holding many companies whose results differ, and an effective number of 50 gives less of that than one of 200.

## Twenty-Five Years Is One Cycle

The company-level test starts at the end of 2000 because the data before that misses too many large companies that have since disappeared, such as the old AT&T and Lucent. So it holds one full turn: the fall of the giants of 2000 and the rise of a new group after 2012. A verdict from one turn depends on where it is cut. Measured from 2001 to 2022, the ten largest returned about 6.4% a year against 7.6% for the rest, so the three strong years from 2023 to 2025 turn a lag into a lead.

Next to that, there is a longer record. Kenneth French's portfolios formed on size include every US stock from 1926, also those that later disappeared. Their largest tenth, the companies above the 90th percentile of New York Stock Exchange values, is a broader group than the top ten, about 50 companies in 1927 and 184 at the end of 2025. Over ten-year spans it usually earned less than the other nine tenths:

{% capture code_long %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-01-01", end_date="2025-12-31", benchmark_ticker=None)

# Kenneth French's ten portfolios formed on size: value-weighted returns, number of firms and average market value
returns = toolkit.performance.get_fama_and_french_portfolios(portfolios="size_10", weighting="value", period="monthly")
firms = toolkit.performance.get_fama_and_french_portfolios(portfolios="size_10", statistic="number_of_firms", period="monthly")
size = toolkit.performance.get_fama_and_french_portfolios(portfolios="size_10", statistic="average_firm_size", period="monthly")

value = firms * size
others = [column for column in returns.columns if column != "Hi 10"]
rest = (returns[others] * value[others]).sum(axis=1) / value[others].sum(axis=1)
monthly = pd.DataFrame({"Largest tenth": returns["Hi 10"], "The other nine tenths": rest}).loc["1926-07":"2025-12"]

yearly = (1 + monthly).groupby(monthly.index.year).prod().loc[1927:2025]
ten_years = yearly.rolling(10).apply(lambda x: x.prod(), raw=True) ** 0.1 - 1
gap = (ten_years["Largest tenth"] - ten_years["The other nine tenths"]).dropna()
```
{% endcapture %}
{% include ft-chart.html id="mcn-long" src="/assets/data/article-charts.json" label="Return a year of the largest tenth of US companies minus the other nine tenths over the ten years to each year-end, 1936 to 2025" code=code_long mcp="From Kenneth French's ten portfolios formed on size, what was the compound yearly value-weighted return of the largest decile and of the other nine deciles from 1927 to 2025, and from 2013 to 2025?" %}

**From 1927 to 2025 the largest tenth of US companies returned 9.9% a year, against 11.1% for the rest of the market.**

They were ahead in 26 of the 90 ten-year spans. This matches the old finding that smaller companies earned more than large ones over the long run, the [size effect](/articles/small-cap-effect), which brings extra risk of its own. It gives the top dog argument some support as a long-run tendency, and it also shows how long the exceptions can last. The ten years to 2025 were the second best for the largest companies in the whole record, just behind the ten years to 1998, which ended in the run-up to the dot-com peak.

How the measure is built matters less. Within the S&P 500, counted on the same basis, the ten largest held 41% rather than 38%, because the S&P 500 leaves out the thousands of smaller companies that the whole market includes. Index providers weigh companies by the shares that are freely traded, which gives founders' companies such as Alphabet, Meta and Tesla a little less weight. Either way the rise since 2015 is the same.

## What This Means for a Portfolio Manager

The textbook view holds up. The market-weighted index is the portfolio all investors hold together, and the size of a company did not reliably tell which way its return would go: the ten largest US companies lagged the rest after 2000 and led after 2012, and over the 25 years the difference could be chance. Over a century the largest tenth did earn a little less than the rest, which is the size effect, and it did not hold in every decade.

What did change is the risk. A market with an effective number of 50 companies behaves more like a concentrated portfolio than one of 200, and in three recent years half of the market's return came from ten names. For a portfolio manager that is a reason to measure and report the concentration of a benchmark: the weight of its ten largest holdings, their part of the return, and how far the portfolio would move if they fell together. My reading of the data is that concentration tells you how much a portfolio depends on a few companies, and very little about what those companies go on to return.

[^arnott]: [Robert Arnott and Lillian Wu, The Winners Curse: Too Big to Succeed? (2012)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2088515){:target="_blank"}
[^bessembinder]: [Hendrik Bessembinder, Do Stocks Outperform Treasury Bills?, Journal of Financial Economics (2018)](https://doi.org/10.1016/j.jfineco.2018.06.004){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at every year-end from 2000 to 2025, their month-end closes and the basic average number of shares of their yearly income statements, via FinancialModelingPrep; month-end closes and total-return closes of the 30 largest companies of each year via Yahoo Finance; Kenneth French's US market return and his portfolios formed on size (from CRSP), monthly from July 1926. All to 31 December 2025.

**How the series is built:** a company's market value at a year-end is its closing price times the average number of shares of its latest fiscal year. Where a merger or a large buyback in the year makes that average differ from FinancialModelingPrep's market value by more than 8%, I use FinancialModelingPrep's value (AIG in 2000 to 2006, JPMorgan in 2004, Procter & Gamble in 2005, AT&T and General Electric in 2015, Broadcom in 2023), except for Berkshire Hathaway, whose value there counts the company about 1.7 times over. Each company counts once, and Berkshire Hathaway is included before it joined the S&P 500 in 2010. The whole US market is the number of firms times their average market value, added up over French's ten size portfolios: every US common stock in CRSP, without foreign companies and funds.

**What I did to it:** the ten largest at each year-end are held through the next calendar year at their starting weights, with dividends reinvested. The rest of the market is French's market return with the ten taken out at their weight. The effective number of companies is one over the sum of the squared weights. The long check compares French's largest size decile with the value-weighted average of the other nine. The average yearly gap between the ten largest and the rest had a t-value of 0.5 from 2001 to 2025, -1.4 to 2012 and 1.8 from 2013.

**Limits:** FinancialModelingPrep has no prices or accounts for many companies that left the S&P 500 before the mid-2000s, among them several that were among the largest in the 1990s, so the company-level test starts at the end of 2000. FinancialModelingPrep also repeats an old close for months for some companies (Intel in 2003 to 2006) and misses General Electric's dividends from 2001 to 2006, which is why the largest companies' prices come from Yahoo Finance. The market values count every share of a company, also unlisted share classes, while CRSP counts listed shares, which adds a little to the share of the ten largest.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index members ([discovery docs](/projects/financetoolkit/docs/discovery)), the market values ([market cap docs](/projects/financetoolkit/docs/ratios)) and Kenneth French's data ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns its data.

**Further reading:** the paper by Robert Arnott and Lillian Wu and the one by Hendrik Bessembinder, both linked above; Rolf Banz, [The Relationship Between Return and Market Value of Common Stocks](https://doi.org/10.1016/0304-405X%2881%2990018-0){:target="_blank"} (Journal of Financial Economics, 1981), the first study of the size effect; and, on this site, [equal weight against cap weight](/articles/equal-weight-vs-cap-weight), on what giving every company the same weight did since 1926.

{% include ft-charts-script.html %}
