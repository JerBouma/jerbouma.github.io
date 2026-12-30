---
title: "The Ohlson O-Score Tested: Its Profit Terms Did the Work"
seo_title: "Ohlson O-Score Tested on S&P 500 Companies, 1990-2025"
date: 2036-10-28 15:00:00 +0100
last_modified_at: 2036-10-28
permalink: /articles/ohlson-o-score-test
excerpt: "Among S&P 500 companies from 1990 to 2025, the riskiest fifth of the Ohlson O-Score saw its shares collapse about as often as the average company. The score's profit terms alone caught almost twice as many collapses as the whole score."
description: "The Ohlson O-Score tested on S&P 500 companies, 1990 to 2025: the riskiest fifth collapsed about as often as average, and its profit terms matched the Z-Score."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "James Ohlson's 1980 model turns nine accounting ratios into a probability of bankruptcy. I tested whether that probability picked out the large US companies whose shares later collapsed."
key_points:
  - "In the S&P 500 from 1990 to 2025, about 2 in 100 companies in the riskiest fifth of the Ohlson O-Score saw their shares lose 80% or more within two years, almost the same as the average company."
  - "The four profit terms of the score, on their own, put 41% of all collapses in their riskiest fifth, as many as the Altman Z-Score. The whole O-Score put 23% there, close to the 20% of a random sort."
  - "The debt ratio moved the score most but said little among large companies, and from 2008 the whole score lost its order. Yum! Brands, whose debts exceeded its assets after buybacks, sat above a 90% probability from 2017 to 2024 without collapsing."
cover:
  image: /assets/images/articles/ohlson-o-score-test/cover.jpg
  alt: "A long, derelict brick factory with empty window frames behind a field of grass, with a rusted water tower rising above it against a pale evening sky."
  credit: "Dilapidated Packard Plant, Detroit, Michigan, Ken Lund, 2015, CC BY-SA 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Dilapidated_Packard_Plant,_Detroit,_Michigan_(21559197950).jpg"
  position: "50% 45%"
  creator: "Ken Lund"
  license: "https://creativecommons.org/licenses/by-sa/2.0/"
---

At the end of 2018 the Ohlson O-Score gave Yum! Brands, the owner of KFC and Pizza Hut, a 99.9% probability of going bankrupt. The company had borrowed heavily to buy back its own shares and had spun off its China business, so its debts were larger than its assets. In the two years that followed, the pandemic crash included, its shares never lost even half of their value.

Did the O-Score pick out the large companies whose shares later collapsed? Among the members of the S&P 500 from 1990 to 2025 it barely did: the fifth of companies with the riskiest score saw their shares collapse about as often as the average company. Most of the warning sat in the score's profit terms, which on their own caught almost twice as many collapses as the whole score. For a credit analyst that means reading the parts of the score rather than its single probability.

The textbook view is that companies with losses, thin cash flow and heavy debts are more likely to fail, and nothing here says otherwise. Ohlson predicted bankruptcy filings, but the data misses many of the best-known failures, so I can't count bankruptcies. As in my test of the [Altman Z-Score](/articles/altman-z-score-test), a collapse here is a fall in the share price of 80% or more within two years of the score. I tested it on the members of the S&P 500 from 1990 onwards, including the companies that later left the index, without banks, insurers, real estate and utilities.

## A Probability From Nine Accounting Terms

James Ohlson published the model in 1980, twelve years after Altman's score.[^ohlson] Altman found his weights with discriminant analysis. Ohlson used a logit model, a regression that turns a score into a probability between 0 and 1. His nine terms cover size, debts, working capital and profits, all taken from the annual accounts, and unlike the Z-Score the share price isn't in it. He set the cut-off at a probability of 3.8%, where the share of failed companies his model missed and the share of healthy companies it flagged added up to the least on his own sample.

In most years about one in twenty large companies sat above that cut-off, and twice as many in the year of the pandemic:

{% capture code_flagged %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the Ohlson O-Score with its nine terms, the Altman Z-Scores, the sector and the daily returns (adjusted for splits and dividends)
ohlson, altman, altman_book, sectors, returns = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ohlson.append(toolkit.models.get_ohlson_o_score())
    altman.append(toolkit.models.get_altman_z_score(method="original"))
    altman_book.append(toolkit.models.get_altman_z_score(method="non-manufacturing"))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_company_year(frames, field=None):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame = frame.xs(field, level=1).stack() if field else frame.stack().unstack(level=1)
    frame.index = pd.MultiIndex.from_tuples([(ticker, int(str(year))) for ticker, year in frame.index], names=["Ticker", "Year"])
    return frame


o = by_company_year(ohlson)
z = by_company_year(altman, "Altman Z-Score").rename("Z")
z_book = by_company_year(altman_book, "Altman Z-Score").rename("Z''")
sector = pd.concat(sectors)
returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# price errors: a jump of more than 25% after a stale week or undone within a week, data splices, illiquid months
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
month = returns.index.to_period("M")
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")  # histories of a later company with the symbol
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# the average member each day: the members at the end of the month before, equally weighted
previous = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(str(m), set()))) for m in previous.unique()}, index=returns.columns).T
average = returns.where(member.loc[previous].to_numpy()).mean(axis=1).fillna(0)

# every score from 1 May of the next year, for members outside financial companies, real estate and utilities
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in returns.columns or not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate", "Utilities"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:  # no prices before: a later company with the symbol
            continue
        two_years, one_year = returns[ticker].iloc[i : i + 504], returns[ticker].iloc[i : i + 252]
        path = (1 + two_years.fillna(0)).cumprod().loc[: two_years.last_valid_index()] if two_years.notna().any() else pd.Series(dtype=float)
        path_one = (1 + one_year.fillna(0)).cumprod().loc[: one_year.last_valid_index()] if one_year.notna().any() else pd.Series(dtype=float)
        full_year = len(returns) - i >= 252
        rows.append({
            "Ticker": ticker, "Year": year,
            "Worst": min(path.min(), 1) - 1 if len(path) and len(returns) - i >= 504 else np.nan,
            "Worst one year": min(path_one.min(), 1) - 1 if len(path_one) and full_year else np.nan,
            "Return": (1 + one_year.fillna(average.iloc[i : i + 252])).prod() - 1 if full_year else np.nan,
            "Average": (1 + average.iloc[i : i + 252]).prod() - 1 if full_year else np.nan,
        })
study = pd.DataFrame(rows).set_index(["Ticker", "Year"]).join(o).join(z).join(z_book).reset_index()
study = study[study["Ohlson O-Score"].notna() & study["Z"].notna() & study["Z''"].notna()]
study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
tested = study[study["Collapse"].notna()].astype({"Collapse": bool})

# the share of companies above Ohlson's cut-off of a 3.8% probability of bankruptcy, per fiscal year
flagged = study.groupby("Year")["Ohlson Bankruptcy Probability"].apply(lambda probability: (probability > 0.038).mean())
```
{% endcapture %}
{% include ft-chart.html id="ohs-flagged" src="/assets/data/article-charts.json" label="Share of S&P 500 non-financial companies with an Ohlson bankruptcy probability above 3.8 percent, fiscal years 1990 to 2024" code=code_flagged mcp="For the S&P 500 members at each year-end from 1990 to 2024, including companies that left the index later, take the Ohlson O-Score on the yearly accounts. Leave out financial companies, real estate and utilities, and give per fiscal year the share of the companies with an Ohlson Bankruptcy Probability above 0.038." %}

**The share above the cut-off rose in the years when many companies reported a loss: 1992, when about one in five did, the years after the dot-com crash, the financial crisis of 2008 and the pandemic.** Because the score has no share price in it, it only moves when the accounts do, after a loss year, a write-down or new debt. That makes it slower than the Z-Score, which falls as soon as the shares do, but it also keeps the swings of the market out of it.

## The Riskiest Fifth Collapsed About as Often as Average

To test the warning, I sorted the company-years into fifths of the score and followed the shares for two years from the spring after the accounts came out. The riskiest fifth collapsed only a little more often than the average company:

{% capture code_collapse %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the Ohlson O-Score with its nine terms, the Altman Z-Scores, the sector and the daily returns (adjusted for splits and dividends)
ohlson, altman, altman_book, sectors, returns = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ohlson.append(toolkit.models.get_ohlson_o_score())
    altman.append(toolkit.models.get_altman_z_score(method="original"))
    altman_book.append(toolkit.models.get_altman_z_score(method="non-manufacturing"))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_company_year(frames, field=None):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame = frame.xs(field, level=1).stack() if field else frame.stack().unstack(level=1)
    frame.index = pd.MultiIndex.from_tuples([(ticker, int(str(year))) for ticker, year in frame.index], names=["Ticker", "Year"])
    return frame


o = by_company_year(ohlson)
z = by_company_year(altman, "Altman Z-Score").rename("Z")
z_book = by_company_year(altman_book, "Altman Z-Score").rename("Z''")
sector = pd.concat(sectors)
returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# price errors: a jump of more than 25% after a stale week or undone within a week, data splices, illiquid months
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
month = returns.index.to_period("M")
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")  # histories of a later company with the symbol
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# the average member each day: the members at the end of the month before, equally weighted
previous = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(str(m), set()))) for m in previous.unique()}, index=returns.columns).T
average = returns.where(member.loc[previous].to_numpy()).mean(axis=1).fillna(0)

# every score from 1 May of the next year, for members outside financial companies, real estate and utilities
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in returns.columns or not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate", "Utilities"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:  # no prices before: a later company with the symbol
            continue
        two_years, one_year = returns[ticker].iloc[i : i + 504], returns[ticker].iloc[i : i + 252]
        path = (1 + two_years.fillna(0)).cumprod().loc[: two_years.last_valid_index()] if two_years.notna().any() else pd.Series(dtype=float)
        path_one = (1 + one_year.fillna(0)).cumprod().loc[: one_year.last_valid_index()] if one_year.notna().any() else pd.Series(dtype=float)
        full_year = len(returns) - i >= 252
        rows.append({
            "Ticker": ticker, "Year": year,
            "Worst": min(path.min(), 1) - 1 if len(path) and len(returns) - i >= 504 else np.nan,
            "Worst one year": min(path_one.min(), 1) - 1 if len(path_one) and full_year else np.nan,
            "Return": (1 + one_year.fillna(average.iloc[i : i + 252])).prod() - 1 if full_year else np.nan,
            "Average": (1 + average.iloc[i : i + 252]).prod() - 1 if full_year else np.nan,
        })
study = pd.DataFrame(rows).set_index(["Ticker", "Year"]).join(o).join(z).join(z_book).reset_index()
study = study[study["Ohlson O-Score"].notna() & study["Z"].notna() & study["Z''"].notna()]
study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
tested = study[study["Collapse"].notna()].astype({"Collapse": bool})

# the share of collapses per fifth of each score (a low Z-Score is the risky end), and the return in the year after
fifths = ["Safest", "2", "3", "4", "Riskiest"]
o_fifths = tested.groupby(pd.qcut(tested["Ohlson O-Score"], 5, labels=fifths), observed=True)["Collapse"].mean()
z_fifths = tested.groupby(pd.qcut(-tested["Z"], 5, labels=fifths), observed=True)["Collapse"].mean()
paid = study[study["Return"].notna()].copy()
paid["Fifth"] = paid.groupby("Year")["Ohlson O-Score"].transform(lambda score: pd.qcut(score, 5, labels=False))
return_by_fifth = paid.groupby("Fifth")[["Return", "Average"]].mean()
```
{% endcapture %}
{% include ft-chart.html id="ohs-collapse" src="/assets/data/article-charts.json" label="Share of S&P 500 companies whose shares fell 80 percent or more within two years, by fifth of the Ohlson O-Score and of the Altman Z-Score, fiscal years 1990 to 2022" code=code_collapse mcp="For the S&P 500 members from 1990 to 2022, including companies that left the index later and leaving out financial companies, real estate and utilities, take the Ohlson O-Score and the original Altman Z-Score on the yearly accounts. From 1 May of the next year, check whether the total return of each company fell 80 percent or more at any point in the next two years, and give the share of companies that did per fifth of each score." %}

**About 2 in 100 companies in the riskiest fifth of the O-Score saw their shares fall 80% or more within two years, almost the same as the average of all companies.** The companies above Ohlson's cut-off did no better as a warning: about 2 in 100 of them collapsed too. Sorted on the Altman Z-Score, the riskiest fifth of the same companies and years stands out: it collapsed about twice as often as the riskiest fifth of the O-Score.

Investors weren't paid for holding the riskiest fifth, nor did they lose by it. In the year after the score it earned a little more than the average member, a difference that could simply be chance. That fits the textbook view that investors are paid for the risk of the whole market falling, not for the risk that one company fails, which a portfolio of many companies can absorb.

## The Profit Terms Carried the Warning

The O-Score is a sum of nine terms, so it can be split. Four of them come from profits and cash flow: net income against assets, operating cash flow against debts, two years of losses in a row and the change in net income. The other five are size, three ratios of debts and liquidity, and a sign for debts larger than assets. With Ohlson's own weights, the profit terms on their own caught almost twice as many collapses as the whole score:

{% capture code_parts %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the Ohlson O-Score with its nine terms, the Altman Z-Scores, the sector and the daily returns (adjusted for splits and dividends)
ohlson, altman, altman_book, sectors, returns = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ohlson.append(toolkit.models.get_ohlson_o_score())
    altman.append(toolkit.models.get_altman_z_score(method="original"))
    altman_book.append(toolkit.models.get_altman_z_score(method="non-manufacturing"))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_company_year(frames, field=None):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame = frame.xs(field, level=1).stack() if field else frame.stack().unstack(level=1)
    frame.index = pd.MultiIndex.from_tuples([(ticker, int(str(year))) for ticker, year in frame.index], names=["Ticker", "Year"])
    return frame


o = by_company_year(ohlson)
z = by_company_year(altman, "Altman Z-Score").rename("Z")
z_book = by_company_year(altman_book, "Altman Z-Score").rename("Z''")
sector = pd.concat(sectors)
returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# price errors: a jump of more than 25% after a stale week or undone within a week, data splices, illiquid months
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
month = returns.index.to_period("M")
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")  # histories of a later company with the symbol
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# the average member each day: the members at the end of the month before, equally weighted
previous = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(str(m), set()))) for m in previous.unique()}, index=returns.columns).T
average = returns.where(member.loc[previous].to_numpy()).mean(axis=1).fillna(0)

# every score from 1 May of the next year, for members outside financial companies, real estate and utilities
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in returns.columns or not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate", "Utilities"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:  # no prices before: a later company with the symbol
            continue
        two_years, one_year = returns[ticker].iloc[i : i + 504], returns[ticker].iloc[i : i + 252]
        path = (1 + two_years.fillna(0)).cumprod().loc[: two_years.last_valid_index()] if two_years.notna().any() else pd.Series(dtype=float)
        path_one = (1 + one_year.fillna(0)).cumprod().loc[: one_year.last_valid_index()] if one_year.notna().any() else pd.Series(dtype=float)
        full_year = len(returns) - i >= 252
        rows.append({
            "Ticker": ticker, "Year": year,
            "Worst": min(path.min(), 1) - 1 if len(path) and len(returns) - i >= 504 else np.nan,
            "Worst one year": min(path_one.min(), 1) - 1 if len(path_one) and full_year else np.nan,
            "Return": (1 + one_year.fillna(average.iloc[i : i + 252])).prod() - 1 if full_year else np.nan,
            "Average": (1 + average.iloc[i : i + 252]).prod() - 1 if full_year else np.nan,
        })
study = pd.DataFrame(rows).set_index(["Ticker", "Year"]).join(o).join(z).join(z_book).reset_index()
study = study[study["Ohlson O-Score"].notna() & study["Z"].notna() & study["Z''"].notna()]
study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
tested = study[study["Collapse"].notna()].astype({"Collapse": bool})

# the O-Score split into its four profit terms and the rest, with Ohlson's weights
profit_weights = {"Net Income to Total Assets": -2.37, "Funds from Operations to Total Liabilities": -1.83, "Negative Income Indicator": 0.285, "Change in Net Income": -0.521}
tested["Profit terms"] = sum(weight * tested[term] for term, weight in profit_weights.items())
tested["Other terms"] = tested["Ohlson O-Score"] - tested["Profit terms"]


def caught(score):
    """The share of all collapses whose score sat in the riskiest fifth."""
    riskiest = pd.qcut(score, 5, labels=False) == 4
    return riskiest[tested["Collapse"]].mean()


caught_by = pd.Series({
    "Profit terms of the O-Score": caught(tested["Profit terms"]), "Altman Z-Score": caught(-tested["Z"]),
    "Altman Z''-Score, without the share price": caught(-tested["Z''"]), "Ohlson O-Score": caught(tested["Ohlson O-Score"]),
    "Other terms of the O-Score": caught(tested["Other terms"]),
})
```
{% endcapture %}
{% include ft-chart.html id="ohs-parts" src="/assets/data/article-charts.json" label="Share of all collapses of S&P 500 companies caught by the riskiest fifth of the Ohlson O-Score, its profit terms, its other terms and the Altman Z-Scores, fiscal years 1990 to 2022" code=code_parts mcp="For the S&P 500 members from 1990 to 2022, including companies that left the index later and leaving out financial companies, real estate and utilities, take the Ohlson O-Score with its nine components and the original and non-manufacturing Altman Z-Score on the yearly accounts. Find the companies whose total return fell 80 percent or more within two years from 1 May of the next year, and give the share of them that sat in the riskiest fifth of each score, and of the four profit components of the O-Score weighted with Ohlson's coefficients." %}

**On their own, the profit terms put 41% of all collapses in their riskiest fifth, as many as the Altman Z-Score with the share price in it.** A score that knew nothing would put about 20% there, the whole O-Score put 23% and its other five terms 19%. Losses say most of it: companies that made a loss saw their shares collapse almost three times as often as profitable ones.

Altman's later version of his score without the share price did better than the O-Score as well, though not as well as his original. So the accounts of large companies do hold a warning, and the weights of the O-Score hide most of it.

## The Debt Term Drowned Out the Losses

Ohlson gave debts over assets a weight of about 6, the largest in the model. Large companies differ a lot in that ratio, so it moves the score almost three times as much as cash flow or size, the next largest terms:

{% capture code_debt %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the Ohlson O-Score with its nine terms, the Altman Z-Scores, the sector and the daily returns (adjusted for splits and dividends)
ohlson, altman, altman_book, sectors, returns = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ohlson.append(toolkit.models.get_ohlson_o_score())
    altman.append(toolkit.models.get_altman_z_score(method="original"))
    altman_book.append(toolkit.models.get_altman_z_score(method="non-manufacturing"))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_company_year(frames, field=None):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame = frame.xs(field, level=1).stack() if field else frame.stack().unstack(level=1)
    frame.index = pd.MultiIndex.from_tuples([(ticker, int(str(year))) for ticker, year in frame.index], names=["Ticker", "Year"])
    return frame


o = by_company_year(ohlson)
z = by_company_year(altman, "Altman Z-Score").rename("Z")
z_book = by_company_year(altman_book, "Altman Z-Score").rename("Z''")
sector = pd.concat(sectors)
returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# price errors: a jump of more than 25% after a stale week or undone within a week, data splices, illiquid months
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
month = returns.index.to_period("M")
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")  # histories of a later company with the symbol
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# the average member each day: the members at the end of the month before, equally weighted
previous = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(str(m), set()))) for m in previous.unique()}, index=returns.columns).T
average = returns.where(member.loc[previous].to_numpy()).mean(axis=1).fillna(0)

# every score from 1 May of the next year, for members outside financial companies, real estate and utilities
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in returns.columns or not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate", "Utilities"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:  # no prices before: a later company with the symbol
            continue
        two_years, one_year = returns[ticker].iloc[i : i + 504], returns[ticker].iloc[i : i + 252]
        path = (1 + two_years.fillna(0)).cumprod().loc[: two_years.last_valid_index()] if two_years.notna().any() else pd.Series(dtype=float)
        path_one = (1 + one_year.fillna(0)).cumprod().loc[: one_year.last_valid_index()] if one_year.notna().any() else pd.Series(dtype=float)
        full_year = len(returns) - i >= 252
        rows.append({
            "Ticker": ticker, "Year": year,
            "Worst": min(path.min(), 1) - 1 if len(path) and len(returns) - i >= 504 else np.nan,
            "Worst one year": min(path_one.min(), 1) - 1 if len(path_one) and full_year else np.nan,
            "Return": (1 + one_year.fillna(average.iloc[i : i + 252])).prod() - 1 if full_year else np.nan,
            "Average": (1 + average.iloc[i : i + 252]).prod() - 1 if full_year else np.nan,
        })
study = pd.DataFrame(rows).set_index(["Ticker", "Year"]).join(o).join(z).join(z_book).reset_index()
study = study[study["Ohlson O-Score"].notna() & study["Z"].notna() & study["Z''"].notna()]
study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
tested = study[study["Collapse"].notna()].astype({"Collapse": bool})

# how far each term moves the score (its spread times Ohlson's weight), and the collapses by debt and by profit
weights = {
    "Log of Total Assets": -0.407, "Total Liabilities to Total Assets": 6.03, "Working Capital to Total Assets": -1.43,
    "Current Liabilities to Current Assets": 0.0757, "Negative Equity Indicator": -1.72, "Net Income to Total Assets": -2.37,
    "Funds from Operations to Total Liabilities": -1.83, "Negative Income Indicator": 0.285, "Change in Net Income": -0.521,
}
spread = pd.Series({term: (weight * study[term]).std() for term, weight in weights.items()}).sort_values()
by_debt = tested.groupby(pd.qcut(tested["Total Liabilities to Total Assets"], 5, labels=False))["Collapse"].mean()
by_profit = tested.groupby(pd.qcut(tested["Net Income to Total Assets"], 5, labels=False))["Collapse"].mean()
```
{% endcapture %}
{% include ft-chart.html id="ohs-debt" src="/assets/data/article-charts.json" label="How far each term moves the Ohlson O-Score, and the share of S&P 500 companies whose shares collapsed by fifth of debts over assets and of net income over assets, fiscal years 1990 to 2024" code=code_debt mcp="For the S&P 500 members from 1990 to 2024, including companies that left the index later and leaving out financial companies, real estate and utilities, take the Ohlson O-Score with its nine components on the yearly accounts. Give the standard deviation of each component times its coefficient in the O-Score, and the share of companies whose total return fell 80 percent or more within two years from 1 May of the next year, per fifth of Total Liabilities to Total Assets and per fifth of Net Income to Total Assets." %}

**Among S&P 500 companies, the most indebted fifth collapsed about as often as the least indebted.** That doesn't make debt harmless. A company with more debt has less room when its profits fall, which is exactly why the losses matter. But my reading is that the debt of a large company often belongs to a steady business that can carry it, or comes from buying back its own shares. With profits behind it, a high debt ratio said little about which shares would collapse, and in the O-Score it outweighed the terms that did.

## Where It Misleads: Buybacks and the Years After 2008

The first trap is a company whose debts are larger than its assets. Ohlson's sign for debts larger than assets lowers the score again, but often not by enough: Yum! Brands sat above a 90% probability in every year from 2017 to 2024. Many such companies, McDonald's and AutoZone among them, got there after years of buying back their own shares. More than a third of their company-years sat above the cut-off, and they made up almost a fifth of all companies above it, yet only two of them were followed by a collapse.

The second trap is time. Before 2008 the riskiest fifth of the O-Score collapsed twice as often as the safest. From 2008 on, the order was gone:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the Ohlson O-Score with its nine terms, the Altman Z-Scores, the sector and the daily returns (adjusted for splits and dividends)
ohlson, altman, altman_book, sectors, returns = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ohlson.append(toolkit.models.get_ohlson_o_score())
    altman.append(toolkit.models.get_altman_z_score(method="original"))
    altman_book.append(toolkit.models.get_altman_z_score(method="non-manufacturing"))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_company_year(frames, field=None):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame = frame.xs(field, level=1).stack() if field else frame.stack().unstack(level=1)
    frame.index = pd.MultiIndex.from_tuples([(ticker, int(str(year))) for ticker, year in frame.index], names=["Ticker", "Year"])
    return frame


o = by_company_year(ohlson)
z = by_company_year(altman, "Altman Z-Score").rename("Z")
z_book = by_company_year(altman_book, "Altman Z-Score").rename("Z''")
sector = pd.concat(sectors)
returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# price errors: a jump of more than 25% after a stale week or undone within a week, data splices, illiquid months
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
month = returns.index.to_period("M")
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")  # histories of a later company with the symbol
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# the average member each day: the members at the end of the month before, equally weighted
previous = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(str(m), set()))) for m in previous.unique()}, index=returns.columns).T
average = returns.where(member.loc[previous].to_numpy()).mean(axis=1).fillna(0)

# every score from 1 May of the next year, for members outside financial companies, real estate and utilities
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in returns.columns or not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate", "Utilities"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:  # no prices before: a later company with the symbol
            continue
        two_years, one_year = returns[ticker].iloc[i : i + 504], returns[ticker].iloc[i : i + 252]
        path = (1 + two_years.fillna(0)).cumprod().loc[: two_years.last_valid_index()] if two_years.notna().any() else pd.Series(dtype=float)
        path_one = (1 + one_year.fillna(0)).cumprod().loc[: one_year.last_valid_index()] if one_year.notna().any() else pd.Series(dtype=float)
        full_year = len(returns) - i >= 252
        rows.append({
            "Ticker": ticker, "Year": year,
            "Worst": min(path.min(), 1) - 1 if len(path) and len(returns) - i >= 504 else np.nan,
            "Worst one year": min(path_one.min(), 1) - 1 if len(path_one) and full_year else np.nan,
            "Return": (1 + one_year.fillna(average.iloc[i : i + 252])).prod() - 1 if full_year else np.nan,
            "Average": (1 + average.iloc[i : i + 252]).prod() - 1 if full_year else np.nan,
        })
study = pd.DataFrame(rows).set_index(["Ticker", "Year"]).join(o).join(z).join(z_book).reset_index()
study = study[study["Ohlson O-Score"].notna() & study["Z"].notna() & study["Z''"].notna()]
study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
tested = study[study["Collapse"].notna()].astype({"Collapse": bool})

# the collapses per fifth of the O-Score up to fiscal year 2007 and from 2008, and falls of half within one year
early, late = tested[tested["Year"] <= 2007], tested[tested["Year"] >= 2008]
early_fifths = early.groupby(pd.qcut(early["Ohlson O-Score"], 5, labels=False))["Collapse"].mean()
late_fifths = late.groupby(pd.qcut(late["Ohlson O-Score"], 5, labels=False))["Collapse"].mean()
one = study[study["Worst one year"].notna()]
one_year_fifths = (one["Worst one year"] <= -0.5).groupby(pd.qcut(one["Ohlson O-Score"], 5, labels=False)).mean()

# the share of the collapses from 2008 caught by the riskiest fifth of the profit terms and of the whole O-Score
profit_weights = {"Net Income to Total Assets": -2.37, "Funds from Operations to Total Liabilities": -1.83, "Negative Income Indicator": 0.285, "Change in Net Income": -0.521}
profit_terms = sum(weight * late[term] for term, weight in profit_weights.items())
profit_caught = (pd.qcut(profit_terms, 5, labels=False)[late["Collapse"]] == 4).mean()
o_caught = (pd.qcut(late["Ohlson O-Score"], 5, labels=False)[late["Collapse"]] == 4).mean()
```
{% endcapture %}
{% include ft-chart.html id="ohs-periods" src="/assets/data/article-charts.json" label="Share of S&P 500 companies whose shares collapsed by fifth of the Ohlson O-Score, fiscal years 1990 to 2007 and 2008 to 2022, and falls of half within one year" code=code_periods mcp="For the S&P 500 members from 1990 to 2023, including companies that left the index later and leaving out financial companies, real estate and utilities, take the Ohlson O-Score on the yearly accounts. Give per fifth of the score the share of companies whose total return fell 80 percent or more within two years from 1 May of the next year, separately for fiscal years 1990 to 2007 and 2008 to 2022, and the share whose total return fell 50 percent or more within one year." %}

**For scores of 2008 and later, the riskiest fifth of the O-Score collapsed no more often than the safest.** The Z-Score kept its order over the same years, helped by the share price in it, so the collapses didn't simply stop. The profit terms kept part of their warning too: from 2008 their riskiest fifth caught about 3 in 10 collapses, against about 1 in 10 for the whole O-Score.

The third trap is the horizon. Ohlson's first model predicts bankruptcy within one year, not two. With a one-year window and a fall of half the share price as the line, the O-Score sorted no better: in every fifth, between 5 and 7 in 100 companies saw their shares halve. And the test covers large companies only. Many failures of the 1990s are missing from the data, and among small listed companies, where bankruptcies are far more common, the model may well do better.

## What This Means for a Credit Analyst

For large US companies from 1990 to 2025, the O-Score as a single probability added little. Its riskiest fifth collapsed about as often as the average member, and its cut-off flagged companies whose debts exceeded their assets after buybacks, such as Yum! Brands, next to companies in trouble. Its profit terms, on their own, did as well as the Altman Z-Score. That fits the idea behind the model, that a company that keeps losing money runs out of room, but among large companies the weight on the debt ratio drowned that out.

My reading is that the O-Score is most useful taken apart. The losses, the cash flow against debts and two loss years in a row come first, and the debt ratio is read next to how the debt came about. A high probability for a company whose debts exceed its assets after buybacks needs a different check than the same probability for a company that has lost money two years running. Next to that, for a large company the share price itself, which sits inside the Z-Score, carried information that the accounts did not.

[^ohlson]: [Ohlson, J. A. (1980). Financial Ratios and the Probabilistic Prediction of Bankruptcy. Journal of Accounting Research, 18(1), 109-131](https://doi.org/10.2307/2490395){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from December 1989 to November 2025 come from the dated index changes published by FinancialModelingPrep, as do the yearly financial statements, the company sectors and the daily prices, adjusted for splits and dividends. Data to 31 December 2025.

**How the series is built.** The score is Ohlson's first model on the yearly accounts: the log of total assets over the US GNP price deflator (1968 = 100), total liabilities, working capital and net income over total assets, current liabilities over current assets, operating cash flow over total liabilities (in place of his funds from operations), a sign for liabilities above assets, a sign for two years of losses and the change in net income. The probability is 1 / (1 + e^-O), with Ohlson's cut-off at 3.8%. Each score counts from 1 May of the year after the fiscal year, for a company that was a member at the end of April and has prices in the month before. Financial companies, real estate and utilities are left out. Only company-years that also have both Altman Z-Scores are used, so the scores are compared on the same companies: 8,048 company-years of 506 companies for fiscal years 1990 to 2022.

**What I did to it.** A collapse is a fall of 80% or more in the share price with dividends, at any point in the two years from that 1 May; a company that stopped trading counts at its last price, and the shares are followed after the company left the index. That gives 145 collapses at 84 companies. Fifths are taken over all company-years for the collapses and within each year for the returns, which are set against the equally weighted average member over the same days. The profit terms are the four terms built on net income and operating cash flow, each with Ohlson's weight. Price errors are removed as in the [Altman Z-Score article](/articles/altman-z-score-test).

**Limits.** The test covers large US companies and share price collapses, not bankruptcy filings, and many members of the 1990s have no prices or accounts in the data. Operating cash flow is a close but not exact stand-in for Ohlson's funds from operations. The sectors come from the company profiles at the end of the data, not from the year of each score, and fiscal years that end before December still count from the next 1 May.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the [Ohlson O-Score](/projects/financetoolkit/docs/models) and the Altman Z-Scores, the company profiles and the daily prices. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Ohlson, J. A. (1980). [Financial Ratios and the Probabilistic Prediction of Bankruptcy](https://doi.org/10.2307/2490395){:target="_blank"}. Journal of Accounting Research, 18(1), 109-131.
- Griffin, J. M., and Lemmon, M. L. (2002). [Book-to-Market Equity, Distress Risk, and Stock Returns](https://doi.org/10.1111/1540-6261.00497){:target="_blank"}. Journal of Finance, 57(5), 2317-2336.
- Campbell, J. Y., Hilscher, J., and Szilagyi, J. (2008). [In Search of Distress Risk](https://doi.org/10.1111/j.1540-6261.2008.01416.x){:target="_blank"}. Journal of Finance, 63(6), 2899-2939.

{% include ft-charts-script.html %}
