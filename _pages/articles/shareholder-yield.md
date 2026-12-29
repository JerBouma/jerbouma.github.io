---
title: "Shareholder Yield Tested: Buybacks Did the Work"
seo_title: "Shareholder Yield vs Dividend Yield, Tested on the S&P 500"
date: 2036-05-13 15:00:00 +0200
last_modified_at: 2036-05-13
permalink: /articles/shareholder-yield
excerpt: "From 2010 to 2025, the S&P 500 companies that handed back the most cash for their price, through dividends and buybacks together, beat the average member by about 2.5 points a year. The buybacks did the work, and most of the lead went once the test came closer to how the idea is used in practice."
description: "Shareholder yield, dividends plus net buybacks, tested on S&P 500 members from 2010 to 2025: it picked better shares than the dividend yield, but the edge was small and easy to lose."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Many large companies return more cash through buybacks than through dividends. Counting both should find the shares that hand back the most for their price, and fifteen years of the S&P 500 show how much that was worth."
key_points:
  - "From 2010 to 2025 the fifth of S&P 500 members that returned the most cash for their price earned about 15% a year, against 12.5% for the average member. The highest dividend yields alone did slightly worse than the average."
  - "Sorted on buybacks alone, the lead was the same, so the buybacks did the work. The companies that returned the least cash, often because they issued new shares, trailed the average by about 3 points a year."
  - "The edge was easy to lose. Weighting the companies by their size, or counting the debt they repaid as well, left less than 1 point a year, and the fund that follows the idea earned what an equal-weight S&P 500 fund earned."
cover:
  image: /assets/images/articles/shareholder-yield/cover.jpg
  alt: "Black and white photograph of about ten men in dark suits seated along a long table with a white cloth, coffee cups, glasses and flowers, in a room with patterned wallpaper and lace curtains."
  credit: "A general meeting of Kirjapaino Oy Kaleva, 1938, Kaleva, JOKA Press Photo Archive, Finnish Heritage Agency (Museovirasto), CC BY 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:A_general_meeting_of_Kirjapaino_Oy_Kaleva_1938_(JOKAKAL3B-3967).tif"
  position: "50% 60%"
  creator: "Kaleva, JOKA Press Photo Archive, Finnish Heritage Agency"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

A dollar put at the end of September 2010 in the fifth of S&P 500 members that returned the most cash to their shareholders for their price, and moved to the new top fifth every year, grew to about $8.40 by the end of 2025. A dollar spread over the average member grew to about $6, and one in the fifth with the highest dividend yield ended a little below that.

Did counting buybacks next to dividends pick better shares than the dividend alone? In these years it did, and the buybacks did the work. Standard theory doesn't predict that: how a company pays out its cash shouldn't change what it is worth, and a high yield mostly marks a cheap share, while cheap shares lagged in these years. Over 15 years the lead could still partly be chance. I use the members of the S&P 500 each year, including those that left the index later, with their cash flow statements, from 2010 to 2025. This tests the yield as a way to sort large US companies, not whether a buyback by one company was a good use of its cash.

## Counting Buybacks Turned a Lag Into a Lead

The shareholder yield is all the cash a company handed back to its shareholders in its last fiscal year, as a share of its market value: the dividends, plus the shares it bought back, minus the new shares it issued. Jacob Boudoukh, Roni Michaely, Matthew Richardson and Michael Roberts called this the net payout yield in 2007, and showed that it says more about future returns than the dividend yield alone.[^bmrr] Every September I split the members into five equal groups on it, from the lowest yield to the highest, and held each group for a year with every company at the same weight:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every September, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-09-30").index) for year in range(2010, 2026)}
tickers = sorted(set().union(*members.values()))

# per fiscal year: the shareholder yield (dividends plus buybacks minus shares issued, over market value) and its parts
yields, prices = {}, []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2008-01-01", end_date="2025-12-31", benchmark_ticker=None)
    years = lambda table: table.set_axis([int(str(c)[:4]) for c in table.columns], axis=1)
    sy = years(toolkit.ratios.get_shareholder_yield())
    cash_flow, market_value, dividend_yield = toolkit.get_cash_flow_statement(), years(toolkit.ratios.get_market_cap()), years(toolkit.ratios.get_dividend_yield())
    item = lambda name: years(cash_flow.xs(name, level=1)).reindex_like(sy)
    # a year is unreliable when the dividends paid are far from the dividend yield times the market value, or both buyback lines are missing
    check = (-item("Common Dividends Paid") / market_value) / dividend_yield
    unreliable = ((dividend_yield > 0.002) & ((check < 0.5) | (check > 2))) | (item("Common Stock Purchased").isna() & item("Common Stock Issued").isna())
    tables = {"Shareholder yield": sy, "Dividend yield": dividend_yield, "Buyback yield": years(toolkit.ratios.get_buyback_yield()),
              "Gross payout yield": years(toolkit.ratios.get_shareholder_yield(method="gross")), "Market value": market_value,
              "With debt paid down": sy - item("Net Debt Issued") / market_value, "Unreliable": unreliable}
    for name, table in tables.items():
        yields.setdefault(name, []).append(table)
    prices.append(toolkit.get_historical_data(period="monthly")["Adj Close"])
yields = {name: pd.concat(tables) for name, tables in yields.items()}
prices = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = prices.diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = prices.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95)).loc[:"2025-12"]

def fifths(measure, month=9, weighted=False, members=members):
    # every September (or June) the members with a reliable yield of the fiscal year before, sorted into fifths and held for twelve months
    groups, average, highest = [], [], {}
    for year in range(2010, 2026):
        formed = pd.Period(f"{year}-{month:02d}", "M")
        hold = returns.loc[formed + 1 : formed + 12]
        names = [t for t in members[year] if t in returns and t in yields["Unreliable"].index and pd.notna(returns.at[formed, t]) and pd.notna(yields["Shareholder yield"].get(year - 1, {}).get(t)) and not yields["Unreliable"].at[t, year - 1]]
        weights = yields["Market value"].loc[names, year - 1].clip(lower=0) if weighted else pd.Series(1.0, index=names)
        mean = lambda group: (hold[group] * weights[group]).sum(axis=1) / (hold[group].notna() * weights[group]).sum(axis=1)
        score = yields[measure].loc[names, year - 1].dropna()
        fifth = pd.qcut(score.rank(method="first"), 5, labels=False)
        groups.append(pd.DataFrame({f"Fifth {i + 1}": mean(list(fifth[fifth == i].index)) for i in range(5)}))
        average.append(mean(names))
        highest[year] = set(fifth[fifth == 4].index)
    return pd.concat(groups), pd.concat(average), highest

per_year = lambda r: (1 + r.dropna()).prod() ** (12 / len(r.dropna())) - 1

# the highest fifth on shareholder yield and on dividend yield, against the average member
by_shareholder_yield, average, _ = fifths("Shareholder yield")
by_dividend_yield, _, _ = fifths("Dividend yield")
groups = pd.DataFrame({"Highest fifth on shareholder yield": by_shareholder_yield["Fifth 5"], "Highest fifth on dividend yield": by_dividend_yield["Fifth 5"], "Average member": average})
value_of_one_dollar = (1 + groups).cumprod()
per_fifth = by_shareholder_yield.apply(per_year)
```
{% endcapture %}
{% include ft-chart.html id="shy-growth" src="/assets/data/article-charts.json" label="Value of one dollar in the highest fifth of S&P 500 members on shareholder yield, the highest fifth on dividend yield and the average member from 2010 to 2025, and the return per year of each fifth on shareholder yield" code=code_growth mcp="What were the shareholder yield, the dividend yield and the buyback yield of Apple, Microsoft, Exxon Mobil, Johnson & Johnson and Home Depot in every fiscal year from 2009 to 2024?" %}

**The fifth with the highest shareholder yield earned about 15% a year, against 12.5% for the average member.** The return rose almost step by step from the lowest group to the highest. Sorted on the dividend yield alone, the highest fifth trailed the average member a little.

Over fifteen years a gap of that size could still be chance, but only just, and the lead was there both before and after 2018.

## Buybacks Did the Work

A shareholder yield has two parts, the dividends and the buybacks, and each can be used to sort the companies on its own. Sorted on the buybacks alone, net of the new shares issued, the highest fifth did as well as on the two together:

{% capture code_parts %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every September, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-09-30").index) for year in range(2010, 2026)}
tickers = sorted(set().union(*members.values()))

# per fiscal year: the shareholder yield (dividends plus buybacks minus shares issued, over market value) and its parts
yields, prices = {}, []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2008-01-01", end_date="2025-12-31", benchmark_ticker=None)
    years = lambda table: table.set_axis([int(str(c)[:4]) for c in table.columns], axis=1)
    sy = years(toolkit.ratios.get_shareholder_yield())
    cash_flow, market_value, dividend_yield = toolkit.get_cash_flow_statement(), years(toolkit.ratios.get_market_cap()), years(toolkit.ratios.get_dividend_yield())
    item = lambda name: years(cash_flow.xs(name, level=1)).reindex_like(sy)
    # a year is unreliable when the dividends paid are far from the dividend yield times the market value, or both buyback lines are missing
    check = (-item("Common Dividends Paid") / market_value) / dividend_yield
    unreliable = ((dividend_yield > 0.002) & ((check < 0.5) | (check > 2))) | (item("Common Stock Purchased").isna() & item("Common Stock Issued").isna())
    tables = {"Shareholder yield": sy, "Dividend yield": dividend_yield, "Buyback yield": years(toolkit.ratios.get_buyback_yield()),
              "Gross payout yield": years(toolkit.ratios.get_shareholder_yield(method="gross")), "Market value": market_value,
              "With debt paid down": sy - item("Net Debt Issued") / market_value, "Unreliable": unreliable}
    for name, table in tables.items():
        yields.setdefault(name, []).append(table)
    prices.append(toolkit.get_historical_data(period="monthly")["Adj Close"])
yields = {name: pd.concat(tables) for name, tables in yields.items()}
prices = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = prices.diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = prices.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95)).loc[:"2025-12"]

def fifths(measure, month=9, weighted=False, members=members):
    # every September (or June) the members with a reliable yield of the fiscal year before, sorted into fifths and held for twelve months
    groups, average, highest = [], [], {}
    for year in range(2010, 2026):
        formed = pd.Period(f"{year}-{month:02d}", "M")
        hold = returns.loc[formed + 1 : formed + 12]
        names = [t for t in members[year] if t in returns and t in yields["Unreliable"].index and pd.notna(returns.at[formed, t]) and pd.notna(yields["Shareholder yield"].get(year - 1, {}).get(t)) and not yields["Unreliable"].at[t, year - 1]]
        weights = yields["Market value"].loc[names, year - 1].clip(lower=0) if weighted else pd.Series(1.0, index=names)
        mean = lambda group: (hold[group] * weights[group]).sum(axis=1) / (hold[group].notna() * weights[group]).sum(axis=1)
        score = yields[measure].loc[names, year - 1].dropna()
        fifth = pd.qcut(score.rank(method="first"), 5, labels=False)
        groups.append(pd.DataFrame({f"Fifth {i + 1}": mean(list(fifth[fifth == i].index)) for i in range(5)}))
        average.append(mean(names))
        highest[year] = set(fifth[fifth == 4].index)
    return pd.concat(groups), pd.concat(average), highest

per_year = lambda r: (1 + r.dropna()).prod() ** (12 / len(r.dropna())) - 1

# the highest and the lowest fifth on each measure of the payout, minus the average member
gaps = {}
for measure in ["Dividend yield", "Buyback yield", "Shareholder yield", "Gross payout yield"]:
    groups, average, _ = fifths(measure)
    gaps[measure] = {"Highest fifth": per_year(groups["Fifth 5"]) - per_year(average), "Lowest fifth": per_year(groups["Fifth 1"]) - per_year(average)}
gaps = pd.DataFrame(gaps).T
```
{% endcapture %}
{% include ft-chart.html id="shy-parts" src="/assets/data/article-charts.json" label="Return per year of the highest and lowest fifth of S&P 500 members minus the average member, sorted on the dividend yield, the buyback yield, the shareholder yield and the gross payout yield, 2010 to 2025" code=code_parts mcp="What were the buyback yield and the gross payout yield of Apple, AutoZone, Oracle, Pfizer and Tesla in every fiscal year from 2009 to 2024?" %}

**Buybacks alone gave the same lead of about 2.5 points a year, and the dividend added nothing to it.** At the other end are the companies that returned the least cash. In a typical year about half of them paid no dividend, and about half issued more shares than they bought back, for example to pay their staff in shares or to fund growth. That group trailed the average member by about 3 points a year.

Standard theory doesn't say buybacks should beat dividends. Merton Miller and Franco Modigliani showed in 1961 that, without taxes and costs, how a company pays out its cash doesn't change what it is worth: a buyback at a fair price is no more a gift than a dividend.[^mm] What a yield of either kind measures is how much cash a shareholder gets for the price paid, so a high one marks a share the market prices low. A screen on the dividend alone misses the cheap companies that pay through buybacks, and that is the case for counting both. How the two kinds of payout grew over the decades is the subject of my article on [the history of the buyback yield](/articles/buyback-yield-history).

## Cheap Shares Don't Explain the Lead

If a high yield simply marks a cheap share, its lead should be what cheap shares earned anyway. A factor model checks that. It splits a return into the part that follows the market and the parts that follow well-known traits, such as being small, cheap, profitable, careful with investment or a recent winner, the factors of Eugene Fama and Kenneth French.[^ff5] I ran it on the lead of the highest fifth over the average member:

{% capture code_factors %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every September, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-09-30").index) for year in range(2010, 2026)}
tickers = sorted(set().union(*members.values()))

# per fiscal year: the shareholder yield (dividends plus buybacks minus shares issued, over market value) and its parts
yields, prices = {}, []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2008-01-01", end_date="2025-12-31", benchmark_ticker=None)
    years = lambda table: table.set_axis([int(str(c)[:4]) for c in table.columns], axis=1)
    sy = years(toolkit.ratios.get_shareholder_yield())
    cash_flow, market_value, dividend_yield = toolkit.get_cash_flow_statement(), years(toolkit.ratios.get_market_cap()), years(toolkit.ratios.get_dividend_yield())
    item = lambda name: years(cash_flow.xs(name, level=1)).reindex_like(sy)
    # a year is unreliable when the dividends paid are far from the dividend yield times the market value, or both buyback lines are missing
    check = (-item("Common Dividends Paid") / market_value) / dividend_yield
    unreliable = ((dividend_yield > 0.002) & ((check < 0.5) | (check > 2))) | (item("Common Stock Purchased").isna() & item("Common Stock Issued").isna())
    tables = {"Shareholder yield": sy, "Dividend yield": dividend_yield, "Buyback yield": years(toolkit.ratios.get_buyback_yield()),
              "Gross payout yield": years(toolkit.ratios.get_shareholder_yield(method="gross")), "Market value": market_value,
              "With debt paid down": sy - item("Net Debt Issued") / market_value, "Unreliable": unreliable}
    for name, table in tables.items():
        yields.setdefault(name, []).append(table)
    prices.append(toolkit.get_historical_data(period="monthly")["Adj Close"])
yields = {name: pd.concat(tables) for name, tables in yields.items()}
prices = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = prices.diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = prices.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95)).loc[:"2025-12"]

def fifths(measure, month=9, weighted=False, members=members):
    # every September (or June) the members with a reliable yield of the fiscal year before, sorted into fifths and held for twelve months
    groups, average, highest = [], [], {}
    for year in range(2010, 2026):
        formed = pd.Period(f"{year}-{month:02d}", "M")
        hold = returns.loc[formed + 1 : formed + 12]
        names = [t for t in members[year] if t in returns and t in yields["Unreliable"].index and pd.notna(returns.at[formed, t]) and pd.notna(yields["Shareholder yield"].get(year - 1, {}).get(t)) and not yields["Unreliable"].at[t, year - 1]]
        weights = yields["Market value"].loc[names, year - 1].clip(lower=0) if weighted else pd.Series(1.0, index=names)
        mean = lambda group: (hold[group] * weights[group]).sum(axis=1) / (hold[group].notna() * weights[group]).sum(axis=1)
        score = yields[measure].loc[names, year - 1].dropna()
        fifth = pd.qcut(score.rank(method="first"), 5, labels=False)
        groups.append(pd.DataFrame({f"Fifth {i + 1}": mean(list(fifth[fifth == i].index)) for i in range(5)}))
        average.append(mean(names))
        highest[year] = set(fifth[fifth == 4].index)
    return pd.concat(groups), pd.concat(average), highest

per_year = lambda r: (1 + r.dropna()).prod() ** (12 / len(r.dropna())) - 1
import statsmodels.api as sm

# the highest fifth on shareholder yield minus the average member, against the US research factors of Kenneth French
groups, average, _ = fifths("Shareholder yield")
difference = (groups["Fifth 5"] - average).loc["2010-10":"2025-12"]
factors = toolkit.performance.get_factor_returns(period="monthly").loc["2010-10":"2025-12"]
model = sm.OLS(difference, sm.add_constant(factors[["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"]])).fit()
exposures = pd.DataFrame({"Coefficient": model.params, "Low": model.conf_int()[0], "High": model.conf_int()[1], "p-value": model.pvalues})
alpha_per_year = model.params["const"] * 12
```
{% endcapture %}
{% include ft-chart.html id="shy-factors" src="/assets/data/article-charts.json" label="Exposure of the highest fifth of S&P 500 members on shareholder yield, minus the average member, to the market, size, value, profitability, investment and momentum factors from 2010 to 2025" code=code_factors mcp="What were the monthly returns of the Fama-French five factors and momentum from October 2010 to December 2025, and what was the compound return per year of the HML value factor over that period?" %}

**The highest fifth leaned clearly towards cheap shares, and in these years that cost it.** Cheap shares as a group trailed expensive ones from 2010 to 2025, so the lean worked against the high yielders. What is left of their lead once the factors are counted is close to 3% a year, a little more than the lead itself. That is more than chance would usually give, but I tried several versions of the test, and that makes me careful with it.

The clearest result is at the bottom. The companies that returned the least cash trailed by about 3.5 points a year after the factors, a gap too large to be chance.

## Weighting by Size and Counting Debt Took Most of the Lead Away

Three choices decide how much of the lead a real portfolio would keep. The first is how the companies are weighted. With each one weighted by its market value, the largest companies carry the result, and some of them, such as Amazon and Alphabet and later Nvidia and Tesla, paid out little and sat in the lowest groups while their shares did very well:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every September, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-09-30").index) for year in range(2010, 2026)}
tickers = sorted(set().union(*members.values()))

# per fiscal year: the shareholder yield (dividends plus buybacks minus shares issued, over market value) and its parts
yields, prices = {}, []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2008-01-01", end_date="2025-12-31", benchmark_ticker=None)
    years = lambda table: table.set_axis([int(str(c)[:4]) for c in table.columns], axis=1)
    sy = years(toolkit.ratios.get_shareholder_yield())
    cash_flow, market_value, dividend_yield = toolkit.get_cash_flow_statement(), years(toolkit.ratios.get_market_cap()), years(toolkit.ratios.get_dividend_yield())
    item = lambda name: years(cash_flow.xs(name, level=1)).reindex_like(sy)
    # a year is unreliable when the dividends paid are far from the dividend yield times the market value, or both buyback lines are missing
    check = (-item("Common Dividends Paid") / market_value) / dividend_yield
    unreliable = ((dividend_yield > 0.002) & ((check < 0.5) | (check > 2))) | (item("Common Stock Purchased").isna() & item("Common Stock Issued").isna())
    tables = {"Shareholder yield": sy, "Dividend yield": dividend_yield, "Buyback yield": years(toolkit.ratios.get_buyback_yield()),
              "Gross payout yield": years(toolkit.ratios.get_shareholder_yield(method="gross")), "Market value": market_value,
              "With debt paid down": sy - item("Net Debt Issued") / market_value, "Unreliable": unreliable}
    for name, table in tables.items():
        yields.setdefault(name, []).append(table)
    prices.append(toolkit.get_historical_data(period="monthly")["Adj Close"])
yields = {name: pd.concat(tables) for name, tables in yields.items()}
prices = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = prices.diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = prices.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95)).loc[:"2025-12"]

def fifths(measure, month=9, weighted=False, members=members):
    # every September (or June) the members with a reliable yield of the fiscal year before, sorted into fifths and held for twelve months
    groups, average, highest = [], [], {}
    for year in range(2010, 2026):
        formed = pd.Period(f"{year}-{month:02d}", "M")
        hold = returns.loc[formed + 1 : formed + 12]
        names = [t for t in members[year] if t in returns and t in yields["Unreliable"].index and pd.notna(returns.at[formed, t]) and pd.notna(yields["Shareholder yield"].get(year - 1, {}).get(t)) and not yields["Unreliable"].at[t, year - 1]]
        weights = yields["Market value"].loc[names, year - 1].clip(lower=0) if weighted else pd.Series(1.0, index=names)
        mean = lambda group: (hold[group] * weights[group]).sum(axis=1) / (hold[group].notna() * weights[group]).sum(axis=1)
        score = yields[measure].loc[names, year - 1].dropna()
        fifth = pd.qcut(score.rank(method="first"), 5, labels=False)
        groups.append(pd.DataFrame({f"Fifth {i + 1}": mean(list(fifth[fifth == i].index)) for i in range(5)}))
        average.append(mean(names))
        highest[year] = set(fifth[fifth == 4].index)
    return pd.concat(groups), pd.concat(average), highest

per_year = lambda r: (1 + r.dropna()).prod() ** (12 / len(r.dropna())) - 1

# the lead of the highest fifth on shareholder yield over the average member, in other versions of the test
lead = lambda groups, average, start="2010-10", end="2025-12": per_year(groups["Fifth 5"].loc[start:end]) - per_year(average.loc[start:end])
groups, average, highest = fifths("Shareholder yield")
turnover = pd.Series({year: len(highest[year] - highest[year - 1]) / len(highest[year]) for year in range(2011, 2026)}).mean()
june_members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-06-30").index) for year in range(2010, 2026)}
checks = {
    "As tested": lead(groups, average),
    "First half, 2010 to 2018": lead(groups, average, "2010-10", "2018-09"),
    "Second half, 2018 to 2025": lead(groups, average, "2018-10", "2025-12"),
    "Sorted in June": lead(*fifths("Shareholder yield", month=6, members=june_members)[:2], start="2010-07"),
    "After 0.5% costs per trade": lead(groups, average) - 2 * 0.005 * turnover,
    "Weighted by market value": lead(*fifths("Shareholder yield", weighted=True)[:2]),
    "Debt paid down counted too": lead(*fifths("With debt paid down")[:2]),
}

# the Cambria Shareholder Yield ETF against the equal-weight S&P 500 fund and the S&P 500 total return index
funds = Toolkit(["SYLD", "RSP", "^SP500TR"], api_key=API_KEY, start_date="2013-05-01", end_date="2025-12-31", benchmark_ticker=None)
fund_returns = funds.get_historical_data(period="monthly")["Return"].loc["2013-06":"2025-12"]
value_of_one_dollar = (1 + fund_returns).cumprod()
```
{% endcapture %}
{% include ft-chart.html id="shy-checks" src="/assets/data/article-charts.json" label="Return per year of the highest fifth of S&P 500 members on shareholder yield minus the average member in seven versions of the test, and the value of one dollar in the Cambria Shareholder Yield ETF, the equal-weight S&P 500 fund and the S&P 500 from 2013 to 2025" code=code_checks mcp="What was the compound annual growth rate of SYLD, RSP and the S&P 500 total return index (^SP500TR) from 31 May 2013 to 31 December 2025?" %}

**Weighted by market value, the lead fell below 1 point a year, a gap that could simply be chance.** The second choice is the debt. Mebane Faber, who wrote a book on shareholder yield in 2013, also counts the debt a company repaid, so a company that borrows to buy back its shares scores lower. Counted that way, with equal weights again, the lead also fell below 1 point a year.

The third is the cost of trading. About half of the highest fifth changed every year, and at 0.5% for every sale and purchase that took about half a point off the lead. Sorting in June instead of September also gave a smaller lead, so the exact result depends on the calendar of the test.

The fund that runs the idea counts the debt and pays real costs. The Cambria Shareholder Yield ETF, which Faber's firm started in May 2013, holds about 100 companies with equal weights and charges 0.59% a year.[^syld] From then to the end of 2025 it earned about 11.4% a year, the same as an equal-weight S&P 500 fund and less than the S&P 500 itself. Over those years my own highest fifth, with the debt counted, earned only a little more on paper, about the size of the fund's fee.

The high yielders also didn't hold up better in every fall. In the pandemic crash of early 2020 they lost about 35%, against about 27% for the average member. Almost three in ten of them were banks and other financial companies, about twice their share of the index, and banks were hit hardest. That is my reading, as the data shows how far the group fell and not why. In 2022, when rising rates hit expensive growth shares, they lost far less than the average.

## What This Means for a Value Screen

From 2010 to 2025, ranking large US companies on all the cash they handed back found better shares than ranking them on dividends alone, and the buybacks did the work. Cheap shares don't explain that lead, so it could partly be chance. The clearest result was at the bottom, where the companies that returned the least cash, many of them issuing new shares, trailed the most.

For a professional, the shareholder yield is a better value measure than the dividend yield for US companies and a sensible first screen, but its edge was small and easy to lose. It needed equal weights and leaving the debt out, it shrank after costs, and the fund that runs the idea earned what an equal-weight index earned. Judge a shareholder yield strategy against an equal-weight index and a value benchmark, not against the S&P 500 alone, and look at how the buybacks are funded before reading a high yield as a strength.

[^bmrr]: [Jacob Boudoukh, Roni Michaely, Matthew Richardson and Michael R. Roberts, On the Importance of Measuring Payout Yield: Implications for Empirical Asset Pricing, Journal of Finance 62(2), 2007](https://doi.org/10.1111/j.1540-6261.2007.01226.x){:target="_blank"}
[^mm]: [Merton H. Miller and Franco Modigliani, Dividend Policy, Growth, and the Valuation of Shares, Journal of Business 34(4), 1961](https://doi.org/10.1086/294442){:target="_blank"}
[^ff5]: [Eugene F. Fama and Kenneth R. French, A Five-Factor Asset Pricing Model, Journal of Financial Economics 116(1), 2015](https://doi.org/10.1016/j.jfineco.2014.10.010){:target="_blank"}
[^syld]: [Cambria Investment Management, Cambria Shareholder Yield ETF (SYLD), fund page](https://www.cambriafunds.com/syld){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at every month-end, including the companies that left the index later, their cash flow statements, dividends and market values per fiscal year, and their daily prices adjusted for splits and dividends, via FinancialModelingPrep, to 31 December 2025. The monthly returns of the Cambria Shareholder Yield ETF (SYLD) from its start in May 2013, of the Invesco S&P 500 Equal Weight ETF (RSP) and of the S&P 500 total return index, via the same source. The US research factors (the five Fama-French factors, momentum and the T-bill rate) from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, October 2010 to December 2025.

**How the series is built:** the shareholder yield of a fiscal year is the dividend yield (dividends per share over the share price at the end of the year) plus the buyback yield (the shares bought back minus the shares issued in the cash flow statement, over the price times the diluted share count). The gross payout yield leaves the shares issued out, and the version with debt adds the debt repaid minus the debt raised, over the market value. Fiscal years are labelled by the calendar year that holds most of them, so the year before a September sort ended in May at the latest and was reported by then.

**What I did to it:** at the end of every September from 2010, the members of that month with a yield and a price are sorted into fifths on the yield of their fiscal year before and held with equal weights from October to September, the last one to December 2025. Returns are compounded into returns per year. I left out a company's year when the dividends in its cash flow statement were less than half or more than twice its dividend yield times its market value, a sign of a wrong share count, or when both buyback lines were missing: about 3.5% of the years from 2009 to 2024. Monthly returns above 300% or below -95% are left out as price errors, and so are prices that stay exactly the same at two or more month-ends in a row, with the month after. The factor regression sets the monthly difference between the highest fifth and the average member against the six factors.

**Limits:** all returns of the sorted groups are before costs and taxes, and the fund's after its fee. The test covers 15 years, because before 2010 the data reaches back mostly for the members that survived: from 1991 to 2003 the average of the members with data earned about 15% a year, against about 8% for the S&P 500, and that bias would flatter any sort. The test holds 369 of the 500 members in 2010 and 496 of 504 in 2025. The t-values behind the verdicts on chance are 2.0 for the highest fifth minus the average member, 1.9 for the highest fifth minus the highest dividend yields, -1.9 for the lowest fifth minus the average member, and 2.5 and -3.3 for what is left of the highest and the lowest fifth after the factors.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which calculates the shareholder yield and its parts ([ratios docs](/projects/financetoolkit/docs/ratios)) and reads the index members, the prices and Kenneth French's factors. The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jacob Boudoukh, Roni Michaely, Matthew Richardson and Michael R. Roberts, [On the Importance of Measuring Payout Yield](https://doi.org/10.1111/j.1540-6261.2007.01226.x){:target="_blank"} (Journal of Finance, 2007), for the net payout yield and what it says about future returns. Eugene F. Fama and Kenneth R. French, [A Five-Factor Asset Pricing Model](https://doi.org/10.1016/j.jfineco.2014.10.010){:target="_blank"} (Journal of Financial Economics, 2015), where the investment factor is defined. My own tests of the neighbouring ideas: [high dividend yield stocks](/articles/high-dividend-yield-stocks), [the Dividend Aristocrats](/articles/dividend-aristocrats-performance) and [price to book](/articles/price-to-book-returns).

{% include ft-charts-script.html %}
