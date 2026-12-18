---
title: "The Accruals Anomaly Tested: 34 Years of the S&P 500"
seo_title: "Accruals Anomaly Tested on S&P 500 Companies Since 1990"
date: 2028-06-08 15:00:00 +0200
last_modified_at: 2028-06-08
permalink: /articles/accruals-anomaly
excerpt: "On accounts up to 2001, the S&P 500 companies with the lowest accruals beat those with the highest by about 8 percentage points a year. From 2002 the gap was gone."
description: "Sloan's accruals anomaly tested on S&P 500 companies from 1990 to 2025: low accruals beat high ones by about 8 points a year until 2001, and not after."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Richard Sloan showed in 1996 that profit without cash behind it tends to fall back, and that share prices didn't see it coming. I tested whether that held for the largest US companies."
key_points:
  - "Among S&P 500 companies with about the same profit, 52% of those with high accruals saw their return on assets fall the next year, against 48% of those with low accruals (1990 to 2024)."
  - "On accounts up to 2001, the fifth of companies with the lowest accruals beat the fifth with the highest by about 8 percentage points a year. From 2002 the gap was gone."
  - "Over all 34 years the gap was about 2 points a year, small enough to be chance, and without the dot-com years the early gap shrinks to about 6 points."
cover:
  image: /assets/images/articles/accruals-anomaly/cover.jpg
  alt: "A painting of the friar Luca Pacioli in a grey habit, holding a pointer, with a young man in a fur-trimmed coat behind him and a glass polyhedron half filled with water hanging on the left."
  credit: "Portrait of Luca Pacioli, attributed to Jacopo de' Barbari, about 1500, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Jacopo_de_Barbari_(attributed)_-_Portrait_of_Fra_Luca_Pacioli.png"
  position: "50% 30%"
  creator: "Jacopo de' Barbari (attributed)"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In July 1996, the accounting professor Richard Sloan published a simple test. He sorted US companies every year by how much of their profit was booked without cash coming in yet, and bought the tenth with the least while selling the tenth with the most. From 1962 to 1991 that earned 10.4% a year, and it made money in 28 of the 30 years.[^sloan]

That finding became known as the accruals anomaly, and it rests on an idea every analyst learns early, that profit backed by cash is worth more than profit that only exists on paper. The question here is whether it held for the largest US companies, and whether it lasted once everyone could read about it. It did, by about 8 percentage points a year on accounts up to 2001. From the accounts of 2002, the year after Enron's collapse, the gap was gone, and over all 34 years it is small enough to be chance.

I used the members of the S&P 500 from 1990 onwards, including the companies that later left the index, and left out banks, insurers and real estate, as Sloan did. The test covers large companies and their share prices, before trading costs.

## Profit Without Cash Fell Back a Little More Often

Accruals are the part of profit that is not yet cash: sales made on credit that still sit in receivables, stock that is built up, and costs such as depreciation that are booked without money going out that year. Sloan measured them from the balance sheet and set them against the company's average total assets. A typical S&P 500 company has accruals of about -4% of its assets, as depreciation pulls the figure below zero. A company far above that is reporting a profit that its cash flow has not caught up with.

Profits that are high tend to come down anyway, and companies with high accruals often had a strong year. So the fair comparison is between companies with about the same profit. Within each group, the ones with high accruals saw it slip more often:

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

# the accruals ratios, the return on assets, the sales growth, the sector and the daily returns
accruals, roa, growth, sectors, returns = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    accruals.append(toolkit.models.get_accruals_ratio())
    roa.append(toolkit.ratios.get_return_on_assets())
    growth.append(toolkit.models.get_beneish_m_score().xs("Sales Growth Index", level=1))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_year(frames):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


accruals = by_year(accruals)
sloan = accruals.xs("Balance Sheet Accruals Ratio", level=1)
broad = accruals.xs("Cash Flow Accruals Ratio", level=1)
roa = by_year(roa)
growth = by_year(growth)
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


# every accruals ratio from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    full = len(returns) - i >= 252  # fiscal year 2024 has no full year of returns before the end of 2025
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if pd.isna(get(sloan, ticker, year)) or ticker not in returns.columns:
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        rows.append({
            "Ticker": ticker, "Year": year, "Sector": sector[ticker], "Accruals": get(sloan, ticker, year),
            "Broad": get(broad, ticker, year), "ROA": get(roa, ticker, year), "ROA next": get(roa, ticker, year + 1),
            "SGI": get(growth, ticker, year),
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market if full else np.nan,
        })
study = pd.DataFrame(rows)


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


study["Fifth"] = study.groupby("Year")["Accruals"].transform(fifths)

# within each fifth of return on assets, accruals above or below the median of that fifth,
# and the share of companies whose return on assets fell in the next fiscal year
profit = study.dropna(subset=["ROA", "ROA next"]).copy()
profit["Fell"] = profit["ROA next"] < profit["ROA"]
profit["ROA fifth"] = profit.groupby("Year")["ROA"].transform(fifths)
profit["High accruals"] = profit.groupby(["Year", "ROA fifth"])["Accruals"].transform(lambda a: a > a.median())
fell = profit.groupby(["ROA fifth", "High accruals"])["Fell"].mean().unstack()
```
{% endcapture %}
{% include ft-chart.html id="acr-profit" src="/assets/data/article-charts.json" label="Share of S&P 500 non-financial members whose return on assets fell the next year, by fifth of return on assets and accruals above or below the median, fiscal years 1990 to 2024" code=code_profit mcp="For the S&P 500 members from 1990 to 2024, including companies that left the index later and leaving out financial companies and real estate, take the balance sheet accruals ratio and the return on assets on the yearly accounts. Each year, sort the members into five equal groups by return on assets and split each group at its median accruals ratio. Give per group and half the share of companies whose return on assets was lower in the next fiscal year." %}

**Among companies with about the same profit, 52% of those with high accruals saw their return on assets fall the next year, against 48% of those with low accruals.** The return on assets is the profit against everything a company owns. The gap points the way Sloan found, in every one of the five groups, but it is small. For the largest companies, a profit built on accruals lasted almost as long as one built on cash, which is a far weaker version of what Sloan found in his much broader sample.

## The Gap in Returns Was Small Over 34 Years

To test the share prices, I followed each company for a year from 1 May after its fiscal year, when almost every annual report is out, and compared its return with dividends against the average member of the index over the same days. Each year I sorted the companies into five groups of equal size by their accruals. Over the whole period, the companies with low accruals came out ahead, though not in a straight line:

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

# the accruals ratios, the return on assets, the sales growth, the sector and the daily returns
accruals, roa, growth, sectors, returns = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    accruals.append(toolkit.models.get_accruals_ratio())
    roa.append(toolkit.ratios.get_return_on_assets())
    growth.append(toolkit.models.get_beneish_m_score().xs("Sales Growth Index", level=1))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_year(frames):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


accruals = by_year(accruals)
sloan = accruals.xs("Balance Sheet Accruals Ratio", level=1)
broad = accruals.xs("Cash Flow Accruals Ratio", level=1)
roa = by_year(roa)
growth = by_year(growth)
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


# every accruals ratio from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    full = len(returns) - i >= 252  # fiscal year 2024 has no full year of returns before the end of 2025
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if pd.isna(get(sloan, ticker, year)) or ticker not in returns.columns:
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        rows.append({
            "Ticker": ticker, "Year": year, "Sector": sector[ticker], "Accruals": get(sloan, ticker, year),
            "Broad": get(broad, ticker, year), "ROA": get(roa, ticker, year), "ROA next": get(roa, ticker, year + 1),
            "SGI": get(growth, ticker, year),
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market if full else np.nan,
        })
study = pd.DataFrame(rows)


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


study["Fifth"] = study.groupby("Year")["Accruals"].transform(fifths)

# the return against the average member over the year from 1 May, by accruals fifth, averaged per fiscal year
returns = study.dropna(subset=["Excess"])
per_year = returns.groupby(["Year", "Fifth"])["Excess"].mean().unstack()
by_fifth = per_year.mean()
lowest_minus_highest = (per_year[1] - per_year[5]).mean()
```
{% endcapture %}
{% include ft-chart.html id="acr-returns" src="/assets/data/article-charts.json" label="Return against the average S&P 500 member in the year after the accounts, by fifth of the accruals ratio, fiscal years 1990 to 2023" code=code_returns mcp="For the S&P 500 members from 1990 to 2023, including companies that left the index later and leaving out financial companies and real estate, take the balance sheet accruals ratio on the yearly accounts. Each year, sort the members into five equal groups by the ratio and give per group the average total return over the year from 1 May of the next year minus that of the equally weighted average member, averaged over the fiscal years." %}

**The fifth with the lowest accruals beat the fifth with the highest by about 2 percentage points a year, a difference that could simply be chance.** The two groups with the lowest accruals both beat the average member, and the three with the highest all trailed it. That is the direction Sloan predicted. Over 34 years, though, it is far from his 10.4%, and much too weak to rely on.

## The Anomaly Faded in the Early 2000s

Many patterns in share prices weaken once they are published, because investors start trading on them.[^mclean] The accruals anomaly did not fade right away. Its gap was, if anything, larger in the six years after Sloan's paper than in the six before, and then it stopped:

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

# the accruals ratios, the return on assets, the sales growth, the sector and the daily returns
accruals, roa, growth, sectors, returns = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    accruals.append(toolkit.models.get_accruals_ratio())
    roa.append(toolkit.ratios.get_return_on_assets())
    growth.append(toolkit.models.get_beneish_m_score().xs("Sales Growth Index", level=1))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_year(frames):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


accruals = by_year(accruals)
sloan = accruals.xs("Balance Sheet Accruals Ratio", level=1)
broad = accruals.xs("Cash Flow Accruals Ratio", level=1)
roa = by_year(roa)
growth = by_year(growth)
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


# every accruals ratio from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    full = len(returns) - i >= 252  # fiscal year 2024 has no full year of returns before the end of 2025
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if pd.isna(get(sloan, ticker, year)) or ticker not in returns.columns:
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        rows.append({
            "Ticker": ticker, "Year": year, "Sector": sector[ticker], "Accruals": get(sloan, ticker, year),
            "Broad": get(broad, ticker, year), "ROA": get(roa, ticker, year), "ROA next": get(roa, ticker, year + 1),
            "SGI": get(growth, ticker, year),
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market if full else np.nan,
        })
study = pd.DataFrame(rows)


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


study["Fifth"] = study.groupby("Year")["Accruals"].transform(fifths)

# per fiscal year, the return against the average member of the lowest accruals fifth minus that of the highest
returns = study.dropna(subset=["Excess"])
per_year = returns.groupby(["Year", "Fifth"])["Excess"].mean().unstack()
spread = per_year[1] - per_year[5]
before, after = spread.loc[:2001].mean(), spread.loc[2002:].mean()
without_dotcom = spread.drop([1998, 1999, 2000]).loc[:2001].mean()
fifths_before, fifths_after = per_year.loc[:2001].mean(), per_year.loc[2002:].mean()
```
{% endcapture %}
{% include ft-chart.html id="acr-years" src="/assets/data/article-charts.json" label="Return of the S&P 500 members with the lowest accruals ratio minus those with the highest, by fiscal year, 1990 to 2023" code=code_years mcp="For the S&P 500 members from 1990 to 2023, including companies that left the index later and leaving out financial companies and real estate, take the balance sheet accruals ratio on the yearly accounts. Each year, sort the members into five equal groups by the ratio and give per fiscal year the average total return over the year from 1 May of the next year of the lowest group minus that of the highest, and the average of that gap for 1990 to 2001 and 2002 to 2023." %}

**On accounts up to 2001, the fifth with the lowest accruals beat the fifth with the highest by about 8 percentage points a year. From 2002 the gap was gone.** In nine of those first 12 years the companies with low accruals came out ahead. After that it was nine years out of 22, and the average gap was close to zero.

Jeremiah Green, John Hand and Mark Soliman found the same in all US stocks: the returns of Sloan's strategy decayed to the point where they were no longer reliably positive.[^ghs] They link it mainly to the money hedge funds put into the trade, and partly to a weaker signal. The [Beneish M-Score](/articles/beneish-m-score-test), which counts accruals among its eight signs of earnings manipulation, lost its edge in the large companies of the S&P 500 at the same time. My reading is that by the early 2000s enough investors were watching accruals to price them in. The data shows the timing, not the reason.

## Where It Misleads: The Dot-Com Years Carry Part of the Gap

The first trap is that the early gap leans on a few years. The accounts of 1998 and 2000, followed through the top of the dot-com bubble and its collapse, each gave a gap of more than 20 points. Without the fiscal years 1998 to 2000, the gap up to 2001 falls from about 8 points to about 6, and it is then small enough to be chance. The early result is real in direction, but its size owes a lot to two unusual years.

The second trap is what high accruals pick up. Accruals grow when a company grows, as receivables and stock rise with sales, and Patricia Fairfield, Scott Whisenant and Teri Yohn argued that the anomaly is part of a wider pattern where fast-growing companies disappoint.[^fwy] In the test, a third of the companies with the highest accruals were among the fastest growers, against a quarter of those with the lowest, and technology companies were overrepresented. Next to that, the way accruals are measured matters. Paul Hribar and Daniel Collins showed that balance sheet changes misstate accruals after takeovers and sales of businesses, and proposed taking them from the cash flow statement instead.[^hc] None of these changes the picture:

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

# the accruals ratios, the return on assets, the sales growth, the sector and the daily returns
accruals, roa, growth, sectors, returns = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    accruals.append(toolkit.models.get_accruals_ratio())
    roa.append(toolkit.ratios.get_return_on_assets())
    growth.append(toolkit.models.get_beneish_m_score().xs("Sales Growth Index", level=1))
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_year(frames):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


accruals = by_year(accruals)
sloan = accruals.xs("Balance Sheet Accruals Ratio", level=1)
broad = accruals.xs("Cash Flow Accruals Ratio", level=1)
roa = by_year(roa)
growth = by_year(growth)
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


# every accruals ratio from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    full = len(returns) - i >= 252  # fiscal year 2024 has no full year of returns before the end of 2025
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if pd.isna(get(sloan, ticker, year)) or ticker not in returns.columns:
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        rows.append({
            "Ticker": ticker, "Year": year, "Sector": sector[ticker], "Accruals": get(sloan, ticker, year),
            "Broad": get(broad, ticker, year), "ROA": get(roa, ticker, year), "ROA next": get(roa, ticker, year + 1),
            "SGI": get(growth, ticker, year),
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market if full else np.nan,
        })
study = pd.DataFrame(rows)


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


study["Fifth"] = study.groupby("Year")["Accruals"].transform(fifths)

# the sensitivity checks: sorted within sectors, cash flow accruals, and without the fifth with the fastest sales growth
study["Growth fifth"] = study.groupby("Year")["SGI"].transform(fifths)
returns = study.dropna(subset=["Excess"])


def lowest_minus_highest(frame, column="Accruals", by="Year"):
    fifth = frame.groupby(by)[column].transform(lambda v: fifths(v) if v.notna().sum() >= 10 else v * np.nan)
    per_year = frame.assign(F=fifth).dropna(subset=["F"]).groupby(["Year", "F"])["Excess"].mean().unstack()
    spread = per_year[1] - per_year[5]
    return spread.loc[:2001].mean(), spread.loc[2002:].mean()


checks = {
    "Sloan's accruals": lowest_minus_highest(returns),
    "Within sectors": lowest_minus_highest(returns, by=["Year", "Sector"]),
    "Cash flow accruals": lowest_minus_highest(returns.dropna(subset=["Broad"]), "Broad"),
    "Without the fastest growers": lowest_minus_highest(returns[returns["Growth fifth"] < 5]),
}
```
{% endcapture %}
{% include ft-chart.html id="acr-checks" src="/assets/data/article-charts.json" label="Return of the S&P 500 members with the lowest accruals minus those with the highest, sorted within sectors, with cash flow accruals and without the fastest growers, fiscal years 1990 to 2001 and 2002 to 2023" code=code_checks mcp="For the S&P 500 members from 1990 to 2023, including companies that left the index later and leaving out financial companies and real estate, take the balance sheet and the cash flow accruals ratio on the yearly accounts. Give the average yearly return gap between the lowest and the highest fifth of accruals, over the year from 1 May of the next year, for 1990 to 2001 and 2002 to 2023: sorted on the balance sheet ratio, sorted within each sector, sorted on the cash flow ratio, and without the fifth of companies with the fastest sales growth." %}

**Sorted within each sector, without the fastest growers or with accruals from the cash flow statement, the early gap stays at 7 to 8 points a year and the later one close to zero.** So the result is not a sector or growth effect in disguise. The third trap is in the setup: the test weighs each company equally, leaves out trading costs and covers only large companies, while Sloan's sample held all the companies with data on the New York and American stock exchanges, many of them small.

## What This Means for an Earnings Quality Check

The textbook view that profit backed by cash is worth more than profit on paper holds in this data, but only just for large companies: high accruals made a fall in profit the next year a little more likely. As a source of extra return in the S&P 500, the accruals anomaly worked for the first dozen years of the data and then disappeared, the way a well-known, published pattern is expected to.

My reading is that for a portfolio of large companies, accruals belong with the questions an analyst asks of the accounts, next to the [Piotroski F-Score](/articles/piotroski-f-score-test) and the Beneish M-Score, and not in the expected return. A company whose profit runs far ahead of its cash flow is a reason to look at the receivables, the stock and the one-off items behind it. What would change this conclusion is the gap between low and high accruals coming back for several years in a row, which the yearly series makes easy to watch.

[^sloan]: [Sloan, R. G. (1996). Do Stock Prices Fully Reflect Information in Accruals and Cash Flows about Future Earnings? The Accounting Review, 71(3), 289-315](https://doi.org/10.2308/tar-9608042309){:target="_blank"}
[^mclean]: [McLean, R. D., and Pontiff, J. (2016). Does Academic Research Destroy Stock Return Predictability? Journal of Finance, 71(1), 5-32](https://doi.org/10.1111/jofi.12365){:target="_blank"}
[^ghs]: [Green, J., Hand, J. R. M., and Soliman, M. T. (2011). Going, Going, Gone? The Apparent Demise of the Accruals Anomaly. Management Science, 57(5), 797-816](https://doi.org/10.1287/mnsc.1110.1320){:target="_blank"}
[^fwy]: [Fairfield, P. M., Whisenant, J. S., and Yohn, T. L. (2003). Accrued Earnings and Growth: Implications for Future Profitability and Market Mispricing. The Accounting Review, 78(1), 353-371](https://doi.org/10.2308/accr.2003.78.1.353){:target="_blank"}
[^hc]: [Hribar, P., and Collins, D. W. (2002). Errors in Estimating Accruals: Implications for Empirical Research. Journal of Accounting Research, 40(1), 105-134](https://doi.org/10.1111/1475-679X.00041){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from December 1989 to November 2025 come from the dated index changes published by FinancialModelingPrep, as do the yearly financial statements, the company sectors and the daily prices, adjusted for splits and dividends. Data to 31 December 2025.

**How the series is built.** The accruals ratio is Sloan's (1996) balance sheet measure: the change in current assets other than cash, minus the change in current liabilities other than short-term debt and taxes payable, minus depreciation and amortisation, over the average of the total assets at the start and the end of the year. The return on assets is net income over the average total assets. Each ratio counts from 1 May of the year after the fiscal year, for a company that was a member at the end of April and has prices in the month before. Financial companies and real estate are left out. That leaves 9,532 company-years of 567 companies for fiscal years 1990 to 2024, and 9,129 company-years with a full year of returns (fiscal years 1990 to 2023), between 127 and 404 a year.

**What I did to it.** The return over the year from 1 May is set against the equally weighted average member over the same days, and a day without a price, such as after a takeover, earns the average member. The fifths are formed on the ratio within each fiscal year and averaged per year, so a year with many companies counts as much as one with few. The ratios are not trimmed: 24 company-years have accruals of more than their total assets in either direction (from -45 to 60 times), mostly from a tiny asset base, and the fifths don't depend on how extreme those are. For the profit test, the companies are sorted into fifths on their return on assets and split at the median accruals of each fifth. The cash flow accruals are net income minus the operating and the investing cash flow, over the average total assets. The fastest growers are the fifth with the highest sales over sales a year earlier, from the Beneish M-Score. Price errors are removed as in the [lottery stocks article](/articles/lottery-stocks-skewness).

**Limits.** The test covers large US companies only, equally weighted and before trading costs. Many members of the 1990s have no prices or accounts in the data, so those years rest on the companies that survived, and some companies' figures are the restated ones. Fiscal years that end before December still count from the next 1 May, so their ratios are a few months older. The early period has only 12 years, so its size is uncertain.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the [accruals ratios](/projects/financetoolkit/docs/models), the return on assets, the Beneish M-Score, the company profiles and the daily prices. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Sloan, R. G. (1996). [Do Stock Prices Fully Reflect Information in Accruals and Cash Flows about Future Earnings?](https://doi.org/10.2308/tar-9608042309){:target="_blank"} The Accounting Review, 71(3), 289-315.
- Richardson, S. A., Sloan, R. G., Soliman, M. T., and Tuna, I. (2005). [Accrual Reliability, Earnings Persistence and Stock Prices](https://doi.org/10.1016/j.jacceco.2005.04.005){:target="_blank"}. Journal of Accounting and Economics, 39(3), 437-485.
- Green, J., Hand, J. R. M., and Soliman, M. T. (2011). [Going, Going, Gone? The Apparent Demise of the Accruals Anomaly](https://doi.org/10.1287/mnsc.1110.1320){:target="_blank"}. Management Science, 57(5), 797-816.

{% include ft-charts-script.html %}
