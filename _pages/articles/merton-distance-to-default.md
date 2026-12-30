---
title: "Merton's Distance to Default Tested: Who, Not When"
seo_title: "Merton Distance to Default Tested on S&P 500 Companies, 1990-2025"
date: 2036-11-11 15:00:00 +0100
last_modified_at: 2036-11-11
permalink: /articles/merton-distance-to-default
excerpt: "Ranked within each year, Merton's distance to default put 60% of the later share price collapses of large US companies in its riskiest fifth, more than the Altman Z-Score. Its level gave no warning of when they would come."
description: "Merton's distance to default tested on S&P 500 companies, 1990 to 2025: it ranked the shares that later collapsed better than the Z-Score, but its level missed 2007."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Robert Merton's 1974 model reads a company's default risk from its share price and its debt. I tested whether it picked out the large US companies whose shares later collapsed, and whether it saw them coming."
key_points:
  - "Ranked within each year, the riskiest fifth of large US companies by Merton's distance to default held 60% of the later share price collapses from 1990 to 2025, against 47% for the Altman Z-Score."
  - "Share volatility alone flagged 51%, a gap with the full model that could be chance, but among the most volatile companies the half with more debt collapsed almost three times as often."
  - "The level gave no warning: the scores of fiscal 2006 were among the safest since 1990, and one in six of those companies saw its shares collapse in the crisis that followed."
cover:
  image: /assets/images/articles/merton-distance-to-default/cover.jpg
  alt: "A large boulder balanced on a narrow column of red sandstone against a deep blue sky with white clouds, with desert shrubs and loose rocks on the slope below."
  credit: "Arches National Park (Balanced Rock), Vulturesong, 2022, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Arches_National_Park_-_HCP_-_November_10,_2022_-_015.jpg"
  position: "50% 35%"
  creator: "Vulturesong"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

At the end of 2006 the median large US company sat almost 13 standard deviations away from default, by the measure that Robert Merton's model gives. Only three years since 1990 looked safer. In the two years from the spring of 2007, the shares of 37 of the 232 companies in my test lost 80% or more of their value.

Did the distance to default pick out the companies whose shares later collapsed? Ranked against each other within each year, it did better than any other measure I tested: the riskiest fifth of S&P 500 companies held three in five of the later collapses, against fewer than half for the Altman Z-Score. Most of that came from the volatility of the shares, and the level of the measure said little about when the collapses would come. For a credit analyst it is a good way to rank companies and a poor way to time them.

The textbook view is that a company with more debt and more volatile assets is closer to default, and the data agrees with it. As in my tests of the [Altman Z-Score](/articles/altman-z-score-test) and the [Ohlson O-Score](/articles/ohlson-o-score-test), I count share price collapses rather than bankruptcy filings, which the data misses for many companies: a fall of 80% or more within two years. The test covers the members of the S&P 500 from 1990 onwards, including the companies that later left the index, without banks, insurers, real estate and utilities.

## Default Risk Read From the Share Price

Robert Merton published the model in 1974, a year after Black and Scholes priced the stock option.[^merton] His idea was that the shareholders of a company with debt own an option on its assets: if the assets are worth more than the debt when it falls due, they keep the difference, and if not, they walk away and the lenders take over. The value of the assets and how much it swings can't be seen, but the model solves both from the market value of the shares and their volatility. The distance to default then counts how many standard deviations the assets lie above the debt one year ahead, with the short-term debt plus half of the long-term debt as the line, the convention of the Moody's KMV model.

Because it moves with the share price, the measure dropped in every market crash:

{% capture code_level %}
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

# the Merton distance to default (solved and naive), the Ohlson O-Score, the Altman Z-Score, the sector and the daily returns (adjusted for splits and dividends)
merton, naive, ohlson, altman, sectors, returns = [], [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    merton.append(toolkit.models.get_merton_distance_to_default())
    naive.append(toolkit.models.get_merton_distance_to_default(method="naive"))
    ohlson.append(toolkit.models.get_ohlson_o_score())
    altman.append(toolkit.models.get_altman_z_score(method="original"))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_company_year(frames, field=None):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame = frame.xs(field, level=1).stack() if field else frame.stack().unstack(level=1)
    frame.index = pd.MultiIndex.from_tuples([(ticker, int(str(year))) for ticker, year in frame.index], names=["Ticker", "Year"])
    return frame


o = by_company_year(ohlson, "Ohlson O-Score").rename("O")
merton_dd = by_company_year(merton)
naive_dd = by_company_year(naive, "Distance to Default").rename("Naive DD")
z = by_company_year(altman, "Altman Z-Score").rename("Z")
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
study = pd.DataFrame(rows).set_index(["Ticker", "Year"]).join(o).join(z).join(merton_dd).join(naive_dd).reset_index()
study["Leverage"] = study["Default Point"] / (study["Equity Value"] + study["Default Point"])
study.loc[study["Default Point"] == 0, ["Distance to Default", "Naive DD"]] = np.inf  # no debt: the safest
study = study.dropna(subset=["O", "Z", "Distance to Default", "Naive DD", "Equity Volatility", "Leverage"])
study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
tested = study[study["Collapse"].notna()].astype({"Collapse": bool})

# the median distance to default and the median share volatility per fiscal year
median = study.groupby("Year")["Distance to Default"].median()
volatility = study.groupby("Year")["Equity Volatility"].median()
```
{% endcapture %}
{% include ft-chart.html id="mdd-level" src="/assets/data/article-charts.json" label="Median Merton distance to default of S&P 500 non-financial companies, fiscal years 1990 to 2024" code=code_level mcp="For the S&P 500 members at each year-end from 1990 to 2024, including companies that left the index later and leaving out financial companies, real estate and utilities, take the Merton distance to default on the yearly accounts. Give per fiscal year the median Distance to Default and the median Equity Volatility." %}

**The median fell below 6 in 2000, 2008 and 2020, the years of the dot-com crash, the financial crisis and the pandemic, and stood above 12 in the calm years before the financial crisis.** An accounting score only moves when the accounts do, after a loss or new debt. The distance to default moves with the market every day, which is why banks use it next to credit ratings. Whether risk really swings that much from one year to the next is a different question, and it comes back below.

## Ranked Within Each Year, It Flagged Three in Five Collapses

To test the warning, I ranked the companies of each year by their distance to default, cut them into five groups of equal size and followed the shares for two years from the spring after the accounts came out. I did the same for share volatility alone, for debt alone and for the two accounting scores, all on the same companies and years:

{% capture code_caught %}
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

# the Merton distance to default (solved and naive), the Ohlson O-Score, the Altman Z-Score, the sector and the daily returns (adjusted for splits and dividends)
merton, naive, ohlson, altman, sectors, returns = [], [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    merton.append(toolkit.models.get_merton_distance_to_default())
    naive.append(toolkit.models.get_merton_distance_to_default(method="naive"))
    ohlson.append(toolkit.models.get_ohlson_o_score())
    altman.append(toolkit.models.get_altman_z_score(method="original"))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_company_year(frames, field=None):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame = frame.xs(field, level=1).stack() if field else frame.stack().unstack(level=1)
    frame.index = pd.MultiIndex.from_tuples([(ticker, int(str(year))) for ticker, year in frame.index], names=["Ticker", "Year"])
    return frame


o = by_company_year(ohlson, "Ohlson O-Score").rename("O")
merton_dd = by_company_year(merton)
naive_dd = by_company_year(naive, "Distance to Default").rename("Naive DD")
z = by_company_year(altman, "Altman Z-Score").rename("Z")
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
study = pd.DataFrame(rows).set_index(["Ticker", "Year"]).join(o).join(z).join(merton_dd).join(naive_dd).reset_index()
study["Leverage"] = study["Default Point"] / (study["Equity Value"] + study["Default Point"])
study.loc[study["Default Point"] == 0, ["Distance to Default", "Naive DD"]] = np.inf  # no debt: the safest
study = study.dropna(subset=["O", "Z", "Distance to Default", "Naive DD", "Equity Volatility", "Leverage"])
study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
tested = study[study["Collapse"].notna()].astype({"Collapse": bool})

# the riskiest fifth of each measure within each fiscal year, and the share of all collapses that sat in it
risk = {
    "Merton distance to default": -tested["Distance to Default"], "Naive distance to default": -tested["Naive DD"],
    "Share volatility alone": tested["Equity Volatility"], "Debt alone": tested["Leverage"],
    "Altman Z-Score": -tested["Z"], "Ohlson O-Score": tested["O"],
}


def fifth(score):
    return score.groupby(tested["Year"]).transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False))


caught = pd.Series({name: (fifth(score)[tested["Collapse"]] == 4).mean() for name, score in risk.items()}).sort_values()
by_fifth = tested.groupby(fifth(risk["Merton distance to default"]))["Collapse"].mean()
```
{% endcapture %}
{% include ft-chart.html id="mdd-caught" src="/assets/data/article-charts.json" label="Share of all share price collapses of S&P 500 companies that sat in the riskiest fifth of the Merton distance to default, share volatility, debt and the Altman and Ohlson scores, fiscal years 1990 to 2022" code=code_caught mcp="For the S&P 500 members from 1990 to 2022, including companies that left the index later and leaving out financial companies, real estate and utilities, take the Merton distance to default (merton and naive), the original Altman Z-Score and the Ohlson O-Score on the yearly accounts. Find the companies whose total return fell 80 percent or more within two years from 1 May of the next year, and give the share of them that sat in the riskiest fifth of each fiscal year by each score, by Equity Volatility alone and by the Default Point over the Default Point plus the Equity Value." %}

**The riskiest fifth by distance to default held 60% of all collapses, three times what a measure that knew nothing would catch and more than the 47% of the Altman Z-Score.** In that fifth about 5 in 100 companies saw their shares collapse, against about 1 in 200 in the two safest fifths. The gap with the Z-Score and with debt alone is too large to be chance. The naive version of Sudheer Bharath and Tyler Shumway, which skips the solving and simply adds up the share value and the debt, did almost as well. In their own test on bankruptcies it even did slightly better than the full model.[^naive]

Holding the riskiest fifth didn't cost investors anything. In the year after the score it earned a little more than the average company, a difference that could simply be chance. Maria Vassalou and Yuhang Xing found that default risk earned a premium in US shares, but mostly among small companies with low valuations, which this test of large companies doesn't cover.

## Share Volatility Did Most of the Work, Debt Added to It

Share volatility alone, the swings of the share price over the past year, put 51% of the collapses in its riskiest fifth. The full model did better, but by a margin that could simply be chance. Part of that is mechanical: a share that swings a lot is more likely to fall by 80%, whatever the reason. The question for Merton's model is whether the debt adds anything on top. Within each band of volatility, the companies with more debt collapsed far more often:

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

# the Merton distance to default (solved and naive), the Ohlson O-Score, the Altman Z-Score, the sector and the daily returns (adjusted for splits and dividends)
merton, naive, ohlson, altman, sectors, returns = [], [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    merton.append(toolkit.models.get_merton_distance_to_default())
    naive.append(toolkit.models.get_merton_distance_to_default(method="naive"))
    ohlson.append(toolkit.models.get_ohlson_o_score())
    altman.append(toolkit.models.get_altman_z_score(method="original"))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_company_year(frames, field=None):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame = frame.xs(field, level=1).stack() if field else frame.stack().unstack(level=1)
    frame.index = pd.MultiIndex.from_tuples([(ticker, int(str(year))) for ticker, year in frame.index], names=["Ticker", "Year"])
    return frame


o = by_company_year(ohlson, "Ohlson O-Score").rename("O")
merton_dd = by_company_year(merton)
naive_dd = by_company_year(naive, "Distance to Default").rename("Naive DD")
z = by_company_year(altman, "Altman Z-Score").rename("Z")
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
study = pd.DataFrame(rows).set_index(["Ticker", "Year"]).join(o).join(z).join(merton_dd).join(naive_dd).reset_index()
study["Leverage"] = study["Default Point"] / (study["Equity Value"] + study["Default Point"])
study.loc[study["Default Point"] == 0, ["Distance to Default", "Naive DD"]] = np.inf  # no debt: the safest
study = study.dropna(subset=["O", "Z", "Distance to Default", "Naive DD", "Equity Volatility", "Leverage"])
study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
tested = study[study["Collapse"].notna()].astype({"Collapse": bool})

# fifths of share volatility within each fiscal year, split into the half with less and the half with more debt
volatility_fifth = tested.groupby("Year")["Equity Volatility"].transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False))
more_debt = tested.groupby(["Year", volatility_fifth])["Leverage"].transform(lambda x: x.rank(method="first") > len(x) / 2)
grid = tested.groupby([volatility_fifth, more_debt])["Collapse"].mean().unstack()
```
{% endcapture %}
{% include ft-chart.html id="mdd-debt" src="/assets/data/article-charts.json" label="Share of S&P 500 companies whose shares collapsed within two years, by fifth of share volatility and half of debt, fiscal years 1990 to 2022" code=code_debt mcp="For the S&P 500 members from 1990 to 2022, including companies that left the index later and leaving out financial companies, real estate and utilities, take the Merton distance to default on the yearly accounts. Within each fiscal year, sort the companies into fifths of Equity Volatility and split each fifth into the half with the lower and the half with the higher Default Point over the Default Point plus the Equity Value. Give per group the share of companies whose total return fell 80 percent or more within two years from 1 May of the next year." %}

**Among the most volatile fifth, the half with more debt saw its shares collapse almost three times as often as the half with less, 6.7% against 2.4%.** The same held in every band. Debt alone caught only 40% of the collapses, because the debt of a large company often belongs to a steady business that can carry it. Next to a share price that swings a lot, it mattered a great deal.

That is the logic of Merton's model: the volatility says how far the assets can move in a year, and the debt says where the floor is. My reading is that the model adds little to share volatility for ranking large companies, but it explains why some volatile companies fail and others don't.

## Where It Misleads: The Calmest Years Came Before the Collapses

The first trap is the level. The collapses came in waves, and the waves followed the years in which companies looked safest:

{% capture code_years %}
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

# the Merton distance to default (solved and naive), the Ohlson O-Score, the Altman Z-Score, the sector and the daily returns (adjusted for splits and dividends)
merton, naive, ohlson, altman, sectors, returns = [], [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    merton.append(toolkit.models.get_merton_distance_to_default())
    naive.append(toolkit.models.get_merton_distance_to_default(method="naive"))
    ohlson.append(toolkit.models.get_ohlson_o_score())
    altman.append(toolkit.models.get_altman_z_score(method="original"))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_company_year(frames, field=None):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame = frame.xs(field, level=1).stack() if field else frame.stack().unstack(level=1)
    frame.index = pd.MultiIndex.from_tuples([(ticker, int(str(year))) for ticker, year in frame.index], names=["Ticker", "Year"])
    return frame


o = by_company_year(ohlson, "Ohlson O-Score").rename("O")
merton_dd = by_company_year(merton)
naive_dd = by_company_year(naive, "Distance to Default").rename("Naive DD")
z = by_company_year(altman, "Altman Z-Score").rename("Z")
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
study = pd.DataFrame(rows).set_index(["Ticker", "Year"]).join(o).join(z).join(merton_dd).join(naive_dd).reset_index()
study["Leverage"] = study["Default Point"] / (study["Equity Value"] + study["Default Point"])
study.loc[study["Default Point"] == 0, ["Distance to Default", "Naive DD"]] = np.inf  # no debt: the safest
study = study.dropna(subset=["O", "Z", "Distance to Default", "Naive DD", "Equity Volatility", "Leverage"])
study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
tested = study[study["Collapse"].notna()].astype({"Collapse": bool})

# the share of companies whose shares collapsed per fiscal year of the score
by_year = tested.groupby("Year")["Collapse"].mean()

# the riskiest fifth within each fiscal year against the riskiest fifth of all fiscal years together
scores = {"Merton distance to default": -tested["Distance to Default"], "Share volatility alone": tested["Equity Volatility"], "Altman Z-Score": -tested["Z"]}
within = {name: (score.groupby(tested["Year"]).transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False))[tested["Collapse"]] == 4).mean() for name, score in scores.items()}
across = {name: (pd.qcut(score.rank(method="first"), 5, labels=False)[tested["Collapse"]] == 4).mean() for name, score in scores.items()}

# the riskiest fifth within each year without the scores of fiscal 2006 and 2007
rest = tested[~tested["Year"].isin([2006, 2007])]
without_crisis = (rest.groupby("Year")["Distance to Default"].transform(lambda x: pd.qcut((-x).rank(method="first"), 5, labels=False))[rest["Collapse"]] == 4).mean()
```
{% endcapture %}
{% include ft-chart.html id="mdd-years" src="/assets/data/article-charts.json" label="Share of S&P 500 companies whose shares collapsed within two years by fiscal year of the score, and the share of collapses in the riskiest fifth ranked within and across years, fiscal years 1990 to 2022" code=code_years mcp="For the S&P 500 members from 1990 to 2022, including companies that left the index later and leaving out financial companies, real estate and utilities, take the Merton distance to default and the original Altman Z-Score on the yearly accounts. Give per fiscal year the share of companies whose total return fell 80 percent or more within two years from 1 May of the next year, and the share of those collapses in the riskiest fifth of the Distance to Default, the Equity Volatility and the Z-Score, ranked within each fiscal year and across all fiscal years together." %}

**The scores of fiscal 2006, among the safest of any year, were followed by one in six companies collapsing, and those of fiscal 2008, the riskiest of all, by none.** The first were taken in the spring of 2007 and followed through the financial crisis. The second were taken in the spring of 2009, close to the low of the market, and followed through the recovery. The same happened on a smaller scale with the calm scores of fiscal 2017, followed by the pandemic crash of early 2020. Share volatility is lowest when markets are calm, and the model takes low volatility as a sign of safety. Ranked across all years together, the riskiest fifth held only 37% of the collapses.

The second trap is that two years carry much of the result: the scores of fiscal 2006 and 2007 hold 61 of the 142 collapses. Without them the riskiest fifth still held about three in five, so the ranking doesn't depend on the financial crisis. For the scores of fiscal 2008 and later it held two in three, where the Ohlson O-Score lost its order in the same years.

The third trap is the probability itself. The model turns the distance into a probability of default, but under the assumptions of option pricing, not as a forecast of how often companies fail. At a distance of 13 standard deviations that probability is practically zero, and in fiscal 2006 that number would have told a credit analyst nothing about the next two years.

## What This Means for a Credit Analyst

For large US companies from 1990 to 2025, the distance to default ranked the companies whose shares later collapsed better than the Altman Z-Score and the Ohlson O-Score. Most of that came from share volatility, and debt made the difference among the companies whose shares swung the most. A naive version that a spreadsheet can calculate did almost as well, which suggests that the value of Merton's model lies in how it combines volatility and debt. Solving its equations added little.

Its level is a different matter. The measure was at its highest just before the financial crisis and at its lowest just before the recovery, so a high reading across the market mostly measured how calm markets were, and in 2007 that calm came just before the crisis. My reading is to use it to rank companies against each other on the same day, next to the accounts, and to keep a separate view on how calm the market is.

[^merton]: [Merton, R. C. (1974). On the Pricing of Corporate Debt: The Risk Structure of Interest Rates. Journal of Finance, 29(2), 449-470](https://doi.org/10.1111/j.1540-6261.1974.tb03058.x){:target="_blank"}
[^naive]: [Bharath, S. T., and Shumway, T. (2008). Forecasting Default with the Merton Distance to Default Model. Review of Financial Studies, 21(3), 1339-1369](https://doi.org/10.1093/rfs/hhn044){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from December 1989 to November 2025 come from the dated index changes published by FinancialModelingPrep, as do the yearly financial statements, the company sectors and the daily prices, adjusted for splits and dividends. Data to 31 December 2025.

**How the series is built.** The distance to default is Merton's model solved on the last trading day of each fiscal year, with the market value of the shares, the volatility of their daily returns over the past 252 trading days, the short-term debt plus half of the long-term debt as the default point, a one-year horizon and the 10-year Treasury yield as the risk-free rate. The naive version is that of Bharath and Shumway (2008). Debt alone is the default point over the default point plus the market value of the shares. Each score counts from 1 May of the year after the fiscal year, for a company that was a member at the end of April and has prices in the month before. Financial companies, real estate and utilities are left out. Only company-years with every measure are used, so all of them are compared on the same companies: 7,896 company-years of 505 companies for fiscal years 1990 to 2022, with 142 collapses at 84 companies.

**What I did to it.** A collapse is a fall of 80% or more in the share price with dividends, at any point in the two years from that 1 May; a company that stopped trading counts at its last price, and the shares are followed after the company left the index. A company without debt has no default point and counts as the safest. Fifths are taken within each fiscal year, and for the second tab of the last chart also over all company-years together. The gaps between the measures are tested with a bootstrap by company. The next-year return of each fifth is set against the equally weighted average member over the same days. Price errors are removed as in the [Altman Z-Score article](/articles/altman-z-score-test).

**Limits.** The test covers large US companies and share price collapses, not bankruptcy filings, and many members of the 1990s have no prices or accounts in the data. The score is taken at the end of the fiscal year, about four months before the clock starts; with the share price and volatility of 30 April instead, the naive version flagged 60% of the collapses rather than 56%. The sectors come from the company profiles at the end of the data, not from the year of each score.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the [Merton distance to default](/projects/financetoolkit/docs/models/merton-distance-to-default), the Altman Z-Score and the Ohlson O-Score, the company profiles and the daily prices. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Merton, R. C. (1974). [On the Pricing of Corporate Debt: The Risk Structure of Interest Rates](https://doi.org/10.1111/j.1540-6261.1974.tb03058.x){:target="_blank"}. Journal of Finance, 29(2), 449-470.
- Bharath, S. T., and Shumway, T. (2008). [Forecasting Default with the Merton Distance to Default Model](https://doi.org/10.1093/rfs/hhn044){:target="_blank"}. Review of Financial Studies, 21(3), 1339-1369.
- Vassalou, M., and Xing, Y. (2004). [Default Risk in Equity Returns](https://doi.org/10.1111/j.1540-6261.2004.00650.x){:target="_blank"}. Journal of Finance, 59(2), 831-868.

{% include ft-charts-script.html %}
