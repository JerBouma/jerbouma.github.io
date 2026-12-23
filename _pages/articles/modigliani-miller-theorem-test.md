---
title: "The Modigliani-Miller Theorem Tested on the S&P 500"
seo_title: "Modigliani-Miller Theorem Tested: Debt, Beta and Value"
date: 2032-02-10 15:00:00 +0100
last_modified_at: 2028-07-20
permalink: /articles/modigliani-miller-theorem-test
excerpt: "When a company carried more debt, its shares got riskier, as Modigliani and Miller predicted, but only about a fifth as much as the textbook formula says. Comparing different companies, the shares of the most indebted were no riskier at all, because companies with calm businesses borrow the most."
description: "The Modigliani-Miller theorem tested on S&P 500 companies from 2000 to 2025: how debt changed the beta of the shares, their return and their value, with the traps."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Modigliani and Miller argued that the way a company is financed doesn't change what it is worth, only how its risk is split between lenders and shareholders. I tested what that predicts on the accounts and share prices of the S&P 500 members since 2000."
key_points:
  - "When a company carried more debt than it usually did, its shares swung more with the market, as Modigliani and Miller predicted, but only about a fifth as much as the textbook formula says."
  - "Comparing different companies, the shares of the most indebted were no riskier than those of the least indebted, because companies with calm businesses, such as utilities, borrow the most."
  - "The shares of the most indebted companies didn't earn a reliably higher return, and investors paid less for each dollar of their operating profit."
cover:
  image: /assets/images/articles/modigliani-miller-theorem-test/cover.jpg
  alt: "A Dutch still life painting of a table with a large decorated pie topped with a turkey, a cut lemon, olives, a glass of wine and a pewter jug against a dark background."
  credit: "Pieter Claesz, Still Life with a Turkey Pie, 1627, Rijksmuseum, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_Claesz._-_Stilleven_met_kalkoenpastei_-_Google_Art_Project.jpg"
  position: "50% 50%"
  creator: "Pieter Claesz"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 2000 to 2023, the typical utility in the S&P 500, a supplier of electricity, gas or water, paid for about 45% of its value with debt, and the typical technology company about 8%. Yet the shares of the utilities moved about half as much with the market as those of the technology companies.

Does debt make a company's shares riskier? The textbook says it does. Franco Modigliani and Merton Miller showed that debt doesn't change the business itself. The risk of that business then falls on a thinner slice of the company, the shares, so they swing more. When a company carried more debt than it usually did, its shares did swing more, but the rise was only about a fifth of what the textbook formula predicts. When different companies are compared, the effect disappears, because the companies that borrow the most have the calmest businesses. I used the yearly accounts and daily share prices of the S&P 500 members from 2000 to 2025, leaving out banks, insurers and real estate.

## Calm Businesses Carried the Most Debt

In 1958 Modigliani and Miller made two claims about a company in a simplified world, without taxes and without costs of going bankrupt.[^mm] The first is that a company's value depends on what its business earns and how risky that is, and not on how much of it is paid for with debt. The second follows from it: the more debt a company has, the riskier its shares, so the higher the return its shareholders should expect.

The usual measure of that risk is a share's beta: how much it moves when the market moves. A share with a beta of 1 moves in step with the market, and one with a beta of 0.5 half as much. In 1972 Robert Hamada turned the second claim into a formula that takes the debt out of a share's beta. What is left, the asset beta, measures the risk of the business alone.[^hamada] I sorted the companies each year into five equal groups, from the least to the most debt as a share of their value. The most indebted group did not have the riskiest shares:

{% capture code_beta %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("2000-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the market value at each fiscal year-end, the balance sheet, the income statement, the sector and the daily returns of every company
market_cap, balance, income, profiles, returns = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1999-01-01", end_date="2025-12-31", benchmark_ticker=None)
    market_cap.append(toolkit.ratios.get_market_cap())
    balance.append(toolkit.get_balance_sheet_statement())
    income.append(toolkit.get_income_statement())
    profiles.append(toolkit.get_profile().loc[["Sector"]].T)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)[:4]) for year in frame.columns]
    return frame.loc[:, ~frame.columns.duplicated()]


equity, balance, income = by_year(pd.concat(market_cap)), by_year(pd.concat(balance)), by_year(pd.concat(income))
debt, leases = balance.xs("Total Debt", level=1), balance.xs("Capital Lease Obligations", level=1)
cash, assets = balance.xs("Cash and Short Term Investments", level=1), balance.xs("Total Assets", level=1)
operating = income.xs("Operating Income", level=1)
sector = pd.concat(profiles)["Sector"]
sector = sector[~sector.index.duplicated()]


def get(frame, ticker, year):
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year from 2000 for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(2000, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, "Sector": sector.get(ticker), "Equity": get(equity, ticker, year),
                     "Gross": get(debt, ticker, year), "Debt": get(debt, ticker, year) - np.nan_to_num(get(leases, ticker, year)),
                     "Cash": get(cash, ticker, year), "Assets": get(assets, ticker, year), "EBIT": get(operating, ticker, year)})
study = pd.DataFrame(rows)
study = study[(study["Equity"] > 0) & (study["Debt"] >= 0)].copy()

# leverage: debt without lease liabilities over debt plus the market value of the shares
study["Leverage"] = study["Debt"] / (study["Debt"] + study["Equity"])
study["Tax"] = np.where(study["Year"] <= 2017, 0.35, 0.21)

returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1999-01-01":"2025-12-31"]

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

# the S&P 500 index
index = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1999-01-01", end_date="2025-12-31", benchmark_ticker=None)

market = index.get_historical_data(period="daily")["Return"]
market.index = market.index.to_timestamp()
market = market.reindex(returns.index)

# the beta of the shares over the 252 trading days from 1 May after the fiscal year, against the S&P 500
betas, vols = [], []
for ticker, year in zip(study["Ticker"], study["Year"]):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    own = returns[ticker].iloc[i : i + 252] if ticker in returns.columns and year <= 2023 else pd.Series(dtype=float)
    ok = own.notna() & market.iloc[i : i + 252].reindex(own.index).notna()
    if ok.sum() < 150:
        betas.append(np.nan), vols.append(np.nan)
        continue
    betas.append(np.cov(own[ok], market.loc[own[ok].index])[0, 1] / np.var(market.loc[own[ok].index], ddof=1))
    vols.append(own[ok].std() * np.sqrt(252))
study["Beta"], study["Volatility"] = betas, vols

# the asset beta: the beta without the debt, with Hamada's formula
study["Asset beta"] = study["Beta"] / (1 + (1 - study["Tax"]) * study["Debt"] / study["Equity"])
study = study.dropna(subset=["Beta"])

# the median beta of the shares and of the business by fifth on leverage, over all companies and within each sector
study["Fifth"] = study.groupby("Year")["Leverage"].transform(lambda values: pd.qcut(values.rank(method="first"), 5, labels=False) + 1)
study["Sector fifth"] = study.groupby(["Year", "Sector"])["Leverage"].transform(
    lambda values: pd.qcut(values.rank(method="first"), 5, labels=False) + 1 if len(values) >= 10 else np.nan)
all_companies = study.groupby("Fifth")[["Beta", "Asset beta"]].median()
within_sector = study.groupby("Sector fifth")[["Beta", "Asset beta"]].median()
by_sector = study.groupby("Sector")[["Leverage", "Beta", "Asset beta"]].median()
```
{% endcapture %}
{% include ft-chart.html id="mm-beta" src="/assets/data/article-charts.json" label="Median beta of the shares and asset beta by fifth on leverage, S&P 500 members outside financials and real estate, fiscal years 2000 to 2023" code=code_beta mcp="For the S&P 500 members from fiscal 2000 to 2023, including companies that left the index later and leaving out financial companies and real estate, take each company's leverage at the fiscal year-end: the total debt without lease liabilities over that debt plus the market capitalization. Give the beta of its daily returns against the S&P 500 over the year from 1 May after the fiscal year, and the asset beta with Hamada's formula at a tax rate of 35 percent to 2017 and 21 percent after. Each year, sort the companies into five equal groups on leverage, and give per group the median beta and asset beta, over all companies and with the groups formed within each sector." %}

**The shares of the companies with the most debt moved a little less with the market than those with the least, while the businesses behind them were about half as risky.**

Companies choose their debt, and lenders lend most against steady cash flows. A utility with regulated prices can carry far more debt than a technology company whose profits can halve in a bad year. Compared only with companies in their own sector, the most indebted did have slightly riskier shares than the least indebted, which is what the textbook predicts.

## Within a Company, More Debt Made the Shares Riskier

The cleanest test compares a company with itself: the years in which it carried more debt than it usually did against the years in which it carried less. The business is then mostly the same. Hamada's formula, which analysts use to carry a beta over from similar companies to the one they value, says how much the beta should rise. In a company's most indebted years its shares did swing more with the market, though far less than the formula says:

{% capture code_within %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("2000-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the market value at each fiscal year-end, the balance sheet, the income statement, the sector and the daily returns of every company
market_cap, balance, income, profiles, returns = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1999-01-01", end_date="2025-12-31", benchmark_ticker=None)
    market_cap.append(toolkit.ratios.get_market_cap())
    balance.append(toolkit.get_balance_sheet_statement())
    income.append(toolkit.get_income_statement())
    profiles.append(toolkit.get_profile().loc[["Sector"]].T)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)[:4]) for year in frame.columns]
    return frame.loc[:, ~frame.columns.duplicated()]


equity, balance, income = by_year(pd.concat(market_cap)), by_year(pd.concat(balance)), by_year(pd.concat(income))
debt, leases = balance.xs("Total Debt", level=1), balance.xs("Capital Lease Obligations", level=1)
cash, assets = balance.xs("Cash and Short Term Investments", level=1), balance.xs("Total Assets", level=1)
operating = income.xs("Operating Income", level=1)
sector = pd.concat(profiles)["Sector"]
sector = sector[~sector.index.duplicated()]


def get(frame, ticker, year):
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year from 2000 for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(2000, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, "Sector": sector.get(ticker), "Equity": get(equity, ticker, year),
                     "Gross": get(debt, ticker, year), "Debt": get(debt, ticker, year) - np.nan_to_num(get(leases, ticker, year)),
                     "Cash": get(cash, ticker, year), "Assets": get(assets, ticker, year), "EBIT": get(operating, ticker, year)})
study = pd.DataFrame(rows)
study = study[(study["Equity"] > 0) & (study["Debt"] >= 0)].copy()

# leverage: debt without lease liabilities over debt plus the market value of the shares
study["Leverage"] = study["Debt"] / (study["Debt"] + study["Equity"])
study["Tax"] = np.where(study["Year"] <= 2017, 0.35, 0.21)

returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1999-01-01":"2025-12-31"]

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

# the S&P 500 index
index = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1999-01-01", end_date="2025-12-31", benchmark_ticker=None)

market = index.get_historical_data(period="daily")["Return"]
market.index = market.index.to_timestamp()
market = market.reindex(returns.index)

# the beta of the shares over the 252 trading days from 1 May after the fiscal year, against the S&P 500
betas, vols = [], []
for ticker, year in zip(study["Ticker"], study["Year"]):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    own = returns[ticker].iloc[i : i + 252] if ticker in returns.columns and year <= 2023 else pd.Series(dtype=float)
    ok = own.notna() & market.iloc[i : i + 252].reindex(own.index).notna()
    if ok.sum() < 150:
        betas.append(np.nan), vols.append(np.nan)
        continue
    betas.append(np.cov(own[ok], market.loc[own[ok].index])[0, 1] / np.var(market.loc[own[ok].index], ddof=1))
    vols.append(own[ok].std() * np.sqrt(252))
study["Beta"], study["Volatility"] = betas, vols

# the asset beta: the beta without the debt, with Hamada's formula
study["Asset beta"] = study["Beta"] / (1 + (1 - study["Tax"]) * study["Debt"] / study["Equity"])
study = study.dropna(subset=["Beta"])

# each company against its own average, with the average of all companies in that year taken off
study = study[study.groupby("Ticker")["Year"].transform("size") >= 8].copy()
asset_beta = study.groupby("Ticker")["Asset beta"].transform("mean")
study["Formula"] = asset_beta * (1 + (1 - study["Tax"]) * study["Debt"] / study["Equity"])
for column in ["Leverage", "Beta", "Formula"]:
    study[column + " gap"] = study[column] - study.groupby("Ticker")[column].transform("mean")
    study[column + " gap"] -= study.groupby("Year")[column + " gap"].transform("mean")

# the measured and the predicted change in beta by fifth on the company's own leverage, and per unit of leverage
study["Fifth"] = pd.qcut(study["Leverage gap"].rank(method="first"), 5, labels=False) + 1
by_fifth = study.groupby("Fifth")[["Beta gap", "Formula gap"]].mean()
measured = np.polyfit(study["Leverage gap"], study["Beta gap"], 1)[0]
formula = np.polyfit(study["Leverage gap"], study["Formula gap"], 1)[0]
```
{% endcapture %}
{% include ft-chart.html id="mm-within" src="/assets/data/article-charts.json" label="Change in the beta of a company's shares by fifth on its leverage against its own average, measured and from Hamada's formula, S&P 500 members, fiscal years 2000 to 2023" code=code_within mcp="For the S&P 500 members from fiscal 2000 to 2023, including companies that left the index later and leaving out financial companies and real estate, take each company's leverage at the fiscal year-end: the total debt without lease liabilities over that debt plus the market capitalization. Give the beta of its daily returns against the S&P 500 over the year from 1 May after the fiscal year. For each company with at least eight years, set its leverage and beta against its own average, take off the average of all companies in that year, and give the change in beta per unit of leverage, measured and as Hamada's formula predicts when the company's average asset beta is relevered at each year's leverage." %}

**Ten percentage points more debt as a share of a company's value raised the beta of its shares by about 0.03, a fifth of the 0.17 the formula predicts.**

The rise is too large to be chance, so the direction of Modigliani and Miller's second claim holds, but the effect was far smaller than the formula says. My reading is that the formula assumes too much stays fixed. It takes the business to be as risky as before and the lenders to carry none of the risk. In practice a company often borrows more once its business has become steadier, and the lenders of a struggling company share in its fate. The data shows the size of the effect, not its cause.

## Indebted Shares Didn't Earn a Reliably Higher Return

If debt makes shares riskier, their holders should be paid for it with a higher return. Over the year after their accounts came out, the shares of the most indebted companies did a little better than those of the least indebted, but not in a way that held up:

{% capture code_returns %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("2000-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the market value at each fiscal year-end, the balance sheet, the income statement, the sector and the daily returns of every company
market_cap, balance, income, profiles, returns = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1999-01-01", end_date="2025-12-31", benchmark_ticker=None)
    market_cap.append(toolkit.ratios.get_market_cap())
    balance.append(toolkit.get_balance_sheet_statement())
    income.append(toolkit.get_income_statement())
    profiles.append(toolkit.get_profile().loc[["Sector"]].T)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)[:4]) for year in frame.columns]
    return frame.loc[:, ~frame.columns.duplicated()]


equity, balance, income = by_year(pd.concat(market_cap)), by_year(pd.concat(balance)), by_year(pd.concat(income))
debt, leases = balance.xs("Total Debt", level=1), balance.xs("Capital Lease Obligations", level=1)
cash, assets = balance.xs("Cash and Short Term Investments", level=1), balance.xs("Total Assets", level=1)
operating = income.xs("Operating Income", level=1)
sector = pd.concat(profiles)["Sector"]
sector = sector[~sector.index.duplicated()]


def get(frame, ticker, year):
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year from 2000 for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(2000, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, "Sector": sector.get(ticker), "Equity": get(equity, ticker, year),
                     "Gross": get(debt, ticker, year), "Debt": get(debt, ticker, year) - np.nan_to_num(get(leases, ticker, year)),
                     "Cash": get(cash, ticker, year), "Assets": get(assets, ticker, year), "EBIT": get(operating, ticker, year)})
study = pd.DataFrame(rows)
study = study[(study["Equity"] > 0) & (study["Debt"] >= 0)].copy()

# leverage: debt without lease liabilities over debt plus the market value of the shares
study["Leverage"] = study["Debt"] / (study["Debt"] + study["Equity"])
study["Tax"] = np.where(study["Year"] <= 2017, 0.35, 0.21)

returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1999-01-01":"2025-12-31"]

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
returns = returns.loc["2000-12-01":"2025-12-31"]
previous = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(str(m), set()))) for m in previous.unique()}, index=returns.columns).T
average = returns.where(member.loc[previous].to_numpy()).mean(axis=1).fillna(0)

# the return over the year from 1 May after the fiscal year, against the average member
excess = {}
for ticker, year in zip(study["Ticker"], study["Year"]):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    if year > 2023 or ticker not in returns.columns or returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
        continue
    own = (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1
    excess[(ticker, year)] = own - ((1 + average.iloc[i : i + 252]).prod() - 1)
priced = study.assign(Excess=[excess.get(key, np.nan) for key in zip(study["Ticker"], study["Year"])]).dropna(subset=["Excess"])

# the average per fifth on leverage, and the fifth with the most debt minus the fifth with the least each year
priced["Fifth"] = priced.groupby("Year")["Leverage"].transform(lambda values: pd.qcut(values.rank(method="first"), 5, labels=False) + 1)
by_fifth = priced.groupby(["Year", "Fifth"])["Excess"].mean().unstack()
most_minus_least = by_fifth[5] - by_fifth[1]
```
{% endcapture %}
{% include ft-chart.html id="mm-returns" src="/assets/data/article-charts.json" label="Return in the year after the accounts by fifth on leverage, against the equally weighted average member, S&P 500 members, fiscal years 2000 to 2023" code=code_returns mcp="For the S&P 500 members from fiscal 2000 to 2023, including companies that left the index later and leaving out financial companies and real estate, take each company's leverage at the fiscal year-end: the total debt without lease liabilities over that debt plus the market capitalization. Each year, sort the companies into five equal groups on leverage and give per group the average total return over the year from 1 May of the next year minus that of the equally weighted average member, and the group with the most debt minus the group with the least for each year." %}

**The most indebted companies beat the least indebted by almost 2 percentage points a year, a gap that could simply be chance.** The gap also didn't last. The shares of the most indebted companies came out ahead in the first half of the period, much of that in a few years such as the rebound after March 2009, the low point of the financial crisis, when the shares that had fallen most rose most. In the second half they fell behind.

That fits what the betas showed. The shares of the most indebted companies were not the riskiest, so there was no reason to expect a higher return from them. The theory promises a higher return only when more debt is put on the same business.

## Debt Didn't Show Up as Extra Value

In 1963 Modigliani and Miller corrected their first claim for taxes. Interest is deducted from profit before it is taxed, so debt saves tax, and a company with more debt should be worth more. The textbook adds that this holds up to a point, beyond which the cost of possibly running into trouble with the debt outweighs the tax saved.

To test it I compared what investors paid for a company's operating profit, the profit before interest and tax. I divided that profit by the enterprise value, which is the market value of the shares plus the debt minus the cash. A lower figure means investors paid more for each dollar of profit. If debt added value, the most indebted companies in a sector should show a lower figure than the least indebted. They showed a higher one:

{% capture code_value %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("2000-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the market value at each fiscal year-end, the balance sheet, the income statement, the sector and the daily returns of every company
market_cap, balance, income, profiles, returns = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1999-01-01", end_date="2025-12-31", benchmark_ticker=None)
    market_cap.append(toolkit.ratios.get_market_cap())
    balance.append(toolkit.get_balance_sheet_statement())
    income.append(toolkit.get_income_statement())
    profiles.append(toolkit.get_profile().loc[["Sector"]].T)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)[:4]) for year in frame.columns]
    return frame.loc[:, ~frame.columns.duplicated()]


equity, balance, income = by_year(pd.concat(market_cap)), by_year(pd.concat(balance)), by_year(pd.concat(income))
debt, leases = balance.xs("Total Debt", level=1), balance.xs("Capital Lease Obligations", level=1)
cash, assets = balance.xs("Cash and Short Term Investments", level=1), balance.xs("Total Assets", level=1)
operating = income.xs("Operating Income", level=1)
sector = pd.concat(profiles)["Sector"]
sector = sector[~sector.index.duplicated()]


def get(frame, ticker, year):
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year from 2000 for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(2000, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, "Sector": sector.get(ticker), "Equity": get(equity, ticker, year),
                     "Gross": get(debt, ticker, year), "Debt": get(debt, ticker, year) - np.nan_to_num(get(leases, ticker, year)),
                     "Cash": get(cash, ticker, year), "Assets": get(assets, ticker, year), "EBIT": get(operating, ticker, year)})
study = pd.DataFrame(rows)
study = study[(study["Equity"] > 0) & (study["Debt"] >= 0)].copy()

# leverage: debt without lease liabilities over debt plus the market value of the shares
study["Leverage"] = study["Debt"] / (study["Debt"] + study["Equity"])
study["Tax"] = np.where(study["Year"] <= 2017, 0.35, 0.21)

# operating profit over enterprise value, by fifth on leverage within each sector, before and after the 2017 tax cut
study["Enterprise value"] = study["Equity"] + study["Debt"] - study["Cash"].fillna(0)
study["Yield"] = study["EBIT"] / study["Enterprise value"]
valued = study[(study["Enterprise value"] > 0) & study["Yield"].notna()].copy()
valued["Sector fifth"] = valued.groupby(["Year", "Sector"])["Leverage"].transform(
    lambda values: pd.qcut(values.rank(method="first"), 5, labels=False) + 1 if len(values) >= 10 else np.nan)
before = valued[valued["Year"] <= 2017].groupby("Sector fifth")["Yield"].median()
after = valued[valued["Year"] >= 2018].groupby("Sector fifth")["Yield"].median()
```
{% endcapture %}
{% include ft-chart.html id="mm-value" src="/assets/data/article-charts.json" label="Median operating profit over enterprise value by fifth on leverage within each sector, S&P 500 members, fiscal years 2000 to 2017 and 2018 to 2024" code=code_value mcp="For the S&P 500 members from fiscal 2000 to 2024, including companies that left the index later and leaving out financial companies and real estate, take each company's leverage at the fiscal year-end: the total debt without lease liabilities over that debt plus the market capitalization. Give the operating income over the enterprise value, the market capitalization plus that debt minus cash and short-term investments. Each year, sort the companies into five equal groups on leverage within each sector, and give per group the median for fiscal 2000 to 2017 and for 2018 to 2024." %}

**Investors paid less for each dollar of operating profit at the companies with the most debt than at those with the least, before and after the 2017 tax cut.**

The cut lowered the federal tax rate on company profits from 35% to 21% and capped the deduction for interest.[^tcja] Debt saved less tax after it, and the gap between the two groups widened slightly. Interest rates and the market's taste for growth companies changed over the same years, though, so I wouldn't read much into it.

The result doesn't say that debt destroys value. Eugene Fama and Kenneth French found the same for US companies in 1998, and read it as a sign that debt says something about how profitable a company is, which hides any tax effect.[^ff] The companies investors value most, with strong growth ahead, rarely need to borrow. Next to that, a company whose shares have fallen has more debt relative to its value without having borrowed a dollar more. That is the first trap of this test.

## A Falling Share Price Looks Like New Debt

This test measures debt against the market value of the company, its debt plus the market value of its shares, so the measure moves with the share price. In the financial crisis of 2008, when the S&P 500 lost almost two fifths of its value, companies looked far more indebted than they had become:

{% capture code_traps %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("2000-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the market value at each fiscal year-end, the balance sheet, the income statement, the sector and the daily returns of every company
market_cap, balance, income, profiles, returns = [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1999-01-01", end_date="2025-12-31", benchmark_ticker=None)
    market_cap.append(toolkit.ratios.get_market_cap())
    balance.append(toolkit.get_balance_sheet_statement())
    income.append(toolkit.get_income_statement())
    profiles.append(toolkit.get_profile().loc[["Sector"]].T)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)[:4]) for year in frame.columns]
    return frame.loc[:, ~frame.columns.duplicated()]


equity, balance, income = by_year(pd.concat(market_cap)), by_year(pd.concat(balance)), by_year(pd.concat(income))
debt, leases = balance.xs("Total Debt", level=1), balance.xs("Capital Lease Obligations", level=1)
cash, assets = balance.xs("Cash and Short Term Investments", level=1), balance.xs("Total Assets", level=1)
operating = income.xs("Operating Income", level=1)
sector = pd.concat(profiles)["Sector"]
sector = sector[~sector.index.duplicated()]


def get(frame, ticker, year):
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


# every fiscal year from 2000 for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(2000, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, "Sector": sector.get(ticker), "Equity": get(equity, ticker, year),
                     "Gross": get(debt, ticker, year), "Debt": get(debt, ticker, year) - np.nan_to_num(get(leases, ticker, year)),
                     "Cash": get(cash, ticker, year), "Assets": get(assets, ticker, year), "EBIT": get(operating, ticker, year)})
study = pd.DataFrame(rows)
study = study[(study["Equity"] > 0) & (study["Debt"] >= 0)].copy()

# leverage: debt without lease liabilities over debt plus the market value of the shares
study["Leverage"] = study["Debt"] / (study["Debt"] + study["Equity"])
study["Tax"] = np.where(study["Year"] <= 2017, 0.35, 0.21)

# the median leverage each year at market value, at book value and with lease liabilities counted as debt
study["Debt over assets"] = study["Debt"] / study["Assets"]
study["With leases"] = study["Gross"] / (study["Gross"] + study["Equity"])
market_leverage = study.groupby("Year")["Leverage"].median()
book_leverage = study[study["Assets"] > 0].groupby("Year")["Debt over assets"].median()
with_leases = study.groupby("Year")["With leases"].median()
```
{% endcapture %}
{% include ft-chart.html id="mm-traps" src="/assets/data/article-charts.json" label="Median leverage at market value, debt over total assets and leverage with leases, S&P 500 members outside financials and real estate, fiscal years 2000 to 2024" code=code_traps mcp="For the S&P 500 members from fiscal 2000 to 2024, including companies that left the index later and leaving out financial companies and real estate, take each company's leverage at the fiscal year-end: the total debt without lease liabilities over that debt plus the market capitalization. Give per fiscal year the median of that leverage, the median of the debt over total assets, and the median leverage when lease liabilities are counted as debt." %}

**The typical company's debt went from about 15% to about 20% of its market value in 2008, while measured against its assets it rose far less.** A test that sorts companies this way therefore pushes those whose shares have just fallen towards the most indebted group.

Leases are the second trap. Since 2019 US companies have to show their leases on the balance sheet, and the data counts part of them as debt. That raises the typical company's debt by one to two percentage points without any new borrowing, which is why I left leases out.

The third trap is the period. The rise in beta with a company's own debt came almost entirely from 2012 on. The years before held two crashes, when share prices drove most of the changes in debt at market value. In those years a company's beta hardly moved with its debt. The direction of Modigliani and Miller's second claim holds over the whole period, but how strong it is depends on the years.

## What This Means for Relevering a Beta

The textbook holds where it can be tested cleanly: within a company, more debt made the shares riskier, as Modigliani and Miller's second claim says. The data doesn't show debt adding value. A comparison between different companies hides both effects, because the ones that borrow the most have the steadiest businesses.

Analysts often estimate a company's cost of equity, the return its shareholders require, from the betas of similar companies. My reading is that it is worth taking the debt out of those betas first, because debt differs so much between sectors. The business of the typical utility had a beta of about 0.36, while its shares had one of 0.59. The formula went furthest from the data in the next step, relevering the beta, which means putting the debt back in for a company that changes its debt. There it predicted about five times the rise in beta that the shares showed.

[^mm]: [Modigliani, F., and Miller, M. H. (1958). The Cost of Capital, Corporation Finance and the Theory of Investment. American Economic Review, 48(3), 261-297](https://www.aeaweb.org/aer/top20/48.3.261-297.pdf){:target="_blank"}
[^hamada]: [Hamada, R. S. (1972). The Effect of the Firm's Capital Structure on the Systematic Risk of Common Stocks. Journal of Finance, 27(2), 435-452](https://ideas.repec.org/a/bla/jfinan/v27y1972i2p435-52.html){:target="_blank"}
[^tcja]: [Public Law 115-97 (the Tax Cuts and Jobs Act), sections 13001 and 13301, 22 December 2017](https://www.congress.gov/115/plaws/publ97/PLAW-115publ97.htm){:target="_blank"}
[^ff]: [Fama, E. F., and French, K. R. (1998). Taxes, Financing Decisions, and Firm Value. Journal of Finance, 53(3), 819-843 (CFA Institute digest summary)](https://rpc.cfainstitute.org/research/cfa-digest/1999/02/taxes-financing-decisions-and-firm-value-digest-summary){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from December 2000 to November 2025 come from the dated index changes published by FinancialModelingPrep, as do the yearly financial statements, the market value of the shares at every fiscal year-end, the company sectors and the daily prices, adjusted for splits and dividends. The S&P 500 index comes from the same source. Data to 31 December 2025.

**How the series is built.** A company counts for a fiscal year when it was a member at the end of April of the next year, outside financial companies and real estate, with a market value and debt in the data: between 215 and 403 companies a year, 557 in all. Leverage is the total debt without lease liabilities over that debt plus the market value of the shares, both at the fiscal year-end. The beta of the shares is the slope of their daily returns on those of the S&P 500 over the 252 trading days from 1 May after the fiscal year, with at least 150 days of prices. The asset beta takes the debt out with Hamada's formula, beta of the shares over one plus one minus the tax rate times debt over equity, at the federal rate of 35% to fiscal 2017 and 21% after, and assumes the debt carries no market risk.

**What I did to it.** The test starts with fiscal 2000, because before that fewer than three in five members have their debt in the data. Betas and returns run to fiscal 2023, the last year with a full year of prices after it. The fifths are formed each year, over all companies or within each sector with at least ten companies. For the comparison within a company, each company with at least eight years (380 companies) is set against its own average, with the average of all companies in that year taken off, and the formula relevers its average asset beta at each year's leverage. The slope of the measured beta on leverage is 0.31 (t-value 4.8, standard errors clustered by company) against 1.71 for the formula, 0.03 against 1.85 from 2000 to 2011 and 0.38 against 1.56 from 2012 to 2023. The most indebted fifth earned 1.7 percentage points a year more than the least indebted over the year from 1 May (t-value 0.6), 2.2 points within sectors (t-value 0.9). Price errors are removed as in the [lottery stocks article](/articles/lottery-stocks-skewness).

**Limits.** Each company's profile gives one sector for all years. Market leverage moves with the share price, and the beta of a single year is a noisy estimate. The test covers the largest US companies, mostly rated investment grade, so it says little about companies close to default, where lenders share more of the risk. The 2017 tax cut also capped the deduction for interest, so the change in the tax saving differs by company.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the [market capitalization](/projects/financetoolkit/docs/ratios/market-capitalization), the statements, the company profiles and the daily prices of the members and the S&P 500. The Toolkit's [unlevered beta](/projects/financetoolkit/docs/models/unlevered-beta) gives Hamada's asset beta directly. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Modigliani, F., and Miller, M. H. (1958). [The Cost of Capital, Corporation Finance and the Theory of Investment](https://www.aeaweb.org/aer/top20/48.3.261-297.pdf){:target="_blank"}. American Economic Review.
- Miller, M. H. (1988). [The Modigliani-Miller Propositions after Thirty Years](https://www.aeaweb.org/articles?id=10.1257/jep.2.4.99){:target="_blank"}. Journal of Economic Perspectives.
- Hamada, R. S. (1972). [The Effect of the Firm's Capital Structure on the Systematic Risk of Common Stocks](https://ideas.repec.org/a/bla/jfinan/v27y1972i2p435-52.html){:target="_blank"}. Journal of Finance.

{% include ft-charts-script.html %}
