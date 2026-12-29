---
title: "Revenue Growth Persistence Tested: Fast Growers Slowed Down"
seo_title: "Does Revenue Growth Persist? S&P 500 Companies, 2000-2024"
date: 2036-09-30 15:00:00 +0200
last_modified_at: 2036-09-30
permalink: /articles/revenue-growth-persistence
excerpt: "The fifth of S&P 500 companies with the fastest revenue growth grew about 20% a year over five years and about 7.5% a year over the next five, against about 4% for the middle of the ranking. Sales growth lasted more often than chance, profit growth less so."
description: "Does revenue growth persist? S&P 500 companies from 2000 to 2024 tested against chance: sales growth lasted longer than luck allows, profit growth less."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "A forecast of fast growth for many years is the most expensive assumption in a valuation. In 2003 three economists checked how often companies delivered it. The accounts of S&P 500 companies put the same test to a later period."
key_points:
  - "The fifth of S&P 500 companies outside finance with the fastest revenue growth over five years grew about 20% a year, and about 7.5% a year over the next five, against about 4% for the middle fifth."
  - "About one in ten companies grew revenue faster than the median company five years in a row, about three times what chance gives. For net income it was about 6%, about twice what chance gives."
  - "Runs of fast revenue growth were about twice as common among companies that made a large acquisition, and without one the share was still about twice what chance gives."
cover:
  image: /assets/images/articles/revenue-growth-persistence/cover.jpg
  alt: "Oil painting of a brown hare leaping across a sandy path in a wooded landscape at sunset, while a small tortoise is already further along the path on the slope ahead."
  credit: "Fable of the hare and the tortoise, Frans Snyders, before 1657, Museo del Prado, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Frans_Snyders_-_Fable_of_the_hare_and_the_tortoise.jpg"
  position: "50% 55%"
  creator: "Frans Snyders"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

The fifth of S&P 500 companies outside finance whose revenue had grown fastest over five years grew it by about 20% a year. Over the next five years the same companies grew their revenue by about 7.5% a year, while the companies in the middle of the ranking went from about 6% to about 4%.

Does fast revenue growth last? A little, but far less than a forecast of high growth for many years assumes. The fast growers stayed ahead of the rest, but lost most of their lead within five years. About one in ten companies grew revenue faster than the median company five years in a row, which is about three times what luck alone would give. Profit growth lasted less often, at about twice what luck gives. That matters for every valuation built on a growth rate, because the value of a fast grower rests on how long its growth holds up. I follow the members of the S&P 500 outside finance from every year between 2000 and 2014 through their accounts to 2024. The test looks at the growth of the companies only and says nothing about the returns on their shares.

## Sales Growth Lasted More Often Than Luck

In 2003 Louis Chan, Jason Karceski and Josef Lakonishok published The Level and Persistence of Growth Rates in the Journal of Finance. They followed all listed US companies from 1951 to 1998 and asked a simple question: how many companies grow faster than the typical company year after year? If one year of fast growth said nothing about the next, half of the companies would beat the median in a year, a quarter two years in a row, and about 3% five years in a row, like a coin that lands on heads five times. They found that sales growth lasted more often than that, and growth in profits hardly did. In their words, there is "no persistence in long-term earnings growth beyond chance".[^ckl]

I run the same test on the members of the S&P 500. For every year from 2000 to 2014 I take the members of that year and count how many grew revenue faster than the median member in each of the years after. The share falls with every year, but more slowly than a coin would allow:

{% capture code_runs %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(2000, 2025)}
tickers = sorted(set().union(*members.values()))

# revenue, operating income and net income of every fiscal year, and the sector of every company
statements, profiles = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1990-01-01", end_date="2025-12-31", benchmark_ticker=None)
    statements.append(toolkit.get_income_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
income = pd.concat(statements)
revenue, operating_income, net_income = (fiscal_years(income.xs(item, level=1)) for item in ["Revenue", "Operating Income", "Net Income"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

# growth against the fiscal year before; a year after a loss ranks lowest, so it counts in the median and as a year below it
growth = lambda level: (level / level.shift(1, axis=1) - 1).where(level.shift(1, axis=1) > 0, -float("inf")).where(level.notna() & level.shift(1, axis=1).notna())
revenue_growth = growth(revenue)

# banks, insurers and real estate companies are left out
sector = profile.loc["Sector"]
left_out = set(sector[sector.isin(["Financial Services", "Real Estate"])].index) | set(LEFT_OUT)
counted = lambda year: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t]) and t in revenue.index]
# for every start from 2000 to 2014: the share of members with growth above the median of the group in each of the next k years,
# counted over the members with growth in all k years, averaged over the 15 starts
def runs(table, starts=range(2000, 2015), by_sector=False):
    shares = {}
    for start in starts:
        group = counted(start)
        above = {}
        for k in range(1, 11):
            column = table.loc[group, start + k]
            median = column.groupby(sector.reindex(group)).transform("median") if by_sector else column.median()
            above[k] = column > median
        above = pd.DataFrame(above)
        for k in range(1, 11):
            years_k = [start + j for j in range(1, k + 1)]
            present = revenue_growth.loc[group, years_k].notna().all(axis=1) & table.loc[group, years_k].notna().all(axis=1)
            shares[(start, k)] = above.loc[present].iloc[:, :k].all(axis=1).mean()
    return pd.Series(shares).unstack().mean()
in_a_row = pd.DataFrame({"Revenue": runs(revenue_growth), "Chance": [0.5**k for k in range(1, 11)]}, index=range(1, 11))

# the checks: against the median of the company's own sector, and by period of the starts
checks = {"Against the sector median": runs(revenue_growth, by_sector=True)[5],
          "Starts 2000 to 2007": runs(revenue_growth, starts=range(2000, 2008))[5],
          "Starts 2008 to 2014": runs(revenue_growth, starts=range(2008, 2015))[5]}
```
{% endcapture %}
{% include ft-chart.html id="rgp-runs" src="/assets/data/article-charts.json" label="Share of S&P 500 members outside finance with revenue growth above the median in each of one to ten years in a row, against chance, starts 2000 to 2014" code=code_runs mcp="What was the revenue growth of Amazon, Microsoft, Coca-Cola, Exxon Mobil and Intel in every fiscal year from 2000 to 2024?" %}

**About one in ten companies grew revenue faster than the median five years in a row, about three times what chance gives.** That leaves nine in ten that didn't, so a run of fast growth was the exception, even if it was more common than luck.

Being in a fast-growing industry explains little of it. Measured against the median of the company's own sector instead of all members, the share of five-year runs is about the same, so the persistence sits with the companies themselves.

## Profit Growth Lasted Less Often Than Sales

Revenue is the top of the income statement, and a valuation depends on what is left further down, after costs, interest and taxes. For the same companies and years, runs of fast growth were rarer there:

{% capture code_profits %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(2000, 2025)}
tickers = sorted(set().union(*members.values()))

# revenue, operating income and net income of every fiscal year, and the sector of every company
statements, profiles = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1990-01-01", end_date="2025-12-31", benchmark_ticker=None)
    statements.append(toolkit.get_income_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
income = pd.concat(statements)
revenue, operating_income, net_income = (fiscal_years(income.xs(item, level=1)) for item in ["Revenue", "Operating Income", "Net Income"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

# growth against the fiscal year before; a year after a loss ranks lowest, so it counts in the median and as a year below it
growth = lambda level: (level / level.shift(1, axis=1) - 1).where(level.shift(1, axis=1) > 0, -float("inf")).where(level.notna() & level.shift(1, axis=1).notna())
revenue_growth = growth(revenue)

# banks, insurers and real estate companies are left out
sector = profile.loc["Sector"]
left_out = set(sector[sector.isin(["Financial Services", "Real Estate"])].index) | set(LEFT_OUT)
counted = lambda year: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t]) and t in revenue.index]
# for every start from 2000 to 2014: the share of members with growth above the median of the group in each of the next k years,
# counted over the members with growth in all k years, averaged over the 15 starts
def runs(table, starts=range(2000, 2015), by_sector=False):
    shares = {}
    for start in starts:
        group = counted(start)
        above = {}
        for k in range(1, 11):
            column = table.loc[group, start + k]
            median = column.groupby(sector.reindex(group)).transform("median") if by_sector else column.median()
            above[k] = column > median
        above = pd.DataFrame(above)
        for k in range(1, 11):
            years_k = [start + j for j in range(1, k + 1)]
            present = revenue_growth.loc[group, years_k].notna().all(axis=1) & table.loc[group, years_k].notna().all(axis=1)
            shares[(start, k)] = above.loc[present].iloc[:, :k].all(axis=1).mean()
    return pd.Series(shares).unstack().mean()
# a year after a loss ranks lowest, so it counts in the median of that year and as a year below it
profit_runs = pd.DataFrame({"Operating income": runs(growth(operating_income.reindex_like(revenue))),
                            "Net income": runs(growth(net_income.reindex_like(revenue))),
                            "Chance": [0.5**k for k in range(1, 11)]}, index=range(1, 11))
```
{% endcapture %}
{% include ft-chart.html id="rgp-profits" src="/assets/data/article-charts.json" label="Share of S&P 500 members outside finance with operating income and net income growth above the median in each of one to ten years in a row, against chance, starts 2000 to 2014" code=code_profits mcp="What was the growth of revenue, operating income and net income of Apple, Johnson & Johnson, Caterpillar, Home Depot and Pfizer in every fiscal year from 2000 to 2024?" %}

**About 6% of companies grew net income faster than the median five years in a row, about twice what chance gives.** Operating income gave about the same, and both were above chance in every one of the 15 start years, so this is unlikely to be luck. A company can keep its sales growing by cutting prices or buying other companies. Its profits also depend on margins, which rise and fall, and on one-off costs, and a single year after a loss ends a run.

That is more than Chan, Karceski and Lakonishok found, since in their data net income beat the median five years in a row about as often as a coin would allow. My reading is that the sample explains part of the difference. These are large companies whose accounts lasted, and growth here is measured in total profit, which also rises when a company buys another with new shares. They measured growth per share. The data can't settle which of the two matters more.

## The Fastest Growers Lost Most of Their Lead

Runs above the median are a strict test, since one slower year breaks them. A gentler one is to rank the companies on their growth over five years and see what they grew over the next five. Every year from 2005 to 2019 I put the members into five groups, from the slowest growers to the fastest. The fastest kept their place at the top, at a far lower pace:

{% capture code_fifths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(2000, 2025)}
tickers = sorted(set().union(*members.values()))

# revenue, operating income and net income of every fiscal year, and the sector of every company
statements, profiles = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1990-01-01", end_date="2025-12-31", benchmark_ticker=None)
    statements.append(toolkit.get_income_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
income = pd.concat(statements)
revenue, operating_income, net_income = (fiscal_years(income.xs(item, level=1)) for item in ["Revenue", "Operating Income", "Net Income"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

# growth against the fiscal year before; a year after a loss ranks lowest, so it counts in the median and as a year below it
growth = lambda level: (level / level.shift(1, axis=1) - 1).where(level.shift(1, axis=1) > 0, -float("inf")).where(level.notna() & level.shift(1, axis=1).notna())
revenue_growth = growth(revenue)

# banks, insurers and real estate companies are left out
sector = profile.loc["Sector"]
left_out = set(sector[sector.isin(["Financial Services", "Real Estate"])].index) | set(LEFT_OUT)
counted = lambda year: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t]) and t in revenue.index]
# at every start from 2005 to 2019: fifths on growth a year over the five fiscal years before, and the median growth of each fifth over the five years after
rows = {}
for start in range(2005, 2020):
    group = [t for t in counted(start) if revenue.at[t, start - 5] > 0 and revenue.at[t, start] > 0]
    before = (revenue.loc[group, start] / revenue.loc[group, start - 5]) ** (1 / 5) - 1
    after = ((revenue.loc[group, start + 5] / revenue.loc[group, start]) ** (1 / 5) - 1).where(revenue.loc[group, start + 5] > 0)
    fifth = pd.qcut(before.rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    for q in range(1, 6):
        rows[(start, q)] = {"Five years before": before[fifth == q].median(), "Five years after": after[fifth == q].median()}
before_and_after = pd.DataFrame(rows).T.groupby(level=1).mean()

# the share of members whose revenue grew faster than each rate a year over the ten years after each start from 2000 to 2014
ten_years = {}
for start in range(2000, 2015):
    group = [t for t in counted(start) if revenue.at[t, start] > 0 and revenue.at[t, start + 10] > 0]
    rate = (revenue.loc[group, start + 10] / revenue.loc[group, start]) ** (1 / 10) - 1
    ten_years[start] = {f"Above {threshold:.0%}": (rate > threshold).mean() for threshold in (0.05, 0.10, 0.15, 0.20)}
ten_years = pd.DataFrame(ten_years).T.mean()
```
{% endcapture %}
{% include ft-chart.html id="rgp-fifths" src="/assets/data/article-charts.json" label="Median revenue growth a year over the five years before and after, by fifth of growth over the five years before, and the share of members whose revenue grew faster than each rate over ten years, S&P 500 members outside finance" code=code_fifths mcp="What was the compound annual revenue growth over five years of Nvidia, Netflix, Salesforce, General Electric and IBM in every fiscal year from 2005 to 2024?" %}

**The fastest fifth grew about 20% a year over five years, and about 7.5% a year over the next five.** The order of the groups held: the fast growers kept growing faster than the middle fifth, which went from about 6% to about 4%. But about three quarters of their lead was gone, and the slowest fifth, whose revenue had fallen, grew about 2% a year in the five years after.

Over ten years, fast growth was rarer still. The median member grew its revenue by about 4% a year, before inflation. About one in seven grew it faster than 10% a year, and only about one in 30 faster than 20% a year, which is what a forecast of a company doubling its revenue every four years asks for.

## Where It Misleads: Runs Were Twice as Common Among Buyers

A company can grow its revenue by buying another company, and a buyer that keeps buying can keep its revenue growing for years. One trace of that is goodwill, what a buyer pays above the book value of what it buys. I count a year as a large acquisition when goodwill rose by more than a twentieth of the company's total assets. For the starts from 2004 on, runs were far more common among the companies that bought others:

{% capture code_deals %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(2000, 2025)}
tickers = sorted(set().union(*members.values()))

# revenue, operating income and net income of every fiscal year, and the sector of every company
statements, profiles = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1990-01-01", end_date="2025-12-31", benchmark_ticker=None)
    statements.append(toolkit.get_income_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
income = pd.concat(statements)
revenue, operating_income, net_income = (fiscal_years(income.xs(item, level=1)) for item in ["Revenue", "Operating Income", "Net Income"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

# growth against the fiscal year before; a year after a loss ranks lowest, so it counts in the median and as a year below it
growth = lambda level: (level / level.shift(1, axis=1) - 1).where(level.shift(1, axis=1) > 0, -float("inf")).where(level.notna() & level.shift(1, axis=1).notna())
revenue_growth = growth(revenue)

# banks, insurers and real estate companies are left out
sector = profile.loc["Sector"]
left_out = set(sector[sector.isin(["Financial Services", "Real Estate"])].index) | set(LEFT_OUT)
counted = lambda year: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t]) and t in revenue.index]
# goodwill and total assets of every fiscal year
balance_sheets = []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker=None)
    balance_sheets.append(toolkit.get_balance_sheet_statement())
balance_sheet = pd.concat(balance_sheets)
goodwill, assets = (fiscal_years(balance_sheet.xs(item, level=1)).reindex(index=revenue.index, columns=revenue.columns) for item in ["Goodwill", "Total Assets"])

# a large acquisition: goodwill up by more than 5% of the total assets of the year before; a jump from zero is left unknown,
# because the data often holds a zero for years in which the company had goodwill
before = goodwill.shift(1, axis=1)
known = goodwill.notna() & before.notna() & assets.shift(1, axis=1).notna() & ~((before == 0) & (goodwill > 0))
deal = ((goodwill - before) / assets.shift(1, axis=1) > 0.05).where(known)

# for every start from 2004 to 2014: the share with revenue growth above the median five years in a row, by whether a large acquisition came in those years
shares = []
for start in range(2004, 2015):
    group = counted(start)
    present = revenue_growth.loc[group, [start + j for j in range(1, 6)]].notna().all(axis=1)
    group = present[present].index
    run = pd.DataFrame({j: revenue_growth.loc[group, start + j] > revenue_growth.loc[group, start + j].median() for j in range(1, 6)}).all(axis=1)
    deals = pd.DataFrame({j: deal.loc[group, start + j] for j in range(1, 6)})
    seen = deals.notna().all(axis=1)
    any_deal = deals.fillna(0).astype(bool).any(axis=1)
    shares.append({"All companies": run.mean(), "No large acquisition": run[seen & ~any_deal].mean(), "A large acquisition": run[seen & any_deal].mean()})
by_acquisition = pd.DataFrame(shares).mean()
```
{% endcapture %}
{% include ft-chart.html id="rgp-deals" src="/assets/data/article-charts.json" label="Share of S&P 500 members outside finance with revenue growth above the median five years in a row, all companies and by whether they made a large acquisition in those years, against chance, starts 2004 to 2014" code=code_deals mcp="What were the goodwill and the total assets of Thermo Fisher Scientific, Danaher, Oracle, CVS Health and Salesforce in every fiscal year from 2004 to 2024?" %}

**Companies with a large acquisition grew revenue faster than the median five years in a row about twice as often as those without one.** About half of all the runs of five years had a large acquisition in them. Without one, about 7% of companies had a run, which is still about twice what chance gives. Part of the persistence in sales came with the deals, then, and part of it came from the companies' own business. The data shows that runs were more common among buyers. It can't show that the deals caused them.

The second trap is in who is counted. A company whose accounts stop, because it was taken over or went bankrupt, drops out of the count, and in 2000 the data held usable revenue for only about six in ten of the members. The median is taken over the same companies that lasted, so it isn't clear in which direction this moves the count, but the test says little about the companies that fell away.

The period matters as well. For starts from 2008 on, the year of the financial crisis, about 11% of companies had a run of five years, against about 8% for starts before it. Taking out energy companies, whose revenue followed the price of oil, changes little.

## What This Means for a Growth Assumption

Sales growth lasted more often than luck would allow, and it still faded fast. In the accounts of S&P 500 companies from 2000 to 2024, the fastest growers over five years lost about three quarters of their lead over the next five, and only about one in seven companies grew revenue faster than 10% a year over ten years. Profit growth lasted less often, though more often than chance. A valuation that holds a high growth rate for ten years therefore assumes what only a few companies did. What these companies showed is a lead that shrinks to a small one within about five years.

A few checks make that assumption sharper. Ask how much of past growth came from acquisitions, since bought growth needs more money and more deals to continue. Forecast revenue and margins apart, because sales growth lasted more often than profit growth. And compare a forecast with the base rates: a company priced for 20% a year over ten years has to do what about one in 30 large companies did. For analysts' own growth forecasts, see [how optimistic analyst forecasts were](/articles/analyst-forecast-optimism), and for how long high returns on capital lasted, [ROIC persistence](/articles/roic-persistence).

[^ckl]: [Chan, L. K. C., Karceski, J., and Lakonishok, J. (2003). The Level and Persistence of Growth Rates. Journal of Finance, 58(2), 643-684](https://doi.org/10.1111/1540-6261.00540){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at the end of every year from 2000 to 2024, with the companies that left the index later, and their annual income statements, balance sheets and company profiles from FinancialModelingPrep. Starts from 2000 to 2014 followed for ten fiscal years, five-year rankings from 2005 to 2019, fiscal years to 2024, data to 31 December 2025.

**How the series is built:** revenue growth is the change in a fiscal year's revenue against the year before, and counts only when the year before is above zero. A fiscal year is labelled with the calendar year that holds most of it. A run of k years means growth above the median of that year's members in each of the k years after the start, counted over the members with revenue growth in all k years and averaged over the starts. The same companies are used for operating and net income, where a year after a loss ranks lowest, so it counts in the median and as a year below it. A large acquisition is a year in which goodwill rose by more than 5% of the total assets of the year before.

**What I did to it:** banks, insurers and real estate companies are left out, because their revenue means something else. Tickers that FinancialModelingPrep gives to a later company with the same ticker are left out, and so is the second share class of companies listed twice. Goodwill that goes from zero to a positive value is treated as unknown, since the data often shows a zero in years in which a company had goodwill. The data stops at fiscal 2024 because it held fiscal 2025 accounts for only about 87% of the companies, against all of them for 2024, the gap mostly those whose fiscal year ends in the first months of 2026. The checks: against the median of the company's own sector 9.0% had a run of five years, starts from 2000 to 2007 8.1%, from 2008 to 2014 11.0%, without energy companies 10.3%, against 9.5% in the main result; with a line at 10% of total assets for a large acquisition, 7.7% without and 15.4% with one.

**Limits:** in 2000 only about 60% of the members outside finance have revenue growth in the data, in 2005 about 71% and in 2010 about 86%, and companies whose accounts end drop out, so the counts lean towards the companies that survived. Growth is in total revenue, so companies that issue shares to buy others grow faster here than per share, which is how Chan, Karceski and Lakonishok measured it. Growth is nominal. The S&P 500 holds large companies only, and the sectors come from the company profiles at the end of the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index members and the [income statements](/projects/financetoolkit/docs/toolkit) and calculates the growth rates. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Louis Chan, Jason Karceski and Josef Lakonishok, [The Level and Persistence of Growth Rates](https://doi.org/10.1111/1540-6261.00540){:target="_blank"} (Journal of Finance, 2003); Eugene Fama and Kenneth French, [Forecasting Profitability and Earnings](https://doi.org/10.1086/209638){:target="_blank"} (Journal of Business, 2000); Ian Little, [Higgledy Piggledy Growth](https://doi.org/10.1111/j.1468-0084.1962.mp24004001.x){:target="_blank"} (Bulletin of the Oxford University Institute of Economics and Statistics, 1962), an early study of the earnings growth of British companies in the 1950s. My own tests of the neighbouring ideas: [ROIC persistence](/articles/roic-persistence), [mean reversion in return on equity](/articles/roe-mean-reversion) and [earnings growth against GDP growth](/articles/earnings-growth-vs-gdp-growth).

{% include ft-charts-script.html %}
