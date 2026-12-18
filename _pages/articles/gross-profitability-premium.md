---
title: "Does Gross Profitability Predict Returns in the S&P 500?"
seo_title: "Gross Profitability Premium Tested on the S&P 500 Since 1990"
date: 2028-06-15 15:00:00 +0200
last_modified_at: 2028-06-15
permalink: /articles/gross-profitability-premium
excerpt: "From 1990 to 2023 the S&P 500 companies with the most gross profit on their assets beat those with the least by about 2 percentage points a year, a gap that could be chance. Within each sector it was zero."
description: "Novy-Marx's gross profitability premium tested on S&P 500 companies from 1990 to 2025: a small gap that could be chance, a good hedge for value, and nothing left within sectors."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Robert Novy-Marx argued that gross profit on assets says as much about future returns as a low valuation does. I tested it on the largest US companies, on its own and next to value."
key_points:
  - "From 1990 to 2023, the fifth of S&P 500 companies with the most gross profit on their assets beat the fifth with the least by about 2 percentage points a year, a gap that could simply be chance."
  - "Profitability and value moved in opposite directions in 27 of 34 years, so ranking on both together earned about 7 points a year up to 2009, though nothing after that, when value stopped working."
  - "Within each sector the gap was zero: in large companies gross profitability mostly tells a retailer from a utility."
cover:
  image: /assets/images/articles/gross-profitability-premium/cover.jpg
  alt: "A painting of a market woman in a straw hat and red sleeves reaching across a stall piled with cabbages, melons, grapes, carrots and bread, with a cow and a man behind her."
  credit: "Pieter Aertsen, Market Woman at a Vegetable Stand, 1567, Gemäldegalerie Berlin, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:1567_Aertsen_Marktfrau_am_Gemuesestand_anagoria.JPG"
  position: "50% 30%"
  creator: "Pieter Aertsen"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2013, the economist Robert Novy-Marx published a measure of profit that is about as simple as accounting gets: revenue minus the cost of the goods sold, divided by the company's total assets. He found that this gross profitability predicted share returns about as well as a low price-to-book ratio, the classic sign of a value share, and that it worked best right next to it.[^novy]

Did it hold for the largest US companies? On its own, only a little. From 1990 to 2023 the fifth of S&P 500 companies with the most gross profit on their assets beat the fifth with the least by about 2 percentage points a year, a gap that could simply be chance. It was more useful as a partner for value investing, and within each sector the gap disappeared.

Profitable companies are no secret, so their shares usually cost more, and a higher price normally means a lower return later. Novy-Marx's point was that the profitable ones earned more anyway. I used the members of the S&P 500 from 1990 onwards, including the companies that later left the index, and left out banks, insurers and real estate, as he did. The test covers large companies, weighs each one equally and leaves out trading costs.

## Profitable Companies Did a Little Better at Three Times the Price

Novy-Marx chose gross profit because it sits at the top of the income statement. Further down, profit is reduced by spending that is really an investment, such as advertising and research, and by interest and taxes. Gross profit on assets says how much a company's assets earn before those choices.

I sorted the companies each year into five groups of equal size on that measure and followed them for a year from 1 May, when almost every annual report is out. The return with dividends is set against that of the average member of the index. The most profitable fifth came out ahead, though not by much:

{% capture code_fifths %}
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

# gross profitability, gross margin, return on assets, price to book, the sector and the daily returns
gross, margin, roa, price_to_book, sectors, returns = [], [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    gross.append(toolkit.ratios.get_gross_profitability())
    margin.append(toolkit.ratios.get_gross_margin())
    roa.append(toolkit.ratios.get_return_on_assets())
    price_to_book.append(toolkit.ratios.get_price_to_book_ratio())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_year(frames):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


gross, margin, roa, price_to_book = by_year(gross), by_year(margin), by_year(roa), by_year(price_to_book)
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


def get(frame, ticker, year):
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    full = len(returns) - i >= 252  # fiscal year 2024 has no full year of returns before the end of 2025
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if pd.isna(get(gross, ticker, year)) or ticker not in returns.columns:
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        ratio = get(price_to_book, ticker, year)
        rows.append({
            "Ticker": ticker, "Year": year, "Sector": sector[ticker], "GPA": get(gross, ticker, year),
            "Margin": get(margin, ticker, year), "ROA": get(roa, ticker, year),
            "BM": 1 / ratio if ratio > 0 else np.nan,
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market if full else np.nan,
        })
study = pd.DataFrame(rows)


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


def fifth_gap(frame, column):
    """The average return against the average member per fiscal year and fifth, and the highest minus the lowest fifth."""
    frame = frame.dropna(subset=[column])
    fifth = frame.groupby("Year")[column].transform(fifths)
    per_year = frame.assign(Fifth=fifth).groupby(["Year", "Fifth"])["Excess"].mean().unstack()
    return per_year, per_year[5] - per_year[1]


followed = study.dropna(subset=["Excess"])

# the return against the average member over the year from 1 May, by fifth of gross profitability
per_year, gap = fifth_gap(followed, "GPA")
by_fifth = per_year.mean()
most_minus_least = gap.mean()

# the median price-to-book ratio per fifth of gross profitability
study["Fifth"] = study.groupby("Year")["GPA"].transform(fifths)
median_price_to_book = 1 / study.groupby("Fifth")["BM"].median()
```
{% endcapture %}
{% include ft-chart.html id="gpr-fifths" src="/assets/data/article-charts.json" label="Return against the average S&P 500 member in the year after the accounts, and the price-to-book ratio, by fifth of gross profitability, fiscal years 1990 to 2023" code=code_fifths mcp="For the S&P 500 members from 1990 to 2023, including companies that left the index later and leaving out financial companies and real estate, take the gross profitability of Novy-Marx on the yearly accounts. Each year, sort the members into five equal groups by it and give per group the average total return over the year from 1 May of the next year minus that of the equally weighted average member, averaged over the fiscal years, and the median price-to-book ratio per group." %}

**The most profitable fifth beat the least profitable by about 2 percentage points a year, and it was ahead in 19 of the 34 years.** That is the direction Novy-Marx found, but it is too small and too uneven to tell apart from chance. His own result for the largest US stocks, about 3 points a year from 1963 to 2010, was not firmly beyond chance either.

These were also the expensive shares. In the typical year the most profitable fifth traded at about three times the price-to-book ratio of the least profitable fifth. A low price is supposed to be what earns the extra return. Over these years the cheapest fifth of the index did beat the most expensive, by about 2.5 points a year, though that too could be chance. Sorted on profitability, the expensive shares did slightly better. That fits what Novy-Marx found and also the wider evidence on [quality shares](/articles/quality-factor-returns), which uses all US companies and a measure of profit lower down the income statement.

## Profitability Paid in the Years Value Did Not

Because profitable companies are the expensive ones, a profitability strategy is close to the opposite of a value strategy, which buys the shares with the highest book value for their price. That is why Novy-Marx's title calls it the other side of value. The two took turns:

{% capture code_value %}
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

# gross profitability, gross margin, return on assets, price to book, the sector and the daily returns
gross, margin, roa, price_to_book, sectors, returns = [], [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    gross.append(toolkit.ratios.get_gross_profitability())
    margin.append(toolkit.ratios.get_gross_margin())
    roa.append(toolkit.ratios.get_return_on_assets())
    price_to_book.append(toolkit.ratios.get_price_to_book_ratio())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_year(frames):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


gross, margin, roa, price_to_book = by_year(gross), by_year(margin), by_year(roa), by_year(price_to_book)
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


def get(frame, ticker, year):
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    full = len(returns) - i >= 252  # fiscal year 2024 has no full year of returns before the end of 2025
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if pd.isna(get(gross, ticker, year)) or ticker not in returns.columns:
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        ratio = get(price_to_book, ticker, year)
        rows.append({
            "Ticker": ticker, "Year": year, "Sector": sector[ticker], "GPA": get(gross, ticker, year),
            "Margin": get(margin, ticker, year), "ROA": get(roa, ticker, year),
            "BM": 1 / ratio if ratio > 0 else np.nan,
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market if full else np.nan,
        })
study = pd.DataFrame(rows)


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


def fifth_gap(frame, column):
    """The average return against the average member per fiscal year and fifth, and the highest minus the lowest fifth."""
    frame = frame.dropna(subset=[column])
    fifth = frame.groupby("Year")[column].transform(fifths)
    per_year = frame.assign(Fifth=fifth).groupby(["Year", "Fifth"])["Excess"].mean().unstack()
    return per_year, per_year[5] - per_year[1]


followed = study.dropna(subset=["Excess"])

# per fiscal year, the most minus the least profitable fifth and the cheapest minus the most expensive fifth
both = followed.dropna(subset=["BM"])
_, profitability = fifth_gap(both, "GPA")
_, value = fifth_gap(both, "BM")
correlation = profitability.corr(value)
opposite = ((profitability > 0) != (value > 0)).sum()

# the yearly swings of each and of a half-half mix
mix = (profitability + value) / 2
swings = pd.Series({"Profitability": profitability.std(), "Value": value.std(), "Half and half": mix.std()})
```
{% endcapture %}
{% include ft-chart.html id="gpr-value" src="/assets/data/article-charts.json" label="Return of the most minus the least profitable fifth and of value minus growth among S&P 500 non-financial members, by fiscal year, 1990 to 2023" code=code_value mcp="For the S&P 500 members from 1990 to 2023, including companies that left the index later and leaving out financial companies and real estate, take the gross profitability of Novy-Marx and the price-to-book ratio on the yearly accounts. Each year, give the average total return over the year from 1 May of the next year, against the equally weighted average member, of the most minus the least profitable fifth and of the fifth with the lowest price to book minus the fifth with the highest, and the correlation between the two." %}

**In 27 of the 34 years, profitability and value pointed in opposite directions.** In the late 1990s, when expensive technology and growth shares ran up, the profitable companies won by a wide margin and value lost. When that boom collapsed after 2000, value won it back.

Correlation measures how closely two series move together, from 1 for always together to -1 for always apart. Here it was -0.57, the same figure Novy-Marx found for all US stocks. A portfolio split half and half between the two strategies earned about as much as either, and swung less than half as much from year to year as value on its own did. In this data, that was the most useful thing about the measure.

## Ranking on Both Worked Until 2009

Novy-Marx also tested a simple version for the 500 largest US companies: rank every company on profitability and on cheapness, add the two ranks, and set the companies at the top against those at the bottom. In his data that earned about 7 points a year. On S&P 500 members it did about the same in the years his paper covered, and not after:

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

# gross profitability, gross margin, return on assets, price to book, the sector and the daily returns
gross, margin, roa, price_to_book, sectors, returns = [], [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    gross.append(toolkit.ratios.get_gross_profitability())
    margin.append(toolkit.ratios.get_gross_margin())
    roa.append(toolkit.ratios.get_return_on_assets())
    price_to_book.append(toolkit.ratios.get_price_to_book_ratio())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_year(frames):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


gross, margin, roa, price_to_book = by_year(gross), by_year(margin), by_year(roa), by_year(price_to_book)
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


def get(frame, ticker, year):
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    full = len(returns) - i >= 252  # fiscal year 2024 has no full year of returns before the end of 2025
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if pd.isna(get(gross, ticker, year)) or ticker not in returns.columns:
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        ratio = get(price_to_book, ticker, year)
        rows.append({
            "Ticker": ticker, "Year": year, "Sector": sector[ticker], "GPA": get(gross, ticker, year),
            "Margin": get(margin, ticker, year), "ROA": get(roa, ticker, year),
            "BM": 1 / ratio if ratio > 0 else np.nan,
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market if full else np.nan,
        })
study = pd.DataFrame(rows)


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


def fifth_gap(frame, column):
    """The average return against the average member per fiscal year and fifth, and the highest minus the lowest fifth."""
    frame = frame.dropna(subset=[column])
    fifth = frame.groupby("Year")[column].transform(fifths)
    per_year = frame.assign(Fifth=fifth).groupby(["Year", "Fifth"])["Excess"].mean().unstack()
    return per_year, per_year[5] - per_year[1]


followed = study.dropna(subset=["Excess"])

# Novy-Marx's large-company strategy: rank on gross profitability and book-to-market, add the ranks,
# and take the 30% with the highest sum minus the 30% with the lowest
both = followed.dropna(subset=["GPA", "BM"])
score = both.groupby("Year")["GPA"].rank(pct=True) + both.groupby("Year")["BM"].rank(pct=True)
position = score.groupby(both["Year"]).rank(pct=True)
combined = both[position > 0.7].groupby("Year")["Excess"].mean() - both[position <= 0.3].groupby("Year")["Excess"].mean()

# the most minus the least profitable fifth, the cheapest minus the most expensive fifth, and the combination,
# in the fiscal years inside his sample (to 2009, followed to April 2011) and after
_, profitability = fifth_gap(followed, "GPA")
_, value = fifth_gap(both, "BM")
gaps = pd.DataFrame({"Profitability": profitability, "Value": value, "Combined": combined})
before, after = gaps.loc[:2009].mean(), gaps.loc[2010:].mean()
```
{% endcapture %}
{% include ft-chart.html id="gpr-years" src="/assets/data/article-charts.json" label="Return of the S&P 500 non-financial members with the highest combined rank on gross profitability and book-to-market minus those with the lowest, by fiscal year, 1990 to 2023" code=code_years mcp="For the S&P 500 members from 1990 to 2023, including companies that left the index later and leaving out financial companies and real estate, take the gross profitability of Novy-Marx and the price-to-book ratio on the yearly accounts. Each year, rank the members on gross profitability and on book to market, add the two ranks and give the average total return over the year from 1 May of the next year, against the equally weighted average member, of the 30 percent with the highest sum minus the 30 percent with the lowest, and the average for 1990 to 2009 and 2010 to 2023." %}

**On accounts up to 2009, the last ones his data could follow, ranking on both earned about 7 percentage points a year. From 2010 it earned nothing.** The profitability half didn't cause the fall: on its own it did a little better after 2009 than before, still by an amount that could be chance. The value half went from a gain of about 7 points a year to a loss of about 3.5.

That loss overlaps the long stretch from 2007 to 2020 in which cheap US shares fell behind expensive ones, the subject of the [value premium article](/articles/value-premium-drawdown). Many patterns in share prices weaken once they are published, because investors start to trade on them.[^mclean] Profitability held up after the paper appeared. My reading is that the combination stopped working because value did, though the data shows the timing, not the reason.

## Where It Misleads: The Gap Is a Sector Gap

The largest trap is what the measure picks up in large companies. A supermarket turns its assets over many times a year and a power company owns power plants, so their gross profit on assets differs for reasons that have nothing to do with how well each is run. In the typical year a consumer staples company earned about four times as much gross profit on its assets as a utility did, and utilities made up a quarter of the least profitable fifth. Comparing each company only with others in its own sector changes the picture:

{% capture code_checks %}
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

# gross profitability, gross margin, return on assets, price to book, the sector and the daily returns
gross, margin, roa, price_to_book, sectors, returns = [], [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    gross.append(toolkit.ratios.get_gross_profitability())
    margin.append(toolkit.ratios.get_gross_margin())
    roa.append(toolkit.ratios.get_return_on_assets())
    price_to_book.append(toolkit.ratios.get_price_to_book_ratio())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_year(frames):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


gross, margin, roa, price_to_book = by_year(gross), by_year(margin), by_year(roa), by_year(price_to_book)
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


def get(frame, ticker, year):
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    full = len(returns) - i >= 252  # fiscal year 2024 has no full year of returns before the end of 2025
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if pd.isna(get(gross, ticker, year)) or ticker not in returns.columns:
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        ratio = get(price_to_book, ticker, year)
        rows.append({
            "Ticker": ticker, "Year": year, "Sector": sector[ticker], "GPA": get(gross, ticker, year),
            "Margin": get(margin, ticker, year), "ROA": get(roa, ticker, year),
            "BM": 1 / ratio if ratio > 0 else np.nan,
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market if full else np.nan,
        })
study = pd.DataFrame(rows)


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


def fifth_gap(frame, column):
    """The average return against the average member per fiscal year and fifth, and the highest minus the lowest fifth."""
    frame = frame.dropna(subset=[column])
    fifth = frame.groupby("Year")[column].transform(fifths)
    per_year = frame.assign(Fifth=fifth).groupby(["Year", "Fifth"])["Excess"].mean().unstack()
    return per_year, per_year[5] - per_year[1]


followed = study.dropna(subset=["Excess"])

# the most minus the least profitable fifth on gross profitability, gross margin and return on assets
_, gross_gap = fifth_gap(followed, "GPA")
_, margin_gap = fifth_gap(followed, "Margin")
_, net_gap = fifth_gap(followed, "ROA")

# the same within each sector with at least ten companies in the year
rank = followed.groupby(["Year", "Sector"])["GPA"].transform(lambda v: fifths(v) if v.notna().sum() >= 10 else pd.Series(np.nan, index=v.index))
per_sector = followed.assign(Fifth=rank).dropna(subset=["Fifth"]).groupby(["Year", "Fifth"])["Excess"].mean().unstack()
sector_gap = per_sector[5] - per_sector[1]

checks = pd.Series({"Gross profit": gross_gap.mean(), "Within sector": sector_gap.mean(), "Gross margin": margin_gap.mean(), "Net profit": net_gap.mean()})
median_by_sector = study.groupby("Sector")["GPA"].median().sort_values(ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="gpr-checks" src="/assets/data/article-charts.json" label="Return of the most minus the least profitable fifth of S&P 500 non-financial members, sorted four ways, and the median gross profitability by sector, fiscal years 1990 to 2023" code=code_checks mcp="For the S&P 500 members from 1990 to 2023, including companies that left the index later and leaving out financial companies and real estate, take the gross profitability of Novy-Marx, the gross margin and the return on assets on the yearly accounts. Give the average yearly return gap, against the equally weighted average member over the year from 1 May of the next year, between the highest and the lowest fifth: sorted on gross profitability, on gross profitability within each sector, on gross margin and on return on assets, and the median gross profitability per sector." %}

**Within each sector, the most profitable fifth did no better than the least profitable.** The small gap over the whole index came from which sectors happened to do well in those years. My reading is that in large companies the measure mostly sorts business models. Novy-Marx found the reverse in all US stocks: taking out the industry average made his measure stronger.

The second trap is how much depends on the exact definition. Gross profit over sales, the gross margin, showed no gap at all. Net profit on assets pointed the wrong way, with the least profitable fifth doing best. That last result supports Novy-Marx's argument for starting at the top of the income statement. Ray Ball and his co-authors later found that subtracting the selling and administrative costs as well predicts returns better still.[^ball]

The third trap is in the setup. The test weighs each company equally, leaves out trading costs and covers only large companies, so a pattern that lives mostly in smaller companies would not show here.

## What This Means for a Profitability Screen

The textbook view is that a cheap share earns more than an expensive one, and that a company's profitability is already in its price. This test doesn't overturn either. The profitable companies were the expensive ones, and their extra return in the S&P 500 was about 2 points a year, small enough to be chance and gone within sectors. What did hold up is the reason Novy-Marx gave for using the measure next to value: the two strategies won in different years, so together they swung far less than value alone.

For a portfolio of large companies, my reading is that gross profitability belongs in a value screen as a check that a cheap company is not cheap because its business earns little, and that it should be compared within a sector, never across them. On its own it is not an expected return. The combination earned about 7 points a year up to 2009 and nothing after it, so what would change this conclusion is value coming back, more than any change in profitability.

[^novy]: [Novy-Marx, R. (2013). The Other Side of Value: The Gross Profitability Premium. Journal of Financial Economics, 108(1), 1-28](https://doi.org/10.1016/j.jfineco.2013.01.003){:target="_blank"}
[^mclean]: [McLean, R. D., and Pontiff, J. (2016). Does Academic Research Destroy Stock Return Predictability? Journal of Finance, 71(1), 5-32](https://doi.org/10.1111/jofi.12365){:target="_blank"}
[^ball]: [Ball, R., Gerakos, J., Linnainmaa, J. T., and Nikolaev, V. V. (2015). Deflating Profitability. Journal of Financial Economics, 117(2), 225-248](https://doi.org/10.1016/j.jfineco.2015.02.004){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from December 1989 to November 2025 come from the dated index changes published by FinancialModelingPrep, as do the yearly financial statements, the company sectors and the daily prices, adjusted for splits and dividends. Data to 31 December 2025.

**How the series is built.** Gross profitability is Novy-Marx's (2013) measure: revenue minus the cost of goods sold, over the total assets at the end of the fiscal year. The price-to-book ratio is the market value of the shares over the book value of equity at the end of the fiscal year, and book-to-market is one over it, for positive book values only. Each ratio counts from 1 May of the year after the fiscal year, for a company that was a member at the end of April and has prices in the month before. Financial companies and real estate are left out. That leaves 9,572 company-years of 568 companies for fiscal years 1990 to 2024, and 9,169 company-years with a full year of returns (fiscal years 1990 to 2023), between 130 and 405 a year.

**What I did to it.** The return over the year from 1 May is set against the equally weighted average member over the same days, and a day without a price, such as after a takeover, earns the average member. The fifths are formed within each fiscal year and averaged per year, so a year with many companies counts as much as one with few. Value is the fifth with the highest book-to-market ratio minus the fifth with the lowest. The combined strategy adds each company's percentile rank on gross profitability and on book-to-market and sets the 30% with the highest sum against the 30% with the lowest. Fiscal year 2009, followed from May 2010 to April 2011, is the last one inside Novy-Marx's sample, which ends in December 2010. Price errors are removed as in the [lottery stocks article](/articles/lottery-stocks-skewness).

**Limits.** Novy-Marx weighs companies by their market value, forms his portfolios at the end of June and uses a market value six months old. This test weighs them equally, starts on 1 May and uses the price at the end of the fiscal year. It covers large US companies only, before trading costs, and uses broad sectors where he used 49 industries. Many members of the 1990s have no prices or accounts in the data, so those years rest on the companies that survived, and some companies' figures are the restated ones. What a company counts as the cost of goods sold differs between companies, which moves the measure for reasons unrelated to profit.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the [gross profitability](/projects/financetoolkit/docs/ratios), the gross margin, the return on assets, the price-to-book ratio, the company profiles and the daily prices. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Novy-Marx, R. (2013). [The Other Side of Value: The Gross Profitability Premium](https://doi.org/10.1016/j.jfineco.2013.01.003){:target="_blank"}. Journal of Financial Economics, 108(1), 1-28.
- Ball, R., Gerakos, J., Linnainmaa, J. T., and Nikolaev, V. V. (2015). [Deflating Profitability](https://doi.org/10.1016/j.jfineco.2015.02.004){:target="_blank"}. Journal of Financial Economics, 117(2), 225-248.
- Asness, C. S., Frazzini, A., and Pedersen, L. H. (2019). [Quality Minus Junk](https://doi.org/10.1007/s11142-018-9470-2){:target="_blank"}. Review of Accounting Studies, 24(1), 34-112.

{% include ft-charts-script.html %}
