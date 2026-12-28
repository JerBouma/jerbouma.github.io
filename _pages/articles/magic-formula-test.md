---
title: "The Magic Formula Tested: Ahead for Decades, Then Far Behind"
seo_title: "Greenblatt's Magic Formula Tested on US Data Since 1963"
date: 2036-03-18 15:00:00 +0100
last_modified_at: 2036-03-18
permalink: /articles/magic-formula-test
excerpt: "US shares that were both cheap and profitable beat the market by 4.3% a year from 1963 to 2004, but trailed it by 15% a year from 2013 to 2025. Among S&P 500 companies, Joel Greenblatt's Magic Formula picked shares that earned the same 13.2% a year as the average member."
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
  - "From 1963 to 2004, before Greenblatt's book came out, the US shares that were both in the cheapest fifth and in the most profitable fifth earned 15.1% a year, against 10.8% for the market."
  - "From 2005 to 2025 the same group earned 6.6% a year against 10.8%, all of it lost from 2013, when it earned -0.5% a year while the market earned 14.8%. Over the whole of 1963 to 2025 it still came out ahead, with 12.2% a year against 10.8%."
  - "Among S&P 500 companies from 1991 to 2025, the best fifth on the Magic Formula earned 13.2% a year, the same as the average member. The 30 best companies trailed the average in 20 of the 35 years."
cover:
  image: /assets/images/articles/magic-formula-test/cover.jpg
  alt: "Black-and-white photograph from 1940 of a man in a waistcoat at a long card sorting machine, with punched cards falling into a row of numbered bins."
  credit: "Card sorter for tabulating machine, Harris & Ewing, 1940, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Card_sorter_for_tabulating_machine_LCCN2016877177.jpg"
  position: "50% 45%"
  creator: "Harris & Ewing"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In his 2005 book The Little Book That Beats the Market, Joel Greenblatt reported that his Magic Formula earned 30.8% a year from 1988 to 2004. The S&P 500 earned 12.4% a year over the same years. The formula ranks companies on two numbers and buys the 30 with the best combined rank, for a year at a time.[^lb]

Did it keep working after the book came out? Over the long run, shares that were both cheap and profitable did beat the market, as finance theory would lead you to expect: in Kenneth French's data from 1963 to 2025 they earned 12.2% a year against 10.8%. But the lead came in long swings of a decade or more, and in the 21 years after the book the group trailed the market by about 4% a year. Among the companies in the S&P 500, the formula itself made no difference, before or after the book. I use French's US portfolios sorted on book-to-market and profitability from 1963 to 2025, and the members of the S&P 500 from 1991 to 2025. This tests a ranking of US shares over set periods, and it doesn't test whether buying cheap, good businesses pays over a lifetime of investing.

## Cheap and Profitable Shares Beat the Market Over Six Decades

The formula has two parts. The earnings yield is operating profit divided by enterprise value, the price of the shares plus the debt minus the cash, which says how much profit you buy per dollar. The return on capital is operating profit divided by the working capital and fixed assets the business needs, which says how good the business is. Greenblatt ranks every company on each, adds the two ranks and buys the lowest totals, so that the formula picks good businesses at low prices.[^lb]

French's library has no Magic Formula, but it does sort all US shares on both ideas at once: on book value against price, for cheapness, and on operating profit against book equity, for quality. The fifth of shares that is cheapest and also most profitable is the nearest long-run match, and over six decades it came out ahead of the market:

{% capture code_french %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's 25 US portfolios formed on book-to-market and operating profitability, value-weighted, monthly
portfolios = toolkit.performance.get_fama_and_french_portfolios("book_to_market_operating_profitability_25", period="monthly").loc["1963-07":"2025-12"]
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1963-07":"2025-12"]

# the cheapest and most profitable fifth against the US market: the value of $1 and the gap per year over ten years
returns = pd.DataFrame({"Cheap and profitable": portfolios["HiBM HiOP"], "US market": factors["Mkt-RF"] + factors["RF"]})
value_of_one_dollar = (1 + returns).cumprod()
per_year = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
ten_year_gap = pd.Series({year: per_year(returns.loc[f"{year - 9}-01":f"{year}-12", "Cheap and profitable"]) - per_year(returns.loc[f"{year - 9}-01":f"{year}-12", "US market"])
                          for year in range(1973, 2026)})
```
{% endcapture %}
{% include ft-chart.html id="mgf-french" src="/assets/data/article-charts.json" label="Value of one dollar in cheap and profitable US shares and in the US market from 1963 to 2025, and the gap per year over ten-year windows" code=code_french mcp="Using Kenneth French's 25 US portfolios formed on book-to-market and operating profitability, value-weighted, what was the compound return per year of the HiBM HiOP portfolio and of the US market from July 1963 to December 2025?" %}

**A dollar in the cheap and profitable group at the end of June 1963 grew to about $1,300 by the end of 2025, against about $600 in the market.** That fits what Eugene Fama and French found when they added profitability to their model: both cheapness and profitability went with higher average returns.[^ff5] A lead of 1.4% a year over 62 years is large in dollars, but month to month the group swings so much that the lead on its own could still be chance.

The ten-year gap shows how uneven that was. It was below zero in the ten-year stretches that ended in the 1970s, above zero in every stretch that ended between 1981 and 2016, and below zero again in every stretch from 2017.

## The Lead Came in Long Swings

Splitting French's data into stretches shows what a single average hides. The cheap and profitable group lost to the market for a decade, then beat it for almost four decades, then lost again for 13 years:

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

# the cheap and profitable group minus the market (or minus the average of the 25 equally weighted portfolios), per stretch
per_year = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
stretches = {"1963 to 1972": ("1963-07", "1972-12"), "1973 to 1987": ("1973-01", "1987-12"), "1988 to 2004": ("1988-01", "2004-12"),
             "2005 to 2012": ("2005-01", "2012-12"), "2013 to 2025": ("2013-01", "2025-12")}
gaps = pd.DataFrame({
    "By market value": [per_year(value_weighted.loc[a:b, "HiBM HiOP"]) - per_year(market.loc[a:b]) for a, b in stretches.values()],
    "Equally weighted": [per_year(equally_weighted.loc[a:b, "HiBM HiOP"]) - per_year(equally_weighted.loc[a:b].mean(axis=1)) for a, b in stretches.values()],
}, index=list(stretches))
```
{% endcapture %}
{% include ft-chart.html id="mgf-periods" src="/assets/data/article-charts.json" label="Return per year of cheap and profitable US shares minus the market in five stretches from 1963 to 2025" code=code_periods mcp="Using Kenneth French's 25 US portfolios formed on book-to-market and operating profitability, what was the compound return per year of the HiBM HiOP portfolio, value-weighted and equally weighted, and of the US market from July 1963 to December 1972, from January 1973 to December 1987, from January 1988 to December 2004, from January 2005 to December 2012 and from January 2013 to December 2025?" %}

**From 2013 to 2025 the cheap and profitable group earned -0.5% a year, while the market earned 14.8%.** Those were the years in which the largest technology companies led the market, and they were rarely cheap on their book value. That is my reading of the timing: the data shows when the group fell behind, not why. The decade from 1963 looks much the same: it was the era of the Nifty Fifty, the large growth companies that investors bought at almost any price until the bear market of 1973 and 1974. In between, the group beat the market by 10% to 15% a year in each stretch, including the 17 years Greenblatt tested, 1988 to 2004, when it earned 23.8% a year against 12.4%.

The book came out at the end of 2005, so the obvious check is to split there. Up to 2004 the group earned 4.3% a year more than the market, a lead that is unlikely to be chance. From 2005 to 2025 it earned 4.2% a year less, which could be chance, and all of that loss came after 2012: from 2005 to 2012, a stretch that includes the financial crisis of 2008, it still won by a wide margin. With every company weighted the same, so that small companies count as much as large ones, the swings are smaller but they come in the same order. What the data shows is a long, strong run that ended eight years after the book, not a pattern that stopped the moment it was published.

## Among S&P 500 Companies the Formula Matched the Average

French's portfolios are a stand-in. To test the formula itself, I ranked the members of the S&P 500 every 1 May on Greenblatt's two numbers from their last annual accounts, leaving out banks, insurers, utilities and real estate as he does, and held the best fifth and the 30 best companies for a year, every company with the same weight. The test runs from May 1991 to December 2025, and the S&P 500 is a much narrower group than the 3,500 companies Greenblatt chose from:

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
returns = returns.mask(lambda r: (r > 3) | (r < -0.95) | (r == 0))
close = pd.concat(closes, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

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
    for month in pd.period_range(start, min(start + 11, pd.Period("2025-12", "M")), freq="M"):
        best[month] = returns.loc[month, combined[combined <= len(combined) / 5].index].mean()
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

**A dollar in the best fifth on 1 May 1991 grew to about $74 by the end of 2025, the same as a dollar spread over every member.** Per year that is 13.2% for both. The 30 best did no better, during the book's test years or after them, and none of the differences is large enough to be more than chance.

The earliest years need one caution. The company accounts don't reach back for every member, and those that do are mostly the companies that survived, which is why the average member earned 15.6% a year from 1991 to 2005 while the S&P 500 earned 10.6%. Both the formula and the average gain from that in the same way, so the comparison between them still holds.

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
returns = returns.mask(lambda r: (r > 3) | (r < -0.95) | (r == 0))
close = pd.concat(closes, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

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
    scores = {"Both ranks": -(ranks["ey"].rank(ascending=False) + ranks["roc"].rank(ascending=False)),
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

**The cheapest fifth on earnings yield beat the dearest by 1.8% a year up to 2005 and trailed it by 2.1% a year after.** That is the same turn the cheap shares took in French's data, on a smaller scale. The return on capital did a little better, with 0.4% a year in both periods. All of these gaps could simply be chance.

Together they explain the flat result: neither half picked better shares among these companies, so adding them up didn't either. My reading is that among large companies, which every analyst follows, a high return on capital like that of Apple or Cisco is no secret and is already in the price. The data shows that the ranking didn't help, not why.

## Losing Years Came in Runs

Greenblatt himself warned that the formula can trail the market for years on end, and that this is why it can keep working: few people stick with it.[^lb] The S&P 500 test shows how long such runs can be. Here are the 30 best companies against the average member, one year at a time:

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
returns = returns.mask(lambda r: (r > 3) | (r < -0.95) | (r == 0))
close = pd.concat(closes, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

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
        average[month] = returns.loc[month, list(ranks.index)].mean()
    year_by_year[year + 1] = per_year(pd.Series(gross).loc[months]) - per_year(pd.Series(average).loc[months])
year_by_year = pd.Series(year_by_year)
gross, net, average = pd.Series(gross), pd.Series(net), pd.Series(average)
after_the_book = {"As tested": per_year(gross.loc["2005-05":]) - per_year(average.loc["2005-05":]),
                  "After 0.5% costs per trade": per_year(net.loc["2005-05":]) - per_year(average.loc["2005-05":])}
```
{% endcapture %}
{% include ft-chart.html id="mgf-years" src="/assets/data/article-charts.json" label="Return of the 30 best S&P 500 companies on the Magic Formula minus the average member in every year from 1991 to 2025, and the checks of the years after the book" code=code_years mcp="Which of Fox, NVR, Deckers Outdoor, General Mills and Cognizant ranked best on the Magic Formula in the fiscal years 2022 to 2024, with their earnings yield and return on capital?" %}

**The 30 best trailed the average member in 20 of the 35 years, and in five years in a row from May 2015 to April 2020.** Up to 2005 they trailed in half the years, after it in 13 of 21. Good years came too, such as a lead of 11.5% in the year from May 2007, as the financial crisis began. Someone who sat through five losing years in the late 2010s would have needed a lot of faith to still be holding when the formula came out 7.8% ahead in the year from May 2020.

Three other things change what the test finds, though none of them changes the verdict. Costs come first: each May about 43% of the 30 companies were replaced, and at 0.5% for every sale and purchase the gap after 2005 widened from 0.4% to 0.9% a year behind the average. The second is companies with no capital to speak of. Interpublic and Molina Healthcare, for example, owe so much in the short term, to clients, suppliers or for medical claims, that their working capital outweighs their fixed assets in some years. Their return on capital can't be calculated then, and the formula leaves them out. Ranking such companies first instead turned the gap after 2005 into a lead of 0.4% a year, which could still be chance. The third is French's group itself. The cheapest and most profitable fifth on both sorts is a small corner of the market, about 25 companies in a typical December, so a handful of large holdings decide its value-weighted return.

## What This Means for a Stock Screen

Buying good businesses at low prices did pay over six decades of US data, in line with what the value and profitability premiums would predict, and that remains the sound part of Greenblatt's idea. What the data doesn't support is a steady edge. The cheap and profitable group won in long stretches and lost in long stretches, and the 13 years to 2025 were as bad for it as the decade from 1963. Among S&P 500 companies the formula's best picks earned what the average member earned, during the book's test years and after them.

For a professional, the formula is a reasonable first screen of companies to study, with two numbers that are easy to explain to a client. It is not a strategy that beats the market on its own, and certainly not among large companies, where the information in both numbers is widely known. Anyone who uses it should judge it over a long stretch and expect runs of five losing years or more. It also needs a rule for companies that have no meaningful capital, and the costs of replacing four in ten holdings every year should be counted.

[^lb]: [Joel Greenblatt, The Little Book That Beats the Market, Wiley, 2005](https://openlibrary.org/books/OL7620738M){:target="_blank"}
[^ff5]: [Eugene F. Fama and Kenneth R. French, A Five-Factor Asset Pricing Model, Journal of Financial Economics 116(1), 2015](https://doi.org/10.1016/j.jfineco.2014.10.010){:target="_blank"}

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the 25 monthly US portfolios formed on book-to-market and operating profitability, value- and equally weighted, with the number of companies per portfolio, and the market return (Mkt-RF plus RF), July 1963 to December 2025. For the S&P 500: the members at every month-end from 1990, including companies that left the index later, their sectors, the Magic Formula's return on capital, operating income, diluted shares, total debt and cash per fiscal year, and their prices adjusted for splits and dividends, via FinancialModelingPrep, to 31 December 2025.

**How the series is built:** every June French sorts all shares on the NYSE, AMEX and NASDAQ into fifths on book equity over market value and, separately, into fifths on operating profitability (revenue minus cost of goods sold, selling, general and administrative expenses and interest, over book equity), with breakpoints from NYSE shares. The cheap and profitable group is the portfolio in the highest fifth of both. The return on capital is operating income over working capital without cash and short-term debt plus net property, plant and equipment, as the Toolkit's Magic Formula defines it. Companies whose capital is zero or negative get none.

**What I did to it:** in French's data I compounded the monthly returns into returns per year and took the group minus the market, or, equally weighted, minus the average of the 25 equally weighted portfolios. In the S&P 500, every 1 May I took the members of the end of April without financial companies, utilities and real estate, and ranked them on the earnings yield (operating income of the last fiscal year over the market value at the end of April, from the closing price and the diluted shares, plus total debt minus cash) and on the return on capital. The two ranks are added, and the best fifth, the 30 best and the worst fifth are held for twelve months, equally weighted (the last group to December 2025). Monthly returns above 300% or below -95% are left out as price errors, and so are prices that stay exactly the same at two or more month-ends in a row, which are gaps in the data, mostly before 2005.

**Limits:** all returns are before costs and taxes, except for the cost check. The statements don't reach back for every member of the S&P 500: the first ranking, of May 1991, has about 130 companies, the one of May 2005 about 210 and the one of May 2025 about 330, and the early ones are mostly companies that survived. Shares that left the index after a takeover or a bankruptcy have no return after their last price. A few earnings yields of the 1990s come from statement errors, and leaving out yields above 50% moved the gap after 2005 from -0.4% to -0.1% a year. The plain t-values of the monthly differences, which the text describes in words, are 2.6 for French's group against the market from 1988 to 2004, 1.5 from 1963 to 2025 and 0.1 from 2005 to 2025, and between -0.2 and 0.1 for the S&P 500 formula against the average member. French's portfolios measure cheapness against book value, not enterprise value, and keep banks and utilities in.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads French's files and calculates the Magic Formula from the company statements ([models docs](/projects/financetoolkit/docs/models)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Marcel Schwartz and Matthias Hanauer, [Formula Investing](https://doi.org/10.3905/jpm.2025.1.691){:target="_blank"} (Journal of Portfolio Management, 2025), which tests the Magic Formula next to other published formulas on US data from 1963 and finds some decay after 2000. Robert Novy-Marx, [The Other Side of Value: The Gross Profitability Premium](https://doi.org/10.1016/j.jfineco.2013.01.003){:target="_blank"} (Journal of Financial Economics, 2013), on why profitable and cheap shares work best together. My own tests of the two halves: [the value premium and its long drought](/articles/value-premium-drawdown) and [the gross profitability premium](/articles/gross-profitability-premium).

{% include ft-charts-script.html %}
