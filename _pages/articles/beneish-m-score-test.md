---
title: "The Beneish M-Score Tested: 34 Years of the S&P 500"
seo_title: "Beneish M-Score Tested on S&P 500 Companies Since 1990"
date: 2028-06-01 15:00:00 +0200
last_modified_at: 2028-06-01
permalink: /articles/beneish-m-score-test
excerpt: "On accounts up to 2001, S&P 500 companies with the highest Beneish M-Score trailed those with the lowest by about 15 percentage points a year. From 2002 the gap was almost gone."
description: "The Beneish M-Score tested on S&P 500 companies from 1990 to 2025: high scores trailed low ones by about 15 points a year until 2001, and hardly at all after."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Messod Beneish's score from 1999 looks for signs of earnings manipulation in the annual accounts. I tested what it said about the largest US companies, and whether their shares paid for it."
key_points:
  - "About 1 in 20 S&P 500 companies scored above Beneish's warning line of -1.78 from 1990 to 2024, and their return on assets rose the next year less often than for the rest (37% against 51%)."
  - "On accounts up to 2001, the fifth of companies with the highest score trailed the fifth with the lowest by about 15 percentage points a year. From 2002 the gap was small enough to be chance."
  - "Half of the flagged companies were among the fastest growers, and the best-known frauds of the period, such as Enron and WorldCom, are missing from the data."
cover:
  image: /assets/images/articles/beneish-m-score-test/cover.jpg
  alt: "A painting of four people around a card table: a young man on the left hides an ace of clubs behind his back, while a woman in a feathered turban and a servant pouring wine exchange glances."
  credit: "The Cheat with the Ace of Clubs, Georges de La Tour, about 1630 to 1634, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Georges_de_La_Tour_-_The_Cheat_with_the_Ace_of_Clubs_-_Google_Art_Project.jpg"
  position: "50% 40%"
  creator: "Georges de La Tour"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the spring of 1998, a group of MBA students at Cornell University went through Enron's accounts with a model built by the accounting professor Messod Beneish and concluded that the company might be manipulating its earnings.[^cornell] [^bln] Enron filed for bankruptcy more than three years later, in December 2001.

That model is the Beneish M-Score, one of the best-known checks on the quality of a company's earnings. A high score is a reason to read the accounts more closely, and no proof of fraud: Beneish found that it caught about half of the manipulators in his sample before they were found out, and it also flags many companies that did nothing wrong. The question here is the one Beneish, Charles Lee and Craig Nichols asked in 2013: do the shares of companies with a high score earn less? Among the largest US companies they did, by about 15 percentage points a year on accounts up to 2001. On accounts from 2002 onwards, the gap was small enough to be chance.

I used the members of the S&P 500 from 1990 onwards, including the companies that later left the index, and left out banks, insurers and real estate, as Beneish did. The test covers large companies and their share prices. It can't tell which of them actually manipulated their accounts.

## One in Twenty Large Companies Is Flagged

Beneish compared companies that were caught manipulating their earnings with other companies in the same industries, and found eight signs in the accounts that set them apart.[^beneish] Each one compares this year with last year, such as receivables growing faster than sales, a falling gross margin, fast sales growth and a profit that runs ahead of the cash coming in. He weighed them into one score, and a score above -1.78 marks a company whose accounts look like those of the manipulators.

Among large US companies, that line is crossed rarely:

{% capture code_flags %}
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

# the Beneish M-Score with its eight indices, the Piotroski criteria, the sector and the daily returns
beneish, piotroski, sectors, returns = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    beneish.append(toolkit.models.get_beneish_m_score())
    piotroski.append(toolkit.models.get_piotroski_score())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
beneish = pd.concat(beneish)
beneish = beneish[~beneish.index.duplicated()]
beneish.columns = [int(str(year)) for year in beneish.columns]
score = beneish.xs("Beneish M-Score", level=1)
growth = beneish.xs("Sales Growth Index", level=1)
piotroski = pd.concat(piotroski)
piotroski = piotroski[~piotroski.index.duplicated()]
piotroski.columns = [int(str(year)) for year in piotroski.columns]
roa_up = piotroski.xs("Change in Return on Assets Criteria", level=1)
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

# every score from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    full = len(returns) - i >= 252  # fiscal year 2024 has no full year of returns before the end of 2025
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in score.index or ticker not in returns.columns or year not in score.columns or pd.isna(score.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        rows.append({
            "Ticker": ticker, "Year": year, "M": score.at[ticker, year], "SGI": growth.at[ticker, year],
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market if full else np.nan,
            "ROA up next year": roa_up.at[ticker, year + 1] if ticker in roa_up.index and year + 1 in roa_up.columns else np.nan,
        })
study = pd.DataFrame(rows)
study["Flag"] = study["M"] > -1.78
# the share of members above the threshold of -1.78 in each fiscal year
flags = study.groupby("Year")["Flag"].mean()
```
{% endcapture %}
{% include ft-chart.html id="bms-flags" src="/assets/data/article-charts.json" label="Share of S&P 500 non-financial members with a Beneish M-Score above -1.78, by fiscal year, 1990 to 2024" code=code_flags mcp="For the S&P 500 members from 1990 to 2024, including companies that left the index later and leaving out financial companies and real estate, take the eight-variable Beneish M-Score on the yearly accounts. Give per fiscal year the share of members with a score above -1.78, and the number of company-years in total." %}

**In an average year about 1 in 20 of the companies in the test scored above -1.78.** The share was highest on the accounts of 1998, during the dot-com boom, when fast-growing companies were everywhere. That fits how the score is built, as sales growth is one of its eight signs, which I come back to below.

## Flagged Profits Fell Back More Often

A company that pushes its profit up with accruals, profit that is booked but not yet backed by cash, tends to see that profit fall back later. The next year's accounts of the flagged companies show this:

{% capture code_profit %}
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

# the Beneish M-Score with its eight indices, the Piotroski criteria, the sector and the daily returns
beneish, piotroski, sectors, returns = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    beneish.append(toolkit.models.get_beneish_m_score())
    piotroski.append(toolkit.models.get_piotroski_score())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
beneish = pd.concat(beneish)
beneish = beneish[~beneish.index.duplicated()]
beneish.columns = [int(str(year)) for year in beneish.columns]
score = beneish.xs("Beneish M-Score", level=1)
growth = beneish.xs("Sales Growth Index", level=1)
piotroski = pd.concat(piotroski)
piotroski = piotroski[~piotroski.index.duplicated()]
piotroski.columns = [int(str(year)) for year in piotroski.columns]
roa_up = piotroski.xs("Change in Return on Assets Criteria", level=1)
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

# every score from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    full = len(returns) - i >= 252  # fiscal year 2024 has no full year of returns before the end of 2025
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in score.index or ticker not in returns.columns or year not in score.columns or pd.isna(score.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        rows.append({
            "Ticker": ticker, "Year": year, "M": score.at[ticker, year], "SGI": growth.at[ticker, year],
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market if full else np.nan,
            "ROA up next year": roa_up.at[ticker, year + 1] if ticker in roa_up.index and year + 1 in roa_up.columns else np.nan,
        })
study = pd.DataFrame(rows)
study["Flag"] = study["M"] > -1.78
# the share of companies whose return on assets rose in the next fiscal year, flagged or not
roa = study.groupby("Flag")["ROA up next year"].mean()
```
{% endcapture %}
{% include ft-chart.html id="bms-profit" src="/assets/data/article-charts.json" label="Share of S&P 500 non-financial members whose return on assets rose in the year after the Beneish M-Score, flagged or not, fiscal years 1990 to 2024" code=code_profit mcp="For the S&P 500 members from 1990 to 2024, including companies that left the index later and leaving out financial companies and real estate, take the eight-variable Beneish M-Score on the yearly accounts. Split the companies into those with a score above -1.78 and the rest, and give per group the share that met the Change in Return on Assets Criteria of the Piotroski score in the next fiscal year." %}

**The return on assets, the profit against everything a company owns, rose the next year for 37% of the flagged companies, against 51% of the others.** So the score does point at profits that are less likely to last. It doesn't say why. A company can also be flagged after a strong year that was simply hard to repeat, which is why a flag is a reason to read the accounts and nothing more.

## High Scores Earned Less, on Average

Beneish, Lee and Nichols found that the shares of US companies with a high score earned about 10 percentage points a year less than the rest from 1993 to 2010.[^bln] To test this on large companies, I followed each company's shares for a year from 1 May after its fiscal year, when almost every annual report is out, and compared the return with dividends against the average member of the index over the same days. Each year I sorted the companies into five groups of equal size by their score:

{% capture code_returns %}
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

# the Beneish M-Score with its eight indices, the Piotroski criteria, the sector and the daily returns
beneish, piotroski, sectors, returns = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    beneish.append(toolkit.models.get_beneish_m_score())
    piotroski.append(toolkit.models.get_piotroski_score())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
beneish = pd.concat(beneish)
beneish = beneish[~beneish.index.duplicated()]
beneish.columns = [int(str(year)) for year in beneish.columns]
score = beneish.xs("Beneish M-Score", level=1)
growth = beneish.xs("Sales Growth Index", level=1)
piotroski = pd.concat(piotroski)
piotroski = piotroski[~piotroski.index.duplicated()]
piotroski.columns = [int(str(year)) for year in piotroski.columns]
roa_up = piotroski.xs("Change in Return on Assets Criteria", level=1)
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

# every score from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    full = len(returns) - i >= 252  # fiscal year 2024 has no full year of returns before the end of 2025
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in score.index or ticker not in returns.columns or year not in score.columns or pd.isna(score.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        rows.append({
            "Ticker": ticker, "Year": year, "M": score.at[ticker, year], "SGI": growth.at[ticker, year],
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market if full else np.nan,
            "ROA up next year": roa_up.at[ticker, year + 1] if ticker in roa_up.index and year + 1 in roa_up.columns else np.nan,
        })
study = pd.DataFrame(rows)
study["Flag"] = study["M"] > -1.78
# fifths on the score within each fiscal year, and the return against the average member over the year from 1 May
returns = study.dropna(subset=["Excess"]).copy()
returns["Fifth"] = returns.groupby("Year")["M"].transform(lambda m: pd.qcut(m.rank(method="first"), 5, labels=False)) + 1
by_fifth = returns.groupby(["Year", "Fifth"])["Excess"].mean().unstack().mean()
by_flag = returns.groupby(["Year", "Flag"])["Excess"].mean().unstack().mean()
```
{% endcapture %}
{% include ft-chart.html id="bms-returns" src="/assets/data/article-charts.json" label="Return against the average S&P 500 member in the year after the Beneish M-Score, by fifth and flagged or not, fiscal years 1990 to 2023" code=code_returns mcp="For the S&P 500 members from 1990 to 2024, including companies that left the index later and leaving out financial companies and real estate, take the eight-variable Beneish M-Score on the yearly accounts. Each year, sort the members into five equal groups by the score and give per group the average total return over the year from 1 May of the next year minus that of the equally weighted average member, averaged over the fiscal years 1990 to 2023. Do the same for the companies above -1.78 and the rest." %}

**The fifth with the highest scores earned about 3% a year less than the average member, and the fifth with the lowest about 3% more.** That gap of about 6 percentage points a year is too large to be chance. The flag itself did less well. Companies above -1.78 trailed the rest by under 2 points a year, a difference that could simply be chance, as few companies are flagged in any year and their returns swing widely.

## The Gap Closed After 2002

Many patterns in share prices weaken once they are published, because investors start trading on them.[^mclean] The M-Score had two such moments: Beneish's paper of 1999, and 2002, when the Sarbanes-Oxley Act, passed after the collapse of Enron and WorldCom, made chief executives and finance chiefs personally sign off on their company's accounts. The highest scores fell behind in almost every year up to 2001, and less often afterwards:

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

# the Beneish M-Score with its eight indices, the Piotroski criteria, the sector and the daily returns
beneish, piotroski, sectors, returns = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    beneish.append(toolkit.models.get_beneish_m_score())
    piotroski.append(toolkit.models.get_piotroski_score())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
beneish = pd.concat(beneish)
beneish = beneish[~beneish.index.duplicated()]
beneish.columns = [int(str(year)) for year in beneish.columns]
score = beneish.xs("Beneish M-Score", level=1)
growth = beneish.xs("Sales Growth Index", level=1)
piotroski = pd.concat(piotroski)
piotroski = piotroski[~piotroski.index.duplicated()]
piotroski.columns = [int(str(year)) for year in piotroski.columns]
roa_up = piotroski.xs("Change in Return on Assets Criteria", level=1)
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

# every score from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    full = len(returns) - i >= 252  # fiscal year 2024 has no full year of returns before the end of 2025
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in score.index or ticker not in returns.columns or year not in score.columns or pd.isna(score.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        rows.append({
            "Ticker": ticker, "Year": year, "M": score.at[ticker, year], "SGI": growth.at[ticker, year],
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market if full else np.nan,
            "ROA up next year": roa_up.at[ticker, year + 1] if ticker in roa_up.index and year + 1 in roa_up.columns else np.nan,
        })
study = pd.DataFrame(rows)
study["Flag"] = study["M"] > -1.78
# per fiscal year, the return against the average member of the highest fifth minus that of the lowest
returns = study.dropna(subset=["Excess"]).copy()
returns["Fifth"] = returns.groupby("Year")["M"].transform(lambda m: pd.qcut(m.rank(method="first"), 5, labels=False)) + 1
per_year = returns.groupby(["Year", "Fifth"])["Excess"].mean().unstack()
gap = per_year[5] - per_year[1]
before, after = gap.loc[:2001].mean(), gap.loc[2002:].mean()
fifths_before, fifths_after = per_year.loc[:2001].mean(), per_year.loc[2002:].mean()
```
{% endcapture %}
{% include ft-chart.html id="bms-years" src="/assets/data/article-charts.json" label="Return of the S&P 500 members with the highest Beneish M-Score minus those with the lowest, by fiscal year, 1990 to 2023" code=code_years mcp="For the S&P 500 members from 1990 to 2024, including companies that left the index later and leaving out financial companies and real estate, take the eight-variable Beneish M-Score on the yearly accounts. Each year, sort the members into five equal groups by the score and give per fiscal year the average total return over the year from 1 May of the next year of the highest group minus that of the lowest, from 1990 to 2023, and the average of that gap for 1990 to 2001 and 2002 to 2023." %}

**On accounts up to 2001, the highest scores trailed the lowest by about 15 percentage points a year. From 2002 the gap was about 1 point, which could simply be chance.** Beneish, Lee and Nichols found the same weakening in their data on all US stocks, where flagged companies trailed by about 15 points a year from 1993 to 2001 and by under 3 points from 2002 to 2010. My reading is that investors and auditors became far more alert to the signs the score looks for after the scandals of 2001 and 2002, and that the price of a large company took them in quickly from then on. The data shows the timing, not the reason.

## Where It Misleads: Fast Growth Sets Off the Alarm

The first trap is sales growth. Beneish included it because fast-growing companies are under more pressure to keep their growth going on paper once the real business slows. Growth on its own raises the score, so honest fast growers get flagged as well:

{% capture code_growth %}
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

# the Beneish M-Score with its eight indices, the Piotroski criteria, the sector and the daily returns
beneish, piotroski, sectors, returns = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    beneish.append(toolkit.models.get_beneish_m_score())
    piotroski.append(toolkit.models.get_piotroski_score())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
beneish = pd.concat(beneish)
beneish = beneish[~beneish.index.duplicated()]
beneish.columns = [int(str(year)) for year in beneish.columns]
score = beneish.xs("Beneish M-Score", level=1)
growth = beneish.xs("Sales Growth Index", level=1)
piotroski = pd.concat(piotroski)
piotroski = piotroski[~piotroski.index.duplicated()]
piotroski.columns = [int(str(year)) for year in piotroski.columns]
roa_up = piotroski.xs("Change in Return on Assets Criteria", level=1)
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

# every score from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    full = len(returns) - i >= 252  # fiscal year 2024 has no full year of returns before the end of 2025
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in score.index or ticker not in returns.columns or year not in score.columns or pd.isna(score.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        rows.append({
            "Ticker": ticker, "Year": year, "M": score.at[ticker, year], "SGI": growth.at[ticker, year],
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market if full else np.nan,
            "ROA up next year": roa_up.at[ticker, year + 1] if ticker in roa_up.index and year + 1 in roa_up.columns else np.nan,
        })
study = pd.DataFrame(rows)
study["Flag"] = study["M"] > -1.78
# fifths on the Sales Growth Index within each fiscal year, and the share flagged in each
study["Growth"] = study.groupby("Year")["SGI"].transform(lambda g: pd.qcut(g.rank(method="first"), 5, labels=False)) + 1
by_growth = study.groupby("Growth")["Flag"].mean()

# the sensitivity check: the score with sales growth set to no change (a Sales Growth Index of 1)
study["Flag without growth"] = study["M"] - 0.892 * (study["SGI"] - 1) > -1.78
returns = study.dropna(subset=["Excess"])
per_year = returns.groupby(["Year", "Flag without growth"])["Excess"].mean().unstack()
gap_without_growth = (per_year[True] - per_year[False]).mean()
```
{% endcapture %}
{% include ft-chart.html id="bms-growth" src="/assets/data/article-charts.json" label="Share of S&P 500 non-financial members with a Beneish M-Score above -1.78, by fifth of sales growth, fiscal years 1990 to 2024" code=code_growth mcp="For the S&P 500 members from 1990 to 2024, including companies that left the index later and leaving out financial companies and real estate, take the eight-variable Beneish M-Score on the yearly accounts. Each year, sort the members into five equal groups by the Sales Growth Index of the score and give per group the share of company-years with a score above -1.78, for the fiscal years 1990 to 2024." %}

**Half of the flagged companies were in the fastest-growing fifth of the index, where about 1 in 8 crossed the line.** That makes the sensitivity check an obvious one: with sales growth set to no change in the score, the flagged companies earned about the same as the others. Sorted into fifths on that score without growth, the highest still trailed the lowest by about 4 points a year. So the score holds more than growth alone. The warning line of -1.78, though, mostly picked out the fast growers.

The second trap is the data. The best-known manipulators of the period, Enron, WorldCom, Qwest and Computer Associates among them, were members of the S&P 500 but have no accounts in the data, so the test misses the very cases the score was built for. Where a company later corrected its accounts, the data can also hold the corrected figures. The profit of Xerox for 1998 is the figure the company restated in 2001, and the SEC charged it the next year over its accounts of 1997 to 2000.[^xerox] Of the companies the SEC charged that the data does hold, the score crossed the line for Under Armour on its accounts of 2015, when its receivables and sales grew fast,[^ua] and missed Xerox and Bristol-Myers Squibb.[^bmy] It also flagged Kraft Heinz on its accounts of 2017, but mainly because of a one-off tax gain in that year's profit, after the US tax reform, and not because of the costs the SEC looked at.[^khc] Testing whether the score catches manipulators needs the accounts as they were first published, which this data doesn't give.

## What This Means for an Earnings Quality Screen

For large US companies from 1990 to 2025, the M-Score did what an accounting score should do. Companies with a high score saw their profits fall back more often, and on accounts up to 2001 their shares earned far less than those with a low score. From 2002 the shares no longer paid for it. That fits the textbook view that a well-known, published signal gets priced in, and it says nothing against the score as a check on the accounts themselves.

My reading is that for a portfolio of large companies, the M-Score belongs with the questions an analyst asks of the accounts, next to the [Piotroski F-Score](/articles/piotroski-f-score-test) and the [Altman Z-Score](/articles/altman-z-score-test), and not in the expected return. A score above -1.78 is a reason to look at the receivables, the margins and the cash flow behind the profit, after first checking whether the company simply grew fast. Anyone who wants more from it should test it on the accounts as first published, and on the smaller companies this test leaves out.

[^bln]: [Beneish, M. D., Lee, C. M. C., and Nichols, D. C. (2013). Earnings Manipulation and Expected Returns. Financial Analysts Journal, 69(2), 57-82](https://ideas.repec.org/a/taf/ufajxx/v69y2013i2p57-82.html){:target="_blank"}
[^cornell]: [The Cornell Daily Sun, Business School Students Caught Enron Early, 29 January 2007](https://cornellsun.com/2007/01/29/business-school-students-caught-enron-early/){:target="_blank"}
[^beneish]: [Beneish, M. D. (1999). The Detection of Earnings Manipulation. Financial Analysts Journal, 55(5), 24-36](https://doi.org/10.2469/faj.v55.n5.2296){:target="_blank"}
[^mclean]: [McLean, R. D., and Pontiff, J. (2016). Does Academic Research Destroy Stock Return Predictability? Journal of Finance, 71(1), 5-32](https://doi.org/10.1111/jofi.12365){:target="_blank"}
[^xerox]: [SEC, Litigation Release 17465, Xerox, 11 April 2002](https://www.sec.gov/litigation/litreleases/lr-17465){:target="_blank"}
[^khc]: [SEC, press release 2021-174, Kraft Heinz, 3 September 2021](https://www.sec.gov/news/press-release/2021-174){:target="_blank"}
[^ua]: [SEC, press release 2021-78, Under Armour, 3 May 2021](https://www.sec.gov/news/press-release/2021-78){:target="_blank"}
[^bmy]: [SEC, press release 2004-105, Bristol-Myers Squibb, 4 August 2004](https://www.sec.gov/news/press/2004-105.htm){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from December 1989 to November 2025 come from the dated index changes published by FinancialModelingPrep, as do the yearly financial statements, the company sectors and the daily prices, adjusted for splits and dividends. Data to 31 December 2025.

**How the series is built.** The M-Score is Beneish's eight-variable model of 1999 on the yearly accounts: -4.84 + 0.92 × receivables index + 0.528 × gross margin index + 0.404 × asset quality index + 0.892 × sales growth index + 0.115 × depreciation index − 0.172 × overhead index + 4.679 × accruals to assets − 0.327 × leverage index, with accruals as net income minus operating cash flow. Each score counts from 1 May of the year after the fiscal year, for a company that was a member at the end of April and has prices in the month before, so a later company that took over a symbol is not counted. Financial companies and real estate are left out. That leaves 8,545 company-years of 554 companies for fiscal years 1990 to 2024, 459 of them above -1.78, and 8,167 company-years with a full year of returns (fiscal years 1990 to 2023).

**What I did to it.** The return over the year from 1 May is set against the equally weighted average member over the same days, and a day without a price, such as after a takeover, earns the average member. The fifths are formed on the score within each fiscal year and averaged per year, so a year with many companies counts as much as one with few. The scores are not trimmed: 36 company-years have a score below -10 or above 5, mostly from a receivables or gross margin index with a tiny denominator, and the fifths and the flag don't depend on how extreme those are. The return on assets in the next year is the Piotroski criterion of a higher return on assets than a year earlier. Price errors are removed as in the [lottery stocks article](/articles/lottery-stocks-skewness). With the five-variable model of 1997 and its threshold of -2.22, 6.9% of company-years are flagged, and they trailed the rest by about 2 percentage points a year, which could be chance.

**Limits.** The test covers large US companies only, and the share prices, not whether a company manipulated its accounts. Several of the best-known fraud cases have no accounts in the data, and some companies' figures are the restated ones. Many members of the 1990s have no prices or accounts in the data, so those years rest on the companies that survived. Fiscal years that end before December still count from the next 1 May, so their scores are a few months older. Costs are left out.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the [Beneish M-Score](/projects/financetoolkit/docs/models) and the Piotroski F-Score, the company profiles and the daily prices. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Beneish, M. D. (1999). [The Detection of Earnings Manipulation](https://doi.org/10.2469/faj.v55.n5.2296){:target="_blank"}. Financial Analysts Journal, 55(5), 24-36.
- Beneish, M. D., Lee, C. M. C., and Nichols, D. C. (2013). [Earnings Manipulation and Expected Returns](https://ideas.repec.org/a/taf/ufajxx/v69y2013i2p57-82.html){:target="_blank"}. Financial Analysts Journal, 69(2), 57-82.
- McLean, R. D., and Pontiff, J. (2016). [Does Academic Research Destroy Stock Return Predictability?](https://doi.org/10.1111/jofi.12365){:target="_blank"} Journal of Finance, 71(1), 5-32.

{% include ft-charts-script.html %}
