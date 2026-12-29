---
title: "R&D Intensity Tested: The Lead Came From the Industry"
seo_title: "R&D Intensity and Stock Returns: S&P 500 Tested, 2010-2025"
date: 2036-07-08 15:00:00 +0200
last_modified_at: 2036-07-08
permalink: /articles/rd-intensity-stock-returns
excerpt: "From 2010 to 2025, the S&P 500 members that spent the most on research for their market value returned about 18% a year, against about 10% for those that spent the least. Compared with companies in their own sector, the lead was gone."
description: "R&D intensity and stock returns tested on S&P 500 members from 2010 to 2025: research-heavy shares returned about 18% a year against 10%, but not within sectors."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Accounting writes research off as a cost in the year it is spent, so a company that invests in its future looks less profitable than it is. If investors fall for that, research-heavy shares should be cheap and go on to earn more."
key_points:
  - "From October 2010 to December 2025 the fifth of S&P 500 members with the most research spending for their market value returned about 18% a year, against about 10% for the fifth with the least."
  - "Ranked against companies in their own sector, the most and least research-heavy shares returned about the same, about 16% a year. The lead came from the industries the companies were in, mostly technology and health care."
  - "Since 1963 the research-heavy industries as a group returned about 12% a year against 11% for the US market, a gap that could simply be chance, and they only matched it from 1963 to 1979 and trailed it in the 2000s."
cover:
  image: /assets/images/articles/rd-intensity-stock-returns/cover.jpg
  alt: "Black and white photograph of a two-storey white clapboard building with a balcony, where a group of men in dark suits and hats stand, behind a picket fence, with a bare tree on the right."
  credit: "Workers outside the main laboratory at Menlo Park, about 1880, unknown author, NPGallery, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Workers_outside_main_laboratory_at_Menlo_Park._(a5bff5f9cc0b45f7adb41b4a60082100).jpg"
  position: "50% 45%"
  creator: "Unknown author"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

One dollar put at the end of September 2010 in the fifth of S&P 500 members that spent the most on research and development for their market value, and moved every year to the companies that did so next, grew to about $12.70 by the end of 2025. The same dollar in the fifth that spent the least grew to about $4.30, and in the average member to about $6.

Do investors undervalue the money companies spend on research? In these years the research-heavy shares earned far more, but almost all of that lead came from the industries they were in. Ranked against companies in their own sector, the most and least research-heavy shares returned about the same. Standard theory says that a figure every company reports, such as its research spending, should already be in the share price, and this test is in line with that. It doesn't ask whether research pays off for a company, only whether the share price was too low for it. I use the S&P 500 members from 2010 to 2025 and Kenneth French's US industry returns since 1963.

## Research Is Written Off the Year It Is Spent

Since 1974, when the US accounting standard setter issued its Statement No. 2, American companies have had to expense research and development in the year they spend it.[^fasb] A factory is put on the balance sheet and written off over its life, but a new drug or a chip design isn't, even though both are meant to pay off for years. Baruch Lev and Theodore Sougiannis showed that research spending is followed by higher earnings for several years, so for a company that researches a lot the accounts understate both its profit and its book value.[^ls]

That matters more than it used to, because research became a larger part of what companies spend:

{% capture code_spend %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, and the second share class of companies listed twice
LEFT_OUT = ["ALTR", "BBBY", "BEAM", "CPWR", "DYN", "FRX", "MI", "MMI", "PLL", "POM", "S", "STI", "TE", "SE", "GOOG", "FOX", "NWS", "DISCK"]

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: [t for t in discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index if t not in LEFT_OUT] for year in range(2009, 2025)}
tickers = sorted(set().union(*members.values()))

# research and development and revenue of every fiscal year
spent, sales = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2004-01-01", end_date="2025-12-31", benchmark_ticker=None)
    income = toolkit.get_income_statement()
    income.columns = [int(str(c)[:4]) for c in income.columns]
    spent.append(income.xs("Research and Development Expenses", level=1))
    sales.append(income.xs("Revenue", level=1))
spent, sales = pd.concat(spent).clip(lower=0), pd.concat(sales)

# a company that reports research in some fiscal years and nothing in others has a gap in the data: those years are left out
reports = (spent > 0).any(axis=1)
known = (spent > 0) | ~reports.values[:, None]

# all members together: research and development over revenue, companies without it counted as zero
share_of_revenue = pd.Series({
    year: spent.reindex(members[year])[year].fillna(0).where(known.reindex(members[year])[year].fillna(False) & (sales.reindex(members[year])[year] > 0)).sum()
    / sales.reindex(members[year])[year].where(known.reindex(members[year])[year].fillna(False) & (sales.reindex(members[year])[year] > 0)).sum()
    for year in members
})
```
{% endcapture %}
{% include ft-chart.html id="rdi-spend" src="/assets/data/article-charts.json" label="Research and development as a share of the revenue of S&P 500 members, fiscal years 2009 to 2024" code=code_spend mcp="What was research and development as a share of revenue (R&D intensity) of Apple, Microsoft, Merck, Intel and Ford in every fiscal year from 2009 to 2024?" %}

**Research and development went from about 2% of the revenue of S&P 500 members to about 3.6%.** The share stayed about flat until the early 2010s and rose almost every year after that. The companies that were in the index in both 2009 and 2024 show about the same rise, so it didn't only come from new members.

In 2001 Louis Chan, Josef Lakonishok and Theodore Sougiannis asked whether investors look past the accounts.[^cls] They found that companies doing research earned about the same as companies without it. Those with a lot of research for their market value, often after a poor run in their share price, did earn more in the years after. Their reading was that investors were too pessimistic about beaten-down companies with large research budgets.

## Research-Heavy Shares Earned Far More

Their measure is research and development of a year over the market value of the company at the end of it: how much research an investor gets for each dollar paid for the shares. Every September I sorted the S&P 500 members that report research into five groups on it, using the fiscal year before so the figures were public, and held each group for a year:

{% capture code_fifths %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, and the second share class of companies listed twice
LEFT_OUT = ["ALTR", "BBBY", "BEAM", "CPWR", "DYN", "FRX", "MI", "MMI", "PLL", "POM", "S", "STI", "TE", "SE", "GOOG", "FOX", "NWS", "DISCK"]

# the S&P 500 members at the end of every September, including the companies that left the index later
members = {year: [t for t in discovery.get_index_constituents("S&P 500", date=f"{year}-09-30").index if t not in LEFT_OUT] for year in range(2010, 2026)}
members_april = {year: [t for t in discovery.get_index_constituents("S&P 500", date=f"{year}-04-30").index if t not in LEFT_OUT] for year in range(2010, 2026)}
tickers = sorted(set().union(*members.values(), *members_april.values()))

# per fiscal year: research and development over the market value at the end of the year, the checks on the data, and monthly prices
tables, prices, sectors = {}, [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2004-01-01", end_date="2025-12-31", benchmark_ticker=None)
    years = lambda table: table.set_axis([int(str(c)[:4]) for c in table.columns], axis=1)
    market_value, dividend_yield = years(toolkit.ratios.get_market_cap()), years(toolkit.ratios.get_dividend_yield())
    dividends = years(toolkit.get_cash_flow_statement().xs("Common Dividends Paid", level=1)).reindex_like(market_value)
    check = (-dividends / market_value) / dividend_yield
    for name, table in {
        "R&D over market value": years(toolkit.ratios.get_research_and_development_ratio(method="market_cap")),
        "R&D over revenue": years(toolkit.ratios.get_research_and_development_ratio(method="revenue")),
        "Market value": market_value,
        # a year is unreliable when the dividends paid are far from the dividend yield times the market value
        "Unreliable": (dividend_yield > 0.002) & ((check < 0.5) | (check > 2)),
    }.items():
        tables.setdefault(name, []).append(table)
    prices.append(toolkit.get_historical_data(period="monthly")["Adj Close"])
    sectors.append(toolkit.get_profile().loc["Sector"])
tables = {name: pd.concat(parts) for name, parts in tables.items()}
sector = pd.concat(sectors)
# a company that reports research in some fiscal years and nothing in others has a gap in the data: those years count as unknown
reports = (tables["R&D over market value"] > 0).any(axis=1)
unknown = ~(tables["R&D over market value"] > 0) & reports.values[:, None]

prices = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = prices.diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = prices.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95)).loc[:"2025-12"]


def fifths(measure="R&D over market value", month=9, weighted=False, within_sector=False, only=None, drop=(), members=members):
    # every September the members with research in the fiscal year before, sorted into fifths and held equally weighted for a year
    groups = []
    for year in range(2010, 2026):
        formed = pd.Period(f"{year}-{month:02d}", "M")
        hold = returns.loc[formed + 1 : min(formed + 12, pd.Period("2025-12", "M"))]
        names = [t for t in members[year] if t in returns and pd.notna(returns.at[formed, t]) and t not in drop
                 and not tables["Unreliable"].reindex(index=[t], columns=[year - 1]).fillna(False).iat[0, 0]
                 and not unknown.reindex(index=[t], columns=[year - 1]).fillna(False).iat[0, 0]]
        score = tables[measure].reindex(names)[year - 1].where(lambda s: s > 0).dropna()
        without = [t for t in names if t not in score.index and pd.notna(tables["Market value"].reindex(index=[t], columns=[year - 1]).iat[0, 0])]
        if only:
            score = score[sector.reindex(score.index).isin(only)]
        if within_sector:
            # rank within every sector with at least ten companies that report research and development
            own = sector.reindex(score.index).dropna()
            score = score[own[own.map(own.value_counts()) >= 10].index]
            fifth = score.groupby(own[score.index]).transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False)).astype(int)
        else:
            fifth = pd.qcut(score.rank(method="first"), 5, labels=False)
        weights = tables["Market value"].reindex(score.index)[year - 1].clip(lower=0) if weighted else pd.Series(1.0, index=score.index)
        mean = lambda group: (hold[group] * weights[group]).sum(axis=1) / (hold[group].notna() * weights[group]).sum(axis=1)
        groups.append(pd.DataFrame({f"Fifth {i + 1}": mean(fifth[fifth == i].index) for i in range(5)})
                      .assign(**{"No R&D": hold[without].mean(axis=1), "All members": hold[names].mean(axis=1)}))
    return pd.concat(groups)


per_year = lambda r: (1 + r.dropna()).prod() ** (12 / len(r.dropna())) - 1

groups = fifths()
return_per_year = groups.apply(per_year)
value_of_one_dollar = (1 + groups[["Fifth 5", "All members", "Fifth 1"]]).cumprod()

# the lead of the most over the least research-heavy fifth that the five factors and momentum don't explain
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"]).loc["2010-10-01":"2025-12-31"]
factors = (1 + factors).groupby(factors.index.asfreq("M")).prod() - 1
lead = groups["Fifth 5"] - groups["Fifth 1"]
unexplained = sm.OLS(lead, sm.add_constant(factors.reindex(lead.index))).fit().params["const"] * 12
```
{% endcapture %}
{% include ft-chart.html id="rdi-fifths" src="/assets/data/article-charts.json" label="Compound return per year of S&P 500 members sorted into fifths on research and development over market value, October 2010 to December 2025, and the value of one dollar" code=code_fifths mcp="What was the research and development to market cap ratio of Merck, Intel, Western Digital, Apple and Electronic Arts in every fiscal year from 2009 to 2024?" %}

**The fifth with the most research for its market value returned about 18% a year, the fifth with the least about 10%.** The order held step by step from one fifth to the next, and the members without any research returned about 12%, a little more than the least research-heavy fifth.

The lead didn't come with much more risk. The research-heavy fifth swung only a little more than the least research-heavy one, and the standard factors for size, value, profitability, investment and momentum explain almost none of the gap. Over fifteen years that is too large to be chance. Up to this point it looks like the result Chan, Lakonishok and Sougiannis found, which makes the next question which companies were in that top fifth.

## Within Each Sector the Lead Was Gone

About half of the most research-heavy fifth were technology companies and a quarter health care companies, in most years names such as Intel, Western Digital, Micron, Merck and Bristol-Myers Squibb. The least research-heavy fifth held many companies that spend little on research for their size, such as materials, industrial and consumer staples companies. A sort across the whole index can therefore pick an industry as much as a company. To separate the two, I ranked the companies against the others in their own sector:

{% capture code_sectors %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, and the second share class of companies listed twice
LEFT_OUT = ["ALTR", "BBBY", "BEAM", "CPWR", "DYN", "FRX", "MI", "MMI", "PLL", "POM", "S", "STI", "TE", "SE", "GOOG", "FOX", "NWS", "DISCK"]

# the S&P 500 members at the end of every September, including the companies that left the index later
members = {year: [t for t in discovery.get_index_constituents("S&P 500", date=f"{year}-09-30").index if t not in LEFT_OUT] for year in range(2010, 2026)}
members_april = {year: [t for t in discovery.get_index_constituents("S&P 500", date=f"{year}-04-30").index if t not in LEFT_OUT] for year in range(2010, 2026)}
tickers = sorted(set().union(*members.values(), *members_april.values()))

# per fiscal year: research and development over the market value at the end of the year, the checks on the data, and monthly prices
tables, prices, sectors = {}, [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2004-01-01", end_date="2025-12-31", benchmark_ticker=None)
    years = lambda table: table.set_axis([int(str(c)[:4]) for c in table.columns], axis=1)
    market_value, dividend_yield = years(toolkit.ratios.get_market_cap()), years(toolkit.ratios.get_dividend_yield())
    dividends = years(toolkit.get_cash_flow_statement().xs("Common Dividends Paid", level=1)).reindex_like(market_value)
    check = (-dividends / market_value) / dividend_yield
    for name, table in {
        "R&D over market value": years(toolkit.ratios.get_research_and_development_ratio(method="market_cap")),
        "R&D over revenue": years(toolkit.ratios.get_research_and_development_ratio(method="revenue")),
        "Market value": market_value,
        # a year is unreliable when the dividends paid are far from the dividend yield times the market value
        "Unreliable": (dividend_yield > 0.002) & ((check < 0.5) | (check > 2)),
    }.items():
        tables.setdefault(name, []).append(table)
    prices.append(toolkit.get_historical_data(period="monthly")["Adj Close"])
    sectors.append(toolkit.get_profile().loc["Sector"])
tables = {name: pd.concat(parts) for name, parts in tables.items()}
sector = pd.concat(sectors)
# a company that reports research in some fiscal years and nothing in others has a gap in the data: those years count as unknown
reports = (tables["R&D over market value"] > 0).any(axis=1)
unknown = ~(tables["R&D over market value"] > 0) & reports.values[:, None]

prices = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = prices.diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = prices.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95)).loc[:"2025-12"]


def fifths(measure="R&D over market value", month=9, weighted=False, within_sector=False, only=None, drop=(), members=members):
    # every September the members with research in the fiscal year before, sorted into fifths and held equally weighted for a year
    groups = []
    for year in range(2010, 2026):
        formed = pd.Period(f"{year}-{month:02d}", "M")
        hold = returns.loc[formed + 1 : min(formed + 12, pd.Period("2025-12", "M"))]
        names = [t for t in members[year] if t in returns and pd.notna(returns.at[formed, t]) and t not in drop
                 and not tables["Unreliable"].reindex(index=[t], columns=[year - 1]).fillna(False).iat[0, 0]
                 and not unknown.reindex(index=[t], columns=[year - 1]).fillna(False).iat[0, 0]]
        score = tables[measure].reindex(names)[year - 1].where(lambda s: s > 0).dropna()
        without = [t for t in names if t not in score.index and pd.notna(tables["Market value"].reindex(index=[t], columns=[year - 1]).iat[0, 0])]
        if only:
            score = score[sector.reindex(score.index).isin(only)]
        if within_sector:
            # rank within every sector with at least ten companies that report research and development
            own = sector.reindex(score.index).dropna()
            score = score[own[own.map(own.value_counts()) >= 10].index]
            fifth = score.groupby(own[score.index]).transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False)).astype(int)
        else:
            fifth = pd.qcut(score.rank(method="first"), 5, labels=False)
        weights = tables["Market value"].reindex(score.index)[year - 1].clip(lower=0) if weighted else pd.Series(1.0, index=score.index)
        mean = lambda group: (hold[group] * weights[group]).sum(axis=1) / (hold[group].notna() * weights[group]).sum(axis=1)
        groups.append(pd.DataFrame({f"Fifth {i + 1}": mean(fifth[fifth == i].index) for i in range(5)})
                      .assign(**{"No R&D": hold[without].mean(axis=1), "All members": hold[names].mean(axis=1)}))
    return pd.concat(groups)


per_year = lambda r: (1 + r.dropna()).prod() ** (12 / len(r.dropna())) - 1

comparison = pd.DataFrame({
    "All together": fifths()[["Fifth 1", "Fifth 5"]].apply(per_year),
    "Within sectors": fifths(within_sector=True)[["Fifth 1", "Fifth 5"]].apply(per_year),
    "Technology": fifths(only=["Technology"])[["Fifth 1", "Fifth 5"]].apply(per_year),
    "Health care": fifths(only=["Healthcare"])[["Fifth 1", "Fifth 5"]].apply(per_year),
}).T.set_axis(["Least R&D", "Most R&D"], axis=1)
```
{% endcapture %}
{% include ft-chart.html id="rdi-sectors" src="/assets/data/article-charts.json" label="Compound return per year of the most and least research-heavy fifths of S&P 500 members across and within sectors, October 2010 to December 2025" code=code_sectors mcp="What were the sector and the research and development to market cap ratio in fiscal 2024 of Merck, Pfizer, Intel, Qualcomm and Nvidia?" %}

**Ranked within their own sector, the most and least research-heavy shares both returned about 16% a year.** The gap of about 8 points a year between the two fifths in the first sort shrank to almost nothing. Within technology alone the research-heavy companies did a little better, and within health care they did about the same, both differences that could simply be chance.

So the lead in the first sort came from which industries the companies were in, in years when technology did very well. Outside technology and health care it looked the same: across the other sectors the research-heavy companies did better, and ranked within each of them they did slightly worse, though neither difference is large enough to rule out chance. Within an industry, which is where the original idea would have to show, there was no sign that investors priced research too low.

## Research-Heavy Industries Led Only in Some Decades

Fifteen years of one index is short, so the next question is whether the industries that do most of the research have beaten the market over a longer stretch. Kenneth French's industry returns go back far enough to show it:

{% capture code_industries %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's 49 US industries, value-weighted, and the market from the daily factors
industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly").loc["1963-07":"2025-12"]
research_heavy = industries[["Drugs", "MedEq", "Hardw", "Softw", "Chips", "LabEq"]].mean(axis=1)

factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["1963-07-01":"2025-12-31"]
factors = (1 + factors).groupby(factors.index.asfreq("M")).prod() - 1
table = pd.DataFrame({"Six research-heavy industries": research_heavy, "US market": factors["Mkt-RF"] + factors["RF"]})

periods = {"1963-1979": ("1963-07", "1979-12"), "1980-1999": ("1980-01", "1999-12"), "2000-2009": ("2000-01", "2009-12"), "2010-2025": ("2010-01", "2025-12")}
per_year = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
by_period = pd.DataFrame({name: table.loc[start:end].apply(per_year) for name, (start, end) in periods.items()}).T
whole_period = table.apply(per_year)
```
{% endcapture %}
{% include ft-chart.html id="rdi-industries" src="/assets/data/article-charts.json" label="Compound return per year of six research-heavy US industries and the US market, July 1963 to December 2025, by period" code=code_industries mcp="Using Kenneth French's 49 industry portfolios (value-weighted, monthly), what was the compound return per year of Drugs, MedEq, Hardw, Softw, Chips and LabEq from July 1963 to December 2025?" %}

**Since 1963 the six research-heavy industries returned about 12% a year, against about 11% for the market.** That difference could simply be chance. They kept pace with the market from 1963 to 1979, ran ahead in the 1980s and 1990s, and fell a little behind in the 2000s, the decade of the dot-com bust in 2000 and the financial crisis of 2008. From 2010 they ran ahead again.

So the S&P 500 test fell in one of the good stretches for these industries. A research ratio sorted across the whole market picks up whichever stretch it happens to fall in.

## Where It Misleads: Weighting and the Later Years

The first trap is the weighting. The test gives every company the same weight, so a small member counts as much as Apple. Weighted by market value, the most research-heavy fifth still came out ahead, by about 5 points a year, but the monthly returns swing so much that this could simply be chance.

The second trap is the period. Most of the lead came in the first seven years: from the autumn of 2010 to September 2017 the gap was about 11 points a year, and in the eight years after it about 5 points, small enough to be chance. A sorting rule that works in one half of a sample and fades in the other is a weak base for a forecast.

The third is to think that a few stocks carried it. Leaving out five chip and memory makers, Micron, Western Digital, AMD, Nvidia and Lam Research, takes a little over one point off the gap, and what is left is still too large to be chance:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, and the second share class of companies listed twice
LEFT_OUT = ["ALTR", "BBBY", "BEAM", "CPWR", "DYN", "FRX", "MI", "MMI", "PLL", "POM", "S", "STI", "TE", "SE", "GOOG", "FOX", "NWS", "DISCK"]

# the S&P 500 members at the end of every September, including the companies that left the index later
members = {year: [t for t in discovery.get_index_constituents("S&P 500", date=f"{year}-09-30").index if t not in LEFT_OUT] for year in range(2010, 2026)}
members_april = {year: [t for t in discovery.get_index_constituents("S&P 500", date=f"{year}-04-30").index if t not in LEFT_OUT] for year in range(2010, 2026)}
tickers = sorted(set().union(*members.values(), *members_april.values()))

# per fiscal year: research and development over the market value at the end of the year, the checks on the data, and monthly prices
tables, prices, sectors = {}, [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2004-01-01", end_date="2025-12-31", benchmark_ticker=None)
    years = lambda table: table.set_axis([int(str(c)[:4]) for c in table.columns], axis=1)
    market_value, dividend_yield = years(toolkit.ratios.get_market_cap()), years(toolkit.ratios.get_dividend_yield())
    dividends = years(toolkit.get_cash_flow_statement().xs("Common Dividends Paid", level=1)).reindex_like(market_value)
    check = (-dividends / market_value) / dividend_yield
    for name, table in {
        "R&D over market value": years(toolkit.ratios.get_research_and_development_ratio(method="market_cap")),
        "R&D over revenue": years(toolkit.ratios.get_research_and_development_ratio(method="revenue")),
        "Market value": market_value,
        # a year is unreliable when the dividends paid are far from the dividend yield times the market value
        "Unreliable": (dividend_yield > 0.002) & ((check < 0.5) | (check > 2)),
    }.items():
        tables.setdefault(name, []).append(table)
    prices.append(toolkit.get_historical_data(period="monthly")["Adj Close"])
    sectors.append(toolkit.get_profile().loc["Sector"])
tables = {name: pd.concat(parts) for name, parts in tables.items()}
sector = pd.concat(sectors)
# a company that reports research in some fiscal years and nothing in others has a gap in the data: those years count as unknown
reports = (tables["R&D over market value"] > 0).any(axis=1)
unknown = ~(tables["R&D over market value"] > 0) & reports.values[:, None]

prices = pd.concat(prices, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
# a price that stays the same at two or more month-ends in a row is a gap in the data: leave it and the month after it out
same = prices.diff() == 0
stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
returns = prices.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False)).mask(lambda r: (r > 3) | (r < -0.95)).loc[:"2025-12"]


def fifths(measure="R&D over market value", month=9, weighted=False, within_sector=False, only=None, drop=(), members=members):
    # every September the members with research in the fiscal year before, sorted into fifths and held equally weighted for a year
    groups = []
    for year in range(2010, 2026):
        formed = pd.Period(f"{year}-{month:02d}", "M")
        hold = returns.loc[formed + 1 : min(formed + 12, pd.Period("2025-12", "M"))]
        names = [t for t in members[year] if t in returns and pd.notna(returns.at[formed, t]) and t not in drop
                 and not tables["Unreliable"].reindex(index=[t], columns=[year - 1]).fillna(False).iat[0, 0]
                 and not unknown.reindex(index=[t], columns=[year - 1]).fillna(False).iat[0, 0]]
        score = tables[measure].reindex(names)[year - 1].where(lambda s: s > 0).dropna()
        without = [t for t in names if t not in score.index and pd.notna(tables["Market value"].reindex(index=[t], columns=[year - 1]).iat[0, 0])]
        if only:
            score = score[sector.reindex(score.index).isin(only)]
        if within_sector:
            # rank within every sector with at least ten companies that report research and development
            own = sector.reindex(score.index).dropna()
            score = score[own[own.map(own.value_counts()) >= 10].index]
            fifth = score.groupby(own[score.index]).transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False)).astype(int)
        else:
            fifth = pd.qcut(score.rank(method="first"), 5, labels=False)
        weights = tables["Market value"].reindex(score.index)[year - 1].clip(lower=0) if weighted else pd.Series(1.0, index=score.index)
        mean = lambda group: (hold[group] * weights[group]).sum(axis=1) / (hold[group].notna() * weights[group]).sum(axis=1)
        groups.append(pd.DataFrame({f"Fifth {i + 1}": mean(fifth[fifth == i].index) for i in range(5)})
                      .assign(**{"No R&D": hold[without].mean(axis=1), "All members": hold[names].mean(axis=1)}))
    return pd.concat(groups)


per_year = lambda r: (1 + r.dropna()).prod() ** (12 / len(r.dropna())) - 1


def lead(**choices):
    # the average monthly return of the most minus the least research-heavy fifth, times twelve
    groups = fifths(**choices)
    return groups["Fifth 5"] - groups["Fifth 1"]


main = lead()
checks = pd.Series({
    "Main test": main.mean() * 12,
    "October 2010 to September 2017": main.loc[:"2017-09"].mean() * 12,
    "October 2017 to December 2025": main.loc["2017-10":].mean() * 12,
    "Weighted by market value": lead(weighted=True).mean() * 12,
    "Without five chip and memory makers": lead(drop=("MU", "WDC", "AMD", "NVDA", "LRCX")).mean() * 12,
    "R&D over revenue instead": lead(measure="R&D over revenue").mean() * 12,
    "Sorted every April": lead(month=4, members=members_april).mean() * 12,
})
```
{% endcapture %}
{% include ft-chart.html id="rdi-checks" src="/assets/data/article-charts.json" label="Lead of the most over the least research-heavy fifth of S&P 500 members under other choices, October 2010 to December 2025" code=code_checks mcp="What were the research and development intensity (R&D to revenue) and the research and development to market cap ratio of Micron, Western Digital, AMD, Nvidia and Lam Research in every fiscal year from 2009 to 2024?" %}

**The lead survives most changes to the sort, but none of them touch the sector effect.** Sorting on research over revenue instead of market value gives about the same gap, which fits the sector reading, as both measures are high for the same industries.

## What This Means for Equity Analysis

Research is a real investment, and expensing it makes the accounts of research-heavy companies look weaker than they are. For valuing a company it still makes sense to add research back, as an asset written off over a few years, before reading its return on capital or its book value, as I did in [the test of price-to-book with research counted as an asset](/articles/price-to-book-returns). What this test doesn't support is buying shares because their research is large for their market value. From 2010 to 2025 that rule mostly bought technology and health care, and within each sector it added about nothing.

For a professional, the useful comparison is the one within an industry: a chip maker against other chip makers, a drug maker against other drug makers. If the research-heavy companies were to pull ahead of their own sector over a long stretch, the original idea would be back. In these fifteen years they didn't, and the long history of the research-heavy industries shows that their lead over the market comes and goes by decade.

[^fasb]: [Financial Accounting Standards Board, Statement of Financial Accounting Standards No. 2, Accounting for Research and Development Costs, October 1974](https://people.wku.edu/jack.hall/fas2.htm){:target="_blank"}
[^ls]: [Baruch Lev and Theodore Sougiannis, The Capitalization, Amortization, and Value-Relevance of R&D, Journal of Accounting and Economics 21(1), 1996](https://doi.org/10.1016/0165-4101(95)00410-6){:target="_blank"}
[^cls]: [Louis K. C. Chan, Josef Lakonishok and Theodore Sougiannis, The Stock Market Valuation of Research and Development Expenditures, Journal of Finance 56(6), 2001](https://doi.org/10.1111/0022-1082.00411){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at every month-end, their financial statements, market values, sectors and daily prices from FinancialModelingPrep, and the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the 49 US industry portfolios and the daily five factors and momentum. The S&P 500 test runs from October 2010 to 31 December 2025, the industries from July 1963 to 31 December 2025.

**How the series is built:** research intensity is the research and development expenses of a fiscal year over the market value of the company at the end of that year, the measure of Chan, Lakonishok and Sougiannis. A fiscal year is labelled with the calendar year that holds most of it, so the year before ends by May at the latest and was reported by the end of September. Every September the members that report research and development are sorted into five equal groups on it and held, equally weighted, for the next twelve months. Returns include dividends. The six research-heavy industries are French's pharmaceuticals, medical equipment, computers, software, electronic equipment and measuring and control equipment, each weighted by market value and averaged equally.

**What I did to it:** daily prices are turned into month-end returns. A price that stays exactly the same at two or more month-ends in a row is treated as a gap, and monthly moves above 300% or below -95% are left out. Fourteen tickers that FinancialModelingPrep now gives to a later company, such as BBBY, whose statements belong to Beyond (formerly Overstock), are left out, and so is the second share class of companies listed twice, such as Alphabet. A company that reports research in some fiscal years and nothing in others counts as unknown in the years without it, as Ford does before 2014, and so does a year in which the dividends paid don't fit the market value. The gaps between fifths are the average monthly difference times twelve. When I say that something could be chance, the t-value is below 2; the t-values are in the chart notes. The part the factors don't explain is the constant of a regression of the monthly gap on the five factors and momentum.

**Limits:** the test starts in 2010 because before that the price history of members that later left the index is too thin: in April 1996 only 189 of 489 members had one. The S&P 500 holds large companies only, the sectors come from the companies' profiles at the end of the data, and the groups have no costs or taxes. Companies report research and development in their own way, so Amazon's technology costs count in it and a company that lists none may still do some.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which calculates [research and development over revenue and over market value](/projects/financetoolkit/docs/ratios) and reads Kenneth French's industry portfolios. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Louis K. C. Chan, Josef Lakonishok and Theodore Sougiannis, [The Stock Market Valuation of Research and Development Expenditures](https://doi.org/10.1111/0022-1082.00411){:target="_blank"} (Journal of Finance, 2001). Baruch Lev and Theodore Sougiannis, [The Capitalization, Amortization, and Value-Relevance of R&D](https://doi.org/10.1016/0165-4101(95)00410-6){:target="_blank"} (Journal of Accounting and Economics, 1996). My own tests of the neighbouring ideas: [price-to-book with research counted as an asset](/articles/price-to-book-returns) and [the investment factor](/articles/investment-factor-cma).

{% include ft-charts-script.html %}
