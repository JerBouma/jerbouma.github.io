---
title: "Does the Altman Z-Score Work? 36 Years of the S&P 500"
seo_title: "Altman Z-Score Tested on S&P 500 Companies Since 1990"
date: 2028-05-18 15:00:00 +0200
last_modified_at: 2028-05-18
permalink: /articles/altman-z-score-test
excerpt: "Large US companies in the Altman Z-Score's distress zone lost 80% or more within two years about four times as often as those in the safe zone. But 96 in 100 of them never did, and a low score paid no extra return."
description: "The Altman Z-Score tested on S&P 500 companies from 1990 to 2025: distress-zone firms collapsed four times as often, yet most warnings were false alarms."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Edward Altman's 1968 score is one of the best-known tools in credit analysis, built on manufacturers that went bankrupt. I tested how well it picked out the large US companies whose shares later collapsed."
key_points:
  - "In the S&P 500 from 1990 to 2025, about 4% of the companies in the distress zone lost 80% or more of their value within two years, against about 1% of those in the safe zone."
  - "Most warnings were false alarms: 96 in 100 distress-zone companies never collapsed, and about a third of all collapses started in the safe zone, most of them in the crashes of 2008 and 2020."
  - "A low score paid no extra return. Companies in the distress zone swung far more in the year after but earned about the same as the average member."
cover:
  image: /assets/images/articles/altman-z-score-test/cover.jpg
  alt: "An engraving of a crowded prison cell with stone walls and a barred window, where a seated man in debt is pressed by his jailer and family while a woman faints."
  credit: "A Rake's Progress, Plate 7, The Prison Scene, William Hogarth, 1735, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:William_Hogarth_-_A_Rake%27s_Progress,_Plate_7,_The_Prison_Scene_-_Google_Art_Project.jpg"
  position: "50% 50%"
  creator: "William Hogarth"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of 2006 Ford's Altman Z-Score was 0.95, deep in what Altman called the distress zone. In the two years that followed, while the financial crisis took hold, its shares lost 84% of their value. General Motors and Chrysler went bankrupt in 2009, and Ford came through without the federal rescue loans its two rivals took. Its score had been in the distress zone in every year since 1990, and it stayed there up to 2024.

Did the Z-score pick out the large companies that later collapsed? In the S&P 500 from 1990 to 2025 it ranked them in the right order. Companies in the distress zone lost 80% or more of their value within two years about four times as often as companies in the safe zone. But most warnings were false alarms: 96 in 100 distress-zone companies never collapsed, and a third of all collapses started in the safe zone. For a credit analyst that makes the score a useful first sort and a poor list of names to avoid.

The textbook claim is that a low score means a higher risk of failure, and the data agrees with it. What the test can't do is count bankruptcies. Many of the famous failures, such as Enron, WorldCom and Kmart, are missing from the data, so the outcome I measure is a collapse of the share price, a fall of 80% or more at any point in the two years after the score. I tested it on the members of the S&P 500 from 1990 onwards, including the companies that later left the index, without banks, insurers, real estate and utilities.

## Five Ratios From the Annual Accounts

Edward Altman built the score in 1968 from 66 US manufacturers, half of which had gone bankrupt.[^altman] He took five ratios from their accounts and weighed them into the one number that best separated the failed companies from the others: working capital, retained earnings, operating profit and sales, each against total assets, and the market value of the shares against total liabilities. A score below 1.81 puts a company in the distress zone, one of 2.99 or more in the safe zone, and the range in between is the grey zone.

About one in six large companies sat in the distress zone in a normal year, and more after a market fall:

{% capture code_zones %}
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

# the Altman Z-Score on the yearly accounts, the sector and the daily returns (adjusted for splits and dividends)
scores, sectors, returns = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    scores.append(toolkit.models.get_altman_z_score(method="original"))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
z = pd.concat(scores)
z = z[~z.index.duplicated()].xs("Altman Z-Score", level=1)
z.columns = [int(str(year)) for year in z.columns]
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
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in z.index or ticker not in returns.columns or year not in z.columns or pd.isna(z.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:  # no prices before: a later company with the symbol
            continue
        two_years = returns[ticker].iloc[i : i + 504]
        last = two_years.last_valid_index()
        path = (1 + two_years.fillna(0)).cumprod().loc[:last] if last is not None else pd.Series(dtype=float)
        one_year = len(returns) - i >= 252
        rows.append({
            "Ticker": ticker, "Year": year, "Sector": sector[ticker], "Z": z.at[ticker, year],
            "Worst": min(path.min(), 1) - 1 if len(path) and len(returns) - i >= 504 else np.nan,
            "Return": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 if one_year else np.nan,
            "Average": (1 + average.iloc[i : i + 252]).prod() - 1 if one_year else np.nan,
        })
study = pd.DataFrame(rows)
study["Zone"] = pd.cut(study["Z"], [-np.inf, 1.81, 2.99, np.inf], labels=["Distress", "Grey", "Safe"], right=False)
study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
sample = study[study["Sector"] != "Utilities"]

# the share of the companies in each zone per fiscal year
zone_share = sample.groupby("Year")["Zone"].value_counts(normalize=True).unstack()[["Distress", "Grey", "Safe"]]
```
{% endcapture %}
{% include ft-chart.html id="alz-zones" src="/assets/data/article-charts.json" label="Share of S&P 500 non-financial companies in the distress, grey and safe zones of the Altman Z-Score, fiscal years 1990 to 2024" code=code_zones mcp="For the S&P 500 members at each year-end from 1990 to 2024, including companies that left the index later, take the Altman Z-Score with zone=true on the yearly accounts. Leave out financial companies, real estate and utilities, and give per fiscal year the share of the companies in the distress, grey and safe zones." %}

**The share in the distress zone moved between about one in nine and more than one in five.** It jumped at the end of 2002, after the dot-com bubble had burst, and at the end of 2008, in the financial crisis. That is the fourth ratio at work: the market value of the shares sits in the score, so a falling share price lowers it before anything changes in the accounts. The rise of the late 2010s came from the accounts instead, while share prices were high: sales and working capital fell against total assets.

This makes the Z-score partly a market signal. A company can drop into the distress zone because its shares fell, and climb out again when they recover, while its balance sheet stays the same.

## Low Scores Collapsed Four Times as Often

To test the warning, I started the clock on 1 May of the year after each fiscal year, when the annual report of almost every company is out, and followed the shares for two years. The lower the score, the more often they collapsed:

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

# the Altman Z-Score on the yearly accounts, the sector and the daily returns (adjusted for splits and dividends)
scores, sectors, returns = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    scores.append(toolkit.models.get_altman_z_score(method="original"))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
z = pd.concat(scores)
z = z[~z.index.duplicated()].xs("Altman Z-Score", level=1)
z.columns = [int(str(year)) for year in z.columns]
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
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in z.index or ticker not in returns.columns or year not in z.columns or pd.isna(z.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:  # no prices before: a later company with the symbol
            continue
        two_years = returns[ticker].iloc[i : i + 504]
        last = two_years.last_valid_index()
        path = (1 + two_years.fillna(0)).cumprod().loc[:last] if last is not None else pd.Series(dtype=float)
        one_year = len(returns) - i >= 252
        rows.append({
            "Ticker": ticker, "Year": year, "Sector": sector[ticker], "Z": z.at[ticker, year],
            "Worst": min(path.min(), 1) - 1 if len(path) and len(returns) - i >= 504 else np.nan,
            "Return": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 if one_year else np.nan,
            "Average": (1 + average.iloc[i : i + 252]).prod() - 1 if one_year else np.nan,
        })
study = pd.DataFrame(rows)
study["Zone"] = pd.cut(study["Z"], [-np.inf, 1.81, 2.99, np.inf], labels=["Distress", "Grey", "Safe"], right=False)
study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
sample = study[study["Sector"] != "Utilities"]

# the share of the companies whose shares fell 80% or more within two years, by zone and by tenth of the score
tested = sample[sample["Collapse"].notna()].astype({"Collapse": bool})
by_zone = tested.groupby("Zone", observed=True)["Collapse"].mean()
by_tenth = tested.groupby(pd.qcut(tested["Z"], 10, labels=False))["Collapse"].mean()
```
{% endcapture %}
{% include ft-chart.html id="alz-collapse" src="/assets/data/article-charts.json" label="Share of S&P 500 companies whose shares fell 80 percent or more within two years, by Altman Z-Score zone and tenth, fiscal years 1990 to 2022" code=code_collapse mcp="For the S&P 500 members from 1990 to 2022, including companies that left the index later and leaving out financial companies, real estate and utilities, take the Altman Z-Score with zone=true on the yearly accounts. From 1 May of the next year, check whether the total return of each company fell 80 percent or more at any point in the next two years, and give the share of companies that did per zone and per tenth of the score." %}

**In the distress zone about 4 in 100 companies lost 80% or more of their value within two years, against about 1 in 100 in the safe zone.** The lowest tenth of scores did worst of all, with about one collapse in twenty. The grey zone sat in between, as Altman's cut-offs would predict.

The order breaks down at the top. The highest scores include technology companies at the end of the 1990s, when their market value was so high that it lifted the score just before the dot-com bubble burst in 2000. That is the same market term at work again, this time in the other direction.

## Most Warnings Were False Alarms

Four in 100 also means that 96 in 100 distress-zone companies never collapsed. Seen from the other side, fewer than four in ten of all collapses started in the distress zone.

Ford shows how long a warning can last. Its score stayed in the distress zone for 35 years, and its shares collapsed only once, in the crisis. My reading is that the loans of its car-finance arm, which sit on its balance sheet, keep the score low without saying much about the carmaker itself.

The collapses came in bunches, and most of them in two market crashes:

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

# the Altman Z-Score on the yearly accounts, the sector and the daily returns (adjusted for splits and dividends)
scores, sectors, returns = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    scores.append(toolkit.models.get_altman_z_score(method="original"))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
z = pd.concat(scores)
z = z[~z.index.duplicated()].xs("Altman Z-Score", level=1)
z.columns = [int(str(year)) for year in z.columns]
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
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in z.index or ticker not in returns.columns or year not in z.columns or pd.isna(z.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:  # no prices before: a later company with the symbol
            continue
        two_years = returns[ticker].iloc[i : i + 504]
        last = two_years.last_valid_index()
        path = (1 + two_years.fillna(0)).cumprod().loc[:last] if last is not None else pd.Series(dtype=float)
        one_year = len(returns) - i >= 252
        rows.append({
            "Ticker": ticker, "Year": year, "Sector": sector[ticker], "Z": z.at[ticker, year],
            "Worst": min(path.min(), 1) - 1 if len(path) and len(returns) - i >= 504 else np.nan,
            "Return": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 if one_year else np.nan,
            "Average": (1 + average.iloc[i : i + 252]).prod() - 1 if one_year else np.nan,
        })
study = pd.DataFrame(rows)
study["Zone"] = pd.cut(study["Z"], [-np.inf, 1.81, 2.99, np.inf], labels=["Distress", "Grey", "Safe"], right=False)
study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
sample = study[study["Sector"] != "Utilities"]

# the number of collapses by fiscal year of the score and its zone
tested = sample[sample["Collapse"].notna()].astype({"Collapse": bool})
collapses = tested[tested["Collapse"]].groupby(["Year", "Zone"], observed=True).size().unstack().reindex(range(1990, 2023)).fillna(0)
```
{% endcapture %}
{% include ft-chart.html id="alz-years" src="/assets/data/article-charts.json" label="Number of S&P 500 companies whose shares fell 80 percent or more within two years, by fiscal year and zone of the Altman Z-Score, 1990 to 2022" code=code_years mcp="For the S&P 500 members from 1990 to 2022, including companies that left the index later and leaving out financial companies, real estate and utilities, take the Altman Z-Score with zone=true on the yearly accounts. Count per fiscal year and zone the companies whose total return fell 80 percent or more at any point in the two years from 1 May of the next year." %}

**About two-thirds of the collapses followed the scores of 2006, 2007, 2017 and 2018, the years just before the financial crisis and the pandemic.** In those falls a safe score was little help. Retailers, homebuilders, steelmakers and oil-service companies with sound accounts lost most of their value within months, because their business dried up with the economy.

The score says which companies are weak if the economy turns. It can't say when that happens, and outside a crash a large company in the distress zone usually carried on.

## A Low Score Paid No Extra Return

The textbook view is that investors are paid for the risk they take. If distress risk were that kind of risk, shares with low scores should earn more on average. Ilia Dichev found the opposite among all US stocks: from 1980, companies with a high risk of bankruptcy earned less than average.[^dichev] John Campbell, Jens Hilscher and Jan Szilagyi found the same with a broader measure of failure risk, and called the low returns anomalous.[^chs]

Among large companies, the year after the score looked like this:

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

# the Altman Z-Score on the yearly accounts, the sector and the daily returns (adjusted for splits and dividends)
scores, sectors, returns = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    scores.append(toolkit.models.get_altman_z_score(method="original"))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
z = pd.concat(scores)
z = z[~z.index.duplicated()].xs("Altman Z-Score", level=1)
z.columns = [int(str(year)) for year in z.columns]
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
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in z.index or ticker not in returns.columns or year not in z.columns or pd.isna(z.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:  # no prices before: a later company with the symbol
            continue
        two_years = returns[ticker].iloc[i : i + 504]
        last = two_years.last_valid_index()
        path = (1 + two_years.fillna(0)).cumprod().loc[:last] if last is not None else pd.Series(dtype=float)
        one_year = len(returns) - i >= 252
        rows.append({
            "Ticker": ticker, "Year": year, "Sector": sector[ticker], "Z": z.at[ticker, year],
            "Worst": min(path.min(), 1) - 1 if len(path) and len(returns) - i >= 504 else np.nan,
            "Return": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 if one_year else np.nan,
            "Average": (1 + average.iloc[i : i + 252]).prod() - 1 if one_year else np.nan,
        })
study = pd.DataFrame(rows)
study["Zone"] = pd.cut(study["Z"], [-np.inf, 1.81, 2.99, np.inf], labels=["Distress", "Grey", "Safe"], right=False)
study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
sample = study[study["Sector"] != "Utilities"]

# the return with dividends in the year from 1 May after the fiscal year, against the average member, and its spread, by zone
paid = sample[sample["Return"].notna()]
by_zone = paid.groupby("Zone", observed=True)[["Return", "Average"]].mean()
spread = paid.groupby("Zone", observed=True)["Return"].std()
```
{% endcapture %}
{% include ft-chart.html id="alz-returns" src="/assets/data/article-charts.json" label="Return in the year after the Altman Z-Score by zone against the average S&P 500 member, and the spread of those returns, fiscal years 1990 to 2023" code=code_returns mcp="For the S&P 500 members from 1990 to 2023, including companies that left the index later and leaving out financial companies, real estate and utilities, take the Altman Z-Score with zone=true on the yearly accounts. Give per zone the average total return over the year from 1 May of the next year, the return of the equally weighted average member over the same year, and the standard deviation of the returns." %}

**Companies in the distress zone earned about the same as the average member in the year after, with far wider swings.** The spread of their returns was about a third larger than in the safe zone. The small lead the distress zone had over the safe zone could simply be chance.

That doesn't overturn the link between risk and return. The risk investors are paid for is the risk they can't spread away, the fall of the whole market. Whether one company fails is mostly its own story, and a spread portfolio holds enough companies to absorb it. Large companies, where failure is rare, show neither the reward nor the shortfall that Dichev found in the wider market.

## Where It Misleads: The Score Was Built for Factories

The first trap is the type of company. Altman built the score on manufacturers, and other businesses land in the distress zone for reasons that have nothing to do with distress:

{% capture code_sectors %}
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

# the Altman Z-Score on the yearly accounts, the sector and the daily returns (adjusted for splits and dividends)
scores, sectors, returns = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    scores.append(toolkit.models.get_altman_z_score(method="original"))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
z = pd.concat(scores)
z = z[~z.index.duplicated()].xs("Altman Z-Score", level=1)
z.columns = [int(str(year)) for year in z.columns]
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
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in z.index or ticker not in returns.columns or year not in z.columns or pd.isna(z.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:  # no prices before: a later company with the symbol
            continue
        two_years = returns[ticker].iloc[i : i + 504]
        last = two_years.last_valid_index()
        path = (1 + two_years.fillna(0)).cumprod().loc[:last] if last is not None else pd.Series(dtype=float)
        one_year = len(returns) - i >= 252
        rows.append({
            "Ticker": ticker, "Year": year, "Sector": sector[ticker], "Z": z.at[ticker, year],
            "Worst": min(path.min(), 1) - 1 if len(path) and len(returns) - i >= 504 else np.nan,
            "Return": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 if one_year else np.nan,
            "Average": (1 + average.iloc[i : i + 252]).prod() - 1 if one_year else np.nan,
        })
study = pd.DataFrame(rows)
study["Zone"] = pd.cut(study["Z"], [-np.inf, 1.81, 2.99, np.inf], labels=["Distress", "Grey", "Safe"], right=False)
study["Collapse"] = (study["Worst"] <= -0.8).where(study["Worst"].notna())
sample = study[study["Sector"] != "Utilities"]

# the share of company-years in the distress zone by sector, utilities included
in_distress = study.groupby("Sector")["Zone"].apply(lambda zone: (zone == "Distress").mean()).sort_values()
```
{% endcapture %}
{% include ft-chart.html id="alz-sectors" src="/assets/data/article-charts.json" label="Share of S&P 500 non-financial companies in the distress zone of the Altman Z-Score by sector, fiscal years 1990 to 2024" code=code_sectors mcp="For the S&P 500 members from 1990 to 2024, including companies that left the index later and leaving out financial companies and real estate, take the Altman Z-Score with zone=true on the yearly accounts and give per sector the share of company-years in the distress zone." %}

**Almost every utility sat in the distress zone, every year.** A power or water company has large fixed assets and low sales against them, and it borrows a lot because its income is regulated and steady. Telecom and media companies came next, with about half of their years in the zone. That is why I left utilities out of the test: for them the zone says nothing about failure.

The second trap is the data. The companies that failed are the ones most likely to be missing. Of the S&P 500 members at the end of 1990, the data has prices for only about a third, and of the members at the end of 2000 for about half. Enron, WorldCom and Kmart have no prices and no accounts at all. The collapse rates of the 1990s are therefore based on the companies that survived long enough to stay in the data, and the real rates were probably higher.

The third trap is the crash years. With so many collapses in 2008 and 2020, those two falls could carry the whole result. They don't: before 2008 and after it, distress-zone companies collapsed three to five times as often as safe-zone ones.

The book-value version of the score, the Z''-Score that Altman later made for companies outside manufacturing, leaves the share price out. It put the companies in the same order, but its distress zone held only about a quarter of the collapses. Part of what the original score catches is a share price that has already started to fall.

## What This Means for a Credit Screen

For large US companies from 1990 to 2025, the Altman Z-Score sorted risk in the right order. A company in the distress zone was about four times as likely to see its shares collapse within two years as one in the safe zone, in the decades before 2008 and after it. That fits Altman's claim, decades after he made it and on the largest companies in the US market.

As a list of names to sell or to avoid lending to, it was weak. Nearly all distress-zone companies came through, a third of the collapses came from the safe zone, and the warnings bunched in market crashes that the score could not time. My reading is that it works best as a first sort, read per sector and next to the share price and the economy, with the companies it flags then checked on cash flow, debt maturities and the dividend. By the time a board cuts the dividend, [most of the fall in the share price has usually happened](/articles/dividend-cut-returns). As a source of extra return it showed nothing: investors in large companies were not paid for holding the ones with low scores.

[^altman]: [Altman, E. I. (1968). Financial Ratios, Discriminant Analysis and the Prediction of Corporate Bankruptcy. Journal of Finance, 23(4), 589-609](https://doi.org/10.1111/j.1540-6261.1968.tb00843.x){:target="_blank"}
[^dichev]: [Dichev, I. D. (1998). Is the Risk of Bankruptcy a Systematic Risk? Journal of Finance, 53(3), 1131-1147](https://doi.org/10.1111/0022-1082.00046){:target="_blank"}
[^chs]: [Campbell, J. Y., Hilscher, J., and Szilagyi, J. (2008). In Search of Distress Risk. Journal of Finance, 63(6), 2899-2939](https://doi.org/10.1111/j.1540-6261.2008.01416.x){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from December 1989 to November 2025 come from the dated index changes published by FinancialModelingPrep, as do the yearly financial statements, the company sectors and the daily prices, adjusted for splits and dividends. Data to 31 December 2025.

**How the series is built.** The score is Altman's original 1968 model on the yearly accounts: working capital, retained earnings, operating profit (EBIT) and sales, each over total assets, and the market value of the shares at the end of the fiscal year over total liabilities. A score below 1.81 is the distress zone, 2.99 or more the safe zone. Each score counts from 1 May of the year after the fiscal year, for a company that was a member at the end of April and has prices in the month before, so a later company that took over a symbol is not counted. Financial companies and real estate are left out, and utilities in all but the sector chart. That leaves 8,069 company-years of 508 companies for fiscal years 1990 to 2022.

**What I did to it.** A collapse is a fall of 80% or more in the share price with dividends, at any point in the two years from that 1 May. A company that stopped trading counts at its last price, and the shares are followed after the company left the index. That gives 147 collapses at 85 companies. The return in the year after is set against the equally weighted average member over the same days, and a day without a price, such as after a takeover, earns the average member. Price errors are removed as in the [lottery stocks article](/articles/lottery-stocks-skewness). The book-value check uses the non-manufacturing model with its own cut-offs of 1.10 and 2.60.

**Limits.** The test covers large US companies and share price collapses, not bankruptcy filings. Many members of the 1990s, and most of the best-known failures, have no prices or accounts in the data, so the collapse rates of the early years rest on the survivors. Fiscal years that end before December still count from the next 1 May, so their scores are a few months older. The sectors come from the company profiles at the end of the data, not from the year of each score. For what credit markets paid for default risk over the same decades, see [credit spreads and defaults](/articles/credit-spread-default-history).

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the [Altman Z-Score](/projects/financetoolkit/docs/models), the company profiles and the daily prices. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Altman, E. I. (1968). [Financial Ratios, Discriminant Analysis and the Prediction of Corporate Bankruptcy](https://doi.org/10.1111/j.1540-6261.1968.tb00843.x){:target="_blank"}. Journal of Finance, 23(4), 589-609.
- Dichev, I. D. (1998). [Is the Risk of Bankruptcy a Systematic Risk?](https://doi.org/10.1111/0022-1082.00046){:target="_blank"} Journal of Finance, 53(3), 1131-1147.
- Campbell, J. Y., Hilscher, J., and Szilagyi, J. (2008). [In Search of Distress Risk](https://doi.org/10.1111/j.1540-6261.2008.01416.x){:target="_blank"}. Journal of Finance, 63(6), 2899-2939.

{% include ft-charts-script.html %}
