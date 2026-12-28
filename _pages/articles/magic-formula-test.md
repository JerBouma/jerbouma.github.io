---
title: "The Magic Formula Tested: Its Edge Faded After the Book"
seo_title: "Greenblatt's Magic Formula Tested on US Data Since 1963"
date: 2036-03-18 15:00:00 +0100
last_modified_at: 2036-03-18
permalink: /articles/magic-formula-test
excerpt: "US shares that were both cheap and profitable beat the market by a wide margin until 2004, and trailed it slightly in the two decades after Joel Greenblatt's book. Among S&P 500 companies, his Magic Formula picked shares that did no better than the average member."
description: "Greenblatt's Magic Formula tested: cheap and profitable US shares since 1963 and the formula in the S&P 500 since 1991, before and after the book."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Joel Greenblatt ranked companies on two numbers, how cheap they are and how good the business is, and bought the best. His book showed it beating the market by a wide margin. Did it keep doing that once anyone could read how it works?"
key_points:
  - "Over six decades of US data, shares that were both cheap and profitable beat the market by a wide margin, as finance theory would lead you to expect."
  - "Almost all of that lead came before Greenblatt's book. In the two decades after it, the same shares trailed the market slightly, by an amount that could simply be chance."
  - "Among S&P 500 companies the Magic Formula made no difference: its best picks earned what the average member earned, and they lost to it in more years than they won."
cover:
  image: /assets/images/articles/magic-formula-test/cover.jpg
  alt: "Black-and-white photograph from 1940 of a man in a waistcoat at a long card sorting machine, with punched cards falling into a row of numbered bins."
  credit: "Card sorter for tabulating machine, Harris & Ewing, 1940, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Card_sorter_for_tabulating_machine_LCCN2016877177.jpg"
  position: "50% 45%"
  creator: "Harris & Ewing"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In his 2005 book The Little Book That Beats the Market, Joel Greenblatt reported that his Magic Formula earned 30.8% a year over 17 years, against 12.4% for the S&P 500.[^mw] The formula ranks companies on two numbers and buys the 30 with the best combined rank, each for a year.[^aaii]

Did it keep working after the book came out? Over the long run, shares that were both cheap and profitable did beat the market, as finance theory would lead you to expect. But almost all of that lead came before the book, and in the two decades after it the same shares trailed the market slightly. Among the companies in the S&P 500 the formula itself made no difference at all. I test this on Kenneth French's US portfolios from 1963 and on the members of the S&P 500 from 1991, both to 2025. That tests a ranking of US shares over set periods. Whether buying cheap, good businesses pays over a lifetime of investing is a different question.

## Cheap and Profitable Shares Beat the Market Over Six Decades

The formula has two parts. The first, the earnings yield, is operating profit divided by what it costs to buy the whole company, shares and debt together, which says how cheap it is. The second, the return on capital, is operating profit divided by the money tied up in the business, which says how good the business is. Greenblatt ranks every company on each, adds the two ranks and buys the best totals. He leaves out banks, insurers and utilities, whose accounts don't fit these measures.[^aaii]

French's library has no Magic Formula, but it does sort all US shares into five equal groups on cheapness and, separately, into five on profitability. The shares that are in the two cheapest groups and also in the two most profitable ones, about 200 companies in a typical year, are the nearest long-run match. Over six decades they came out well ahead of the market:

{% capture code_french %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's 25 US portfolios formed on book-to-market and operating profitability, value-weighted, monthly
portfolios = toolkit.performance.get_fama_and_french_portfolios("book_to_market_operating_profitability_25", period="monthly").loc["1963-07":"2025-12"]
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1963-07":"2025-12"]

# the two cheapest and two most profitable fifths (four portfolios, averaged) against the US market
group = portfolios[["BM4 OP4", "BM4 OP5", "BM5 OP4", "HiBM HiOP"]].mean(axis=1)
returns = pd.DataFrame({"Cheap and profitable": group, "US market": factors["Mkt-RF"] + factors["RF"]})
value_of_one_dollar = (1 + returns).cumprod()
per_year = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
ten_year_gap = pd.Series({year: per_year(returns.loc[f"{year - 9}-01":f"{year}-12", "Cheap and profitable"]) - per_year(returns.loc[f"{year - 9}-01":f"{year}-12", "US market"])
                          for year in range(1973, 2026)})
```
{% endcapture %}
{% include ft-chart.html id="mgf-french" src="/assets/data/article-charts.json" label="Value of one dollar in cheap and profitable US shares and in the US market from 1963 to 2025, and the gap per year over ten-year windows" code=code_french mcp="Using Kenneth French's 25 US portfolios formed on book-to-market and operating profitability, value-weighted, what was the compound return per year of the average of the BM4 OP4, BM4 OP5, BM5 OP4 and HiBM HiOP portfolios and of the US market from July 1963 to December 2025?" %}

**A dollar in the cheap and profitable group in 1963 grew to about $5,000 by the end of 2025, against about $600 in the market.** That fits what Eugene Fama and French found when they added profitability to their model: both cheapness and profitability went with higher returns.[^ff5] A lead that large over six decades is too large to be chance. It came almost entirely before 2015, though: every ten-year stretch since then ended with the group behind the market.

## The Lead Stopped After the Book

Greenblatt's own test ran from 1988 to 2004, and the book came out at the end of 2005. Splitting French's data at those years gives three periods, before his test, during it and after the book. The group led in the first two and not in the third:

{% capture code_periods %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# the 25 portfolios weighted by market value and equally, and the US market
value_weighted = toolkit.performance.get_fama_and_french_portfolios("book_to_market_operating_profitability_25", period="monthly").loc["1963-07":"2025-12"]
equally_weighted = toolkit.performance.get_fama_and_french_portfolios("book_to_market_operating_profitability_25", period="monthly", weighting="equal").loc["1963-07":"2025-12"]
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1963-07":"2025-12"]
market = factors["Mkt-RF"] + factors["RF"]

# the two cheapest and two most profitable fifths minus the market (or minus the average of the 25 equally weighted portfolios)
group = ["BM4 OP4", "BM4 OP5", "BM5 OP4", "HiBM HiOP"]
per_year = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
periods = {"1963 to 1987": ("1963-07", "1987-12"), "1988 to 2004": ("1988-01", "2004-12"), "2005 to 2025": ("2005-01", "2025-12")}
gaps = pd.DataFrame({
    "By market value": [per_year(value_weighted.loc[a:b, group].mean(axis=1)) - per_year(market.loc[a:b]) for a, b in periods.values()],
    "Equally weighted": [per_year(equally_weighted.loc[a:b, group].mean(axis=1)) - per_year(equally_weighted.loc[a:b].mean(axis=1)) for a, b in periods.values()],
}, index=list(periods))
```
{% endcapture %}
{% include ft-chart.html id="mgf-periods" src="/assets/data/article-charts.json" label="Return per year of cheap and profitable US shares minus the market from 1963 to 1987, 1988 to 2004 and 2005 to 2025" code=code_periods mcp="Using Kenneth French's 25 US portfolios formed on book-to-market and operating profitability, what was the compound return per year of the average of the BM4 OP4, BM4 OP5, BM5 OP4 and HiBM HiOP portfolios, value-weighted and equally weighted, and of the US market from July 1963 to December 1987, from January 1988 to December 2004 and from January 2005 to December 2025?" %}

**Before the book the group earned about 6.5% a year more than the market, and in the two decades after it about 1.4% a year less.** The lead was almost as large before Greenblatt's test years as during them, so his years weren't a lucky window. Counting small companies as much as large ones gives the same picture.

The loss after the book is small enough that it could simply be chance, and it came late. The group still led until about 2012 and fell behind after that, while the largest technology companies, which were rarely cheap, led the market. That is my reading of the timing: the data shows when the group fell behind, not why. Either way, two decades without a lead is a long time for an investor who bought the book expecting one.

## Among S&P 500 Companies the Formula Matched the Average

French's portfolios are a stand-in. To test the formula itself, I ranked the members of the S&P 500 every May on Greenblatt's two numbers, leaving out banks, insurers, utilities and real estate, and held the best fifth of them for a year. These are large companies only, a much narrower group than the 3,500 Greenblatt chose from:

{% capture code_sp500 %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every April with their sectors, including the companies that left the index later
members = {year: discovery.get_index_constituents("S&P 500", date=f"{year}-04-30") for year in range(1991, 2026)}
tickers = sorted(set().union(*[set(m.index) for m in members.values()]))

# the Magic Formula's return on capital, the statement items of the earnings yield and the month-end prices
capital, income, balance, prices, closes = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    capital.append(toolkit.models.get_magic_formula().xs("Return on Capital", level=1))
    income.append(toolkit.get_income_statement())
    balance.append(toolkit.get_balance_sheet_statement())
    history = toolkit.get_historical_data(period="monthly")
    prices.append(history["Adj Close"])
    closes.append(history["Close"])
yearly = lambda parts, item=None: pd.concat(parts).pipe(lambda t: t if item is None else t.xs(item, level=1)).pipe(lambda t: t[~t.index.duplicated()]).rename(columns=lambda c: int(str(c)))
return_on_capital = yearly(capital)
operating_income = yearly(income, "Operating Income")
shares = yearly(income, "Weighted Average Shares Diluted")
debt, cash = yearly(balance, "Total Debt").fillna(0), yearly(balance, "Cash and Cash Equivalents").fillna(0)
returns = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()]).pct_change(fill_method=None)
close = pd.concat(closes, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()]).diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = returns.mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95))
close = close.mask(stale)

# every 1 May: rank on the earnings yield (operating income over enterprise value at the end of April) and the return on capital
excluded = {"Financial Services", "Utilities", "Real Estate"}
best, thirty, average = {}, {}, {}
for year in range(1990, 2025):
    start = pd.Period(f"{year + 1}-05", "M")
    listed = members[year + 1]
    names = [t for t in listed.index if listed.loc[t, "Sector"] not in excluded and t in returns.columns and pd.notna(returns.loc[start - 1, t])]
    enterprise_value = close.loc[start - 1, names] * shares.reindex(names)[year] + debt.reindex(names)[year] - cash.reindex(names)[year]
    ranks = pd.DataFrame({"Earnings Yield": operating_income.reindex(names)[year] / enterprise_value.where(enterprise_value > 0),
                          "Return on Capital": return_on_capital.reindex(names)[year]}).dropna()
    combined = (ranks["Earnings Yield"].rank(ascending=False) + ranks["Return on Capital"].rank(ascending=False)).rank(method="first")
    fifth = pd.qcut((-combined).rank(method="first"), 5, labels=False)
    for month in pd.period_range(start, min(start + 11, pd.Period("2025-12", "M")), freq="M"):
        best[month] = returns.loc[month, fifth[fifth == 4].index].mean()
        thirty[month] = returns.loc[month, combined.nsmallest(30).index].mean()
        average[month] = returns.loc[month, names].mean()
groups = pd.DataFrame({"Best fifth": best, "30 best": thirty, "Average member": average})

# the value of $1 and the return per year during and after the book's test period
value_of_one_dollar = (1 + groups).cumprod()
per_year = lambda r: (1 + r.dropna()).prod() ** (12 / len(r.dropna())) - 1
per_period = pd.DataFrame({period: groups.loc[a:b].apply(per_year) for period, (a, b) in
                           {"May 1991 to April 2005": ("1991-05", "2005-04"), "May 2005 to December 2025": ("2005-05", "2025-12")}.items()})
```
{% endcapture %}
{% include ft-chart.html id="mgf-sp500" src="/assets/data/article-charts.json" label="Value of one dollar in the best fifth of the S&P 500 on the Magic Formula and in the average member from 1991 to 2025, and the return per year during and after the book's test period" code=code_sp500 mcp="What were the earnings yield and the return on capital of the Magic Formula, and the ranks among them, of Interpublic, Molina Healthcare, Elevance Health, Jabil and NVR for the fiscal years 2020 to 2024?" %}

**A dollar in the best fifth in 1991 grew to about $74 by the end of 2025, the same as a dollar spread over the average member.** Holding only the 30 best companies, as Greenblatt does, did no better, during his test years or after them.

Two cautions go with this. The price history of the early 1990s covers only about a third of the members, mostly companies that survived, so the first years flatter every group. And in a wider group of US shares, Marcel Schwartz and Matthias Hanauer found that the formula still did well after 2000, if less than before.[^sh] Their companies reach far below the S&P 500, which may explain the difference.

## Neither Measure Picked Winners Among Large Companies

If the two halves of the formula pulled in opposite directions, the combined rank could hide a part that worked. Sorting the same members on each measure alone shows that neither did much:

{% capture code_halves %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every April with their sectors, including the companies that left the index later
members = {year: discovery.get_index_constituents("S&P 500", date=f"{year}-04-30") for year in range(1991, 2026)}
tickers = sorted(set().union(*[set(m.index) for m in members.values()]))

capital, income, balance, prices, closes = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    capital.append(toolkit.models.get_magic_formula().xs("Return on Capital", level=1))
    income.append(toolkit.get_income_statement())
    balance.append(toolkit.get_balance_sheet_statement())
    history = toolkit.get_historical_data(period="monthly")
    prices.append(history["Adj Close"])
    closes.append(history["Close"])
yearly = lambda parts, item=None: pd.concat(parts).pipe(lambda t: t if item is None else t.xs(item, level=1)).pipe(lambda t: t[~t.index.duplicated()]).rename(columns=lambda c: int(str(c)))
return_on_capital, operating_income = yearly(capital), yearly(income, "Operating Income")
shares = yearly(income, "Weighted Average Shares Diluted")
debt, cash = yearly(balance, "Total Debt").fillna(0), yearly(balance, "Cash and Cash Equivalents").fillna(0)
returns = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()]).pct_change(fill_method=None)
close = pd.concat(closes, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()]).diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = returns.mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95))
close = close.mask(stale)

# every 1 May: the best and worst fifth on both ranks added, on the earnings yield alone and on the return on capital alone
excluded = {"Financial Services", "Utilities", "Real Estate"}
legs = {name: {"best": {}, "worst": {}} for name in ["Both ranks", "Earnings yield", "Return on capital"]}
for year in range(1990, 2025):
    start = pd.Period(f"{year + 1}-05", "M")
    listed = members[year + 1]
    names = [t for t in listed.index if listed.loc[t, "Sector"] not in excluded and t in returns.columns and pd.notna(returns.loc[start - 1, t])]
    enterprise_value = close.loc[start - 1, names] * shares.reindex(names)[year] + debt.reindex(names)[year] - cash.reindex(names)[year]
    ranks = pd.DataFrame({"ey": operating_income.reindex(names)[year] / enterprise_value.where(enterprise_value > 0),
                          "roc": return_on_capital.reindex(names)[year]}).dropna()
    scores = {"Both ranks": -(ranks["ey"].rank(ascending=False) + ranks["roc"].rank(ascending=False)).rank(method="first"),
              "Earnings yield": ranks["ey"], "Return on capital": ranks["roc"]}
    for name, score in scores.items():
        fifth = pd.qcut(score.rank(method="first"), 5, labels=False)
        for month in pd.period_range(start, min(start + 11, pd.Period("2025-12", "M")), freq="M"):
            legs[name]["best"][month] = returns.loc[month, fifth[fifth == 4].index].mean()
            legs[name]["worst"][month] = returns.loc[month, fifth[fifth == 0].index].mean()

# best minus worst fifth, return per year, during and after the book's test period
per_year = lambda r: (1 + r.dropna()).prod() ** (12 / len(r.dropna())) - 1
periods = {"May 1991 to April 2005": ("1991-05", "2005-04"), "May 2005 to December 2025": ("2005-05", "2025-12")}
halves = pd.DataFrame({name: [per_year(pd.Series(leg["best"]).loc[a:b]) - per_year(pd.Series(leg["worst"]).loc[a:b]) for a, b in periods.values()]
                       for name, leg in legs.items()}, index=list(periods))
```
{% endcapture %}
{% include ft-chart.html id="mgf-halves" src="/assets/data/article-charts.json" label="Return per year of the best minus the worst fifth of the S&P 500 on the Magic Formula, on the earnings yield alone and on the return on capital alone, 1991 to 2005 and 2005 to 2025" code=code_halves mcp="What were the earnings yield and the return on capital of the Magic Formula of Apple, Cisco, Comcast, Chevron and Best Buy for the fiscal years 2020 to 2025?" %}

**The cheapest companies beat the dearest by about 2% a year up to 2005 and trailed them by about as much after.** That is a smaller version of the turn in French's data. Sorting on the quality of the business made almost no difference in either period, and all of these gaps could simply be chance.

So neither half picked better shares among these companies, and adding them up didn't either. My reading is that among large companies, which every analyst follows, a high return on capital like that of Apple or Cisco is no secret and is already in the price. The data shows that the ranking didn't help, not why.

## Losing Years Came in Runs

Greenblatt himself warned that the formula doesn't work every year, and that its lagging years would make most investors give up on it before it had a chance to work.[^mw] The S&P 500 test shows how long such runs can be, with the 30 best companies held for a year at a time against the average member:

{% capture code_years %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every April with their sectors, including the companies that left the index later
members = {year: discovery.get_index_constituents("S&P 500", date=f"{year}-04-30") for year in range(1991, 2026)}
tickers = sorted(set().union(*[set(m.index) for m in members.values()]))

capital, income, balance, prices, closes = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    capital.append(toolkit.models.get_magic_formula().xs("Return on Capital", level=1))
    income.append(toolkit.get_income_statement())
    balance.append(toolkit.get_balance_sheet_statement())
    history = toolkit.get_historical_data(period="monthly")
    prices.append(history["Adj Close"])
    closes.append(history["Close"])
yearly = lambda parts, item=None: pd.concat(parts).pipe(lambda t: t if item is None else t.xs(item, level=1)).pipe(lambda t: t[~t.index.duplicated()]).rename(columns=lambda c: int(str(c)))
return_on_capital, operating_income = yearly(capital), yearly(income, "Operating Income")
shares = yearly(income, "Weighted Average Shares Diluted")
debt, cash = yearly(balance, "Total Debt").fillna(0), yearly(balance, "Cash and Cash Equivalents").fillna(0)
returns = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()]).pct_change(fill_method=None)
close = pd.concat(closes, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()]).diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = returns.mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95))
close = close.mask(stale)

# every 1 May: the 30 best, held for a year, as tested and after 0.5% of costs on every sale and purchase
excluded = {"Financial Services", "Utilities", "Real Estate"}
per_year = lambda r: (1 + r.dropna()).prod() ** (12 / len(r.dropna())) - 1
year_by_year, gross, net, average, previous = {}, {}, {}, {}, set()
for year in range(1990, 2025):
    start = pd.Period(f"{year + 1}-05", "M")
    listed = members[year + 1]
    names = [t for t in listed.index if listed.loc[t, "Sector"] not in excluded and t in returns.columns and pd.notna(returns.loc[start - 1, t])]
    enterprise_value = close.loc[start - 1, names] * shares.reindex(names)[year] + debt.reindex(names)[year] - cash.reindex(names)[year]
    ranks = pd.DataFrame({"ey": operating_income.reindex(names)[year] / enterprise_value.where(enterprise_value > 0),
                          "roc": return_on_capital.reindex(names)[year]}).dropna()
    thirty = list((ranks["ey"].rank(ascending=False) + ranks["roc"].rank(ascending=False)).rank(method="first").nsmallest(30).index)
    replaced = len(set(thirty) - previous) / 30
    previous = set(thirty)
    months = pd.period_range(start, min(start + 11, pd.Period("2025-12", "M")), freq="M")
    for i, month in enumerate(months):
        gross[month] = returns.loc[month, thirty].mean()
        net[month] = gross[month] - (2 * 0.005 * replaced if i == 0 else 0)
        average[month] = returns.loc[month, names].mean()
    total = lambda r: (1 + r.dropna()).prod() - 1
    year_by_year[year + 1] = total(pd.Series(gross).loc[months]) - total(pd.Series(average).loc[months])
year_by_year = pd.Series(year_by_year)
gross, net, average = pd.Series(gross), pd.Series(net), pd.Series(average)
after_the_book = {"As tested": per_year(gross.loc["2005-05":]) - per_year(average.loc["2005-05":]),
                  "After 0.5% costs per trade": per_year(net.loc["2005-05":]) - per_year(average.loc["2005-05":])}
```
{% endcapture %}
{% include ft-chart.html id="mgf-years" src="/assets/data/article-charts.json" label="Return of the 30 best S&P 500 companies on the Magic Formula minus the average member in every year from 1991 to 2025, and the checks of the years after the book" code=code_years mcp="Which of Fox, NVR, Deckers Outdoor, General Mills and Cognizant ranked best on the Magic Formula in the fiscal years 2022 to 2024, with their earnings yield and return on capital?" %}

**Over 35 years the 30 best lost to the average member in 20, including five years in a row in the late 2010s.** Good years came too, such as the year from May 2020, when they came out almost 8% ahead. But someone who had sat through five losing years would have needed a lot of faith to still be holding by then.

Costs make it slightly worse. Each May about four in ten of the 30 companies were replaced, and at 0.5% for every sale and purchase the formula fell more than twice as far behind the average after 2005. How the formula treats companies with no capital to speak of, such as Interpublic and Molina Healthcare, moves the result a little either way, and none of these checks changes the verdict.

## What This Means for a Stock Screen

Buying good businesses at low prices did pay over six decades of US data, as the value and profitability premiums would predict, and that remains the sound part of Greenblatt's idea. What the data doesn't support is that the edge carried on after the book: in the two decades to 2025 the cheap and profitable group trailed the market slightly, and among S&P 500 companies the formula's best picks earned what the average member earned. Twenty years of data can't tell whether the premium is gone or only going through a long dry spell.

For a professional, the formula is a reasonable first screen of companies to study, with two numbers that are easy to explain to a client. On its own it doesn't beat the market, least of all among large companies, where both numbers are widely known. Anyone who uses it should judge it over a long stretch, expect runs of five losing years, and count the cost of replacing four in ten holdings every year.

[^mw]: [Chris Mayer, The two simple numbers behind successful stock-picking, MoneyWeek, 24 May 2006](https://moneyweek.com/11236/the-two-simple-numbers-behind-successful-stock-picking){:target="_blank"}
[^aaii]: [Andrew Gomes, Greenblatt's Magic Formula for Beating the Market, AAII, 15 November 2023](https://www.aaii.com/latest/article/99688-greenblatts-magic-formula-for-beating-the-market){:target="_blank"}
[^ff5]: [Eugene F. Fama and Kenneth R. French, A Five-Factor Asset Pricing Model, Journal of Financial Economics 116(1), 2015](https://doi.org/10.1016/j.jfineco.2014.10.010){:target="_blank"}
[^sh]: [Marcel Schwartz and Matthias X. Hanauer, Formula Investing, Journal of Portfolio Management, 2025](https://doi.org/10.3905/jpm.2025.1.691){:target="_blank"}

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the 25 monthly US portfolios formed on book-to-market and operating profitability, value- and equally weighted, with the number of companies per portfolio, and the market return (Mkt-RF plus RF), July 1963 to December 2025. For the S&P 500: the members at every month-end from 1990, including companies that left the index later, their sectors, the Magic Formula's return on capital, operating income, diluted shares, total debt and cash per fiscal year, and their prices adjusted for splits and dividends, via FinancialModelingPrep, to 31 December 2025.

**How the series is built:** every June French sorts all shares on the NYSE, AMEX and NASDAQ into fifths on book equity over market value and, separately, into fifths on operating profitability (revenue minus cost of goods sold, selling, general and administrative expenses and interest, over book equity), with breakpoints from NYSE shares. The cheap and profitable group is the simple average of the four portfolios in the two highest fifths of both, about 200 companies in a typical December. The return on capital is operating income over working capital without cash and short-term debt plus net property, plant and equipment, as the Toolkit's Magic Formula defines it. Companies whose capital is zero or negative get none.

**What I did to it:** in French's data I compounded the monthly returns into returns per year and took the group minus the market, or, equally weighted, minus the average of the 25 equally weighted portfolios. In the S&P 500, every 1 May I took the members of the end of April without financial companies, utilities and real estate, and ranked them on the earnings yield (operating income of the last fiscal year over the market value at the end of April, from the closing price and the diluted shares, plus total debt minus cash) and on the return on capital. The two ranks are added, and the best fifth, the 30 best and the worst fifth are held for twelve months, equally weighted (the last group to December 2025). Monthly returns above 300% or below -95% are left out as price errors, and so are prices that stay exactly the same at two or more month-ends in a row, which are gaps in the data, mostly before 2005, together with the return of the month after such a gap.

**Limits:** all returns are before costs and taxes, except for the cost check. The price history doesn't reach back for every member of the S&P 500: at the end of April 1991 there are prices for 171 of the 490 members and in 2005 for 315 of 498. After the exclusions, the first ranking, of May 1991, has about 130 companies with both measures, the one of May 2005 about 210 and the one of May 2025 about 330, and the early ones are mostly companies that survived. Shares that left the index after a takeover or a bankruptcy have no return after their last price. A few earnings yields of the 1990s come from statement errors, and leaving out yields above 50% moved the gap after 2005 from -0.4% to -0.1% a year. The plain t-values of the monthly differences, which the text describes in words, are 2.6 for French's group against the market from 1963 to 1987 and from 1988 to 2004, 3.7 from 1963 to 2004, 2.8 from 1963 to 2025 and 0.1 from 2005 to 2025, where the monthly average is slightly positive even though the compounded return is lower, and between -0.2 and 0.1 for the S&P 500 formula against the average member. French's portfolios measure cheapness against book value, not enterprise value, and keep banks and utilities in.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads French's files and calculates the Magic Formula from the company statements ([models docs](/projects/financetoolkit/docs/models)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Joel Greenblatt, [The Little Book That Beats the Market](https://openlibrary.org/books/OL7620738M){:target="_blank"} (Wiley, 2005), for the formula and its test in his own words. Robert Novy-Marx, [The Other Side of Value: The Gross Profitability Premium](https://doi.org/10.1016/j.jfineco.2013.01.003){:target="_blank"} (Journal of Financial Economics, 2013), on why profitable and cheap shares work best together. My own tests of the two halves: [the value premium and its long drought](/articles/value-premium-drawdown) and [the gross profitability premium](/articles/gross-profitability-premium).

{% include ft-charts-script.html %}
