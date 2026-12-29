---
title: "Earnings Smoothness Tested: Investors Didn't Pay for It"
seo_title: "Do Smooth Earnings Lower the Cost of Equity? S&P 500, 1995-2025"
date: 2036-10-14 15:00:00 +0200
last_modified_at: 2036-10-14
permalink: /articles/earnings-smoothness
excerpt: "From 1995 to 2025 the S&P 500 companies with the smoothest earnings earned 12.6% a year and those with the least smooth 13.1%, a gap that could be chance. Within sectors, investors paid no more for smooth earnings."
description: "Do smooth earnings lower the cost of equity? S&P 500 companies sorted on earnings smoothness, 1995 to 2025: no extra return for volatile earnings, no higher valuation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Many executives believe a steady path of earnings makes their shares less risky and their capital cheaper. Thirty years of returns and valuations of S&P 500 companies put that belief to the test."
key_points:
  - "From July 1995 to December 2025 the fifth of S&P 500 members outside finance with the smoothest earnings earned 12.6% a year and the least smooth fifth 13.1%, a gap that could simply be chance."
  - "The shares of the smoothest fifth moved less, with a market beta of 0.88 against 1.11 for the least smooth fifth. The least smooth fifth earned about 1.6 points a year less than that higher beta called for, a shortfall that could also be chance."
  - "Smooth earnings often came with a steady sector: utilities were about one in seven of the smoothest fifth and one in 20 of the least smooth. Sorted within sectors, the return gap and the valuation gap almost disappeared."
cover:
  image: /assets/images/articles/earnings-smoothness/cover.jpg
  alt: "Oil painting of three shirtless men on their knees in an empty Paris apartment, planing a wooden floor smooth, with curls of shaved wood around them and light falling in from a balcony window."
  credit: "The Floor Scrapers, Gustave Caillebotte, 1875, Musée d'Orsay, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Gustave_Caillebotte_-_The_Floor_Planers_-_Google_Art_Project.jpg"
  position: "50% 55%"
  creator: "Gustave Caillebotte"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From July 1995 to December 2025, the fifth of S&P 500 companies with the smoothest earnings earned 12.6% a year on their shares, dividends included. The fifth with the least smooth earnings earned 13.1% a year, and all companies in the test together 13.2%.

Do investors reward a company for smooth earnings with a higher share price, and so a lower return? In this data they hardly did. The companies with volatile earnings had more market risk and earned a little more, though less than the textbook link between risk and return would call for, and that shortfall could simply be chance. Earnings volatility on its own was not paid for. Within the same sector, investors also paid about the same price for a dollar of smooth earnings as for a dollar of volatile ones. That matters for anyone who sets a discount rate, because a steady earner looks like a safer company and it is tempting to give it a lower rate. I sort the members of the S&P 500 outside finance on how smooth their earnings were over five years, with accounts from 1990 to 2024 and returns from July 1995 to December 2025. The test covers what shareholders earned and paid, and does not say whether the smooth earnings were managed.

## Most Companies Reported Earnings Smoother Than Their Cash

In 2004 Jennifer Francis, Ryan LaFond, Per Olsson and Katherine Schipper related the cost of equity to seven attributes of earnings in The Accounting Review, smoothness among them. They found that companies with the least favourable values of each attribute generally had a higher cost of equity.[^francis] Six years later, John McInnis started from "a belief among corporate executives that smooth earnings paths lead to a lower cost of equity capital" and found no relation between smoothness and average stock returns over 30 years.[^mcinnis]

Their measure of smoothness compares two numbers. The first is how much a company's net income moved from year to year, the second how much its cash flow from operations moved, both as a share of its assets. A ratio below 1 means the reported earnings moved less than the cash the business brought in, so the accounting smoothed the swings. Sorted into five equal groups on this ratio, the smoothest fifth reported calm earnings on top of the most uneven cash flows:

{% capture code_measure %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose data now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1994, 2025)}
tickers = sorted(set().union(*members.values()))

# smoothness over five fiscal years, the statement lines behind it and the sector of every company
attributes, incomes, cash_flows, balances, profiles = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    attributes.append(toolkit.models.get_earnings_attributes(window=5))
    incomes.append(toolkit.get_income_statement())
    cash_flows.append(toolkit.get_cash_flow_statement())
    balances.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T.apply(pd.to_numeric, errors="coerce")
smoothness = fiscal_years(pd.concat(attributes).xs("Smoothness", level=1))
income, cash_flow, balance = pd.concat(incomes), pd.concat(cash_flows), pd.concat(balances)
net_income = fiscal_years(income.xs("Net Income from Continuing Operations", level=1)).combine_first(fiscal_years(income.xs("Net Income", level=1)))
operating_cash_flow = fiscal_years(cash_flow.xs("Cash Flow from Operations", level=1))
assets = fiscal_years(balance.xs("Total Assets", level=1))
sector = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()]).loc["Sector"]

# banks, insurers and real estate companies are left out
left_out = set(sector[sector.isin(["Financial Services", "Real Estate"])].index) | set(LEFT_OUT)
counted = lambda year: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t]) and t in sector.index]

# how much net income and cash flow from operations moved over five years, both over the total assets at the start of each year
start_assets = assets.shift(1, axis=1).where(lambda a: a > 0)
earnings_volatility = (net_income.reindex_like(assets) / start_assets).T.rolling(5).std().T
cash_flow_volatility = (operating_cash_flow.reindex_like(assets) / start_assets).T.rolling(5).std().T

# every fiscal year from 1994 to 2024: five equal groups on smoothness (1 the smoothest), the median volatility of each,
# and the share of members whose earnings moved less than their cash flow
by_fifth, below_one = {}, {}
for year in range(1994, 2025):
    score = smoothness.reindex(counted(year))[year]
    score = score[np.isfinite(score) & (score > 0)]
    below_one[year] = (score < 1).mean()
    fifth = pd.qcut(score.rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    for k in range(1, 6):
        group = fifth[fifth == k].index
        by_fifth[(year, k)] = {"Net income": earnings_volatility.reindex(group)[year].median(),
                               "Cash flow from operations": cash_flow_volatility.reindex(group)[year].median()}
by_fifth = pd.DataFrame(by_fifth).T.groupby(level=1).mean()
below_one = pd.Series(below_one)
```
{% endcapture %}
{% include ft-chart.html id="esm-measure" src="/assets/data/article-charts.json" label="Standard deviation of net income and of cash flow from operations over total assets by fifth of earnings smoothness, and the share of S&P 500 members outside finance whose earnings moved less than their cash flow, 1994 to 2024" code=code_measure mcp="What was the earnings smoothness of Francis, LaFond, Olsson and Schipper over five years of Coca-Cola, Procter & Gamble, Duke Energy, Intel and Ford in every fiscal year from 1995 to 2024?" %}

**In the smoothest fifth, earnings moved by about 1% of assets a year while cash flow moved by more than 3%.** Accruals, the part of earnings that isn't cash yet, such as receivables, inventories and provisions, absorbed most of the swings. The least smooth fifth was the reverse: steady cash flows with earnings that jumped around them, which is what large write-downs and one-off charges do.

For most of the 1990s and 2000s about two in three companies reported earnings smoother than their cash flow. By the late 2010s it was about one in two. The data shows that change but not its cause.

## Volatile Earnings Earned About the Same

If smooth earnings make a share less risky in the eyes of investors, they pay more for it and accept a lower return. Every June I sort the members on the smoothness of the fiscal year before and hold each fifth for twelve months with equal weights. The return hardly changed from the smoothest fifth to the least smooth:

{% capture code_returns %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose data now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1994, 2025)}
tickers = sorted(set().union(*members.values()))

# smoothness over five fiscal years, the sector and the monthly total returns of every company
attributes, profiles, prices = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    attributes.append(toolkit.models.get_earnings_attributes(window=5))
    profiles.append(toolkit.get_profile())
    prices.append(toolkit.get_historical_data(period="monthly"))
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T.apply(pd.to_numeric, errors="coerce")
smoothness = fiscal_years(pd.concat(attributes).xs("Smoothness", level=1))
sector = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()]).loc["Sector"]
prices = pd.concat(prices, axis=1)
close, returns = prices["Close"], prices["Return"]

# prices that stand still for two months or more and the jump after them count as missing, and so does a rise of more than 100%
# in the adjusted price that the unadjusted price doesn't show
flat = close.diff() == 0
stale = flat & (flat.shift(1, fill_value=False) | flat.shift(-1, fill_value=False))
returns = returns.mask(stale | (stale.shift(1, fill_value=False) & ~stale) | ((returns > 1) & (close.pct_change(fill_method=None) < 0.5)))

# banks, insurers and real estate companies are left out
left_out = set(sector[sector.isin(["Financial Services", "Real Estate"])].index) | set(LEFT_OUT)
counted = lambda year: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t]) and t in sector.index]


# every June from 1995 to 2025: five equal groups of the members of the year before on the smoothness of the fiscal year before (1 the smoothest)
def fifths(table):
    groups = {}
    for year in range(1994, 2025):
        score = table.reindex(counted(year))[year]
        score = score[np.isfinite(score) & (score > 0)]
        if len(score) >= 50:
            groups[year] = pd.qcut(score.rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    return groups


# the monthly return of every fifth with equal weights in the twelve months after each sort, to December 2025
def portfolios(groups):
    rows = []
    for year, group in groups.items():
        months = [m for m in pd.period_range(f"{year + 1}-07", f"{year + 2}-06", freq="M") if m <= pd.Period("2025-12", "M")]
        for month, r in returns.reindex(index=months, columns=group.index).iterrows():
            rows.append({"month": month, **{k: r[group[group == k].index].mean() for k in range(1, 6)}, "All": r.mean()})
    return pd.DataFrame(rows).set_index("month")


fifth_returns = portfolios(fifths(smoothness))
return_per_year = (1 + fifth_returns).prod() ** (12 / len(fifth_returns)) - 1
value_of_one_dollar = (1 + fifth_returns[[1, 5, "All"]]).cumprod()

# could the gap between the smoothest and least smooth fifth be chance?
gap = fifth_returns[1] - fifth_returns[5]
t_value = gap.mean() / gap.std() * len(gap) ** 0.5
```
{% endcapture %}
{% include ft-chart.html id="esm-returns" src="/assets/data/article-charts.json" label="Return per year and value of one dollar of S&P 500 members outside finance by fifth of earnings smoothness, July 1995 to December 2025" code=code_returns mcp="What was the monthly total return of Coca-Cola, Procter & Gamble, Duke Energy, Intel and Ford from July 1995 to December 2025?" %}

**The smoothest fifth earned 12.6% a year and the least smooth fifth 13.1%, a gap that could simply be chance.** The fifths in between earned between about 12% and 14%, without an order from smooth to volatile, and the smoothest fifth was ahead in fewer than half of the years. Owners of companies with volatile earnings were not paid much extra for it, and owners of smooth earners didn't accept a much lower return. That is what McInnis found for the 30 years before his paper.

## Smooth Earnings Came With Calmer Shares

Smooth earnings did go with steadier shares. A share's volatility, the usual measure of how much its price swings, was lower for every step towards smoother earnings, and so was its beta, how strongly it moved with the market as a whole:

{% capture code_risk %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose data now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1994, 2025)}
tickers = sorted(set().union(*members.values()))

# smoothness over five fiscal years, the sector and the monthly total returns of every company
attributes, profiles, prices = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    attributes.append(toolkit.models.get_earnings_attributes(window=5))
    profiles.append(toolkit.get_profile())
    prices.append(toolkit.get_historical_data(period="monthly"))
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T.apply(pd.to_numeric, errors="coerce")
smoothness = fiscal_years(pd.concat(attributes).xs("Smoothness", level=1))
sector = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()]).loc["Sector"]
prices = pd.concat(prices, axis=1)
close, returns = prices["Close"], prices["Return"]

# prices that stand still for two months or more and the jump after them count as missing, and so does a rise of more than 100%
# in the adjusted price that the unadjusted price doesn't show
flat = close.diff() == 0
stale = flat & (flat.shift(1, fill_value=False) | flat.shift(-1, fill_value=False))
returns = returns.mask(stale | (stale.shift(1, fill_value=False) & ~stale) | ((returns > 1) & (close.pct_change(fill_method=None) < 0.5)))

# banks, insurers and real estate companies are left out
left_out = set(sector[sector.isin(["Financial Services", "Real Estate"])].index) | set(LEFT_OUT)
counted = lambda year: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t]) and t in sector.index]

# every June from 1995 to 2025: five equal groups on smoothness (1 the smoothest), the median volatility of the shares in the twelve months
# after the sort, and the monthly return of every fifth with equal weights
volatility, rows = {}, []
for year in range(1994, 2025):
    score = smoothness.reindex(counted(year))[year]
    score = score[np.isfinite(score) & (score > 0)]
    fifth = pd.qcut(score.rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    months = [m for m in pd.period_range(f"{year + 1}-07", f"{year + 2}-06", freq="M") if m <= pd.Period("2025-12", "M")]
    held = returns.reindex(index=months, columns=fifth.index)
    share_volatility = held.std() * 12**0.5
    volatility[year] = {k: share_volatility[fifth[fifth == k].index].median() for k in range(1, 6)}
    for month, r in held.iterrows():
        rows.append({"month": month, **{k: r[fifth[fifth == k].index].mean() for k in range(1, 6)}, "All": r.mean()})
volatility = pd.DataFrame(volatility).T.mean()
fifth_returns = pd.DataFrame(rows).set_index("month")

# beta against all members, and the return per year that the beta doesn't explain
# one-month Treasury bills from Kenneth French's daily factors, compounded into months
factors = Toolkit(["SPY"], api_key=API_KEY, benchmark_ticker=None).performance.get_factor_returns(["RF"]).loc["1995-07-01":"2025-12-31"]
bills = ((1 + factors["RF"]).groupby(factors.index.asfreq("M")).prod() - 1).reindex(fifth_returns.index)

# beta on returns above Treasury bills against all members, the return per year that the beta doesn't explain,
# and the same for the gap between the smoothest and the least smooth fifth
market = sm.add_constant((fifth_returns["All"] - bills).rename("Market"))
fits = {k: sm.OLS(fifth_returns[k] - bills, market).fit() for k in range(1, 6)}
beta = pd.Series({k: fit.params["Market"] for k, fit in fits.items()})
alpha_per_year = pd.Series({k: fit.params["const"] * 12 for k, fit in fits.items()})
spread = sm.OLS(fifth_returns[1] - fifth_returns[5], market).fit()
spread_alpha_per_year, spread_t_value = spread.params["const"] * 12, spread.tvalues["const"]
```
{% endcapture %}
{% include ft-chart.html id="esm-risk" src="/assets/data/article-charts.json" label="Volatility of the shares and market beta of S&P 500 members outside finance by fifth of earnings smoothness, July 1995 to December 2025" code=code_risk mcp="What were the annualized volatility and the beta against SPY of the monthly returns of Coca-Cola, Procter & Gamble, Duke Energy, Intel and Ford from July 1995 to December 2025?" %}

**The smoothest fifth had a beta of 0.88 and the least smooth fifth 1.11.** A higher beta should earn a higher return. Over these years a beta gap that size called for about 2.4 points a year more for the least smooth fifth, and it earned about half a point more. That shortfall of about 1.6 points a year is not large enough to rule out chance.

So the volatile earners carried more market risk, and the extra return the CAPM puts on that risk mostly didn't arrive, as in [the test of the CAPM itself](/articles/capm-beta-test), where high-beta shares earned less than the model predicts. The volatility of the earnings themselves wasn't rewarded either. That fits the CAPM's own logic, in which investors are paid for the risk they can't spread away, and a jump in one company's earnings is mostly risk they can.

## Investors Paid No More for Smooth Earnings

The other half of the executives' belief is that smooth earnings get a higher price. The earnings yield, net income over market value, turns that around: a higher yield means a lower price for every dollar of earnings. Across all members the smoothest fifth was cheaper, but within each sector the difference almost disappeared:

{% capture code_value %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose data now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1994, 2025)}
tickers = sorted(set().union(*members.values()))

# smoothness over five fiscal years, the P/E ratio of every fiscal year and the sector of every company
attributes, ratios, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    attributes.append(toolkit.models.get_earnings_attributes(window=5))
    ratios.append(toolkit.ratios.get_price_to_earnings_ratio())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T.apply(pd.to_numeric, errors="coerce")
smoothness = fiscal_years(pd.concat(attributes).xs("Smoothness", level=1))
earnings_yield = (1 / fiscal_years(pd.concat(ratios))).replace([np.inf, -np.inf], np.nan)
sector = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()]).loc["Sector"]

# banks, insurers and real estate companies are left out
left_out = set(sector[sector.isin(["Financial Services", "Real Estate"])].index) | set(LEFT_OUT)
counted = lambda year: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t]) and t in sector.index]

# every fiscal year from 1994 to 2024: five equal groups on smoothness (1 the smoothest), the median earnings yield of each,
# and the median gap to the earnings yield of the company's own sector
rows = {}
for year in range(1994, 2025):
    score = smoothness.reindex(counted(year))[year]
    score = score[np.isfinite(score) & (score > 0)]
    fifth = pd.qcut(score.rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    yields = earnings_yield.reindex(fifth.index)[year]
    against_sector = yields - yields.groupby(sector.reindex(fifth.index)).transform("median")
    for k in range(1, 6):
        group = fifth[fifth == k].index
        rows[(year, k)] = {"All members": yields[group].median(), "Within sectors": against_sector[group].median()}
by_fifth = pd.DataFrame(rows).T.groupby(level=1).mean()
```
{% endcapture %}
{% include ft-chart.html id="esm-value" src="/assets/data/article-charts.json" label="Earnings yield of S&P 500 members outside finance by fifth of earnings smoothness, across all members and against the median of the company's own sector, fiscal years 1994 to 2024" code=code_value mcp="What was the price-to-earnings ratio of Duke Energy, Home Depot, Microsoft, Nvidia and Exxon Mobil in every fiscal year from 1995 to 2025?" %}

**Within their own sector, the smoothest and the least smooth fifth were priced within about 0.3 percentage points of earnings yield of each other.** Across all members the smoothest fifth had an earnings yield of about 5.3% against 4.6%, a P/E of about 19 against 22. The smooth earners were cheaper, which is the opposite of the belief, but that came from the sectors they were in. Compared with their own sector, investors paid about the same for smooth and volatile earnings.

## Where It Misleads: The Smoothest Fifth Held the Utilities

Smooth earnings often say more about the business than about the accounting. Utilities, with regulated prices and steady demand, were about one in seven of the smoothest fifth and one in 20 of the least smooth. Technology companies were the reverse, about one in 13 of the smoothest and one in five of the least smooth. Sorting within each sector, so that every fifth has the same mix, closes the return gap almost completely:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose data now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1994, 2025)}
tickers = sorted(set().union(*members.values()))

# smoothness over five and ten fiscal years, net income and total assets, the sector and the monthly total returns of every company
attributes, attributes_ten, incomes, balances, profiles, prices = [], [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    attributes.append(toolkit.models.get_earnings_attributes(window=5))
    attributes_ten.append(toolkit.models.get_earnings_attributes(window=10))
    incomes.append(toolkit.get_income_statement())
    balances.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
    prices.append(toolkit.get_historical_data(period="monthly"))
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T.apply(pd.to_numeric, errors="coerce")
smoothness = fiscal_years(pd.concat(attributes).xs("Smoothness", level=1))
smoothness_ten = fiscal_years(pd.concat(attributes_ten).xs("Smoothness", level=1))
income, balance = pd.concat(incomes), pd.concat(balances)
net_income = fiscal_years(income.xs("Net Income from Continuing Operations", level=1)).combine_first(fiscal_years(income.xs("Net Income", level=1)))
assets = fiscal_years(balance.xs("Total Assets", level=1))
earnings_volatility = (net_income.reindex_like(assets) / assets.shift(1, axis=1).where(lambda a: a > 0)).T.rolling(5).std().T
sector = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()]).loc["Sector"]
prices = pd.concat(prices, axis=1)
close, returns = prices["Close"], prices["Return"]

# prices that stand still for two months or more and the jump after them count as missing, and so does a rise of more than 100%
# in the adjusted price that the unadjusted price doesn't show
flat = close.diff() == 0
stale = flat & (flat.shift(1, fill_value=False) | flat.shift(-1, fill_value=False))
returns = returns.mask(stale | (stale.shift(1, fill_value=False) & ~stale) | ((returns > 1) & (close.pct_change(fill_method=None) < 0.5)))

# banks, insurers and real estate companies are left out
left_out = set(sector[sector.isin(["Financial Services", "Real Estate"])].index) | set(LEFT_OUT)
counted = lambda year: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t]) and t in sector.index]


# every June from 1995 to 2025: five groups of the members of the year before (1 the smoothest), across all members or within each sector
def fifths(table, by_sector=False):
    groups = {}
    for year in range(1994, 2025):
        score = table.reindex(counted(year))[year]
        score = score[np.isfinite(score) & (score > 0)]
        if len(score) < 50:
            continue
        if by_sector:
            groups[year] = np.ceil(score.groupby(sector.reindex(score.index)).rank(pct=True) * 5).clip(1, 5).astype(int)
        else:
            groups[year] = pd.qcut(score.rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    return groups


# the monthly return of every fifth with equal weights in the twelve months after each sort, to December 2025
def portfolios(groups):
    rows = []
    for year, group in groups.items():
        months = [m for m in pd.period_range(f"{year + 1}-07", f"{year + 2}-06", freq="M") if m <= pd.Period("2025-12", "M")]
        for month, r in returns.reindex(index=months, columns=group.index).iterrows():
            rows.append({"month": month, **{k: r[group[group == k].index].mean() for k in range(1, 6)}})
    return pd.DataFrame(rows).set_index("month")


def gap(fifth_returns):
    per_year = (1 + fifth_returns).prod() ** (12 / len(fifth_returns)) - 1
    return per_year[1] - per_year[5]


main = portfolios(fifths(smoothness))
checks = pd.Series({
    "Main result": gap(main),
    "Within sectors": gap(portfolios(fifths(smoothness, by_sector=True))),
    "Ten-year window": gap(portfolios(fifths(smoothness_ten))),
    "Earnings volatility alone": gap(portfolios(fifths(earnings_volatility))),
    "July 1995 to 2007": gap(main.loc[:"2007-12"]),
    "2008 to 2025": gap(main.loc["2008-01":]),
})
```
{% endcapture %}
{% include ft-chart.html id="esm-checks" src="/assets/data/article-charts.json" label="Return per year of the smoothest fifth minus the least smooth fifth of S&P 500 members outside finance, in the main sort and five checks, July 1995 to December 2025" code=code_checks mcp="What was the earnings smoothness of Francis, LaFond, Olsson and Schipper over ten years of Duke Energy, American Electric Power, Nvidia, Intel and Micron in every fiscal year from 2000 to 2024?" %}

**Sorted within sectors, the smoothest and the least smooth fifth earned almost the same, just under 13% a year.** None of the other checks finds a gap that couldn't simply be chance either. The smoothness over ten years, the window of Francis and her co-authors, gives about the same as five years. So does a sort on the volatility of earnings alone, without the cash flow. Before 2008, the year of the financial crisis, the smoothest fifth trailed by about 2 points a year, and from 2008 on it was slightly ahead.

The second trap is in the word itself. A low ratio can come from earnings that management kept steady, but just as well from cash flow that swings for ordinary reasons, such as a retailer that ties up more cash in stock in one year than in the next. The ratio shows that the earnings were smooth. Whether anyone smoothed them, it can't tell.

The third is who is counted. A company needs five years of accounts to get a ratio: in 1994 about six in ten members outside finance had them, in 2024 almost all. A company whose shares stop trading, after a takeover or a bankruptcy, drops out of its fifth, sometimes without its last loss. My reading is that failures were more common among the volatile earners, so if anything the least smooth fifth looks a little better here than it was.

## What This Means for a Cost of Equity

In the accounts and returns of S&P 500 companies from 1995 to 2025, smooth earnings came with calmer shares and a lower beta. The least smooth fifth earned only about half a point more a year, less than its higher market risk called for, and within sectors investors paid the same for smooth and volatile earnings. Neither points to cheaper capital for the smooth earners. That agrees with McInnis, and not with the belief that steady reported earnings make capital cheaper.

For a cost of equity, that means the discount rate follows the market risk of the shares, not the shape of the earnings path. A company that looks steady because its earnings are steady already has that in its beta, and a lower rate on top of it counts the same thing twice. Next to that, a low smoothness ratio is a reason for an analyst to look at the accruals that do the smoothing, since earnings that move far less than cash rest on estimates such as provisions and inventory values. For how those accruals related to later returns, see [the accruals anomaly](/articles/accruals-anomaly).

[^francis]: [Francis, J., LaFond, R., Olsson, P. M., and Schipper, K. (2004). Costs of Equity and Earnings Attributes. The Accounting Review, 79(4), 967-1010](https://doi.org/10.2308/accr.2004.79.4.967){:target="_blank"}
[^mcinnis]: [McInnis, J. (2010). Earnings Smoothness, Average Returns, and Implied Cost of Equity Capital. The Accounting Review, 85(1), 315-341](https://doi.org/10.2308/accr.2010.85.1.315){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at the end of every year from 1994 to 2024, with the companies that left the index later, and their annual income statements, cash flow statements, balance sheets, company profiles and monthly prices from FinancialModelingPrep; one-month Treasury bills from Kenneth French's data library. Fiscal years 1990 to 2024, returns from July 1995 to December 2025, data to 31 December 2025.

**How the series is built:** smoothness is the standard deviation of net income from continuing operations over the standard deviation of cash flow from operations, both divided by the total assets at the start of each year, over the five fiscal years to the sort year (Francis, LaFond, Olsson and Schipper, 2004). At the end of every June from 1995 to 2025 the members of the year before are put into five equal groups on the smoothness of the fiscal year before and held for twelve months with equal weights; the last holding period runs from July to December 2025. Returns are monthly total returns with dividends. The earnings yield is 1 over the P/E ratio of the fiscal year of the sort. Beta is the slope of a fifth's monthly return above one-month Treasury bills on the same return of all members in the test.

**What I did to it:** banks, insurers and real estate companies are left out, because their earnings and cash flows mean something else. Tickers that FinancialModelingPrep gives to a later company with the same ticker are left out, and so is the second share class of companies listed twice. In the price data, prices that stand still for two months or more and the jump after them count as missing, and so does a rise of more than 100% in the adjusted price that the unadjusted price doesn't show; these were data errors such as a price of $0.57 for Electronic Arts. A ratio of zero or without a value is left out. The gap between the smoothest and least smooth fifth has a t-value of -0.66 in the main sort, -0.27 within sectors, -0.77 over ten years, -0.78 on earnings volatility alone, -0.74 from July 1995 to 2007 and -0.19 from 2008; after market risk the smoothest fifth has an alpha of 0.7% a year (t 0.71), the least smooth fifth -0.9% (t -1.05) and the gap between them 1.6% (t 1.03), with all members 10.5% a year above Treasury bills.

**Limits:** in 1994 about 60% of the members outside finance have a smoothness in the data, in 2004 about 80% and from 2014 more than 90%, so the early years lean towards companies with long histories. Companies whose prices stop drop out of the returns. The S&P 500 holds large companies only, the sectors come from the company profiles at the end of the data, and the ratio can't tell smoothing by management from a business with steady earnings and uneven cash flow.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index members, the statements and the prices and calculates the [earnings attributes](/projects/financetoolkit/docs/models) and the P/E ratios. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Jennifer Francis, Ryan LaFond, Per Olsson and Katherine Schipper, [Costs of Equity and Earnings Attributes](https://doi.org/10.2308/accr.2004.79.4.967){:target="_blank"} (The Accounting Review, 2004); John McInnis, [Earnings Smoothness, Average Returns, and Implied Cost of Equity Capital](https://doi.org/10.2308/accr.2010.85.1.315){:target="_blank"} (The Accounting Review, 2010). My own tests of the neighbouring ideas: [the accruals anomaly](/articles/accruals-anomaly), [the Beneish M-Score](/articles/beneish-m-score-test), [the CAPM](/articles/capm-beta-test) and [the low-volatility anomaly](/articles/low-volatility-anomaly).

{% include ft-charts-script.html %}
