---
title: "DuPont Analysis: Where Return on Equity Comes From"
seo_title: "DuPont Analysis Tested on the S&P 500 Since 1990"
date: 2028-06-22 15:00:00 +0200
last_modified_at: 2028-06-22
permalink: /articles/dupont-analysis-roe
excerpt: "From 1990 to 2024 the typical S&P 500 company more than doubled its profit margin, yet its return on equity hardly moved, because its assets turned over half as often."
description: "DuPont analysis tested on S&P 500 companies from 1990 to 2024: margins doubled, asset turnover halved, return on equity stayed near 15%, and turnover lasted longest."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "The DuPont formula splits a company's return on equity into its profit margin, how hard its assets work and how much it borrows. I used it on the largest US companies to see where their returns came from, and which part lasts."
key_points:
  - "The typical S&P 500 company kept about 5 cents of each dollar of sales as profit in 1990 and almost 12 cents in 2024, yet its return on equity stayed close to 15%, because its assets turned over half as often."
  - "Asset turnover was the part that lasted: more than four in five companies in its top fifth were still there five years later, against half for return on equity itself."
  - "A high return on equity faded toward the middle within a few years and did not earn a higher share return. Companies with negative equity, about one in fifteen members by 2024, turn the ratio upside down."
cover:
  image: /assets/images/articles/dupont-analysis-roe/cover.jpg
  alt: "A black and white photograph of two women pushing a wooden cart loaded with powder along a plank walkway between wooden sheds and trees."
  credit: "Women trucking powder at the Brandywine powder works, about 1918, War Industries Board, National Archives, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Women_at_brandywine_works.jpg"
  position: "50% 40%"
  creator: "War Industries Board"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the years before the First World War, the DuPont powder company already judged each of its businesses by one number: the net earnings it made on the assets put into it.[^johnson] Splitting that return on investment into the profit on each dollar of sales and the sales on each dollar of assets became known as the DuPont formula. Add a third number, how much of the assets is paid for with the shareholders' own money, and you have the DuPont analysis of return on equity that every finance course teaches.

What does it say about the largest US companies? From 1990 to 2024 the typical member of the S&P 500 more than doubled its profit margin, yet its return on equity hardly moved, because its assets turned over half as often. Of the three parts, turnover lasted longest, and a high return on equity mostly faded back toward the middle within five years.

Return on equity is where many stock screens start, and a high one is often read as the sign of a good business. The DuPont split shows whether it comes from pricing, from using few assets or from borrowing, and those differ in how long they last. I used the members of the S&P 500 from 1990 onwards, including the companies that later left the index, and left out banks, insurers and real estate, whose balance sheets work differently. That leaves about 600 companies and their yearly accounts.

## Three Ways to the Same Return on Equity

The formula has three parts. The net profit margin is the share of each dollar of sales that is left as profit. Asset turnover is the sales a company makes in a year for each dollar of assets. The equity multiplier is the assets for each dollar of the shareholders' own money, so it rises as a company borrows more. Multiply the three and you get the return on equity, the profit on the shareholders' money.

Across sectors the parts differed far more than the result:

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

# the DuPont analysis (standard and extended) and the sector of every company
standard, extended, sectors = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    standard.append(toolkit.models.get_dupont_analysis())
    extended.append(toolkit.models.get_dupont_analysis(method="extended"))
    sectors.append(toolkit.get_profile().loc["Sector"])


def by_year(frames):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


standard, extended = by_year(standard), by_year(extended)
sector = pd.concat(sectors)
sector = sector[~sector.index.duplicated()]
names = {"Net Profit Margin": "Margin", "Asset Turnover": "Turnover", "Equity Multiplier": "Leverage", "Return on Equity": "ROE",
         "Operating Profit Margin": "Operating", "Interest Burden Ratio": "Interest", "Tax Burden Ratio": "Tax"}
standard_items = set(standard.index.get_level_values(1))
part = {name: (standard if item in standard_items else extended).xs(item, level=1) for item, name in names.items()}


def get(name, ticker, year):
    frame = part[name]
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, "Sector": sector[ticker], **{name: get(name, ticker, year) for name in part}})
study = pd.DataFrame(rows).dropna(subset=["Margin", "Turnover", "Leverage", "ROE"])
study = study[np.isfinite(study[["Margin", "Turnover", "Leverage", "ROE"]]).all(axis=1)]

# the median of each part per sector
by_sector = study.groupby("Sector")[["Margin", "Turnover", "Leverage", "ROE"]].median()
```
{% endcapture %}
{% include ft-chart.html id="dpa-sectors" src="/assets/data/article-charts.json" label="Median net profit margin, asset turnover, equity multiplier and return on equity by sector, S&P 500 non-financial members, fiscal years 1990 to 2024" code=code_sectors mcp="For the S&P 500 members from 1990 to 2024, including companies that left the index later and leaving out financial companies and real estate, run the DuPont analysis on the yearly accounts and give per sector the median net profit margin, asset turnover, equity multiplier and return on equity over all company-years." %}

**Technology companies and retailers earned about the same on their equity, one through its margin and the other through its turnover.** The typical technology company kept about 14 cents of each dollar of sales as profit, a retailer or carmaker about 6 cents. The retailer turned its assets over almost twice as often, so both came out at about 17%.

Utilities show the third route. A power company needs about three dollars of plants and grids for each dollar of yearly sales, so its turnover was the lowest of all sectors. It made up part of that by borrowing: a typical utility had almost four dollars of assets for each dollar of equity, twice as much as a technology company. With all that debt it still earned the lowest return on equity, about 10%.

## Margins More Than Doubled, Return on Equity Barely Moved

The same split works over time. Following the typical member of the index through 35 years of accounts, the parts moved far more than the result:

{% capture code_trend %}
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

# the DuPont analysis (standard and extended) and the sector of every company
standard, extended, sectors = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    standard.append(toolkit.models.get_dupont_analysis())
    extended.append(toolkit.models.get_dupont_analysis(method="extended"))
    sectors.append(toolkit.get_profile().loc["Sector"])


def by_year(frames):
    frame = pd.concat(frames)
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


standard, extended = by_year(standard), by_year(extended)
sector = pd.concat(sectors)
sector = sector[~sector.index.duplicated()]
names = {"Net Profit Margin": "Margin", "Asset Turnover": "Turnover", "Equity Multiplier": "Leverage", "Return on Equity": "ROE",
         "Operating Profit Margin": "Operating", "Interest Burden Ratio": "Interest", "Tax Burden Ratio": "Tax"}
standard_items = set(standard.index.get_level_values(1))
part = {name: (standard if item in standard_items else extended).xs(item, level=1) for item, name in names.items()}


def get(name, ticker, year):
    frame = part[name]
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, "Sector": sector[ticker], **{name: get(name, ticker, year) for name in part}})
study = pd.DataFrame(rows).dropna(subset=["Margin", "Turnover", "Leverage", "ROE"])
study = study[np.isfinite(study[["Margin", "Turnover", "Leverage", "ROE"]]).all(axis=1)]

# the median of each part per fiscal year, and indexed to 1990 = 100
median = study.groupby("Year")[["Margin", "Turnover", "Leverage", "ROE", "Operating", "Interest", "Tax"]].median()
indexed = median / median.loc[1990] * 100

# the same split within each sector: the 2015 to 2024 median over the 1990s median
early, late = study[study["Year"] <= 1999], study[study["Year"] >= 2015]
within_sector = late.groupby("Sector")[["Margin", "Turnover"]].median() / early.groupby("Sector")[["Margin", "Turnover"]].median()

# the share of the rise in the median net margin from 1990 to 2024 that came from the operating margin, interest and tax
change = np.log(median.loc[2024, ["Operating", "Interest", "Tax"]] / median.loc[1990, ["Operating", "Interest", "Tax"]])
share_of_rise = change / change.sum()
```
{% endcapture %}
{% include ft-chart.html id="dpa-trend" src="/assets/data/article-charts.json" label="Median net profit margin, asset turnover, equity multiplier and return on equity of S&P 500 non-financial members by fiscal year, 1990 = 100, and the parts of the net margin, 1990 to 2024" code=code_trend mcp="For the S&P 500 members from 1990 to 2024, including companies that left the index later and leaving out financial companies and real estate, run the standard and the extended DuPont analysis on the yearly accounts and give per fiscal year the median net profit margin, asset turnover, equity multiplier, return on equity, operating margin, interest burden and tax burden, each also indexed to 1990 = 100." %}

**The typical company kept about 5 cents of each dollar of sales as profit in 1990 and almost 12 cents in 2024, but its return on equity only went from about 15% to 16%.** The wider margin was almost all used up by the slower turnover: by 2024 a dollar of assets brought in about 60 cents of sales a year, half of what it did in 1990. Borrowing rose a little over the period and did not change the picture.

Higher margins and slower turnover showed up in every one of the nine sectors, so the index filling up with software companies explains at most part of it. My reading is that companies came to own more of what doesn't show up in sales right away, such as goodwill and other intangible assets from takeovers, and cash, but the data shows the shift, not its cause.

Part of the wider margin came from lower taxes. The extended version of the formula splits the net margin into the operating margin, what is left after interest and what is left after tax. In 1990 the typical company kept 62 cents of each dollar of profit before tax, and in 2024 about 80 cents. The largest step came in 2018, after Congress cut the federal corporate tax rate from 35% to 21%. Lower tax accounts for about a third of the rise in the net margin, and the wider operating margin for most of the rest. Michael Smolyansky of the Federal Reserve found that lower interest and tax rates explain over 40% of the real growth in US corporate profits from 1989 to 2019.[^smolyansky]

## Turnover Lasts, Margins Do Not

The next question for an analyst is which part of a high return on equity will still be there in a few years. Patricia Fairfield and Teri Yohn found that a change in asset turnover tells you something about next year's profitability, and Mark Soliman showed that investors and analysts don't take that information in fully.[^soliman] To test which part lasts, I sorted the members each year into five groups of equal size on each part, and checked how many companies in the top group were back in it five years later. Turnover was by far the most stable:

{% capture code_persist %}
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

# the DuPont analysis and the sector of every company
standard, sectors = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    standard.append(toolkit.models.get_dupont_analysis())
    sectors.append(toolkit.get_profile().loc["Sector"])

standard = pd.concat(standard)
standard = standard[~standard.index.duplicated()]
standard.columns = [int(str(year)) for year in standard.columns]
sector = pd.concat(sectors)
sector = sector[~sector.index.duplicated()]
names = {"Net Profit Margin": "Margin", "Asset Turnover": "Turnover", "Equity Multiplier": "Leverage", "Return on Equity": "ROE"}
part = {name: standard.xs(item, level=1) for item, name in names.items()}


def get(name, ticker, year):
    frame = part[name]
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, "Sector": sector[ticker], **{name: get(name, ticker, year) for name in part}})
study = pd.DataFrame(rows).dropna(subset=list(names.values()))
study = study[np.isfinite(study[list(names.values())]).all(axis=1)]


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


# the share of the top fifth on each part that is in the top fifth again five years later (positive equity only)
positive = study[study["Leverage"] > 0]
still_top = {}
for name in ["Turnover", "Leverage", "Margin", "ROE"]:
    fifth = positive.set_index(["Ticker", "Year"])[name].groupby(level="Year").transform(fifths)
    top = fifth[(fifth == 5) & (fifth.index.get_level_values("Year") <= 2019)]
    later = [fifth.get((ticker, year + 5)) for ticker, year in top.index]
    still_top[name] = np.mean([value == 5 for value in later if value is not None])

# the change in return on assets over the next fiscal year, by fifth on this year's change in turnover or in margin
roa = part["Margin"] * part["Turnover"]
change = study[study["Year"] <= 2023].copy()
change["Turnover change"] = [get("Turnover", t, y) / get("Turnover", t, y - 1) - 1 for t, y in zip(change["Ticker"], change["Year"])]
change["Margin change"] = [get("Margin", t, y) - get("Margin", t, y - 1) for t, y in zip(change["Ticker"], change["Year"])]
change["ROA next"] = [roa.at[t, y + 1] - roa.at[t, y] if t in roa.index and y + 1 in roa.columns else np.nan
                      for t, y in zip(change["Ticker"], change["Year"])]
change = change.replace([np.inf, -np.inf], np.nan)
next_year = {}
for column in ["Turnover change", "Margin change"]:
    frame = change.dropna(subset=[column, "ROA next"])
    fifth = frame.groupby("Year")[column].transform(fifths)
    next_year[column] = frame.assign(Fifth=fifth).groupby(["Year", "Fifth"])["ROA next"].median().unstack().mean()
```
{% endcapture %}
{% include ft-chart.html id="dpa-persist" src="/assets/data/article-charts.json" label="Share of S&P 500 non-financial members in the top fifth on each DuPont part that are in the top fifth again five years later, and the change in return on assets the year after a change in turnover or margin, fiscal years 1990 to 2024" code=code_persist mcp="For the S&P 500 members from 1990 to 2024, including companies that left the index later and leaving out financial companies, real estate and companies with negative equity, run the DuPont analysis on the yearly accounts. Each year, sort the members into five equal groups on asset turnover, the equity multiplier, the net profit margin and the return on equity, and give for each the share of the top group that is in the top group again five years later. Then sort them each year on the change in asset turnover and on the change in net profit margin over the year, and give per group the median change in return on assets over the next year." %}

**More than four in five companies in the top fifth for asset turnover were still there five years later, against about half for return on equity.** Margins changed places more often, and the equity multiplier sat in between. How fast a company turns over its assets follows from what kind of business it is, a supermarket or a chemical plant, and that rarely changes in five years, while a high margin draws in competitors.

The year-to-year changes point the same way. Companies whose turnover rose most in a year also saw their return on assets rise a little the year after. The companies whose margin jumped most gave part of it back the next year, and those whose margin fell most won part of it back. Both patterns are too large to be chance. In the share price the signal didn't show, though: the companies whose turnover rose most did about half a point a year better than those whose turnover fell most, a difference that could simply be chance.

## A High Return on Equity Fades Toward the Middle

Eugene Fama and Kenneth French showed that profitability is pulled back toward the average, at a rate of about 40% a year in their simple model, because competition goes after high returns.[^ff] The largest US companies were pulled back too, the most profitable ones slowly and the least profitable ones fast:

{% capture code_fade %}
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

# the DuPont analysis, the sector and the daily returns of every company
standard, sectors, returns = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    standard.append(toolkit.models.get_dupont_analysis())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])

standard = pd.concat(standard)
standard = standard[~standard.index.duplicated()]
standard.columns = [int(str(year)) for year in standard.columns]
sector = pd.concat(sectors)
sector = sector[~sector.index.duplicated()]
names = {"Net Profit Margin": "Margin", "Asset Turnover": "Turnover", "Equity Multiplier": "Leverage", "Return on Equity": "ROE"}
part = {name: standard.xs(item, level=1) for item, name in names.items()}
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


def get(name, ticker, year):
    frame = part[name]
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1


# every fiscal year for the members at the end of April of the next year, outside financial companies and real estate,
# with the return over the year from 1 May against the average member
rows = []
for year in range(1990, 2025):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        priced = year <= 2023 and ticker in returns.columns and returns[ticker].iloc[max(0, i - 21) : i].notna().sum() >= 10
        rows.append({
            "Ticker": ticker, "Year": year, **{name: get(name, ticker, year) for name in part},
            **{f"ROE {k}": get("ROE", ticker, year + k) if year + k <= 2024 else np.nan for k in range(6)},
            "Turnover change": get("Turnover", ticker, year) / get("Turnover", ticker, year - 1) - 1,
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market if priced else np.nan,
        })
study = pd.DataFrame(rows).dropna(subset=list(names.values()))
study = study[np.isfinite(study[list(names.values())]).all(axis=1)]

# the median return on equity of each fifth in the year of the sort and the five years after (positive equity, fiscal years 1990 to 2019)
positive = study[study["Leverage"] > 0].copy()
positive["Fifth"] = positive.groupby("Year")["ROE"].transform(fifths)
sorted_years = positive[positive["Year"] <= 2019]
fade = sorted_years.groupby("Fifth")[[f"ROE {k}" for k in range(6)]].median()
top_fifth_median, top_fifth_mean = sorted_years[sorted_years["Fifth"] == 5]["ROE"].agg(["median", "mean"])

# the return over the year from 1 May against the average member, by fifth, averaged over the fiscal years 1990 to 2023
by_fifth = positive.dropna(subset=["Excess"]).groupby(["Year", "Fifth"])["Excess"].mean().unstack()
highest_minus_lowest = (by_fifth[5] - by_fifth[1]).mean()

# the same return by fifth on the change in asset turnover over the fiscal year (fiscal years 1990 to 2023)
turnover = study[study["Year"] <= 2023].replace([np.inf, -np.inf], np.nan).dropna(subset=["Turnover change", "Excess"])
turnover["Fifth"] = turnover.groupby("Year")["Turnover change"].transform(fifths)
by_turnover = turnover.groupby(["Year", "Fifth"])["Excess"].mean().unstack()
rise_minus_fall = (by_turnover[5] - by_turnover[1]).mean()
```
{% endcapture %}
{% include ft-chart.html id="dpa-fade" src="/assets/data/article-charts.json" label="Median return on equity in the five years after the sort, by fifth on return on equity, and the return in the year after the accounts, S&P 500 non-financial members, fiscal years 1990 to 2023" code=code_fade mcp="For the S&P 500 members from 1990 to 2024, including companies that left the index later and leaving out financial companies, real estate and companies with negative equity, take the return on equity from the DuPont analysis of the yearly accounts. Each year, sort the members into five equal groups by it and give per group the median return on equity in that year and in each of the five years after, and the average total return over the year from 1 May of the next year minus that of the equally weighted average member." %}

**The companies with the highest return on equity earned about 37% in the year they were sorted and about 27% five years later.** That is still well above the average, so a high return on equity is partly lasting. The weakest group came back faster, from about 1% to about 10%, which fits Fama and French's finding that a low profitability recovers more quickly than a high one fades.

Investors seem to know this. In the year after the accounts came out, the members with the highest return on equity did about a point worse than those with the lowest, a difference that could simply be chance. My reading is that a high return on equity is so easy to see that it is already in the price.

## Negative Equity Turns the Ratio Upside Down

The largest trap in the formula is its denominator. A company that pays out more in buybacks and dividends over the years than it earns and raises, or that makes large losses, ends up with negative equity, and its return on equity then stops meaning anything. In the 1990s this happened to about one or two in a hundred members. By 2024 it was 27 companies, about one in fifteen:

{% capture code_negative %}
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

# the DuPont analysis and the sector of every company
standard, sectors = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    standard.append(toolkit.models.get_dupont_analysis())
    sectors.append(toolkit.get_profile().loc["Sector"])

standard = pd.concat(standard)
standard = standard[~standard.index.duplicated()]
standard.columns = [int(str(year)) for year in standard.columns]
sector = pd.concat(sectors)
sector = sector[~sector.index.duplicated()]
names = {"Net Profit Margin": "Margin", "Asset Turnover": "Turnover", "Equity Multiplier": "Leverage", "Return on Equity": "ROE"}
part = {name: standard.xs(item, level=1) for item, name in names.items()}


def get(name, ticker, year):
    frame = part[name]
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(1990, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, **{name: get(name, ticker, year) for name in part}})
study = pd.DataFrame(rows).dropna(subset=list(names.values()))
study = study[np.isfinite(study[list(names.values())]).all(axis=1)]

# the share of members with negative equity per fiscal year, and McDonald's
negative = study.groupby("Year")["Leverage"].apply(lambda values: (values < 0).mean())
negative_in_2024 = (study[study["Year"] == 2024]["Leverage"] < 0).sum()
mcdonalds = study[study["Ticker"] == "MCD"].set_index("Year").loc[2000:2024, ["ROE", "Margin"]]

# McDonald's buybacks, profit and debt from 2014 to 2018, in billions of dollars
toolkit = Toolkit(["MCD"], api_key=API_KEY, start_date="2013-01-01", end_date="2025-12-31", benchmark_ticker=None)
cash_flow = toolkit.get_cash_flow_statement()
balance_sheet = toolkit.get_balance_sheet_statement()
buybacks = -cash_flow.loc["Common Stock Purchased", "2014":"2018"].sum() / 1e9
profit = cash_flow.loc["Net Income", "2014":"2018"].sum() / 1e9
debt = balance_sheet.loc["Total Debt", ["2014", "2018"]] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="dpa-negative" src="/assets/data/article-charts.json" label="Share of S&P 500 non-financial members with negative equity by fiscal year, 1990 to 2024, and McDonald's return on equity and net profit margin, 2000 to 2024" code=code_negative mcp="For the S&P 500 members from 1990 to 2024, including companies that left the index later and leaving out financial companies and real estate, run the DuPont analysis on the yearly accounts and give per fiscal year the share of members with a negative equity multiplier. Then give the DuPont analysis of McDonald's (MCD) from 2000 to 2024." %}

**McDonald's earned 192% on its equity in 2016 and a negative return every year from 2017, while its profit margin rose from about 19% to over 30%.** The business itself did well. From 2014 to 2018 McDonald's spent about $30 billion on its own shares, more than its profit over those years, and its debt doubled to about $31 billion. Its equity fell below zero, and the formula divided a growing profit by a negative number. Boeing, after years of losses, and Starbucks, Lowe's and the tobacco company Philip Morris, after years of payouts, were among the members in the same position at the end of the period.

The same small denominators distort averages. In the top fifth of members on return on equity, the median company earned about 37% on its equity, the plain average about 96%, pulled up by a handful of companies with almost no equity left. That is why every number in this article is a median, and why a screen should exclude negative equity or switch to return on assets.

The 1990 accounts cover only about 150 members with full data and came in a recession year, so the starting point matters. Starting in 1998 instead, when about 220 members are covered, the typical return on equity was about 17% then and 16% in 2024, while margins still went up and turnover down.

## What This Means for a Return on Equity Screen

The textbook says that leverage raises a company's return on equity and its risk with it, and that high profitability attracts competition and fades. The data for the largest US companies agrees with both. Research also finds that more profitable companies have earned higher share returns, as in the [gross profitability](/articles/gross-profitability-premium) and [quality](/articles/quality-factor-returns) premiums. This test doesn't show that for return on equity, but it sorts on that one ratio alone, weighs companies equally, covers only large ones and doesn't take the share price into account, so it is no evidence against those findings.

For an analyst, my reading is that a return on equity should be compared only within a sector and read through its parts. Turnover is the part most likely to still be there in five years, a margin that just jumped tends to give some of it back, and a ratio built on thin or negative equity says more about the balance sheet than about the business. Over these 35 years the margin of the typical large company more than doubled with the help of lower taxes and interest, while its return on equity stayed where it was. A forecast that assumes margins keep widening should also say what happens to turnover and to the tax rate.

[^johnson]: [Johnson, H. T. (1975). Management Accounting in an Early Integrated Industrial: E. I. duPont de Nemours Powder Company, 1903-1912. Business History Review, 49(2), 184-204](https://doi.org/10.2307/3113699){:target="_blank"}
[^smolyansky]: [Smolyansky, M. (2023). End of an Era: The Coming Long-Run Slowdown in Corporate Profit Growth and Stock Returns. Finance and Economics Discussion Series 2023-041, Federal Reserve Board](https://doi.org/10.17016/feds.2023.041){:target="_blank"}
[^soliman]: [Soliman, M. T. (2008). The Use of DuPont Analysis by Market Participants. The Accounting Review, 83(3), 823-853](https://doi.org/10.2308/accr.2008.83.3.823){:target="_blank"}, building on [Fairfield, P. M., and Yohn, T. L. (2001). Using Asset Turnover and Profit Margin to Forecast Changes in Profitability. Review of Accounting Studies, 6(4), 371-385](https://doi.org/10.1023/A:1012430513430){:target="_blank"}
[^ff]: [Fama, E. F., and French, K. R. (2000). Forecasting Profitability and Earnings. Journal of Business, 73(2), 161-175](https://doi.org/10.1086/209638){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from December 1989 to November 2025 come from the dated index changes published by FinancialModelingPrep, as do the yearly financial statements, the company sectors and the daily prices, adjusted for splits and dividends. Data to 31 December 2025.

**How the series is built.** The DuPont analysis writes the return on equity as the net profit margin (net income over revenue) times the asset turnover (revenue over the average of the total assets at the start and end of the year) times the equity multiplier (average total assets over average equity). The extended version splits the net margin into the operating margin (operating income over revenue), the interest burden (profit before tax over operating income) and the tax burden (net income over profit before tax). A company counts for a fiscal year when it was a member at the end of April of the next year, when almost every annual report is out. Financial companies and real estate are left out. That leaves 10,199 company-years of 598 companies for fiscal years 1990 to 2024, between 154 and 404 a year.

**What I did to it.** Every figure is a median over the members of the year, or over all company-years for the sectors; the medians of the three parts don't multiply exactly to the median return on equity. The share of net margin growth from lower tax compares the logarithmic change of the median tax burden from 1990 to 2024 with that of the median operating margin and interest burden. For the five-year comparisons the fifths are formed among members with positive equity, and a company counts when it is a member in both years; the five-year paths follow a company in its own accounts, also after it left the index. The change in return on assets is that of the net margin times the turnover, with the fifths formed each year and the median change averaged over the years; the gap between the highest and lowest fifth is 0.65 percentage points for turnover (t-value 3.5) and -2.34 for margin (t-value -6.8). The return over the year from 1 May is set against the equally weighted average member over the same days; the gap between the highest and lowest fifth on return on equity is -1.2 percentage points a year (t-value -0.5), and on the change in turnover +0.5 (t-value 0.2). Price errors are removed as in the [lottery stocks article](/articles/lottery-stocks-skewness).

**Limits.** Soliman, Fairfield and Yohn split the return on net operating assets, which leaves out cash and debt; this test uses the return on equity on total assets, the version most screens use. Many members of the 1990s have no accounts in the data, so those years rest on the companies that survived, and some companies' figures are the restated ones. Goodwill, buybacks and one-off charges move the equity and the margin for reasons unrelated to the business in a given year. The test covers large US companies only.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the [DuPont analysis](/projects/financetoolkit/docs/models/dupont-analysis) in its standard and extended form, the company profiles, McDonald's cash flow statement and balance sheet, and the daily prices. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Soliman, M. T. (2008). [The Use of DuPont Analysis by Market Participants](https://doi.org/10.2308/accr.2008.83.3.823){:target="_blank"}. The Accounting Review, 83(3), 823-853.
- Nissim, D., and Penman, S. H. (2001). [Ratio Analysis and Equity Valuation: From Research to Practice](https://doi.org/10.1023/A:1011338221623){:target="_blank"}. Review of Accounting Studies, 6(1), 109-154.
- Fama, E. F., and French, K. R. (2000). [Forecasting Profitability and Earnings](https://doi.org/10.1086/209638){:target="_blank"}. Journal of Business, 73(2), 161-175.

{% include ft-charts-script.html %}
