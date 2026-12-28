---
title: "Dividend Aristocrats Tested: Smaller Falls, Market Returns"
seo_title: "S&P 500 Dividend Aristocrats Performance Tested Since 1997"
date: 2036-04-15 15:00:00 +0200
last_modified_at: 2036-04-15
permalink: /articles/dividend-aristocrats-performance
excerpt: "S&P 500 companies that raised their dividend for 25 years in a row earned about what the S&P 500 earned from 1997 to 2025, 9.3% a year against 9.7%, and fell less in most sell-offs. The fund that tracks them trailed the index by four points a year from 2013."
description: "The S&P 500 Dividend Aristocrats tested from 1997 to 2025: market-like returns with smaller falls, a fund that trailed the S&P 500 from 2013, and the hindsight trap."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Companies that raise their dividend every year for a quarter of a century sound like the safest shares there are. Were they also the best investment, or only the calmest?"
key_points:
  - "Rebuilt each January from what was known then, the S&P 500 companies with 25 years of dividend raises earned 9.3% a year from 1997 to 2025, against 9.7% for the S&P 500, with less risk."
  - "They lost far less in the dot-com bust, the 2008 crisis and 2022, but fell slightly more than the index in the 2020 pandemic sell-off."
  - "The fund that holds them trailed the S&P 500 by about four points a year from 2013 to 2025, and the list as it stood in 2025 looks far better in a backtest than any investor could have done."
cover:
  image: /assets/images/articles/dividend-aristocrats-performance/cover.jpg
  alt: "Painting from about 1750 of a young English couple, the man standing with a gun and the woman seated on a bench under an oak tree, with their wheat fields and pastures stretching out behind them."
  credit: "Mr and Mrs Andrews, Thomas Gainsborough, about 1750, National Gallery, London, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Gainsborough-Andrews.jpg"
  position: "50% 45%"
  creator: "Thomas Gainsborough"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From the end of October 2013 to the end of 2025, a dollar in the fund that holds the S&P 500 Dividend Aristocrats grew to $3.14. A dollar in the S&P 500 itself grew to $4.85. The aristocrats are the members of the S&P 500 that raised their dividend every year for at least 25 years, companies that, in the fund manager's words, "have not only paid but grown dividends for 25+ years".[^nobl]

Did a long record of dividend raises lead to better returns? Over the long run it did not. Rebuilt each January from what was known at the time, the aristocrats earned about what the S&P 500 earned from 1997 to 2025, with less risk and smaller losses in most sell-offs. That fits the textbook: a dividend record doesn't make a company worth more, and shares with less risk shouldn't be expected to earn more. I test this on the members of the S&P 500 and their dividends since 1970, and on the aristocrat fund from its start in 2013, all to the end of 2025. This tests one rule for picking large US companies, not whether dividends are a good source of income.

## The Fund Trailed the S&P 500 by Four Points a Year

The fund holds each aristocrat with about the same weight, so a small industrial company counts as much as Walmart or Exxon Mobil. The S&P 500 weights its members by their market value, so its largest companies, mostly technology firms in those years, carry the most weight. An equal-weight fund of the whole S&P 500 shows how much of the gap comes from that choice alone:

{% capture code_fund %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NOBL", "RSP", "^SP500TR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-10-01", end_date="2025-12-31", benchmark_ticker=None)

# monthly total returns of the Dividend Aristocrats fund, the equal-weight S&P 500 fund and the S&P 500 total return index
returns = toolkit.get_historical_data(period="monthly")["Return"].loc["2013-11":"2025-12"]
value_of_one_dollar = (1 + returns).cumprod()
per_year = (1 + returns).prod() ** (12 / len(returns)) - 1
```
{% endcapture %}
{% include ft-chart.html id="dar-fund" src="/assets/data/article-charts.json" label="Value of one dollar in the Dividend Aristocrats fund, the equal-weight S&P 500 fund and the S&P 500 from October 2013 to December 2025" code=code_fund mcp="What was the compound annual growth rate of NOBL, RSP and the S&P 500 total return index (^SP500TR) from 31 October 2013 to 31 December 2025?" %}

**The fund earned 9.9% a year and the S&P 500 13.9%, a gap of four points a year.** Most of that gap came from weighting companies equally. The equal-weight fund of the whole S&P 500 earned 10.9% a year, three points behind the index. The dividend rule cost about one point a year more, a difference that could simply be chance over 12 years.

So the fund's lag mostly says that the largest US companies did better than the average one in those years. A dividend record says nothing about that, and the lead of the largest companies can turn the other way.

## Over 29 Years the Aristocrats Earned What the Market Earned

Twelve years of a fund is a short test. To go back further, I rebuilt the list myself: every January from 1997 I took the members of the S&P 500 that had raised their dividend in each of the 25 years before, held them with equal weights for the year and repeated it. From 2013 this rebuilt group earned 9.8% a year, almost exactly what the fund did. The dividend data starts in 1970, so the group holds only six to 14 companies until 2008, against 56 in 2025, and its early years rest on a handful of names. Over the whole stretch it kept up with the index:

{% capture code_long %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year - 1}-12-31").index) for year in range(1997, 2026)}
tickers = sorted(set().union(*members.values()))

# every dividend since 1960 (split-adjusted) and the monthly returns (adjusted for splits and dividends)
dividends, prices = [], []
for i in range(0, len(tickers), 60):
    toolkit = Toolkit(tickers[i : i + 60], api_key=API_KEY, start_date="1960-01-01", end_date="2025-12-31", benchmark_ticker=None)
    dividends.append(toolkit.get_dividend_calendar()["Adj Dividend"])
    history = Toolkit(tickers[i : i + 60], api_key=API_KEY, start_date="1996-12-01", end_date="2025-12-31", benchmark_ticker=None)
    prices.append(history.get_historical_data(period="monthly")["Adj Close"])
prices = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = prices.diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = prices.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95))

# dividends per calendar year without special dividends (more than 1.5 times the payment before and the one after)
paid = pd.concat(dividends).rename("Paid").reset_index()
paid.columns = ["Ticker", "Ex", "Paid"]
paid["Ex"] = pd.to_datetime(paid["Ex"].astype(str))
paid = paid[paid["Paid"] > 0].groupby(["Ticker", "Ex"], as_index=False)["Paid"].sum()
yearly, first_payment = {}, {}
for ticker, g in paid.groupby("Ticker"):
    special = (g["Paid"] > 1.5 * g["Paid"].shift(1)) & (g["Paid"] > 1.5 * g["Paid"].shift(-1))
    regular = g[~special]
    yearly[ticker] = regular.groupby(regular["Ex"].dt.year)["Paid"].agg(["sum", "count"])
    first_payment[ticker] = g["Ex"].min()

def raised(s, year):
    # a raise: the year's dividends add up to more, or the average payment times the usual number of payments is higher
    usual = s["count"].reindex(range(year - 5, year)).dropna().median()
    before, this = s.loc[year - 1], s.loc[year]
    rate = lambda row: row["sum"] / row["count"] * usual
    return this["count"] >= usual - 1 and (this["sum"] > before["sum"] * 1.000001 or rate(this) > rate(before) * 1.000001)

def streak(year, years=25):
    # members at the end of the year before that raised their dividend in each of the 25 (or 10) years before
    return [t for t in members[year] if t in yearly and t in returns and first_payment[t] <= pd.Timestamp(f"{year - years - 1}-01-31")
            and all(y in yearly[t].index for y in range(year - years - 1, year)) and all(raised(yearly[t], y) for y in range(year - years, year))]

# every January the aristocrats (and the ten-year raisers), equally weighted for the year, and the S&P 500 total return
aristocrats = pd.concat([returns.loc[f"{year}-01":f"{year}-12", streak(year)].mean(axis=1) for year in range(1997, 2026)])
ten_year = pd.concat([returns.loc[f"{year}-01":f"{year}-12", streak(year, 10)].mean(axis=1) for year in range(1997, 2026)])
index = Toolkit(["^SP500TR"], api_key=API_KEY, start_date="1996-12-01", end_date="2025-12-31", benchmark_ticker=None)
sp500 = index.get_historical_data(period="monthly")["Return"]["^SP500TR"].loc["1997-01":"2025-12"]

groups = pd.DataFrame({"Aristocrats": aristocrats, "Ten-year raisers": ten_year, "S&P 500": sp500})
value_of_one_dollar = (1 + groups).cumprod()
per_year = lambda r: (1 + r.dropna()).prod() ** (12 / len(r.dropna())) - 1
periods = {"1997 to Oct 2013": ("1997-01", "2013-10"), "Nov 2013 to 2025": ("2013-11", "2025-12"), "1997 to 2025": ("1997-01", "2025-12")}
per_period = pd.DataFrame({name: groups.loc[a:b].apply(per_year) for name, (a, b) in periods.items()}).T
companies = pd.Series({year: int(returns.loc[f"{year}-01", streak(year)].notna().sum()) for year in range(1997, 2026)})
```
{% endcapture %}
{% include ft-chart.html id="dar-long" src="/assets/data/article-charts.json" label="Value of one dollar in the rebuilt Dividend Aristocrats, the ten-year dividend raisers and the S&P 500 from 1997 to 2025, the return per year by period and the number of companies in the group" code=code_long mcp="What were the dividends per share of Coca-Cola, Procter & Gamble, Johnson & Johnson, Emerson Electric and Colgate-Palmolive in every year from 1970 to 2025, and did each of them raise its dividend in every year?" %}

**A dollar in the rebuilt aristocrats in 1997 grew to about $13 by the end of 2025, against about $15 in the S&P 500.** That is 9.3% a year against 9.7%, a difference that could simply be chance. The aristocrats were ahead until 2013 and behind after it, so the timing of the test decides which one looks better. Companies with a record of at least ten years, about 200 of them by 2025, did slightly better than both, at 10.9% a year.

Earning about the market's return is what finance theory leads you to expect. Merton Miller and Franco Modigliani showed in 1961 that how a company splits its profit between dividends and reinvestment doesn't change what the company is worth, in a world without taxes and costs.[^mm] A record of raises tells you something about the business behind it. By itself it adds nothing to the return.

## They Fell Less in Most Sell-Offs

Where the aristocrats did stand out is in the bad years. In three of the four large US sell-offs since 1997 they lost far less than the index:

{% capture code_falls %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year - 1}-12-31").index) for year in range(1997, 2026)}
tickers = sorted(set().union(*members.values()))

# every dividend since 1960 (split-adjusted) and the monthly returns (adjusted for splits and dividends)
dividends, prices = [], []
for i in range(0, len(tickers), 60):
    toolkit = Toolkit(tickers[i : i + 60], api_key=API_KEY, start_date="1960-01-01", end_date="2025-12-31", benchmark_ticker=None)
    dividends.append(toolkit.get_dividend_calendar()["Adj Dividend"])
    history = Toolkit(tickers[i : i + 60], api_key=API_KEY, start_date="1996-12-01", end_date="2025-12-31", benchmark_ticker=None)
    prices.append(history.get_historical_data(period="monthly")["Adj Close"])
prices = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = prices.diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = prices.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95))

# dividends per calendar year without special dividends (more than 1.5 times the payment before and the one after)
paid = pd.concat(dividends).rename("Paid").reset_index()
paid.columns = ["Ticker", "Ex", "Paid"]
paid["Ex"] = pd.to_datetime(paid["Ex"].astype(str))
paid = paid[paid["Paid"] > 0].groupby(["Ticker", "Ex"], as_index=False)["Paid"].sum()
yearly, first_payment = {}, {}
for ticker, g in paid.groupby("Ticker"):
    special = (g["Paid"] > 1.5 * g["Paid"].shift(1)) & (g["Paid"] > 1.5 * g["Paid"].shift(-1))
    regular = g[~special]
    yearly[ticker] = regular.groupby(regular["Ex"].dt.year)["Paid"].agg(["sum", "count"])
    first_payment[ticker] = g["Ex"].min()

def raised(s, year):
    # a raise: the year's dividends add up to more, or the average payment times the usual number of payments is higher
    usual = s["count"].reindex(range(year - 5, year)).dropna().median()
    before, this = s.loc[year - 1], s.loc[year]
    rate = lambda row: row["sum"] / row["count"] * usual
    return this["count"] >= usual - 1 and (this["sum"] > before["sum"] * 1.000001 or rate(this) > rate(before) * 1.000001)

def streak(year, years=25):
    # members at the end of the year before that raised their dividend in each of the 25 (or 10) years before
    return [t for t in members[year] if t in yearly and t in returns and first_payment[t] <= pd.Timestamp(f"{year - years - 1}-01-31")
            and all(y in yearly[t].index for y in range(year - years - 1, year)) and all(raised(yearly[t], y) for y in range(year - years, year))]

# every January the aristocrats (and the ten-year raisers), equally weighted for the year, and the S&P 500 total return
aristocrats = pd.concat([returns.loc[f"{year}-01":f"{year}-12", streak(year)].mean(axis=1) for year in range(1997, 2026)])
ten_year = pd.concat([returns.loc[f"{year}-01":f"{year}-12", streak(year, 10)].mean(axis=1) for year in range(1997, 2026)])
index = Toolkit(["^SP500TR"], api_key=API_KEY, start_date="1996-12-01", end_date="2025-12-31", benchmark_ticker=None)
sp500 = index.get_historical_data(period="monthly")["Return"]["^SP500TR"].loc["1997-01":"2025-12"]

groups = pd.DataFrame({"Aristocrats": aristocrats, "Ten-year raisers": ten_year, "S&P 500": sp500})
sell_offs = {"Dot-com bust": ("2000-01", "2002-12"), "Financial crisis": ("2007-11", "2009-02"), "Pandemic": ("2020-01", "2020-03"), "Rate rises": ("2022-01", "2022-12")}
falls = pd.DataFrame({name: groups.loc[a:b].apply(lambda r: (1 + r).prod() - 1) for name, (a, b) in sell_offs.items()}).T
fall_from_peak = (1 + groups).cumprod().pipe(lambda v: v / v.cummax() - 1)
```
{% endcapture %}
{% include ft-chart.html id="dar-falls" src="/assets/data/article-charts.json" label="Total return of the rebuilt Dividend Aristocrats, the ten-year dividend raisers and the S&P 500 in four sell-offs from 2000 to 2022, and their fall from the previous peak" code=code_falls mcp="What was the total return of CL, ED, EMR, JNJ, KO, LLY, MDT, MMM, PBI, PEP, PFE, PG, WMT, XOM and the S&P 500 total return index (^SP500TR) from 31 October 2007 to 27 February 2009?" %}

**In the 2008 financial crisis the aristocrats lost about 30%, against about 51% for the S&P 500.** In the dot-com bust of 2000 to 2002, when technology shares collapsed, they even gained 7% while the index lost 38%. In 2022, when the Federal Reserve raised rates quickly to fight inflation, they lost 6% against 18%. Their worst fall from a peak was about a third, where the index lost half.

The exception is the pandemic sell-off of early 2020, when the aristocrats fell 23% and the index 20%. Many of them are industrial companies, which the lockdowns hit hard, while the large technology companies held up. That is my reading. The data shows when the group fell, not why. A long dividend record helped most when expensive growth shares fell, and it didn't help when the economy shut down.

## A Long Dividend Record Picks Steady, Profitable Companies

If the aristocrats earned the market's return with less risk, what kind of companies are they? A regression on the Fama-French factors answers that. It sets the group's returns against those of the US market and of five long-short portfolios: small against large companies, cheap against expensive ones, profitable against unprofitable ones, companies that invest little against those that invest a lot, and recent winners against losers. Eugene Fama and Kenneth French showed in 2015 that profitable companies that invest little earned more than their risk alone explains:[^ff5]

{% capture code_factors %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year - 1}-12-31").index) for year in range(1997, 2026)}
tickers = sorted(set().union(*members.values()))

# every dividend since 1960 (split-adjusted) and the monthly returns (adjusted for splits and dividends)
dividends, prices = [], []
for i in range(0, len(tickers), 60):
    toolkit = Toolkit(tickers[i : i + 60], api_key=API_KEY, start_date="1960-01-01", end_date="2025-12-31", benchmark_ticker=None)
    dividends.append(toolkit.get_dividend_calendar()["Adj Dividend"])
    history = Toolkit(tickers[i : i + 60], api_key=API_KEY, start_date="1996-12-01", end_date="2025-12-31", benchmark_ticker=None)
    prices.append(history.get_historical_data(period="monthly")["Adj Close"])
prices = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = prices.diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = prices.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95))

# dividends per calendar year without special dividends (more than 1.5 times the payment before and the one after)
paid = pd.concat(dividends).rename("Paid").reset_index()
paid.columns = ["Ticker", "Ex", "Paid"]
paid["Ex"] = pd.to_datetime(paid["Ex"].astype(str))
paid = paid[paid["Paid"] > 0].groupby(["Ticker", "Ex"], as_index=False)["Paid"].sum()
yearly, first_payment = {}, {}
for ticker, g in paid.groupby("Ticker"):
    special = (g["Paid"] > 1.5 * g["Paid"].shift(1)) & (g["Paid"] > 1.5 * g["Paid"].shift(-1))
    regular = g[~special]
    yearly[ticker] = regular.groupby(regular["Ex"].dt.year)["Paid"].agg(["sum", "count"])
    first_payment[ticker] = g["Ex"].min()

def raised(s, year):
    # a raise: the year's dividends add up to more, or the average payment times the usual number of payments is higher
    usual = s["count"].reindex(range(year - 5, year)).dropna().median()
    before, this = s.loc[year - 1], s.loc[year]
    rate = lambda row: row["sum"] / row["count"] * usual
    return this["count"] >= usual - 1 and (this["sum"] > before["sum"] * 1.000001 or rate(this) > rate(before) * 1.000001)

def streak(year, years=25):
    # members at the end of the year before that raised their dividend in each of the 25 (or 10) years before
    return [t for t in members[year] if t in yearly and t in returns and first_payment[t] <= pd.Timestamp(f"{year - years - 1}-01-31")
            and all(y in yearly[t].index for y in range(year - years - 1, year)) and all(raised(yearly[t], y) for y in range(year - years, year))]

# every January the aristocrats (and the ten-year raisers), equally weighted for the year, and the S&P 500 total return
aristocrats = pd.concat([returns.loc[f"{year}-01":f"{year}-12", streak(year)].mean(axis=1) for year in range(1997, 2026)])
ten_year = pd.concat([returns.loc[f"{year}-01":f"{year}-12", streak(year, 10)].mean(axis=1) for year in range(1997, 2026)])
index = Toolkit(["^SP500TR"], api_key=API_KEY, start_date="1996-12-01", end_date="2025-12-31", benchmark_ticker=None)
sp500 = index.get_historical_data(period="monthly")["Return"]["^SP500TR"].loc["1997-01":"2025-12"]

# the US research factors of Kenneth French and a regression of the aristocrats' return above the T-bill rate on them
factors = index.performance.get_factor_returns(period="monthly").loc["1997-01":"2025-12"]
names = ["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"]
model = sm.OLS(aristocrats - factors["RF"], sm.add_constant(factors[names])).fit()
exposures = pd.DataFrame({"Coefficient": model.params, "Low": model.conf_int()[0], "High": model.conf_int()[1], "p-value": model.pvalues})
```
{% endcapture %}
{% include ft-chart.html id="dar-factors" src="/assets/data/article-charts.json" label="Exposure of the rebuilt Dividend Aristocrats to the market, size, value, profitability, investment and momentum factors from 1997 to 2025" code=code_factors mcp="Using the Fama-French five-factor model, what were the market, size, value, profitability and investment exposures and the alpha of NOBL from 31 October 2013 to 31 December 2025, over the whole period?" %}

**The aristocrats moved about 0.8 for 1 with the market and leaned strongly towards profitable companies that invest little.** They were not cheap or expensive as a group, and they didn't follow recent winners. Once those traits are counted, the return beyond the factors is slightly negative, an amount that could simply be chance.

So 25 years of raises is a way to find a well-known kind of company: mature, profitable, careful with its money and less sensitive to the market than average. Those traits explain both the smaller falls and the ordinary return. Anyone who wants them can also get them directly, by screening on profitability and investment, without waiting 25 years for a company to qualify.

## The 2025 List Looks Far Better Than It Was

The most common way to show how good the aristocrats are is to take the current list and look at how those companies did in the past. That uses something nobody knew at the start: which companies would keep raising for decades. Held back to 1997, the list of January 2025 makes the idea look far better than it was:

{% capture code_hindsight %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year - 1}-12-31").index) for year in range(1997, 2026)}
tickers = sorted(set().union(*members.values()))

# every dividend since 1960 (split-adjusted) and the monthly returns (adjusted for splits and dividends)
dividends, prices = [], []
for i in range(0, len(tickers), 60):
    toolkit = Toolkit(tickers[i : i + 60], api_key=API_KEY, start_date="1960-01-01", end_date="2025-12-31", benchmark_ticker=None)
    dividends.append(toolkit.get_dividend_calendar()["Adj Dividend"])
    history = Toolkit(tickers[i : i + 60], api_key=API_KEY, start_date="1996-12-01", end_date="2025-12-31", benchmark_ticker=None)
    prices.append(history.get_historical_data(period="monthly")["Adj Close"])
prices = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = prices.diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = prices.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95))

# dividends per calendar year without special dividends (more than 1.5 times the payment before and the one after)
paid = pd.concat(dividends).rename("Paid").reset_index()
paid.columns = ["Ticker", "Ex", "Paid"]
paid["Ex"] = pd.to_datetime(paid["Ex"].astype(str))
paid = paid[paid["Paid"] > 0].groupby(["Ticker", "Ex"], as_index=False)["Paid"].sum()
yearly, first_payment = {}, {}
for ticker, g in paid.groupby("Ticker"):
    special = (g["Paid"] > 1.5 * g["Paid"].shift(1)) & (g["Paid"] > 1.5 * g["Paid"].shift(-1))
    regular = g[~special]
    yearly[ticker] = regular.groupby(regular["Ex"].dt.year)["Paid"].agg(["sum", "count"])
    first_payment[ticker] = g["Ex"].min()

def raised(s, year):
    # a raise: the year's dividends add up to more, or the average payment times the usual number of payments is higher
    usual = s["count"].reindex(range(year - 5, year)).dropna().median()
    before, this = s.loc[year - 1], s.loc[year]
    rate = lambda row: row["sum"] / row["count"] * usual
    return this["count"] >= usual - 1 and (this["sum"] > before["sum"] * 1.000001 or rate(this) > rate(before) * 1.000001)

def streak(year, years=25):
    # members at the end of the year before that raised their dividend in each of the 25 (or 10) years before
    return [t for t in members[year] if t in yearly and t in returns and first_payment[t] <= pd.Timestamp(f"{year - years - 1}-01-31")
            and all(y in yearly[t].index for y in range(year - years - 1, year)) and all(raised(yearly[t], y) for y in range(year - years, year))]

# every January the aristocrats (and the ten-year raisers), equally weighted for the year, and the S&P 500 total return
aristocrats = pd.concat([returns.loc[f"{year}-01":f"{year}-12", streak(year)].mean(axis=1) for year in range(1997, 2026)])
ten_year = pd.concat([returns.loc[f"{year}-01":f"{year}-12", streak(year, 10)].mean(axis=1) for year in range(1997, 2026)])
index = Toolkit(["^SP500TR"], api_key=API_KEY, start_date="1996-12-01", end_date="2025-12-31", benchmark_ticker=None)
sp500 = index.get_historical_data(period="monthly")["Return"]["^SP500TR"].loc["1997-01":"2025-12"]

# the list of January 2025 held back to 1997, against the list known in each year
held_back = returns.loc["1997-01":"2025-12", streak(2025)].mean(axis=1)
groups = pd.DataFrame({"2025 list held back": held_back, "Aristocrats": aristocrats, "S&P 500": sp500})
value_of_one_dollar = (1 + groups).cumprod()
calendar_years = groups.groupby(groups.index.year).apply(lambda r: (1 + r).prod() - 1)
gap_per_year = calendar_years["Aristocrats"] - calendar_years["S&P 500"]
```
{% endcapture %}
{% include ft-chart.html id="dar-hindsight" src="/assets/data/article-charts.json" label="Value of one dollar in the 2025 Dividend Aristocrats held back to 1997, the rebuilt Dividend Aristocrats and the S&P 500, and the yearly return of the rebuilt group minus the S&P 500" code=code_hindsight mcp="What was the compound annual growth rate of ADP, CAT, GWW, LOW, SHW, ITW, TGT, WMT, ECL and the S&P 500 total return index (^SP500TR) from 31 December 1996 to 31 December 2025?" %}

**The 2025 list earned 13.2% a year from 1997, against 9.3% for the aristocrats an investor could have known about.** A dollar grew to about $37 instead of $13. The companies that later cut their dividend, such as Pfizer in the 2009 crisis and 3M in 2024, after it spun off its health care business, are missing from the 2025 list, and companies that grew fast enough to start a long run of raises are in it. A backtest of the current list mostly measures that.

The long-run result also rests on one stretch. Leave out 2000 to 2002 and the aristocrats earned 10.2% a year against 13.0% for the S&P 500. Year by year they beat the index in only 13 of 29 years, and they trailed it by more than ten points in 2020, 2023 and 2024. The small early group adds a third caution. In 2008 the 14 aristocrats of that year lost 30%, but the 90 companies with at least ten years of raises lost 49%, about as much as the index. How much protection a dividend record gave in that crisis depends on a handful of companies.

## What This Means for an Income Portfolio

Over the 29 years to 2025, the S&P 500 companies with 25 years of dividend raises earned about what the index earned, with less risk and much smaller losses in three of the four big sell-offs. That fits standard theory. Lower risk came with about the market's return, and the dividend record itself added nothing once the companies' profitability and investment are counted. The fund's lag of four points a year from 2013 says more about equal weighting and the largest technology companies than about dividends.

For a professional, the aristocrats are a reasonable defensive holding for a client who values steadier results and a rising income, as long as the client expects to trail the index in strong markets, sometimes by ten points in a year, and accepts that they don't protect against every fall. Judge them against an equal-weighted index and a defensive factor portfolio, not the S&P 500 alone, and never against a backtest of the current list.

[^nobl]: [ProShares, S&P 500 Dividend Aristocrats ETF (NOBL), fund page](https://www.proshares.com/our-etfs/strategic/nobl){:target="_blank"}
[^mm]: [Merton H. Miller and Franco Modigliani, Dividend Policy, Growth, and the Valuation of Shares, The Journal of Business 34(4), 1961](https://doi.org/10.1086/294442){:target="_blank"}
[^ff5]: [Eugene F. Fama and Kenneth R. French, A Five-Factor Asset Pricing Model, Journal of Financial Economics 116(1), 2015](https://doi.org/10.1016/j.jfineco.2014.10.010){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at every month-end from 1996, including the companies that left the index later, their dividends since 1960 with the ex-dividend dates, adjusted for splits, and their prices adjusted for splits and dividends, via FinancialModelingPrep, to 31 December 2025. The daily prices of the ProShares S&P 500 Dividend Aristocrats ETF (NOBL) from its start on 9 October 2013, of the Invesco S&P 500 Equal Weight ETF (RSP) and of the S&P 500 total return index, via the same source. The US research factors (the five Fama-French factors, momentum and the T-bill rate) from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, January 1997 to December 2025.

**How the series is built:** every January from 1997, the aristocrats are the members of the S&P 500 at the end of December that raised their dividend in each of the 25 calendar years before. A year counts as a raise when its dividends add up to more than those of the year before, or when its average payment times the usual number of payments a year is higher, so that a payment that falls just before or after New Year doesn't break a streak. A year with more than one payment fewer than usual is never a raise, and a special dividend, a payment more than 1.5 times both the one before and the one after, is left out. The ten-year raisers follow the same rule with ten years.

**What I did to it:** each group is held with equal weights for the calendar year, rebalanced every month, and compared with the S&P 500 total return index, which is weighted by market value. Returns are compounded into returns per year, and the falls in the sell-offs run from the last month-end before each one to the last month-end in it. Monthly returns above 300% or below -95% are left out as price errors, and so are prices that stay exactly the same at two or more month-ends in a row, which are gaps in the data, together with the return of the month after such a gap. The factor regression sets the group's monthly return above the T-bill rate against the six factors, January 1997 to December 2025.

**Limits:** all returns of the rebuilt groups are before costs and taxes, and those of the two funds after their fees. The rebuilt group is not S&P's index. S&P also requires a minimum size and trading volume, adjusts dividends for spin-offs and makes its own calls on special dividends, and the dividend history in the data starts in 1970 for the oldest companies and in the 1980s for many others, so the rebuilt group finds 56 aristocrats in January 2025, fewer than S&P's index holds, and only six to 14 before 2008. Shares that left the index after a takeover or a bankruptcy have no return after their last price. The plain t-values of the monthly differences, which the text describes in words, are -0.4 for the rebuilt group against the S&P 500 from 1997 to 2025, -1.9 for the fund against the S&P 500 and -0.9 for the fund against the equal-weight fund from November 2013 to 2025, and -1.1 for the alpha after the factors.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index members, the dividend history, the prices and Kenneth French's factors ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Merton H. Miller and Franco Modigliani, [Dividend Policy, Growth, and the Valuation of Shares](https://doi.org/10.1086/294442){:target="_blank"} (The Journal of Business, 1961), for why dividend policy by itself doesn't change what a company is worth. Eugene F. Fama and Kenneth R. French, [A Five-Factor Asset Pricing Model](https://doi.org/10.1016/j.jfineco.2014.10.010){:target="_blank"} (Journal of Financial Economics, 2015), for the profitability and investment factors. My own tests of the traits behind the aristocrats: [the low-volatility anomaly](/articles/low-volatility-anomaly), [equal weight against cap weight](/articles/equal-weight-vs-cap-weight) and [how shares react to a dividend cut](/articles/dividend-cut-returns).

{% include ft-charts-script.html %}
