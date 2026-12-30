---
title: "Earnings Smoothness Tested: Investors Didn't Pay for It"
seo_title: "Do Smooth Earnings Lower the Cost of Equity? S&P 500, 1995-2025"
date: 2036-10-14 15:00:00 +0200
last_modified_at: 2036-10-14
permalink: /articles/earnings-smoothness
excerpt: "From 1995 to 2025 the S&P 500 companies with the smoothest earnings earned about a point a year less than those with the most volatile earnings, a gap that could be chance. Compared with their own sector, investors paid no more for them."
description: "Do smooth earnings lower the cost of equity? S&P 500 companies sorted on earnings smoothness, 1995 to 2025: no clear extra return for volatile earnings, no higher valuation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Many executives believe a steady path of earnings makes their shares less risky and their capital cheaper. Thirty years of returns and valuations of S&P 500 companies put that belief to the test."
key_points:
  - "From 1995 to 2025 the fifth of S&P 500 companies outside finance with the smoothest earnings earned about 12% a year, and the fifth with the most volatile earnings about 13%. That gap could simply be chance."
  - "Shares of companies with smooth earnings moved less with the market. The companies with volatile earnings did not earn the extra return that this extra market risk should bring, though that shortfall could also be chance."
  - "Smooth earnings often came with a steady business such as a utility. Compared with their own sector, investors paid no more for smooth earnings than for volatile ones."
cover:
  image: /assets/images/articles/earnings-smoothness/cover.jpg
  alt: "Oil painting of three shirtless men on their knees in an empty Paris apartment, planing a wooden floor smooth, with curls of shaved wood around them and light falling in from a balcony window."
  credit: "The Floor Scrapers, Gustave Caillebotte, 1875, Musée d'Orsay, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Gustave_Caillebotte_-_The_Floor_Planers_-_Google_Art_Project.jpg"
  position: "50% 55%"
  creator: "Gustave Caillebotte"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

If steady earnings made shares safer, shareholders would ask a lower return on them. From July 1995 to December 2025 the S&P 500 doesn't show that. The fifth of companies with the smoothest earnings earned 12.4% a year on their shares, dividends included, and the fifth with the least smooth earnings 13.4%.

That gap is small enough to be chance, and compared with other companies in the same sector, smooth earners were not more expensive. That matters for anyone who sets a discount rate, because a steady earner looks like a safer company and it is tempting to give it a lower rate.

The textbook says that shares with more market risk should earn more. The companies with volatile earnings did carry a little more market risk, but they earned less extra than that risk calls for, which could also be chance. I sort the members of the S&P 500 outside finance on how smooth their earnings were over five years, with accounts from 1990 to 2025 and returns from July 1995 to December 2025. The test covers what shareholders earned and paid, and does not say whether anyone managed the earnings to make them smooth.

## Most Companies Reported Earnings Smoother Than Their Cash

In 2004 Jennifer Francis, Ryan LaFond, Per Olsson and Katherine Schipper related the cost of equity, the return shareholders ask for, to seven attributes of earnings in The Accounting Review, smoothness among them. They found that companies with the least favourable values of each attribute generally had a higher cost of equity.[^francis] Six years later, John McInnis started from "a belief among corporate executives that smooth earnings paths lead to a lower cost of equity capital" and found no relation between smoothness and average stock returns over 30 years.[^mcinnis]

Their measure of smoothness compares how much a company's net income moved from year to year with how much its cash flow from operations moved, both as a share of its assets. A ratio below 1 means the reported earnings moved less than the cash the business brought in. Every year I put the companies into five equal groups on this ratio, and the smoothest fifth reported calm earnings on top of the most uneven cash flows:

{% capture code_measure %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# one company without the lines it needs (Charles Schwab) empties the earnings attributes of its whole batch, so such a batch is calculated one company at a time
def earnings_attributes(toolkit, batch, window, end_date):
    result = toolkit.models.get_earnings_attributes(window=window)
    if result.empty:
        result = pd.concat([Toolkit([t], api_key=API_KEY, start_date="1985-01-01", end_date=end_date, benchmark_ticker=None).models.get_earnings_attributes(window=window) for t in batch])
    return result

# tickers whose data now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1994, 2026)}
tickers = sorted(set().union(*members.values()))

# fiscal 2025 of the companies whose year ends in January to May 2026 has a date in 2026, so the statements are read to June 2026
# smoothness over five fiscal years, the statement lines behind it and the sector of every company
attributes, incomes, cash_flows, balances, profiles = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2026-06-30", benchmark_ticker=None)
    attributes.append(earnings_attributes(toolkit, tickers[i : i + 40], 5, "2026-06-30"))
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

# every fiscal year from 1994 to 2025: five equal groups on smoothness (1 the smoothest), the median volatility of each,
# and the share of members whose earnings moved less than their cash flow
by_fifth, below_one = {}, {}
for year in range(1994, 2026):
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
{% include ft-chart.html id="esm-measure" src="/assets/data/article-charts.json" label="Standard deviation of net income and of cash flow from operations over total assets by fifth of earnings smoothness, and the share of S&P 500 members outside finance whose earnings moved less than their cash flow, 1994 to 2025" code=code_measure mcp="What was the earnings smoothness of Francis, LaFond, Olsson and Schipper over five years of Coca-Cola, Procter & Gamble, Duke Energy, Intel and Ford in every fiscal year from 1995 to 2025?" %}

**In the smoothest fifth, earnings moved about a third as much as cash flow.** Accruals, the part of earnings that isn't cash yet, such as money owed by customers, inventories and provisions, absorbed most of the swings. The least smooth fifth was the reverse: steady cash flows with earnings that jumped around them, which is what large write-downs and one-off charges do.

For most of the 1990s and 2000s about two in three companies reported earnings smoother than their cash flow, and by the late 2010s about half did. The data shows that change but not its cause.

## Volatile Earners Returned Only a Little More

Every June I sort the companies on their smoothness and hold each fifth for a year, with the same amount in every company. The return changed little from the smoothest fifth to the least smooth:

{% capture code_returns %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# one company without the lines it needs (Charles Schwab) empties the earnings attributes of its whole batch, so such a batch is calculated one company at a time
def earnings_attributes(toolkit, batch, window, end_date):
    result = toolkit.models.get_earnings_attributes(window=window)
    if result.empty:
        result = pd.concat([Toolkit([t], api_key=API_KEY, start_date="1985-01-01", end_date=end_date, benchmark_ticker=None).models.get_earnings_attributes(window=window) for t in batch])
    return result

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
    attributes.append(earnings_attributes(toolkit, tickers[i : i + 40], 5, "2025-12-31"))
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

**The smoothest fifth earned 12.4% a year and the least smooth fifth 13.4%, a gap that could simply be chance.** The fifths in between didn't line up from smooth to volatile either. Owners of companies with volatile earnings were not paid much extra for them, which is what McInnis found for the 30 years before his paper.

## Smooth Earnings Came With Calmer Shares

Smooth earnings did go with steadier shares. Beta measures how strongly a share moves with the market as a whole: a share with a beta of 1 moves in step with it, and one above 1 swings more. With every step towards smoother earnings the beta was lower, and so were the swings in the share price:

{% capture code_risk %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# one company without the lines it needs (Charles Schwab) empties the earnings attributes of its whole batch, so such a batch is calculated one company at a time
def earnings_attributes(toolkit, batch, window, end_date):
    result = toolkit.models.get_earnings_attributes(window=window)
    if result.empty:
        result = pd.concat([Toolkit([t], api_key=API_KEY, start_date="1985-01-01", end_date=end_date, benchmark_ticker=None).models.get_earnings_attributes(window=window) for t in batch])
    return result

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
    attributes.append(earnings_attributes(toolkit, tickers[i : i + 40], 5, "2025-12-31"))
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

**The companies with volatile earnings moved more with the market, but they didn't earn the extra return that should bring.** In the textbook model of risk and return, the CAPM, a higher beta earns a higher return. Over these years its higher beta called for the least smooth fifth to earn about 2.4 points a year more than the smoothest fifth, and it earned about one point more. That shortfall could simply be chance, but it fits [my test of the CAPM itself](/articles/capm-beta-test), where high-beta shares also earned less than the model predicts.

The swings in the earnings themselves weren't rewarded either. That fits the CAPM's own logic, in which investors are paid only for the risk they can't spread away by holding many shares, and a jump in one company's earnings is mostly risk they can.

## Investors Paid No More for Smooth Earnings

The other half of the executives' belief is that smooth earnings get a higher share price. The earnings yield, net income divided by the market value of the company, measures that the other way round: a higher yield means a lower price for every dollar of earnings. Across all companies the smooth earners were the cheapest, the opposite of the belief, but much of that came from the sectors they were in:

{% capture code_value %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# one company without the lines it needs (Charles Schwab) empties the earnings attributes of its whole batch, so such a batch is calculated one company at a time
def earnings_attributes(toolkit, batch, window, end_date):
    result = toolkit.models.get_earnings_attributes(window=window)
    if result.empty:
        result = pd.concat([Toolkit([t], api_key=API_KEY, start_date="1985-01-01", end_date=end_date, benchmark_ticker=None).models.get_earnings_attributes(window=window) for t in batch])
    return result

# tickers whose data now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1994, 2026)}
tickers = sorted(set().union(*members.values()))

# fiscal 2025 of the companies whose year ends in January to May 2026 has a date in 2026, so the statements are read to June 2026
# smoothness over five fiscal years, the P/E ratio of every fiscal year and the sector of every company
attributes, ratios, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2026-06-30", benchmark_ticker=None)
    attributes.append(earnings_attributes(toolkit, tickers[i : i + 40], 5, "2026-06-30"))
    ratios.append(toolkit.ratios.get_price_to_earnings_ratio())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T.apply(pd.to_numeric, errors="coerce")
smoothness = fiscal_years(pd.concat(attributes).xs("Smoothness", level=1))
earnings_yield = (1 / fiscal_years(pd.concat(ratios))).replace([np.inf, -np.inf], np.nan)
sector = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()]).loc["Sector"]

# banks, insurers and real estate companies are left out
left_out = set(sector[sector.isin(["Financial Services", "Real Estate"])].index) | set(LEFT_OUT)
counted = lambda year: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t]) and t in sector.index]

# every fiscal year from 1994 to 2025: five equal groups on smoothness (1 the smoothest), the median earnings yield of each,
# and the median gap to the earnings yield of the company's own sector
rows = {}
for year in range(1994, 2026):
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
{% include ft-chart.html id="esm-value" src="/assets/data/article-charts.json" label="Earnings yield of S&P 500 members outside finance by fifth of earnings smoothness, across all members and against the median of the company's own sector, fiscal years 1994 to 2025" code=code_value mcp="What was the price-to-earnings ratio of Duke Energy, Home Depot, Microsoft, Nvidia and Exxon Mobil in every fiscal year from 1995 to 2025?" %}

**Compared with their own sector, investors paid no more for smooth earnings than for volatile ones.** Within each sector about half of the difference was left, and the smooth earners were still slightly cheaper.

## Where It Misleads: The Smoothest Fifth Held More Utilities

Smooth earnings often say more about the business than about the accounting. Utilities, with regulated prices and steady demand, were about one in seven of the smoothest fifth and one in 20 of the least smooth, and technology companies were the reverse. So I also sorted the companies within each sector, which gives every fifth the same mix of sectors:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# one company without the lines it needs (Charles Schwab) empties the earnings attributes of its whole batch, so such a batch is calculated one company at a time
def earnings_attributes(toolkit, batch, window, end_date):
    result = toolkit.models.get_earnings_attributes(window=window)
    if result.empty:
        result = pd.concat([Toolkit([t], api_key=API_KEY, start_date="1985-01-01", end_date=end_date, benchmark_ticker=None).models.get_earnings_attributes(window=window) for t in batch])
    return result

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
    attributes.append(earnings_attributes(toolkit, tickers[i : i + 40], 5, "2025-12-31"))
    attributes_ten.append(earnings_attributes(toolkit, tickers[i : i + 40], 10, "2025-12-31"))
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

**With the same mix of sectors, the smoothest and the least smooth fifth both earned just under 13% a year.** The other checks, such as smoothness over ten years instead of five, or the years before and after the 2008 financial crisis on their own, found no gap that couldn't simply be chance either.

The second trap is in the word itself. A low ratio can come from earnings that management kept steady, but just as well from cash flow that swings for ordinary reasons, such as a retailer that ties up more cash in stock in one year than in the next. The ratio shows that the earnings were smooth. Whether anyone smoothed them, it can't tell.

The third is who is counted. A company needs five years of accounts to get a ratio, so the early years lean towards companies with long histories. A company whose shares stop trading, after a takeover or a bankruptcy, drops out of its fifth, sometimes without its last loss. My reading is that failures were more common among the volatile earners, so if anything the least smooth fifth looks a little better here than it was.

## What This Means for a Cost of Equity

In thirty years of S&P 500 accounts and returns, smooth earnings came with calmer shares, but not with clearly lower returns, and compared with their own sector investors paid no more for them. That agrees with McInnis, and not with the belief that steady reported earnings make capital cheaper.

For a cost of equity, that means the discount rate follows the market risk of the shares, and the shape of the earnings path adds nothing to it. A company that looks steady because its earnings are steady already has that in its beta, and a lower rate on top of it counts the same thing twice. Next to that, a low smoothness ratio is a reason for an analyst to look at the accruals that do the smoothing, since earnings that move far less than cash rest on estimates such as provisions and inventory values. For how those accruals related to later returns, see [the accruals anomaly](/articles/accruals-anomaly).

[^francis]: [Francis, J., LaFond, R., Olsson, P. M., and Schipper, K. (2004). Costs of Equity and Earnings Attributes. The Accounting Review, 79(4), 967-1010](https://doi.org/10.2308/accr.2004.79.4.967){:target="_blank"}
[^mcinnis]: [McInnis, J. (2010). Earnings Smoothness, Average Returns, and Implied Cost of Equity Capital. The Accounting Review, 85(1), 315-341](https://doi.org/10.2308/accr.2010.85.1.315){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at the end of every year from 1994 to 2025, with the companies that left the index later, and their annual income statements, cash flow statements, balance sheets, company profiles and monthly prices from FinancialModelingPrep; one-month Treasury bills from Kenneth French's data library. Fiscal years 1990 to 2025, the last of them ending in May 2026, returns from July 1995 to December 2025, data to 31 December 2025.

**How the series is built:** smoothness is the standard deviation of net income from continuing operations over the standard deviation of cash flow from operations, both divided by the total assets at the start of each year, over the five fiscal years to the sort year (Francis, LaFond, Olsson and Schipper, 2004). At the end of every June from 1995 to 2025 the members of the year before are put into five equal groups on the smoothness of the fiscal year before and held for twelve months with equal weights; the last holding period runs from July to December 2025, so the sorts use the fiscal years to 2024. The smoothness by fifth and the earnings yields also hold fiscal 2025. For a company whose fiscal year ends in January to May 2026, that year comes from statements read to June 2026. Returns are monthly total returns with dividends. The earnings yield is 1 over the P/E ratio of the fiscal year of the sort. Beta is the slope of a fifth's monthly return above one-month Treasury bills on the same return of all members in the test.

**What I did to it:** banks, insurers and real estate companies are left out, because their earnings and cash flows mean something else. Tickers that FinancialModelingPrep gives to a later company with the same ticker are left out, and so is the second share class of companies listed twice. In the price data, prices that stand still for two months or more and the jump after them count as missing, and so does a rise of more than 100% in the adjusted price that the unadjusted price doesn't show; these were data errors such as a price of $0.57 for Electronic Arts. A ratio of zero or without a value is left out. The gap between the smoothest and least smooth fifth has a t-value of -0.90 in the main sort, -0.43 within sectors, -0.95 over ten years, -0.78 on earnings volatility alone, -1.07 from July 1995 to 2007 and -0.22 from 2008. After market risk the smoothest fifth has an alpha of 0.5% a year (t 0.55), the least smooth fifth -0.6% (t -0.75) and the gap between them 1.1% (t 0.77), with all members 10.5% a year above Treasury bills.

**Limits:** in 1994 about 60% of the members outside finance have a smoothness in the data, in 2004 about 80% and from 2014 more than 90%, so the early years lean towards companies with long histories. Companies whose prices stop drop out of the returns. The S&P 500 holds large companies only, the sectors come from the company profiles at the end of the data, and the ratio can't tell smoothing by management from a business with steady earnings and uneven cash flow.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index members, the statements and the prices and calculates the [earnings attributes](/projects/financetoolkit/docs/models) and the P/E ratios. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Jennifer Francis, Ryan LaFond, Per Olsson and Katherine Schipper, [Costs of Equity and Earnings Attributes](https://doi.org/10.2308/accr.2004.79.4.967){:target="_blank"} (The Accounting Review, 2004); John McInnis, [Earnings Smoothness, Average Returns, and Implied Cost of Equity Capital](https://doi.org/10.2308/accr.2010.85.1.315){:target="_blank"} (The Accounting Review, 2010). My own tests of the neighbouring ideas: [the accruals anomaly](/articles/accruals-anomaly), [the Beneish M-Score](/articles/beneish-m-score-test), [the CAPM](/articles/capm-beta-test) and [the low-volatility anomaly](/articles/low-volatility-anomaly).

{% include ft-charts-script.html %}
