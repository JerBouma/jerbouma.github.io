---
title: "Do Rising Interest Rates Squeeze Interest Coverage?"
seo_title: "Interest Coverage Ratio and Interest Rates Since 1929"
date: 2028-07-06 15:00:00 +0200
last_modified_at: 2028-07-06
permalink: /articles/interest-coverage-and-rates
excerpt: "From 1985 to 1991, when Baa bond yields were about 10% or more, US companies earned their interest about 2.7 times over. After the 2022 rate hikes, S&P 500 companies paid less than a point more on their debt by 2024, and their coverage stayed above its recession lows."
description: "The interest coverage ratio tested against interest rates: all US companies since 1929 and the S&P 500 through the 2022 rate hikes, with the traps."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Interest coverage tells a lender how many times a company's profit pays its interest bill. I compared it with corporate bond yields for all US companies since 1929 and for the S&P 500 through the 2022 rate hikes."
key_points:
  - "From 1985 to 1991, when Baa bond yields were about 10% or more, US non-financial companies earned their net interest about 2.7 times over. In 2024 it was about 10 times: over the decades, high rates came with thin coverage."
  - "From 2021 to 2024 the Baa yield rose by about 2.4 percentage points, but the rate S&P 500 companies paid on their debt rose by less than one point, because most of it was in fixed-rate bonds."
  - "The median S&P 500 company's coverage fell from about 9.6 times to 7.6, still above its lows of 2009 and 2020, and the shares of thinly covered companies didn't reliably trail in the years yields rose."
cover:
  image: /assets/images/articles/interest-coverage-and-rates/cover.jpg
  alt: "A colour photograph from a bridge over a wide railway yard with long rows of brown boxcars, steam from locomotives in the distance and a worker crossing the tracks."
  credit: "Jack Delano, View of a classification yard at the Chicago and North Western railroad's Proviso yard, Chicago, December 1942, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:View_of_a_classification_yard_at_C_%26_NW_RR%27s_(i.e._Chicago_and_North_Western_railroad%27s)_Proviso_yard,_Chicago,_Ill._LCCN2017878016.jpg"
  position: "50% 55%"
  creator: "Jack Delano"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2021 a US company with a Baa credit rating, the lowest rung of investment grade, could borrow for the long term at about 3.4% a year. Three years later the same bond yielded about 5.8%. Yet the typical company in the S&P 500 paid about 4.3% on its debt in 2024, less than a point more than in 2021.

Do rising rates squeeze interest coverage, the number of times a company's operating profit pays its interest? The textbook says they do: higher rates raise the interest bill, and a company that covers its interest only barely is closer to default. Over decades the data agrees, as US companies covered their interest least in the years of the highest rates after the Second World War. Within one cycle of rate hikes the effect is slow, because most large companies borrow at fixed rates for many years, and the coverage of the S&P 500 stayed above its lows of the 2009 and 2020 recessions. I used the national accounts for all US non-financial companies from 1929 to 2025, and the yearly accounts of the S&P 500 members from 2008 to 2024.

## Coverage Was Thinnest When Rates Were Highest

Credit analysts have long judged a borrower by this ratio. Benjamin Graham used railroads to teach it at the New York Institute of Finance in 1946, and warned that the coverage of fixed charges looks better than it really is when a railroad rents its equipment instead of borrowing to buy it.[^graham] The ratio divides operating profit before interest by the interest, so at 1 the profit just pays the interest.

For all US non-financial companies together the long history comes from the national accounts, which add up profit and the interest paid minus the interest received. Over the decades it moved against the corporate bond yield:

{% capture code_history %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1929-01-01", end_date="2025-12-31")

coverage = economics.get_corporate_interest_coverage_ratio(period="yearly")

fixed_income = FixedIncome(start_date="1929-01-01", end_date="2025-12-31", fred_api_key="...")

baa = fixed_income.get_moodys_corporate_bond_yields(period="yearly")["Baa"]
```
{% endcapture %}
{% include ft-chart.html id="icr-history" src="/assets/data/article-charts.json" label="Interest coverage of US non-financial corporations from the national accounts and the Moody's Baa corporate bond yield, 1929 to 2025" code=code_history mcp="Give the interest coverage ratio of all US non-financial corporations from the national accounts, profits before tax plus net interest over net interest, for every year from 1929 to 2025, and the yearly average Moody's Baa corporate bond yield over the same years." %}

**From 1985 to 1991, when Baa yields were about 10% or more, US companies earned their net interest about 2.7 times over, and in 2024 about 10 times, the most since the mid-1960s.** In 1932, the worst year of the Great Depression, profits before interest didn't cover the interest at all. In the late 1940s, when the interest bill was small next to profits and the Baa yield was about 3%, they earned it about 40 times.

The slide from there to the low of 1990, a year of recession in the US, came in two steps. In the 1950s and 1960s the interest bill grew far faster than profits, while companies borrowed more and rates crept up. Then came the inflation of the 1970s and 1982, when the Federal Reserve under Paul Volcker had pushed rates to a record to break it and the Baa yield averaged about 16%. Coverage only recovered as rates fell from the 1990s. Still, the rate is only part of the ratio, as how much companies borrow and how much they earn matter just as much.

## Companies Paid the Old Rate for Years

Coverage depends on what a company pays on all its debt, most of which it borrowed years before, and that can be far from the yield on a new bond. In the S&P 500 the two came far apart after 2022, when the Federal Reserve raised rates at the fastest pace since the 1980s to bring down inflation:

{% capture code_rate %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, FixedIncome, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("2008-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the interest coverage ratio, the income statement, the balance sheet and the sector of every company
coverage, income, balance, profiles = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2005-01-01", end_date="2025-12-31", benchmark_ticker=None)
    coverage.append(toolkit.ratios.get_interest_coverage_ratio())
    income.append(toolkit.get_income_statement())
    balance.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile().loc[["Sector"]].T)


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


icr = by_year(pd.concat(coverage))
income, balance = by_year(pd.concat(income)), by_year(pd.concat(balance))
interest, operating = income.xs("Interest Expense", level=1), income.xs("Operating Income", level=1)
debt, leases = balance.xs("Total Debt", level=1), balance.xs("Capital Lease Obligations", level=1)
sector = pd.concat(profiles)["Sector"]
sector = sector[~sector.index.duplicated()]


def get(frame, ticker, year):
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year from 2008 for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(2008, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        without_leases = [get(debt, ticker, y) - np.nan_to_num(get(leases, ticker, y)) for y in (year - 1, year)]
        rows.append({"Ticker": ticker, "Year": year, "icr": get(icr, ticker, year), "interest": get(interest, ticker, year),
                     "operating": get(operating, ticker, year), "debt": np.nanmean(without_leases),
                     "debt_with_leases": np.nanmean([get(debt, ticker, y) for y in (year - 1, year)])})
study = pd.DataFrame(rows).replace([np.inf, -np.inf], np.nan)
study = study[study["interest"] > 0].dropna(subset=["icr"])

# the median interest expense over average debt without leases, and the yearly average Baa yield
rated = study[study["debt"] > 0].assign(rate=lambda frame: frame["interest"] / frame["debt"])
rate_paid = rated[rated["rate"] < 0.3].groupby("Year")["rate"].median()

fixed_income = FixedIncome(start_date="2008-01-01", end_date="2025-12-31", fred_api_key="...")

baa = fixed_income.get_moodys_corporate_bond_yields(period="yearly")["Baa"]
```
{% endcapture %}
{% include ft-chart.html id="icr-rate" src="/assets/data/article-charts.json" label="Median interest rate S&P 500 non-financial members paid on their debt and the Moody's Baa corporate bond yield, fiscal years 2008 to 2024" code=code_rate mcp="For the S&P 500 members from 2008 to 2024, including companies that left the index later and leaving out financial companies and real estate, give the interest expense and the total debt without lease liabilities from the yearly accounts, and per fiscal year the median of the interest expense over the average debt at the start and end of the year. Then give the yearly average Moody's Baa corporate bond yield for 2008 to 2024." %}

**From 2021 to 2024 the Baa yield rose by about 2.4 percentage points, while the rate the typical S&P 500 company paid rose by less than one, from about 3.4% to 4.3%.** It worked the same way when rates fell. The Baa yield dropped from about 5.7% in 2011 to below 5% in 2012, and the rate companies paid kept falling for three more years, to about 3.9% in 2015, while old bonds with higher coupons matured.

Two Federal Reserve notes found the same. In the first, the cost of companies' existing debt rose much more slowly than the rates on new loans, which market commentators put down to the long fixed-rate bonds companies sold while rates were low during the pandemic.[^kitsul] The second expected the share of debt at risk to keep rising for two to three years as that debt matures.[^kadyrzhanova] So fixed-rate debt delays the higher rate rather than avoiding it, because every bond that matures is refinanced at the new rate.

## Coverage Stayed Above the Recession Lows

With interest costs rising slowly, the coverage of S&P 500 companies fell from a high point and ended close to where it was before the pandemic:

{% capture code_sp500 %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("2008-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the interest coverage ratio, the income statement and the sector of every company
coverage, income, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2005-01-01", end_date="2025-12-31", benchmark_ticker=None)
    coverage.append(toolkit.ratios.get_interest_coverage_ratio())
    income.append(toolkit.get_income_statement())
    profiles.append(toolkit.get_profile().loc[["Sector"]].T)


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


icr = by_year(pd.concat(coverage))
income = by_year(pd.concat(income))
interest, operating = income.xs("Interest Expense", level=1), income.xs("Operating Income", level=1)
sector = pd.concat(profiles)["Sector"]
sector = sector[~sector.index.duplicated()]


def get(frame, ticker, year):
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year from 2008 for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(2008, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, "icr": get(icr, ticker, year), "interest": get(interest, ticker, year),
                     "operating": get(operating, ticker, year)})
study = pd.DataFrame(rows).replace([np.inf, -np.inf], np.nan)
study = study[study["interest"] > 0].dropna(subset=["icr"])

# the median coverage and the share below 1.5 times per fiscal year
median = study.groupby("Year")["icr"].median()
below = study.groupby("Year")["icr"].apply(lambda values: (values < 1.5).mean())

# the same companies in fiscal 2021 and 2024: the median change in interest expense and operating income
indexed = study.set_index(["Ticker", "Year"])
both = [ticker for ticker in study[study["Year"] == 2021]["Ticker"] if (ticker, 2024) in indexed.index]
before = indexed.loc[[(ticker, 2021) for ticker in both]]
after = indexed.loc[[(ticker, 2024) for ticker in both]]
interest_change = np.nanmedian(after["interest"].to_numpy() / before["interest"].to_numpy() - 1)
operating_change = np.nanmedian(after["operating"].to_numpy() / before["operating"].to_numpy() - 1)
```
{% endcapture %}
{% include ft-chart.html id="icr-sp500" src="/assets/data/article-charts.json" label="Median interest coverage of S&P 500 non-financial members and the share with coverage below 1.5 times, fiscal years 2008 to 2024" code=code_sp500 mcp="For the S&P 500 members from 2008 to 2024, including companies that left the index later and leaving out financial companies and real estate, give the interest coverage ratio from the yearly accounts of every company that reports an interest expense, and per fiscal year the median and the share of companies with a coverage below 1.5." %}

**The median S&P 500 company covered its interest about 9.6 times in 2021 and about 7.6 times in 2024, close to its level of 2019.** That was a larger fall than in either recession of these years, but it started from a peak, because 2021 was a year of record profits after the pandemic. In 2009, after the financial crisis, the median fell to about 6.8, and in 2020, when lockdowns closed much of the economy, to about 6.4, both lower than where the rate hikes left it.

Following the same 348 companies from 2021 to 2024 shows where the fall came from. The typical company's interest bill rose by about 29%, and its operating profit by about 12%. The share of companies whose profit covered their interest less than 1.5 times, a thin cushion for a lender, went from about 5% to 8% and back to about 6% in 2024. In 2009 it was 14% and in 2020 17%. Among the companies with the least room, the recessions did far more damage than the rate hikes.

## Thinly Covered Shares Didn't Reliably Trail When Yields Rose

If rising rates hurt the companies that cover their interest least, their shares should trail in the years yields rise. To test it I sorted the members each year into five groups on their coverage and measured their return over the year from 1 May after the accounts, against the average member:

{% capture code_returns %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, FixedIncome, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("2008-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the interest coverage ratio, the income statement, the sector and the daily returns of every company
coverage, income, profiles, returns = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2005-01-01", end_date="2025-12-31", benchmark_ticker=None)
    coverage.append(toolkit.ratios.get_interest_coverage_ratio())
    income.append(toolkit.get_income_statement())
    profiles.append(toolkit.get_profile().loc[["Sector"]].T)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


icr = by_year(pd.concat(coverage))
income = by_year(pd.concat(income))
interest = income.xs("Interest Expense", level=1)
sector = pd.concat(profiles)["Sector"]
sector = sector[~sector.index.duplicated()]


def get(frame, ticker, year):
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year from 2008 for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(2008, 2024):
    for ticker in members.get(f"{year + 1}-04", set()):
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, "icr": get(icr, ticker, year), "interest": get(interest, ticker, year)})
study = pd.DataFrame(rows).replace([np.inf, -np.inf], np.nan)
study = study[study["interest"] > 0].dropna(subset=["icr"])

returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["2008-12-01":"2025-12-31"]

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

# the average member each day: the members at the end of the month before, equally weighted
previous = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(str(m), set()))) for m in previous.unique()}, index=returns.columns).T
average = returns.where(member.loc[previous].to_numpy()).mean(axis=1).fillna(0)

# the return over the year from 1 May after the fiscal year, against the average member
excess = {}
for ticker, year in zip(study["Ticker"], study["Year"]):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    if ticker not in returns.columns or returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
        continue
    own = (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1
    excess[(ticker, year)] = own - ((1 + average.iloc[i : i + 252]).prod() - 1)
priced = study.assign(Excess=[excess.get(key, np.nan) for key in zip(study["Ticker"], study["Year"])]).dropna(subset=["Excess"])

# the average return per fifth on coverage, and the lowest minus the highest fifth each year
priced["Fifth"] = priced.groupby("Year")["icr"].transform(lambda values: pd.qcut(values.rank(method="first"), 5, labels=False) + 1)
by_fifth = priced.groupby(["Year", "Fifth"])["Excess"].mean().unstack()
lowest_minus_highest = by_fifth[1] - by_fifth[5]

# the years in which the Baa yield rose from one April to the next
fixed_income = FixedIncome(start_date="2009-01-01", end_date="2025-12-31", fred_api_key="...")

baa = fixed_income.get_moodys_corporate_bond_yields(period="monthly")["Baa"]
baa.index = baa.index.astype(str)
rising = pd.Series({year: baa[f"{year + 2}-04"] > baa[f"{year + 1}-04"] for year in by_fifth.index})
by_fifth_rising = by_fifth[rising].mean()
```
{% endcapture %}
{% include ft-chart.html id="icr-returns" src="/assets/data/article-charts.json" label="Return in the year after the accounts by fifth on interest coverage, against the equally weighted average member, in all years and in the years the Baa yield rose, and the lowest minus the highest fifth each year, S&P 500 non-financial members, fiscal years 2008 to 2023" code=code_returns mcp="For the S&P 500 members from 2008 to 2023, including companies that left the index later and leaving out financial companies and real estate, take the interest coverage ratio from the yearly accounts of every company that reports an interest expense. Each year, sort the members into five equal groups on it and give per group the average total return over the year from 1 May of the next year minus that of the equally weighted average member, and the lowest minus the highest group for each year. Also give the Moody's Baa corporate bond yield at the end of every April from 2009 to 2025." %}

**Over the 16 years, the fifth with the thinnest coverage earned about 1.5 percentage points a year more than the fifth with the thickest, a gap that could simply be chance.** Nearly all of it came from the rebound after the financial crisis, in the year from May 2009, when the most indebted companies recovered most. Without that year the gap is close to zero.

In the eight years in which the Baa yield rose, the thinly covered fifth trailed by less than one point a year, which could also be chance. Its worst year was the one from May 2023, after a year of rate hikes, when it trailed by about 12 points. That is a single year, and the S&P 500 holds few companies that couldn't pay their interest, so a note of caution is due in both directions. The test covers share returns. Whether thin coverage goes with more defaults among weaker borrowers is a separate question, which a sample of the largest US companies can't answer.

## Net Interest and Leases Make Coverage Look Better

The ratio divides two numbers, and both can mean something other than what the reader assumes. For this test that mattered in three places, and the first is net against gross interest. The national accounts count the interest companies pay minus what they receive, and large companies held so much cash that higher rates also raised their interest income. After the rate hikes the net interest of all US non-financial companies hardly moved, while the S&P 500 members paid far more:

{% capture code_traps %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Economics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("2008-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the income statement, the balance sheet and the sector of every company
income, balance, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2005-01-01", end_date="2025-12-31", benchmark_ticker=None)
    income.append(toolkit.get_income_statement())
    balance.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile().loc[["Sector"]].T)


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


income, balance = by_year(pd.concat(income)), by_year(pd.concat(balance))
interest = income.xs("Interest Expense", level=1)
debt, leases = balance.xs("Total Debt", level=1), balance.xs("Capital Lease Obligations", level=1)
sector = pd.concat(profiles)["Sector"]
sector = sector[~sector.index.duplicated()]


def get(frame, ticker, year):
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


rows = []
for year in range(2008, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        without_leases = [get(debt, ticker, y) - np.nan_to_num(get(leases, ticker, y)) for y in (year - 1, year)]
        rows.append({"Ticker": ticker, "Year": year, "interest": get(interest, ticker, year), "debt": np.nanmean(without_leases),
                     "debt_with_leases": np.nanmean([get(debt, ticker, y) for y in (year - 1, year)])})
study = pd.DataFrame(rows).replace([np.inf, -np.inf], np.nan)
study = study[study["interest"] > 0]

# gross interest of the members against net interest in the national accounts, both 2021 = 100
gross = study.groupby("Year")["interest"].sum()
gross = gross / gross.loc[2021] * 100

economics = Economics(start_date="2008-01-01", end_date="2025-12-31")

net = economics.get_corporate_interest_coverage_ratio(period="yearly")["Net Interest"]
net = net / net.loc["2021"] * 100

# the median rate paid with and without lease liabilities as debt
rate = {}
for column in ["debt", "debt_with_leases"]:
    rated = study[study[column] > 0].assign(rate=lambda frame: frame["interest"] / frame[column])
    rate[column] = rated[rated["rate"] < 0.3].groupby("Year")["rate"].median()
```
{% endcapture %}
{% include ft-chart.html id="icr-traps" src="/assets/data/article-charts.json" label="Net interest of US non-financial corporations from the national accounts and the gross interest expense of S&P 500 non-financial members, 2021 = 100, and the median rate S&P 500 members paid with and without lease liabilities as debt, 2008 to 2024" code=code_traps mcp="For the S&P 500 members from 2008 to 2024, including companies that left the index later and leaving out financial companies and real estate, give per fiscal year the sum of the interest expense of the members that report one, and the net interest of all US non-financial corporations from the national accounts, both as an index with 2021 = 100. Then give per fiscal year the median of the interest expense over the average debt, once without and once with lease liabilities counted as debt." %}

**The S&P 500 members' interest bill rose by about 30% from 2021 to 2024, while the national accounts' net interest was slightly lower.** That is why the economy-wide coverage climbed so high in 2024. Net interest measures the interest a company can't earn back on its cash, which is fair for a company that has both, and says little about a company with debt and hardly any cash.

Next to that, there are Graham's rentals. Since 2019 US companies carry their leases on the balance sheet, but the cost of a lease stays among the operating expenses, so the ratio never sees it. Counting the lease liabilities as debt lowers the measured rate in 2024 from about 4.3% to 3.9%, without a dollar more or less of interest. A retailer that rents its stores can show a high coverage and still have large fixed payments.

Finally, there is the sample itself. The S&P 500 holds the largest companies, most of them rated investment grade, with long fixed-rate bonds. Bank loans, which smaller companies rely on more, usually reset their rate every one to three months,[^kitsul] and a scenario analysis by Federal Reserve staff singled out smaller, more indebted companies and those with weaker balance sheets as the most vulnerable.[^kadyrzhanova] A Boston Fed study found that about half of a rise in the policy rate passed into the average company's interest costs, with the largest effect about five quarters later.[^braeuning] This test of the S&P 500 doesn't cover those smaller borrowers.

## What This Means for a Credit Analysis

The textbook claim holds. Higher rates raise interest costs and lower coverage, and in the decades after the Second World War US companies covered their interest least when rates were highest. The data adds how slowly it happens. For large companies with fixed-rate bonds, a rate shock reaches the interest bill over years, as debt matures, while a recession reaches profits within months. From 2021 to 2024 the rate cycle cut the median S&P 500 coverage from about 9.6 times to 7.6, a large fall from a peak that still left it above the lows of the 2009 and 2020 recessions, and it pushed far fewer companies below 1.5 times than those recessions did.

For an analyst, my reading is that coverage is best read next to the company's debt maturities and its share of floating-rate debt, and with the rate on new bonds instead of the rate in the accounts when much of the debt is due soon. Gross interest is the safer measure for a company with debt and little cash, and lease payments belong in fixed charges for companies that rent much of what they use. In the S&P 500 from 2009 to 2025, the shares of the most thinly covered companies didn't reliably trail the rest, not even in the years yields rose.

[^graham]: [Benjamin Graham, Current Problems in Security Analysis, Lecture Number Three, New York Institute of Finance, 1946-1947 (Columbia Business School)](https://business.columbia.edu/sites/default/files-efs/imce-uploads/Graham_Sept1946Feb1947_CurrentProblemsinSecurityAnalysis_Lecture3.pdf){:target="_blank"}
[^kitsul]: [Kitsul, Y., Lang, B., and Samadi, M. (2023). Monetary Policy Tightening and Debt Servicing Costs of Nonfinancial Companies. FEDS Notes, Board of Governors of the Federal Reserve System, 1 December 2023](https://www.federalreserve.gov/econres/notes/feds-notes/monetary-policy-tightening-and-debt-servicing-costs-of-nonfinancial-companies-20231201.html){:target="_blank"}
[^kadyrzhanova]: [Kadyrzhanova, D., Perez-Orive, A., and Singer, E. (2024). Stress Testing the Corporate Debt Servicing Capacity: A Scenario Analysis. FEDS Notes, Board of Governors of the Federal Reserve System, 9 May 2024](https://www.federalreserve.gov/econres/notes/feds-notes/stress-testing-the-corporate-debt-servicing-capacity-a-scenario-analysis-20240509.html){:target="_blank"}
[^braeuning]: [Bräuning, F., Joaquim, G., and Stein, H. (2023). Interest Expenses, Coverage Ratio, and Firm Distress. Federal Reserve Bank of Boston, Current Policy Perspectives, 29 August 2023](https://www.bostonfed.org/publications/current-policy-perspectives/2023/interest-expenses-coverage-ratio-and-firm-distress){:target="_blank"}

### Data and method

**Source.** The interest coverage of all US non-financial corporations comes from the US Bureau of Economic Analysis's national income and product accounts (table 1.14), yearly from 1929 to 2025, and the Baa corporate bond yield from Moody's via FRED, monthly from 1919. The members of the S&P 500 at every month-end from December 2008 to November 2025 come from the dated index changes published by FinancialModelingPrep, as do the yearly financial statements, the company sectors and the daily prices, adjusted for splits and dividends. Data to 31 December 2025.

**How the series is built.** The economy-wide coverage is profits before tax (without the inventory valuation and capital consumption adjustments) plus net interest and miscellaneous payments, over the net interest. A company's interest coverage is its operating income over its interest expense. The rate paid is the interest expense over the average of the debt at the start and end of the fiscal year, without lease liabilities unless stated. A company counts for a fiscal year when it was a member at the end of April of the next year, outside financial companies and real estate, and reported an interest expense: between 274 and 390 companies a year.

**What I did to it.** The company test starts with fiscal 2008, because before that many members with debt show no interest expense in the data: only about half reported one in 2005 and 2006 and 63% in 2007, against 92% in 2008. Every company figure is a median over the members of the year. A rate paid above 30% is dropped as a data error. The fifths on coverage are formed each year, and the return over the year from 1 May is set against the equally weighted average member over the same days. The lowest minus the highest fifth is +1.5 percentage points a year (t-value 0.6), -0.2 without the year from May 2009 (t-value -0.1) and -0.7 in the eight years in which the Baa yield rose from one April to the next (t-value -0.3). From 1947 to 2025 the correlation between the Baa yield and the logarithm of the economy-wide coverage is -0.68. Price errors are removed as in the [lottery stocks article](/articles/lottery-stocks-skewness).

**Limits.** The national accounts and the S&P 500 measure different things: net interest of every US non-financial company against gross interest of the largest. Each company's profile gives one sector for all years. Interest expense in the accounts can include capitalised interest or not, depending on the company. The test covers large US companies only, from 2008 to 2024, which holds one full cycle of rate hikes.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the [interest coverage ratio](/projects/financetoolkit/docs/ratios/interest-coverage-ratio), the statements, the company profiles, the daily prices, the Moody's bond yields and the national accounts' coverage of US non-financial corporations. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Graham, B. (1946-1947). [Current Problems in Security Analysis, Lecture Number Three](https://business.columbia.edu/sites/default/files-efs/imce-uploads/Graham_Sept1946Feb1947_CurrentProblemsinSecurityAnalysis_Lecture3.pdf){:target="_blank"}. New York Institute of Finance.
- Kitsul, Y., Lang, B., and Samadi, M. (2023). [Monetary Policy Tightening and Debt Servicing Costs of Nonfinancial Companies](https://www.federalreserve.gov/econres/notes/feds-notes/monetary-policy-tightening-and-debt-servicing-costs-of-nonfinancial-companies-20231201.html){:target="_blank"}. FEDS Notes.
- Bräuning, F., Joaquim, G., and Stein, H. (2023). [Interest Expenses, Coverage Ratio, and Firm Distress](https://www.bostonfed.org/publications/current-policy-perspectives/2023/interest-expenses-coverage-ratio-and-firm-distress){:target="_blank"}. Federal Reserve Bank of Boston.

{% include ft-charts-script.html %}
