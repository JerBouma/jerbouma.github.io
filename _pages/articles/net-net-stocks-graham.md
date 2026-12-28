---
title: "Graham's Net-Nets Tested: Rare, Mostly Biotech and Ahead"
seo_title: "Graham's Net-Net Stocks Tested on US Data, 2012 to 2025"
date: 2036-04-01 15:00:00 +0200
last_modified_at: 2036-04-01
permalink: /articles/net-net-stocks-graham
excerpt: "US companies priced below two-thirds of their net current asset value earned 30.9% a year from 2012 to 2025, against 11.1% for all companies. Most were drug developers spending their cash, and the typical one lost money in half of the years."
description: "Benjamin Graham's net-net stocks tested: US companies priced below their net current asset value from 2012 to 2025, how rare they were and what they returned."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Benjamin Graham bought companies for less than the cash and stock in their accounts after every debt was paid, and called it almost unfailingly dependable. Did such companies keep turning up decades later, and did buying them keep paying?"
key_points:
  - "From 2012 to 2021 only 3 to 14 US companies a year traded below two-thirds of their net current asset value. From 2022 it was 37 to 76 a year, three-quarters of them in healthcare and almost all making losses."
  - "Bought each May and held for a year, these net-nets earned 30.9% a year from 2012 to 2025, against 11.1% for all companies, and still 19.8% without the ten best purchases."
  - "The typical net-net lost money in 7 of the 14 years, and if every share that stopped trading had lost everything, the lead would have been gone."
cover:
  image: /assets/images/articles/net-net-stocks-graham/cover.jpg
  alt: "Black-and-white photograph from 1936 of the ground floor of a long brick warehouse on a cobbled Brooklyn street, with rows of arched iron doors and shutters, two fire hydrants and a man reading a newspaper by a doorway."
  credit: "Warehouse, Water and Dock Streets, Brooklyn, Berenice Abbott, 1936, New York Public Library, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Warehouse,_Water_and_Dock_Streets,_Brooklyn_(NYPL_b13668355-482805).jpg"
  position: "50% 50%"
  creator: "Berenice Abbott"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the autumn of 1976, the year he died, Benjamin Graham described in the Financial Analysts Journal the method he called "almost unfailingly dependable": buying shares for less than their net current asset value, the current assets left after every debt is paid, with no value for the factories and buildings at all. Over 30-odd years, he said, his fund earned "an average of some 20 per cent per year from this source", and in January 1976 he counted over 300 such shares in Standard & Poor's Stock Guide, about a tenth of the total.[^graham]

Did net-nets keep turning up in the 2010s and 2020s, and did buying them keep paying? They became rare: from 2012 to 2021 only a handful of US companies a year traded below two-thirds of their net current asset value, Graham's margin of safety. Bought every May and held for a year, they earned 30.9% a year to the end of 2025, against 11.1% for all companies, which fits the textbook idea that the smallest and cheapest shares, which carry the most risk, earned the most over the long run. But most of them were drug developers spending their cash, the typical one lost money in half of the years, and the lead depends on how the companies that stopped trading ended. I use the accounts and prices of US companies on the NYSE, NASDAQ and NYSE American from 2012 to 2025, and Kenneth French's portfolios of the smallest and cheapest US shares from 1926 to 2025. This tests one screen on US data; it doesn't test whether buying cheap assets pays over a lifetime of investing.

## Only a Handful of US Companies Were Net-Nets

The net current asset value, NCAV for short, is a company's current assets, such as cash, receivables and inventory, minus all of its liabilities, the long-term debt included, and minus any preferred stock. It is roughly what shareholders would get back if the company were wound up and its fixed assets were worth nothing. Graham bought when the market value of the shares was at most two-thirds of it, to leave room for errors in the accounts.[^aaii] Henry Oppenheimer tested net-nets on US shares from 1970 to 1983 and found that they earned more than the market, also after adjusting for risk.[^opp]

Every 1 May from 2012 to 2025 I measured each US company's market value at the end of April against the NCAV in its last annual accounts. Net-nets were scarce for a decade and then came back:

{% capture code_count %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# US companies on the three exchanges and the stocks delisted from them, without financials, real estate and utilities
exchanges = ["NYSE", "NASDAQ", "AMEX"]
listed = pd.concat([discovery.get_stock_screener(exchange=exchange, is_etf=False, limit=10000) for exchange in exchanges])
delisted = pd.concat([discovery.get_delisted_stocks(page=page) for page in range(175)])
delisted = delisted[delisted["Exchange"].isin(exchanges)]
tickers = sorted(set(listed.index[listed["Country"] == "US"]) | set(delisted.index))

# the net current asset value minus preferred stock per fiscal year, the diluted shares per quarter and per year, the profile and the month-end prices
ncav, preferred, shares, yearly_shares, profile, close, adj = [], [], [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2011-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ncav.append(toolkit.ratios.get_net_current_asset_value())
    preferred.append(toolkit.get_balance_sheet_statement().xs("Preferred Stock", level=1))
    yearly_shares.append(toolkit.get_income_statement().xs("Weighted Average Shares Diluted", level=1))
    profile.append(toolkit.get_profile().T)
    history = toolkit.get_historical_data(period="monthly")
    close.append(history["Close"])
    adj.append(history["Adj Close"])
    quarterly = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2011-01-01", end_date="2025-12-31", quarterly=True, benchmark_ticker=None)
    shares.append(quarterly.get_income_statement().xs("Weighted Average Shares Diluted", level=1))
rows = lambda parts: pd.concat(parts).pipe(lambda t: t[~t.index.duplicated()]).rename(columns=lambda c: str(c))
columns = lambda parts: pd.concat(parts, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
ncav = rows(ncav) - rows(preferred).fillna(0)
shares, yearly_shares, profile, close, adj = rows(shares), rows(yearly_shares), rows(profile), columns(close), columns(adj)

# US companies outside finance, real estate and utilities, no warrants, units or rights
keep = profile[(profile["Country"] == "US") & profile["Sector"].notna() & ~profile["Sector"].isin(["Financial Services", "Real Estate", "Utilities"])]
keep = keep[~keep.index.str.fullmatch(r"[A-Z]{4}[WURQ]")]
# no prices at or below zero (errors in the data) and none after a delisting
adj, close = adj.where(adj > 0), close.where(close > 0)
for ticker, date in delisted["Delisted Date"].items():
    if ticker in adj.columns:
        adj.loc[pd.Period(date, "M") + 1 :, ticker] = float("nan")
        close.loc[pd.Period(date, "M") + 1 :, ticker] = float("nan")
# a month-end price four times the one before is a break in the data: a share held then leaves at its last price before it
jumps = adj / adj.shift(1) > 4

# every 1 May: the market value at the end of April (diluted shares of the first quarter) against the last fiscal year's NCAV
ranking = {}
for year in range(2012, 2026):
    april = pd.Period(f"{year}-04", "M")
    names = [t for t in keep.index if t in close.columns and t in ncav.index and t in shares.index]
    quarter = shares.loc[names, [c for c in shares.columns if f"{year - 1}Q2" <= c <= f"{year}Q1"]].ffill(axis=1).iloc[:, -1]
    r = pd.DataFrame({"Market Value": close.loc[april, names] * quarter, "NCAV": ncav.loc[names, str(year - 1)],
                      "Share Check": quarter / yearly_shares.reindex(names)[str(year - 1)], "Sector": keep.loc[names, "Sector"],
                      "CIK": keep.loc[names, "CIK"]}).dropna(subset=["Market Value", "NCAV"])
    # one symbol per company; market values below $10 million and share counts more than twice apart are mostly errors in the data
    r = r.sort_values("Market Value").drop_duplicates("CIK", keep="last").drop_duplicates(["Market Value", "NCAV"], keep="last")
    r = r[(r["Market Value"] >= 10e6) & r["Share Check"].between(0.5, 2)]
    r["Ratio"] = r["Market Value"] / r["NCAV"].where(r["NCAV"] > 0)
    ranking[year] = r

# the share and the number of companies priced below two-thirds of, and below, their net current asset value
share = pd.DataFrame({year: {"Below two-thirds of NCAV": (r["Ratio"] <= 2 / 3).mean(), "Below NCAV": (r["Ratio"] < 1).mean()} for year, r in ranking.items()}).T
number = pd.DataFrame({year: {"Below two-thirds of NCAV": (r["Ratio"] <= 2 / 3).sum(), "Below NCAV": ((r["Ratio"] > 2 / 3) & (r["Ratio"] < 1)).sum()} for year, r in ranking.items()}).T
```
{% endcapture %}
{% include ft-chart.html id="nnt-count" src="/assets/data/article-charts.json" label="Number and share of US companies priced below two-thirds of, and below, their net current asset value from 2012 to 2025" code=code_count mcp="What were the net current asset value and the market capitalization of Atea Pharmaceuticals, Tutor Perini, Vanda Pharmaceuticals, NETGEAR and EQRx for the fiscal years 2020 to 2024?" %}

**From 2012 to 2021 between 3 and 14 companies a year traded below two-thirds of their NCAV, at most about one in 200 of the companies in the test.** Below the full NCAV, without Graham's margin, there were about four times as many, still under 2%. From 2022, after the boom in small biotechnology shares of 2020 and 2021 had turned into a long fall, the number rose to between 37 and 76 a year, about one company in 50. That is still far below the tenth Graham counted in 1976, after the crash of 1973 and 1974 had halved the stock market.

They were also small. In May 2023 the median net-net was worth about $41 million, against about $900 million for the median company in the test, and that is after leaving out every company worth less than $10 million.

## Most Were Drug Developers Burning Cash

A company with more cash than its market value sounds like a bargain, unless it spends that cash. Most of the net-nets did:

{% capture code_sectors %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# US companies on the three exchanges and the stocks delisted from them, without financials, real estate and utilities
exchanges = ["NYSE", "NASDAQ", "AMEX"]
listed = pd.concat([discovery.get_stock_screener(exchange=exchange, is_etf=False, limit=10000) for exchange in exchanges])
delisted = pd.concat([discovery.get_delisted_stocks(page=page) for page in range(175)])
delisted = delisted[delisted["Exchange"].isin(exchanges)]
tickers = sorted(set(listed.index[listed["Country"] == "US"]) | set(delisted.index))

# the net current asset value minus preferred stock per fiscal year, the diluted shares per quarter and per year, the profile and the month-end prices
ncav, preferred, shares, yearly_shares, profile, close, adj = [], [], [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2011-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ncav.append(toolkit.ratios.get_net_current_asset_value())
    preferred.append(toolkit.get_balance_sheet_statement().xs("Preferred Stock", level=1))
    yearly_shares.append(toolkit.get_income_statement().xs("Weighted Average Shares Diluted", level=1))
    profile.append(toolkit.get_profile().T)
    history = toolkit.get_historical_data(period="monthly")
    close.append(history["Close"])
    adj.append(history["Adj Close"])
    quarterly = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2011-01-01", end_date="2025-12-31", quarterly=True, benchmark_ticker=None)
    shares.append(quarterly.get_income_statement().xs("Weighted Average Shares Diluted", level=1))
rows = lambda parts: pd.concat(parts).pipe(lambda t: t[~t.index.duplicated()]).rename(columns=lambda c: str(c))
columns = lambda parts: pd.concat(parts, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
ncav = rows(ncav) - rows(preferred).fillna(0)
shares, yearly_shares, profile, close, adj = rows(shares), rows(yearly_shares), rows(profile), columns(close), columns(adj)

# US companies outside finance, real estate and utilities, no warrants, units or rights
keep = profile[(profile["Country"] == "US") & profile["Sector"].notna() & ~profile["Sector"].isin(["Financial Services", "Real Estate", "Utilities"])]
keep = keep[~keep.index.str.fullmatch(r"[A-Z]{4}[WURQ]")]
# no prices at or below zero (errors in the data) and none after a delisting
adj, close = adj.where(adj > 0), close.where(close > 0)
for ticker, date in delisted["Delisted Date"].items():
    if ticker in adj.columns:
        adj.loc[pd.Period(date, "M") + 1 :, ticker] = float("nan")
        close.loc[pd.Period(date, "M") + 1 :, ticker] = float("nan")
# a month-end price four times the one before is a break in the data: a share held then leaves at its last price before it
jumps = adj / adj.shift(1) > 4

# every 1 May: the market value at the end of April (diluted shares of the first quarter) against the last fiscal year's NCAV
ranking = {}
for year in range(2012, 2026):
    april = pd.Period(f"{year}-04", "M")
    names = [t for t in keep.index if t in close.columns and t in ncav.index and t in shares.index]
    quarter = shares.loc[names, [c for c in shares.columns if f"{year - 1}Q2" <= c <= f"{year}Q1"]].ffill(axis=1).iloc[:, -1]
    r = pd.DataFrame({"Market Value": close.loc[april, names] * quarter, "NCAV": ncav.loc[names, str(year - 1)],
                      "Share Check": quarter / yearly_shares.reindex(names)[str(year - 1)], "Sector": keep.loc[names, "Sector"],
                      "CIK": keep.loc[names, "CIK"]}).dropna(subset=["Market Value", "NCAV"])
    # one symbol per company; market values below $10 million and share counts more than twice apart are mostly errors in the data
    r = r.sort_values("Market Value").drop_duplicates("CIK", keep="last").drop_duplicates(["Market Value", "NCAV"], keep="last")
    r = r[(r["Market Value"] >= 10e6) & r["Share Check"].between(0.5, 2)]
    r["Ratio"] = r["Market Value"] / r["NCAV"].where(r["NCAV"] > 0)
    ranking[year] = r

# the sectors of the companies priced at or below two-thirds of their net current asset value
netnets = pd.concat({year: r[r["Ratio"] <= 2 / 3] for year, r in ranking.items()})
group = netnets["Sector"].where(netnets["Sector"].isin(["Healthcare", "Technology"]), "Other")
mix = pd.crosstab(netnets.index.get_level_values(0), group, normalize="index")[["Healthcare", "Technology", "Other"]]
```
{% endcapture %}
{% include ft-chart.html id="nnt-sectors" src="/assets/data/article-charts.json" label="Sectors of the US companies priced below two-thirds of their net current asset value from 2012 to 2025" code=code_sectors mcp="Which of Nuvation Bio, Seer, Quantum-Si, Invivyd and Third Harmonic Bio had a net current asset value above their market capitalization in the fiscal years 2021 to 2024?" %}

**From 2022 three-quarters of the net-nets were healthcare companies, mostly drug developers, and before 2022 about a third.** Healthcare made up less than a third of all companies in the test. Almost all of the net-nets, 92%, made an operating loss in the year before they were bought, against 39% of all companies. A biotech that raised money on the stock market holds it as cash and short-term investments, which count in full in the NCAV, and its losses take a slice of it every quarter. When the market values such a company below its cash, it expects much of that cash to be spent on research before any of it reaches the shareholders.

That changes what the floor under the price means. Graham's rule treats a dollar of current assets as a dollar the shareholders could get back, but a dollar that the company spends on research first is no floor at all. The NCAV in the last annual accounts is often already lower by the time the shares are bought.

## As a Group They Earned Almost Three Times as Much

Bought in equal amounts each May and held for twelve months, Graham's net-nets beat the average company by a wide margin:

{% capture code_returns %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# US companies on the three exchanges and the stocks delisted from them, without financials, real estate and utilities
exchanges = ["NYSE", "NASDAQ", "AMEX"]
listed = pd.concat([discovery.get_stock_screener(exchange=exchange, is_etf=False, limit=10000) for exchange in exchanges])
delisted = pd.concat([discovery.get_delisted_stocks(page=page) for page in range(175)])
delisted = delisted[delisted["Exchange"].isin(exchanges)]
tickers = sorted(set(listed.index[listed["Country"] == "US"]) | set(delisted.index))

# the net current asset value minus preferred stock per fiscal year, the diluted shares per quarter and per year, the profile and the month-end prices
ncav, preferred, shares, yearly_shares, profile, close, adj = [], [], [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2011-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ncav.append(toolkit.ratios.get_net_current_asset_value())
    preferred.append(toolkit.get_balance_sheet_statement().xs("Preferred Stock", level=1))
    yearly_shares.append(toolkit.get_income_statement().xs("Weighted Average Shares Diluted", level=1))
    profile.append(toolkit.get_profile().T)
    history = toolkit.get_historical_data(period="monthly")
    close.append(history["Close"])
    adj.append(history["Adj Close"])
    quarterly = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2011-01-01", end_date="2025-12-31", quarterly=True, benchmark_ticker=None)
    shares.append(quarterly.get_income_statement().xs("Weighted Average Shares Diluted", level=1))
rows = lambda parts: pd.concat(parts).pipe(lambda t: t[~t.index.duplicated()]).rename(columns=lambda c: str(c))
columns = lambda parts: pd.concat(parts, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
ncav = rows(ncav) - rows(preferred).fillna(0)
shares, yearly_shares, profile, close, adj = rows(shares), rows(yearly_shares), rows(profile), columns(close), columns(adj)

# US companies outside finance, real estate and utilities, no warrants, units or rights
keep = profile[(profile["Country"] == "US") & profile["Sector"].notna() & ~profile["Sector"].isin(["Financial Services", "Real Estate", "Utilities"])]
keep = keep[~keep.index.str.fullmatch(r"[A-Z]{4}[WURQ]")]
# no prices at or below zero (errors in the data) and none after a delisting
adj, close = adj.where(adj > 0), close.where(close > 0)
for ticker, date in delisted["Delisted Date"].items():
    if ticker in adj.columns:
        adj.loc[pd.Period(date, "M") + 1 :, ticker] = float("nan")
        close.loc[pd.Period(date, "M") + 1 :, ticker] = float("nan")
# a month-end price four times the one before is a break in the data: a share held then leaves at its last price before it
jumps = adj / adj.shift(1) > 4

# every 1 May: the market value at the end of April (diluted shares of the first quarter) against the last fiscal year's NCAV
ranking = {}
for year in range(2012, 2026):
    april = pd.Period(f"{year}-04", "M")
    names = [t for t in keep.index if t in close.columns and t in ncav.index and t in shares.index]
    quarter = shares.loc[names, [c for c in shares.columns if f"{year - 1}Q2" <= c <= f"{year}Q1"]].ffill(axis=1).iloc[:, -1]
    r = pd.DataFrame({"Market Value": close.loc[april, names] * quarter, "NCAV": ncav.loc[names, str(year - 1)],
                      "Share Check": quarter / yearly_shares.reindex(names)[str(year - 1)], "Sector": keep.loc[names, "Sector"],
                      "CIK": keep.loc[names, "CIK"]}).dropna(subset=["Market Value", "NCAV"])
    # one symbol per company; market values below $10 million and share counts more than twice apart are mostly errors in the data
    r = r.sort_values("Market Value").drop_duplicates("CIK", keep="last").drop_duplicates(["Market Value", "NCAV"], keep="last")
    r = r[(r["Market Value"] >= 10e6) & r["Share Check"].between(0.5, 2)]
    r["Ratio"] = r["Market Value"] / r["NCAV"].where(r["NCAV"] > 0)
    ranking[year] = r

# buy the names in equal amounts on 1 May and hold them for twelve months; a share that stops trading is held as cash
def hold(names, year, lost=0.0):
    start = pd.Period(f"{year}-05", "M")
    end = min(start + 11, pd.Period("2025-12", "M"))
    prices = adj.loc[start - 1 : end, [t for t in names if t in adj.columns and pd.notna(adj.loc[start - 1, t])]].copy()
    for ticker in prices.columns:
        if jumps.loc[start:end, ticker].any():
            prices.loc[jumps.loc[start:end, ticker].idxmax() :, ticker] = float("nan")
    growth = prices / prices.iloc[0]
    stops = growth.apply(lambda s: s.last_valid_index())
    growth = growth.ffill()
    for ticker in growth.columns:
        if stops[ticker] < end:
            growth.loc[growth.index > stops[ticker], ticker] *= 1 - lost
    return growth.iloc[1:]

groups = {"Graham's net-nets": lambda r: r.index[r["Ratio"] <= 2 / 3], "All companies": lambda r: r.index}
value_of_one_dollar, year_by_year = {}, {}
for name, pick in groups.items():
    level, path, years = 1.0, [], {}
    for year, r in ranking.items():
        growth = hold(list(pick(r)), year).mean(axis=1)
        years[year] = growth.iloc[-1] - 1
        path.append(growth * level)
        level = path[-1].iloc[-1]
    value_of_one_dollar[name], year_by_year[name] = pd.concat(path), years
value_of_one_dollar, year_by_year = pd.DataFrame(value_of_one_dollar), pd.DataFrame(year_by_year)
per_year = value_of_one_dollar.iloc[-1] ** (12 / len(value_of_one_dollar)) - 1
```
{% endcapture %}
{% include ft-chart.html id="nnt-returns" src="/assets/data/article-charts.json" label="Value of one dollar in Graham's net-nets and in all US companies from 2012 to 2025, and the return of each year" code=code_returns mcp="What was the total return of Atea Pharmaceuticals, Tutor Perini, Nuvation Bio, Seer and Quantum-Si from 28 April 2023 to 30 April 2024?" %}

**A dollar put into the net-nets in May 2012 grew to about $40 by the end of 2025, against about $4 in all companies, or 30.9% a year against 11.1%.** The US stock market as a whole, weighted by market value, earned 14.3% a year over the same months. The net-nets came out ahead of all companies in 10 of the 14 years, and the lead is large enough that it is unlikely to be chance alone.

It does rest on few companies. Before 2022 the group held between 3 and 14 companies a year, so a single share could make or break a year: in the twelve months from May 2018 the three net-nets almost doubled in value together, while all companies gained about 5%.

## The Typical Net-Net Lost Money in Half the Years

The group's return is an average, and the companies that multiplied in value lift it far above what most of them did. The median, the share that did better than half of the group and worse than the other half, tells a different story:

{% capture code_typical %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# US companies on the three exchanges and the stocks delisted from them, without financials, real estate and utilities
exchanges = ["NYSE", "NASDAQ", "AMEX"]
listed = pd.concat([discovery.get_stock_screener(exchange=exchange, is_etf=False, limit=10000) for exchange in exchanges])
delisted = pd.concat([discovery.get_delisted_stocks(page=page) for page in range(175)])
delisted = delisted[delisted["Exchange"].isin(exchanges)]
tickers = sorted(set(listed.index[listed["Country"] == "US"]) | set(delisted.index))

# the net current asset value minus preferred stock per fiscal year, the diluted shares per quarter and per year, the profile and the month-end prices
ncav, preferred, shares, yearly_shares, profile, close, adj = [], [], [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2011-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ncav.append(toolkit.ratios.get_net_current_asset_value())
    preferred.append(toolkit.get_balance_sheet_statement().xs("Preferred Stock", level=1))
    yearly_shares.append(toolkit.get_income_statement().xs("Weighted Average Shares Diluted", level=1))
    profile.append(toolkit.get_profile().T)
    history = toolkit.get_historical_data(period="monthly")
    close.append(history["Close"])
    adj.append(history["Adj Close"])
    quarterly = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2011-01-01", end_date="2025-12-31", quarterly=True, benchmark_ticker=None)
    shares.append(quarterly.get_income_statement().xs("Weighted Average Shares Diluted", level=1))
rows = lambda parts: pd.concat(parts).pipe(lambda t: t[~t.index.duplicated()]).rename(columns=lambda c: str(c))
columns = lambda parts: pd.concat(parts, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
ncav = rows(ncav) - rows(preferred).fillna(0)
shares, yearly_shares, profile, close, adj = rows(shares), rows(yearly_shares), rows(profile), columns(close), columns(adj)

# US companies outside finance, real estate and utilities, no warrants, units or rights
keep = profile[(profile["Country"] == "US") & profile["Sector"].notna() & ~profile["Sector"].isin(["Financial Services", "Real Estate", "Utilities"])]
keep = keep[~keep.index.str.fullmatch(r"[A-Z]{4}[WURQ]")]
# no prices at or below zero (errors in the data) and none after a delisting
adj, close = adj.where(adj > 0), close.where(close > 0)
for ticker, date in delisted["Delisted Date"].items():
    if ticker in adj.columns:
        adj.loc[pd.Period(date, "M") + 1 :, ticker] = float("nan")
        close.loc[pd.Period(date, "M") + 1 :, ticker] = float("nan")
# a month-end price four times the one before is a break in the data: a share held then leaves at its last price before it
jumps = adj / adj.shift(1) > 4

# every 1 May: the market value at the end of April (diluted shares of the first quarter) against the last fiscal year's NCAV
ranking = {}
for year in range(2012, 2026):
    april = pd.Period(f"{year}-04", "M")
    names = [t for t in keep.index if t in close.columns and t in ncav.index and t in shares.index]
    quarter = shares.loc[names, [c for c in shares.columns if f"{year - 1}Q2" <= c <= f"{year}Q1"]].ffill(axis=1).iloc[:, -1]
    r = pd.DataFrame({"Market Value": close.loc[april, names] * quarter, "NCAV": ncav.loc[names, str(year - 1)],
                      "Share Check": quarter / yearly_shares.reindex(names)[str(year - 1)], "Sector": keep.loc[names, "Sector"],
                      "CIK": keep.loc[names, "CIK"]}).dropna(subset=["Market Value", "NCAV"])
    # one symbol per company; market values below $10 million and share counts more than twice apart are mostly errors in the data
    r = r.sort_values("Market Value").drop_duplicates("CIK", keep="last").drop_duplicates(["Market Value", "NCAV"], keep="last")
    r = r[(r["Market Value"] >= 10e6) & r["Share Check"].between(0.5, 2)]
    r["Ratio"] = r["Market Value"] / r["NCAV"].where(r["NCAV"] > 0)
    ranking[year] = r

# buy the names in equal amounts on 1 May and hold them for twelve months; a share that stops trading is held as cash
def hold(names, year, lost=0.0):
    start = pd.Period(f"{year}-05", "M")
    end = min(start + 11, pd.Period("2025-12", "M"))
    prices = adj.loc[start - 1 : end, [t for t in names if t in adj.columns and pd.notna(adj.loc[start - 1, t])]].copy()
    for ticker in prices.columns:
        if jumps.loc[start:end, ticker].any():
            prices.loc[jumps.loc[start:end, ticker].idxmax() :, ticker] = float("nan")
    growth = prices / prices.iloc[0]
    stops = growth.apply(lambda s: s.last_valid_index())
    growth = growth.ffill()
    for ticker in growth.columns:
        if stops[ticker] < end:
            growth.loc[growth.index > stops[ticker], ticker] *= 1 - lost
    return growth.iloc[1:]

# the median return of the shares bought each May, the net-nets and all companies
typical = pd.DataFrame({year: {"Typical net-net": hold(list(r.index[r["Ratio"] <= 2 / 3]), year).iloc[-1].median() - 1,
                               "Typical company": hold(list(r.index), year).iloc[-1].median() - 1} for year, r in ranking.items()}).T
```
{% endcapture %}
{% include ft-chart.html id="nnt-typical" src="/assets/data/article-charts.json" label="Median return of the net-nets and of all US companies bought each May from 2012 to 2025" code=code_typical mcp="What were the returns of Atea Pharmaceuticals, Nuvation Bio, Invivyd, Third Harmonic Bio and Seer from 28 April 2023 to 30 April 2024, and which of them lost money?" %}

**The typical net-net lost money in 7 of the 14 years, and the typical company in 5.** In an average year 45% of the net-nets fell in price. The ten best purchases were all biotech companies, each worth eight to eleven times as much a year later. Without those ten the net-nets still earned 19.8% a year, well ahead of all companies, so the lead doesn't hang on them alone.

Graham saw this pattern too. He called the method foolproof "not on the basis of individual results but in terms of the expectable group outcome".[^graham] An investor who holds a handful of net-nets will often see most of them disappoint, and the result of the group only shows for someone who buys every one of them, every year.

## Small Cheap Shares Led for a Century, Not Since 2010

Fourteen years is short, and before 2016 the company data holds mostly the companies that survived. Kenneth French's data has no net-nets, but it has the place where they sit: the US shares in the smallest fifth by market value that are also in the cheapest fifth on book value against price. Over a century these earned far more than the market:

{% capture code_french %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's 25 US portfolios formed on size and book-to-market, value-weighted, monthly, and the US market
portfolios = toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_25", period="monthly").loc["1926-07":"2025-12"]
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc["1926-07":"2025-12"]
returns = pd.DataFrame({"Smallest and cheapest fifth": portfolios["SMALL HiBM"], "US market": factors["Mkt-RF"] + factors["RF"]})

value_of_one_dollar = (1 + returns).cumprod()
per_year = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
ten_year_gap = pd.Series({year: per_year(returns.loc[f"{year - 9}-01":f"{year}-12"]).diff(-1).iloc[0] for year in range(1936, 2026)})
periods = pd.DataFrame({name: per_year(returns.loc[a:b]) for name, (a, b) in
                        {"1926 to 1975": ("1926-07", "1975-12"), "1976 to 2025": ("1976-01", "2025-12"), "2010 to 2025": ("2010-01", "2025-12")}.items()}).T
```
{% endcapture %}
{% include ft-chart.html id="nnt-french" src="/assets/data/article-charts.json" label="Value of one dollar in the smallest and cheapest fifth of US shares and in the US market from 1926 to 2025, the ten-year gap and the return per period" code=code_french mcp="Using Kenneth French's 25 US portfolios formed on size and book-to-market, value-weighted, what was the compound return per year of the SMALL HiBM portfolio and of the US market from July 1926 to December 2025 and from January 2010 to December 2025?" %}

**From 1926 to 2025 the smallest and cheapest fifth earned 15.9% a year, weighted by market value, against 10.3% for the US market.** That lead, which is too large to be chance, held before and after Graham's interview: about 6 percentage points a year from 1926 to 1975 and about 5 from 1976 to 2025. This is the size and value premium that Eugene Fama and Kenneth French described, and net-nets sit at its far end.[^ff]

It stopped in 2010, though. From 2010 to 2025 the smallest and cheapest fifth earned 13.9% a year and the market 14.1%, years in which the largest companies led. So the net-nets did well in a period when the small and cheap shares around them did not. My reading is that the lead came from what these companies were, drug developers with cash in the bank of which a few succeeded, more than from a premium for small and cheap shares, but the data can't prove that.

## The Companies That Stopped Trading Decide the Result

Three traps change the reading of the test, and I reran it with each one taken out or priced in:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# US companies on the three exchanges and the stocks delisted from them, without financials, real estate and utilities
exchanges = ["NYSE", "NASDAQ", "AMEX"]
listed = pd.concat([discovery.get_stock_screener(exchange=exchange, is_etf=False, limit=10000) for exchange in exchanges])
delisted = pd.concat([discovery.get_delisted_stocks(page=page) for page in range(175)])
delisted = delisted[delisted["Exchange"].isin(exchanges)]
tickers = sorted(set(listed.index[listed["Country"] == "US"]) | set(delisted.index))

# the net current asset value minus preferred stock per fiscal year, the diluted shares per quarter and per year, the profile and the month-end prices
ncav, preferred, shares, yearly_shares, profile, close, adj = [], [], [], [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2011-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ncav.append(toolkit.ratios.get_net_current_asset_value())
    preferred.append(toolkit.get_balance_sheet_statement().xs("Preferred Stock", level=1))
    yearly_shares.append(toolkit.get_income_statement().xs("Weighted Average Shares Diluted", level=1))
    profile.append(toolkit.get_profile().T)
    history = toolkit.get_historical_data(period="monthly")
    close.append(history["Close"])
    adj.append(history["Adj Close"])
    quarterly = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2011-01-01", end_date="2025-12-31", quarterly=True, benchmark_ticker=None)
    shares.append(quarterly.get_income_statement().xs("Weighted Average Shares Diluted", level=1))
rows = lambda parts: pd.concat(parts).pipe(lambda t: t[~t.index.duplicated()]).rename(columns=lambda c: str(c))
columns = lambda parts: pd.concat(parts, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
ncav = rows(ncav) - rows(preferred).fillna(0)
shares, yearly_shares, profile, close, adj = rows(shares), rows(yearly_shares), rows(profile), columns(close), columns(adj)

# US companies outside finance, real estate and utilities, no warrants, units or rights
keep = profile[(profile["Country"] == "US") & profile["Sector"].notna() & ~profile["Sector"].isin(["Financial Services", "Real Estate", "Utilities"])]
keep = keep[~keep.index.str.fullmatch(r"[A-Z]{4}[WURQ]")]
# no prices at or below zero (errors in the data) and none after a delisting
adj, close = adj.where(adj > 0), close.where(close > 0)
for ticker, date in delisted["Delisted Date"].items():
    if ticker in adj.columns:
        adj.loc[pd.Period(date, "M") + 1 :, ticker] = float("nan")
        close.loc[pd.Period(date, "M") + 1 :, ticker] = float("nan")
# a month-end price four times the one before is a break in the data: a share held then leaves at its last price before it
jumps = adj / adj.shift(1) > 4

# every 1 May: the market value at the end of April (diluted shares of the first quarter) against the last fiscal year's NCAV
ranking = {}
for year in range(2012, 2026):
    april = pd.Period(f"{year}-04", "M")
    names = [t for t in keep.index if t in close.columns and t in ncav.index and t in shares.index]
    quarter = shares.loc[names, [c for c in shares.columns if f"{year - 1}Q2" <= c <= f"{year}Q1"]].ffill(axis=1).iloc[:, -1]
    r = pd.DataFrame({"Market Value": close.loc[april, names] * quarter, "NCAV": ncav.loc[names, str(year - 1)],
                      "Share Check": quarter / yearly_shares.reindex(names)[str(year - 1)], "Sector": keep.loc[names, "Sector"],
                      "CIK": keep.loc[names, "CIK"]}).dropna(subset=["Market Value", "NCAV"])
    # one symbol per company; market values below $10 million and share counts more than twice apart are mostly errors in the data
    r = r.sort_values("Market Value").drop_duplicates("CIK", keep="last").drop_duplicates(["Market Value", "NCAV"], keep="last")
    r = r[(r["Market Value"] >= 10e6) & r["Share Check"].between(0.5, 2)]
    r["Ratio"] = r["Market Value"] / r["NCAV"].where(r["NCAV"] > 0)
    ranking[year] = r

# buy the names in equal amounts on 1 May and hold them for twelve months; a share that stops trading is held as cash
def hold(names, year, lost=0.0):
    start = pd.Period(f"{year}-05", "M")
    end = min(start + 11, pd.Period("2025-12", "M"))
    prices = adj.loc[start - 1 : end, [t for t in names if t in adj.columns and pd.notna(adj.loc[start - 1, t])]].copy()
    for ticker in prices.columns:
        if jumps.loc[start:end, ticker].any():
            prices.loc[jumps.loc[start:end, ticker].idxmax() :, ticker] = float("nan")
    growth = prices / prices.iloc[0]
    stops = growth.apply(lambda s: s.last_valid_index())
    growth = growth.ffill()
    for ticker in growth.columns:
        if stops[ticker] < end:
            growth.loc[growth.index > stops[ticker], ticker] *= 1 - lost
    return growth.iloc[1:]

def per_year(pick, years=range(2012, 2026), cost=0.0, lost=0.0):
    level, months = 1.0, 0
    for year in years:
        growth = hold(list(pick(ranking[year])), year, lost).mean(axis=1)
        level *= growth.iloc[-1] * (1 - 2 * cost)
        months += len(growth)
    return level ** (12 / months) - 1

netnets, everyone = (lambda r: r.index[r["Ratio"] <= 2 / 3]), (lambda r: r.index)
no_rally = [year for year in ranking if year != 2020]
for year in ranking:
    ranking[year].name = year
# the ten purchases that gained the most in their year
gains = pd.Series({(year, t): v for year, r in ranking.items() for t, v in (hold(list(netnets(r)), year).iloc[-1] - 1).items()})
best = set(gains.nlargest(10).index)
without_best = lambda r: [t for t in netnets(r) if (r.name, t) not in best]
checks = pd.DataFrame({
    "As tested": [per_year(netnets), per_year(everyone)],
    "Without the year from May 2020": [per_year(netnets, years=no_rally), per_year(everyone, years=no_rally)],
    "Without the 10 best purchases": [per_year(without_best), per_year(everyone)],
    "Costs of 2% per trade": [per_year(netnets, cost=0.02), per_year(everyone)],
    "Shares that stop trading lose another 30%": [per_year(netnets, lost=0.3), per_year(everyone, lost=0.3)],
    "Shares that stop trading lose everything": [per_year(netnets, lost=1.0), per_year(everyone, lost=1.0)],
}, index=["Graham's net-nets", "All companies"]).T
lead = checks["Graham's net-nets"] - checks["All companies"]
```
{% endcapture %}
{% include ft-chart.html id="nnt-checks" src="/assets/data/article-charts.json" label="Return per year of Graham's net-nets minus all US companies under six checks, 2012 to 2025" code=code_checks mcp="What was the total return of Flexsteel Industries, Richardson Electronics, Friedman Industries, AMCON Distributing and Flotek Industries from 30 April 2020 to 30 April 2021?" %}

**If every net-net that stopped trading had lost everything from that month, the net-nets would have earned 8.9% a year, against 8.5% for all companies.** Of the three traps, this one matters most. About one in nine net-net purchases stopped trading within its year, through a takeover, a delisting or a gap in the data, and the test holds them as cash at their last price. A takeover at a premium deserves that, a bankruptcy doesn't, and the data doesn't say which it was. A further loss of 30% on every share that stopped trading still leaves the net-nets at 25.9% a year. The true answer lies somewhere between, and below the result as tested.

Next to that, there is the one year in which nearly everything rose. Without the twelve months from May 2020, as shares recovered from the crash of the pandemic, the net-nets earned 25.6% a year against 5.9%. Costs change less. At 2% for every purchase and every sale, a modest estimate for shares this small, the net-nets still earned 25.5% a year.

The data itself is the third trap. For the smallest companies the share counts and prices are often wrong: a company with 22 shares, or a share price that is a small fraction of the real one, turns up as a deep net-net. I left out every company worth less than $10 million and every company whose quarterly and yearly share counts were more than twice apart, which removed 225 apparent net-nets. Warrants and units that carry the parent's financial statements make false net-nets too, and so does a company that books a business it is about to sell as an asset held for sale, a current asset. A screen run on raw data finds many of them.

## What This Means for a Value Screen

Buying shares below their net current asset value paid as a group from 2012 to 2025, in line with the textbook idea that the smallest and cheapest shares, which carry the most risk, earn more over the long run. The data doesn't show a safe method, though. The typical net-net lost money in half of the years, most of them were drug developers whose cash was being spent, and the lead hangs on what happened to the companies that stopped trading, which the data doesn't record.

For a professional, a net-net screen produces a short list of small companies, most of them making losses, that the market prices for failure. It is a list for research, company by company, and it says nothing about the quality of the business or how fast it uses its cash. Anyone who runs the strategy itself should hold all of the names, not a handful, judge it over many years, check the share counts and prices by hand, count the cost of trading such small shares, and find out what happened to every company that left the list.

[^graham]: [A Conversation with Benjamin Graham, Financial Analysts Journal 32(5), September/October 1976](https://doi.org/10.2469/faj.v32.n5.20){:target="_blank"}
[^aaii]: [Wayne A. Thorp, Benjamin Graham's Net Current Asset Value Approach, AAII Journal, February 2010](https://www.aaii.com/journal/article/benjamin-graham-s-net-current-asset-value-approach){:target="_blank"}
[^opp]: [Henry R. Oppenheimer, Ben Graham's Net Current Asset Values: A Performance Update, Financial Analysts Journal 42(6), 1986](https://rpc.cfainstitute.org/research/financial-analysts-journal/1986/ben-grahams-net-current-asset-values-a-performance-update){:target="_blank"}
[^ff]: [Eugene F. Fama and Kenneth R. French, The Cross-Section of Expected Stock Returns, Journal of Finance 47(2), 1992](https://doi.org/10.1111/j.1540-6261.1992.tb04398.x){:target="_blank"}

### Data and method

**Source:** for the companies, every US company listed on the NYSE, NASDAQ and NYSE American at the end of 2026 and every stock delisted from those exchanges that FinancialModelingPrep's delisted list holds, with their yearly balance sheets, quarterly diluted share counts, profiles and month-end prices adjusted for splits and dividends, via FinancialModelingPrep, fiscal years 2011 to 2024 and prices to 31 December 2025. For the long run, the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the 25 monthly US portfolios formed on size and book-to-market, value-weighted, and the market return (Mkt-RF plus RF), July 1926 to December 2025.

**How the series is built:** the net current asset value is total current assets minus total liabilities, from the last annual balance sheet, minus preferred stock. The market value is the closing price at the end of April times the diluted shares of the first quarter of the year, which is close to the share count on the cover of the annual report, or of the last quarter before it. The yearly average share count would understate the shares of a company that raised money or listed during the year. A net-net is a company whose market value is at most two-thirds of a positive NCAV. French's smallest and cheapest fifth is the portfolio of shares in the lowest fifth of market value and the highest fifth of book equity over market value, with NYSE breakpoints, formed every June.

**What I did to it:** I kept US companies outside financial services, real estate and utilities, left out warrants, units and rights, and kept one symbol per company. I cut the prices of delisted symbols at their delisting date and masked prices at or below zero. Companies worth less than $10 million at the end of April, and companies whose diluted share count of the quarter and of the year were more than twice apart, are left out of both groups, because their share counts or prices are mostly wrong; that removed 225 apparent net-nets. A month-end price more than four times the one before is treated as a break in the data, and a share held at that point leaves the portfolio at its last price before it. Every 1 May from 2012 to 2025 the net-nets and all companies with a price at the end of April are bought in equal amounts and held for twelve months, the last group to December 2025; a share that stops trading is held as cash. I compounded the monthly values into returns per year. The operating loss is the operating income of the last fiscal year before each purchase.

**Limits:** returns are before costs and taxes, except for the cost check. The delisted list starts in 2016, so companies that left the exchanges before 2016 are almost all missing, and the early years hold mostly survivors; a symbol used by two companies has the data of the later one. The universe grows from about 1,700 companies in 2012 to about 3,200 in 2022. Before 2022 the net-nets number 3 to 14 a year. The plain t-value of the yearly gap between the net-nets and all companies is 2.3 over 14 years. For French's portfolio against the market it is 3.8 from 1926 to 2025, 2.8 for both halves and 0.3 from 2010 to 2025. Equally weighted, French's portfolio leads by more, but monthly rebalancing of very small shares adds returns that a buyer paying the bid-ask spread wouldn't earn. The US market return of 14.3% a year from May 2012 to December 2025 is French's Mkt-RF plus RF.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which lists the companies, reads their statements and calculates the net current asset value ([valuation docs](/projects/financetoolkit/docs/ratios)), and reads French's files. The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Benjamin Graham and David Dodd, [Security Analysis](https://openlibrary.org/works/OL273188W){:target="_blank"} (McGraw-Hill, 1934), for the net current asset value as a rough measure of what a company would fetch in a liquidation. Tyler Shumway, [The Delisting Bias in CRSP Data](https://doi.org/10.1111/j.1540-6261.1997.tb03818.x){:target="_blank"} (Journal of Finance, 1997), on why the returns of delisted shares matter so much in tests like this one. My own tests of the two premiums underneath: [the size effect after its discovery](/articles/small-cap-effect) and [the value premium and its long drought](/articles/value-premium-drawdown).

{% include ft-charts-script.html %}
