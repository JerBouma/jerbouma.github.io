---
title: "Dividend Signalling Tested: Raises Followed the Profits"
seo_title: "Do Dividend Increases Signal Future Earnings? S&P 500 Data"
date: 2036-11-25 15:00:00 +0100
last_modified_at: 2036-11-25
permalink: /articles/dividend-signaling-earnings
excerpt: "S&P 500 companies that raised their dividend by 10% or more had grown their profits in the two years before and grew them no faster afterwards. What the raise did say was that the profits would hold: 39% saw net income fall the next year, against 49% of comparable companies that kept their dividend."
description: "Do dividend increases signal future earnings? S&P 500 raises from 1995 to 2023 followed profit growth, did not predict more of it, but the gains held up more often."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "The textbook says a board raises the dividend to tell investors it expects higher profits. I tested what S&P 500 raises said about the earnings that came after them."
key_points:
  - "S&P 500 companies outside finance that raised their dividend by 10% or more had seen net income grow by about 1% of their assets in each of the two years up to the raise, and by less than 0.2% in the year after."
  - "What a raise did say was that the profits would hold: 39% of raisers saw net income fall the next year, against 49% of companies with the same change in profits that kept their dividend unchanged."
  - "The edge lasted one year. In the second year after the raise profits grew no faster than at comparable companies, and the shares did about as well as other companies once the news was out."
cover:
  image: /assets/images/articles/dividend-signaling-earnings/cover.jpg
  alt: "Oil painting of a red and white striped lighthouse on a low rocky point beside a small stone house, with a calm grey-blue sea, a white sail in the distance and rocks in the foreground under a cloudy sky."
  credit: "The Lighthouse, Lea von Littrow, before 1925, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Lea_von_Littrow_-_The_Lighthouse.jpg"
  position: "50% 55%"
  creator: "Lea von Littrow"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 22 September 2008, a week after Lehman Brothers filed for bankruptcy, Microsoft raised its quarterly dividend from 11 to 13 cents a share.[^msft] It had just closed its most profitable year, with net income of about $17.7 billion in the fiscal year to June 2008. In the fiscal year that followed, while the recession took hold, its net income fell by about a sixth, to $14.6 billion.

Does a dividend raise tell investors that profits will grow? For the members of the S&P 500 outside finance from 1995 to 2023, mostly not. Companies that raised their dividend by 10% or more had grown their profits in the two years before, and grew them no faster than other companies afterwards. What a raise did say was that the profits it followed would hold: 39% of raisers saw their net income fall the next year, against 49% of companies with the same change in profits that kept their dividend. That matters for an earnings forecast, since adding growth for a raise counts the same profits twice. I test it on the dividends and annual accounts of companies in the index at the time, including those that left it later.

A raise is good news, and this test doesn't say otherwise. What it asks is what kind of news it is. John Lintner interviewed the managers of large American companies in the 1950s and found that they set the dividend as a share of long-run earnings, moved it slowly and raised it only when they were sure they would not have to cut it again.[^lintner] Merton Miller and Franco Modigliani wrote in 1961 that a change in the dividend could therefore carry information about what managers expect.[^mm] In the signalling models that followed, a raise is a costly promise that only a company with good prospects can afford to make.[^mr]

## Raises Came After Two Years of Rising Profits

To compare companies of every size, I measure the change in net income of each year against the company's total assets before the dividend change. A change of 1% means that a company with $10 billion of assets earned $100 million more than the year before. Raisers had seen their profits grow well before the board acted:

{% capture code_path %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# tickers whose statements now belong to a later company with the same ticker, and second share classes
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI",
            "MD", "MEI", "MMI", "NL", "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM",
            "DYN", "FRX", "MI", "POM", "S", "STI", "TE", "GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1994, 2023)}
tickers = sorted(set().union(*members.values()))

# dividends with their declaration dates, net income, total assets and the sector of every company
dividends, net_income, assets, sectors = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1990-01-01", end_date="2025-12-31", benchmark_ticker=None)
    dividends.append(toolkit.get_dividend_calendar())
    income = toolkit.get_income_statement()
    balance = toolkit.get_balance_sheet_statement()
    net_income.append(income.xs("Net Income", level=1).T)
    assets.append(balance.xs("Total Assets", level=1).T)
    sectors.append(toolkit.get_profile().loc["Sector"])
net_income = pd.concat(net_income, axis=1)
assets = pd.concat(assets, axis=1)
net_income.index, assets.index = net_income.index.year, assets.index.year
sector = pd.concat(sectors)
dividends = pd.concat(dividends).reset_index()
dividends.columns = ["Ticker", "Ex"] + dividends.columns[2:].tolist()
dividends["Ex"] = pd.to_datetime(dividends["Ex"].astype(str))
dividends = dividends[dividends["Adj Dividend"] > 0].drop_duplicates(["Ticker", "Ex"]).sort_values(["Ticker", "Ex"])

# every member at the end of the year before, outside finance and real estate: the last regular dividend of the year
# against the last one of the year before, with specials left out and the same number of payments in both years
rows = []
for ticker, g in dividends.groupby("Ticker"):
    if ticker not in net_income.columns or ticker in LEFT_OUT or sector.get(ticker) in ["Financial Services", "Real Estate"]:
        continue
    amounts = g["Adj Dividend"].to_numpy()
    special = []
    for k in range(len(amounts)):
        around = np.delete(amounts[max(0, k - 4) : k + 5], min(k, 4))
        special.append(len(around) > 0 and amounts[k] > 1.5 * np.median(around))
    paid = pd.Series(amounts, index=pd.DatetimeIndex(g["Ex"]))[~np.array(special)]
    if len(paid) < 6:
        continue
    for year in range(1995, 2024):
        if ticker not in members[year - 1] or year <= LEFT_OUT_UNTIL.get(ticker, 0):
            continue
        now, before = paid[paid.index.year == year], paid[paid.index.year == year - 1]
        gaps = np.diff(paid[(paid.index.year >= year - 1) & (paid.index.year <= year)].index.values).astype("timedelta64[D]").astype(int)
        base = assets[ticker].get(year - 1, np.nan)
        if len(now) == 0 or len(now) != len(before) or len(gaps) == 0 or not 60 <= np.median(gaps) <= 200 or not base > 0:
            continue
        row = {"Ticker": ticker, "Year": year, "Sector": sector.get(ticker), "Change": now.iloc[-1] / before.iloc[-1] - 1}
        # the change in net income of each fiscal year as a share of the total assets before the dividend change
        for k in [-2, -1, 0, 1, 2]:
            row[k] = (net_income[ticker].get(year + k, np.nan) - net_income[ticker].get(year + k - 1, np.nan)) / base
        row["Fell"] = float(net_income[ticker].get(year + 1, np.nan) < net_income[ticker].get(year, np.nan)) if pd.notna(row[1]) else np.nan
        rows.append(row)
table = pd.DataFrame(rows)
table["Group"] = np.select([table["Change"] >= 0.1, table["Change"] > 0.005, table["Change"].abs() <= 0.005, table["Change"] <= -0.1],
                           ["Raise of 10% or more", "Raise under 10%", "Unchanged", "Cut of 10% or more"], "Other")
table = table[table["Group"] != "Other"].copy()
for k in [-2, -1, 0, 1, 2]:
    table[k] = table[k].clip(*table[k].quantile([0.01, 0.99]))

# each year the companies are split into fifths on the change in net income in the year of the dividend decision
table["Fifth"] = table.groupby("Year")[0].transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False)) + 1

# the average change in net income around the dividend decision
path = table.groupby("Group")[[-2, -1, 0, 1, 2]].mean().loc[["Raise of 10% or more", "Unchanged", "Cut of 10% or more"]]
```
{% endcapture %}
{% include ft-chart.html id="dsg-path" src="/assets/data/article-charts.json" label="Average yearly change in net income as a share of total assets around a dividend raise of 10% or more, an unchanged dividend and a cut of 10% or more, S&P 500 members outside finance, dividend years 1995 to 2023" code=code_path mcp="For Microsoft, Procter & Gamble, Caterpillar, Exxon Mobil and Target, give every dividend with its declaration date and the net income and total assets of every fiscal year from 2005 to 2012." %}

**Raisers' net income grew by about 1% of their assets in each of the two years up to the raise, and by less than 0.2% in the year after.** Companies that kept their dividend unchanged grew their profits by about 0.4% of their assets in that next year, so the raisers did not pull ahead. The cuts show the same pattern the other way round: profits fell before the board cut, and recovered in the year after.

That is what Lintner's managers would do. They look at the profits they have already made and raise the dividend once they trust them. Shlomo Benartzi, Roni Michaely and Richard Thaler found the same in American companies in the 1980s: earnings rose in the year of the raise and the year before it, and showed no extra growth after it.[^bmt] Doron Nissim and Amir Ziv came to the opposite answer with a different model of what profits would have done otherwise, which is why the comparison in the next section matters.[^nz]

## A Raise Said the Profits Would Hold

A strong year in profits often falls back in the next, because part of it is luck. Raisers came out of strong years, so setting them against all other companies is unfair to them. A fairer comparison is with companies that kept their dividend unchanged in the same year after a similar change in profits. Each year I split the companies into five equal groups on that change and compare within each group. Among the companies whose profits had grown, those that kept their dividend saw their net income fall back far more often:

{% capture code_stick %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# tickers whose statements now belong to a later company with the same ticker, and second share classes
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI",
            "MD", "MEI", "MMI", "NL", "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM",
            "DYN", "FRX", "MI", "POM", "S", "STI", "TE", "GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1994, 2023)}
tickers = sorted(set().union(*members.values()))

# dividends with their declaration dates, net income, total assets and the sector of every company
dividends, net_income, assets, sectors = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1990-01-01", end_date="2025-12-31", benchmark_ticker=None)
    dividends.append(toolkit.get_dividend_calendar())
    income = toolkit.get_income_statement()
    balance = toolkit.get_balance_sheet_statement()
    net_income.append(income.xs("Net Income", level=1).T)
    assets.append(balance.xs("Total Assets", level=1).T)
    sectors.append(toolkit.get_profile().loc["Sector"])
net_income = pd.concat(net_income, axis=1)
assets = pd.concat(assets, axis=1)
net_income.index, assets.index = net_income.index.year, assets.index.year
sector = pd.concat(sectors)
dividends = pd.concat(dividends).reset_index()
dividends.columns = ["Ticker", "Ex"] + dividends.columns[2:].tolist()
dividends["Ex"] = pd.to_datetime(dividends["Ex"].astype(str))
dividends = dividends[dividends["Adj Dividend"] > 0].drop_duplicates(["Ticker", "Ex"]).sort_values(["Ticker", "Ex"])

# every member at the end of the year before, outside finance and real estate: the last regular dividend of the year
# against the last one of the year before, with specials left out and the same number of payments in both years
rows = []
for ticker, g in dividends.groupby("Ticker"):
    if ticker not in net_income.columns or ticker in LEFT_OUT or sector.get(ticker) in ["Financial Services", "Real Estate"]:
        continue
    amounts = g["Adj Dividend"].to_numpy()
    special = []
    for k in range(len(amounts)):
        around = np.delete(amounts[max(0, k - 4) : k + 5], min(k, 4))
        special.append(len(around) > 0 and amounts[k] > 1.5 * np.median(around))
    paid = pd.Series(amounts, index=pd.DatetimeIndex(g["Ex"]))[~np.array(special)]
    if len(paid) < 6:
        continue
    for year in range(1995, 2024):
        if ticker not in members[year - 1] or year <= LEFT_OUT_UNTIL.get(ticker, 0):
            continue
        now, before = paid[paid.index.year == year], paid[paid.index.year == year - 1]
        gaps = np.diff(paid[(paid.index.year >= year - 1) & (paid.index.year <= year)].index.values).astype("timedelta64[D]").astype(int)
        base = assets[ticker].get(year - 1, np.nan)
        if len(now) == 0 or len(now) != len(before) or len(gaps) == 0 or not 60 <= np.median(gaps) <= 200 or not base > 0:
            continue
        row = {"Ticker": ticker, "Year": year, "Sector": sector.get(ticker), "Change": now.iloc[-1] / before.iloc[-1] - 1}
        # the change in net income of each fiscal year as a share of the total assets before the dividend change
        for k in [-2, -1, 0, 1, 2]:
            row[k] = (net_income[ticker].get(year + k, np.nan) - net_income[ticker].get(year + k - 1, np.nan)) / base
        row["Fell"] = float(net_income[ticker].get(year + 1, np.nan) < net_income[ticker].get(year, np.nan)) if pd.notna(row[1]) else np.nan
        rows.append(row)
table = pd.DataFrame(rows)
table["Group"] = np.select([table["Change"] >= 0.1, table["Change"] > 0.005, table["Change"].abs() <= 0.005, table["Change"] <= -0.1],
                           ["Raise of 10% or more", "Raise under 10%", "Unchanged", "Cut of 10% or more"], "Other")
table = table[table["Group"] != "Other"].copy()
for k in [-2, -1, 0, 1, 2]:
    table[k] = table[k].clip(*table[k].quantile([0.01, 0.99]))

# each year the companies are split into fifths on the change in net income in the year of the dividend decision
table["Fifth"] = table.groupby("Year")[0].transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False)) + 1

# the share whose net income fell in the next fiscal year, by fifth of the change in net income in the year of the decision
fell = table[table["Group"].isin(["Raise of 10% or more", "Unchanged"])].pivot_table(index="Fifth", columns="Group", values="Fell", aggfunc="mean")

# raisers against the unchanged payers of the same year and the same fifth
cell = table[table["Group"] == "Unchanged"].groupby(["Year", "Fifth"])["Fell"].mean().rename("Matched")
raisers = table[table["Group"] == "Raise of 10% or more"].join(cell, on=["Year", "Fifth"]).dropna(subset=["Matched", "Fell"])
matched = raisers[["Fell", "Matched"]].mean()
```
{% endcapture %}
{% include ft-chart.html id="dsg-stick" src="/assets/data/article-charts.json" label="Share of S&P 500 members outside finance whose net income fell in the year after the dividend decision, raises of 10% or more against unchanged dividends, by fifth of the change in net income in the year of the decision, 1995 to 2023" code=code_stick mcp="For Microsoft, Home Depot, Caterpillar, Nucor and Intel, give every dividend with its declaration date and the net income of every fiscal year from 2004 to 2012, and say in which years net income fell." %}

**Across all five groups, 39% of raisers saw their net income fall in the next year, against 49% of comparable companies that kept their dividend unchanged.** That difference is too large to be chance, and it held in every part of the data I tried. In the year after, the raisers' profits also changed by about half a percent of their assets more than those of the unchanged payers with the same start.

So the raise did carry news, though about the level of profits and not about their growth. A board that raises the dividend by a tenth or more is saying that the gain of the year before is not a one-off, which is the finding Benartzi, Michaely and Thaler called a somewhat permanent increase in earnings. Microsoft in 2008 was among the four in ten whose profits fell anyway. And after a year in which profits had fallen, raisers did no better than other companies.

## The Share Price Moved About Half a Percent

If investors read a raise this way, the news should move the price a little on the day and then nothing more. About three in ten raises came out within a day of the company's earnings, so the move on those days mixes the two pieces of news. Left out, the price still moved more as the raise was larger:

{% capture code_react %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1997, 2025)}
tickers = sorted(set().union(*members.values()))

# daily prices, dividends with their declaration dates and the dates of the earnings releases
closes, dividends, releases = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1997-12-01", end_date="2025-12-31", benchmark_ticker=None)
    closes.append(toolkit.get_historical_data(period="daily")["Adj Close"])
    dividends.append(toolkit.get_dividend_calendar())
    releases.append(toolkit.get_earnings_surprise())
close = pd.concat(closes, axis=1)
close = close.loc[:, ~close.columns.duplicated()]
close.index = pd.to_datetime(close.index.astype(str))
returns = close.pct_change(fill_method=None)
# price errors: a jump of more than 25% undone within a week, impossible moves
level = close.ffill()
undone = (level.shift(-5) / level.shift(1) - 1).abs() < 0.1
returns = returns.mask((returns.abs() > 0.25) & undone | (returns > 1) | (returns < -0.95))
releases = pd.concat(releases)
release_days = {t: pd.to_datetime(g.index.get_level_values(1).astype(str)) for t, g in releases.groupby(level=0)}
dividends = pd.concat(dividends).reset_index()
dividends.columns = ["Ticker", "Ex"] + dividends.columns[2:].tolist()
dividends["Decl"] = pd.to_datetime(dividends["Declaration Date"], errors="coerce")
dividends = dividends[dividends["Adj Dividend"] > 0].drop_duplicates(["Ticker", "Ex"]).sort_values(["Ticker", "Ex"])

# the equally weighted average member at the end of the year before
member = pd.DataFrame(False, index=returns.index, columns=returns.columns)
for year in range(1998, 2026):
    member.loc[str(year), [t for t in members[year - 1] if t in returns.columns]] = True
growth = np.cumprod(1 + returns.where(member).mean(axis=1).fillna(0).to_numpy())

# every declaration of a regular dividend against the one before, and the return over three days minus that of the average member
rows = []
for ticker, g in dividends.groupby("Ticker"):
    if ticker not in returns.columns:
        continue
    amount, paid, declared = g["Adj Dividend"].to_numpy(), g["Dividend"].to_numpy(), g["Decl"].to_numpy()
    ex = pd.to_datetime(g["Ex"].astype(str)).to_numpy()
    for k in range(4, len(g)):
        usual = np.median(amount[k - 4 : k])
        gaps = np.diff(ex[k - 4 : k + 1]).astype("timedelta64[D]").astype(int)
        if amount[k - 1] > 1.5 * usual or amount[k] > 1.5 * usual or pd.isna(declared[k]):
            continue
        # a dividend at the company's usual interval of 60 to 200 days
        if not 60 <= np.median(gaps) <= 200 or not 0.6 * np.median(gaps) <= gaps[-1] <= 1.6 * np.median(gaps):
            continue
        date = pd.Timestamp(declared[k])
        if not pd.Timestamp("1998-02-01") <= date <= pd.Timestamp("2025-12-24") or ticker not in members[date.year - 1]:
            continue
        change, declared_change = amount[k] / amount[k - 1] - 1, paid[k] / paid[k - 1] - 1
        group = ("Cut of 10% or more" if change <= -0.1 and declared_change <= -0.1 else "Unchanged" if abs(change) <= 0.005 else "Raise under 5%" if 0.005 < change < 0.05
                 else "Raise of 5% to 10%" if 0.05 <= change < 0.1 else "Raise of 10% or more" if change >= 0.1 and declared_change >= 0.1 else None)
        i = returns.index.searchsorted(date)
        window = returns[ticker].iloc[i - 1 : i + 2]
        if group is None or i < 2 or i + 2 >= len(returns) or window.isna().any():
            continue
        days = release_days.get(ticker, pd.DatetimeIndex([]))
        results = bool(((days >= returns.index[i - 1] - pd.Timedelta(days=1)) & (days <= returns.index[i + 1])).any())
        rows.append({"Group": group, "Results": results, "Reaction": (1 + window).prod() - growth[i + 1] / growth[i - 2]})
events = pd.DataFrame(rows)

reaction = pd.DataFrame({
    "All declarations": events.groupby("Group")["Reaction"].mean(),
    "No earnings release in the same days": events[~events["Results"]].groupby("Group")["Reaction"].mean(),
})
```
{% endcapture %}
{% include ft-chart.html id="dsg-react" src="/assets/data/article-charts.json" label="Return over three days around the declaration of a regular dividend minus that of the equally weighted average S&P 500 member, by size of the change in the dividend, with and without an earnings release in the same days, 1998 to 2025" code=code_react mcp="For Microsoft, Caterpillar, Target, Nucor and Intel, give every dividend with its declaration date from 2005 to 2012 and the daily prices of the shares and of SPY around each declaration." %}

**A raise of 10% or more added about half a percent against the average member over three days, and about 0.4% on days without earnings news.** A raise of less than 5% moved the price by about 0.2%. Cuts moved it far more, as the test of [dividend cuts](/articles/dividend-cut-returns) found.

After that the news was in the price. Over the year after the declaration, raisers did about as well as companies with an unchanged dividend, a difference that could simply be chance. Benartzi, Michaely and Thaler had found modest gains for raisers over the three years after, in the years before their paper. In this data, which starts after it was published, that gain is gone.

## Where It Misleads: Strong Years Fall Back on Their Own

The plain comparison hides the result. Without matching on the change in profits, 39% of raisers saw net income fall the next year against 42% of all companies with an unchanged dividend, which looks like almost nothing. Raisers came out of strong years, and strong years fall back more often. The same trap works the other way for growth: raisers grew their profits more slowly than unchanged payers in the year after, which reads as if a raise were bad news, until the size of the gain before it is taken into account.

The edge lasted one year. In the second year after the raise, profits changed by about as much as those of the comparable companies. Whatever a raise told investors, it told them about the next set of accounts only.

The result did not depend on one period or one kind of company. The gap held in both halves of the data, without the years around the financial crisis of 2008 and the pandemic of 2020, when profits fell across the board, and within sectors. It was smaller for small raises:

{% capture code_check %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# tickers whose statements now belong to a later company with the same ticker, and second share classes
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI",
            "MD", "MEI", "MMI", "NL", "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM",
            "DYN", "FRX", "MI", "POM", "S", "STI", "TE", "GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1994, 2023)}
tickers = sorted(set().union(*members.values()))

# dividends with their declaration dates, net income, total assets and the sector of every company
dividends, net_income, assets, sectors = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1990-01-01", end_date="2025-12-31", benchmark_ticker=None)
    dividends.append(toolkit.get_dividend_calendar())
    income = toolkit.get_income_statement()
    balance = toolkit.get_balance_sheet_statement()
    net_income.append(income.xs("Net Income", level=1).T)
    assets.append(balance.xs("Total Assets", level=1).T)
    sectors.append(toolkit.get_profile().loc["Sector"])
net_income = pd.concat(net_income, axis=1)
assets = pd.concat(assets, axis=1)
net_income.index, assets.index = net_income.index.year, assets.index.year
sector = pd.concat(sectors)
dividends = pd.concat(dividends).reset_index()
dividends.columns = ["Ticker", "Ex"] + dividends.columns[2:].tolist()
dividends["Ex"] = pd.to_datetime(dividends["Ex"].astype(str))
dividends = dividends[dividends["Adj Dividend"] > 0].drop_duplicates(["Ticker", "Ex"]).sort_values(["Ticker", "Ex"])

# every member at the end of the year before, outside finance and real estate: the last regular dividend of the year
# against the last one of the year before, with specials left out and the same number of payments in both years
rows = []
for ticker, g in dividends.groupby("Ticker"):
    if ticker not in net_income.columns or ticker in LEFT_OUT or sector.get(ticker) in ["Financial Services", "Real Estate"]:
        continue
    amounts = g["Adj Dividend"].to_numpy()
    special = []
    for k in range(len(amounts)):
        around = np.delete(amounts[max(0, k - 4) : k + 5], min(k, 4))
        special.append(len(around) > 0 and amounts[k] > 1.5 * np.median(around))
    paid = pd.Series(amounts, index=pd.DatetimeIndex(g["Ex"]))[~np.array(special)]
    if len(paid) < 6:
        continue
    for year in range(1995, 2024):
        if ticker not in members[year - 1] or year <= LEFT_OUT_UNTIL.get(ticker, 0):
            continue
        now, before = paid[paid.index.year == year], paid[paid.index.year == year - 1]
        gaps = np.diff(paid[(paid.index.year >= year - 1) & (paid.index.year <= year)].index.values).astype("timedelta64[D]").astype(int)
        base = assets[ticker].get(year - 1, np.nan)
        if len(now) == 0 or len(now) != len(before) or len(gaps) == 0 or not 60 <= np.median(gaps) <= 200 or not base > 0:
            continue
        row = {"Ticker": ticker, "Year": year, "Sector": sector.get(ticker), "Change": now.iloc[-1] / before.iloc[-1] - 1}
        # the change in net income of each fiscal year as a share of the total assets before the dividend change
        for k in [-2, -1, 0, 1, 2]:
            row[k] = (net_income[ticker].get(year + k, np.nan) - net_income[ticker].get(year + k - 1, np.nan)) / base
        row["Fell"] = float(net_income[ticker].get(year + 1, np.nan) < net_income[ticker].get(year, np.nan)) if pd.notna(row[1]) else np.nan
        rows.append(row)
table = pd.DataFrame(rows)
table["Group"] = np.select([table["Change"] >= 0.1, table["Change"] > 0.005, table["Change"].abs() <= 0.005, table["Change"] <= -0.1],
                           ["Raise of 10% or more", "Raise under 10%", "Unchanged", "Cut of 10% or more"], "Other")
table = table[table["Group"] != "Other"].copy()
for k in [-2, -1, 0, 1, 2]:
    table[k] = table[k].clip(*table[k].quantile([0.01, 0.99]))

# each year the companies are split into fifths on the change in net income in the year of the dividend decision
table["Fifth"] = table.groupby("Year")[0].transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False)) + 1

# raisers against the unchanged payers of the same year and the same fifth (and sector), in parts of the data
def gap(part, group="Raise of 10% or more", by=("Year", "Fifth")):
    cell = part[part["Group"] == "Unchanged"].groupby(list(by))["Fell"].mean().rename("Matched")
    raisers = part[part["Group"] == group].join(cell, on=list(by)).dropna(subset=["Matched", "Fell"])
    return (raisers["Matched"] - raisers["Fell"]).mean() * 100

checks = pd.Series({
    "All dividend years, 1995 to 2023": gap(table),
    "1995 to 2008": gap(table[table["Year"] <= 2008]),
    "2009 to 2023": gap(table[table["Year"] >= 2009]),
    "Without 2007 to 2009 and 2019 to 2020": gap(table[~table["Year"].isin([2007, 2008, 2009, 2019, 2020])]),
    "Same sector as well": gap(table, by=("Year", "Fifth", "Sector")),
    "Raises under 10%": gap(table, group="Raise under 10%"),
})
```
{% endcapture %}
{% include ft-chart.html id="dsg-check" src="/assets/data/article-charts.json" label="Percentage points fewer raisers whose net income fell the next year than unchanged payers of the same year and fifth of earnings change, S&P 500 members outside finance, in parts of the data" code=code_check mcp="For Procter & Gamble, Coca-Cola, Johnson & Johnson, 3M and Exxon Mobil, give every dividend with its declaration date and the net income of every fiscal year from 2000 to 2025." %}

**The gap was about 13 percentage points from 1995 to 2008 and about 8 points from 2009 to 2023, and stayed close to 10 points within sectors.** For raises of less than a tenth it was about 4 points. A small raise is often the routine yearly step a company takes anyway, so it says less.

## What This Means for an Earnings Forecast

A dividend raise is a statement about the profits a company has already made. In the S&P 500 from 1995 to 2023 it did not forecast faster growth, and an analyst who adds growth for it counts the same profits twice. What it did tell was how far to trust the last year: after a raise of 10% or more the chance that net income fell back the next year was about a fifth lower than for a comparable company that held its dividend.

In a model that means fading a strong year less after a large raise, for one year, and leaving the growth rate alone. The price took the news in within days, so there was nothing left to earn from it in the shares. Even so, a raise is a judgement by people who know the business, and as Microsoft's next year showed, a recession can undo a gain the board trusted.

[^msft]: [Microsoft, quarterly report for the quarter ended 30 September 2008 (Form 10-Q), dividends declared](https://www.sec.gov/Archives/edgar/data/789019/000119312508215207/d10q.htm){:target="_blank"}
[^lintner]: [Lintner, J. (1956). Distribution of Incomes of Corporations Among Dividends, Retained Earnings, and Taxes. American Economic Review, 46(2), 97-113](https://www.jstor.org/stable/1910664){:target="_blank"}
[^mm]: [Miller, M. H., and Modigliani, F. (1961). Dividend Policy, Growth, and the Valuation of Shares. Journal of Business, 34(4), 411-433](https://doi.org/10.1086/294442){:target="_blank"}
[^mr]: [Miller, M. H., and Rock, K. (1985). Dividend Policy under Asymmetric Information. Journal of Finance, 40(4), 1031-1051](https://doi.org/10.1111/j.1540-6261.1985.tb02362.x){:target="_blank"}
[^bmt]: [Benartzi, S., Michaely, R., and Thaler, R. (1997). Do Changes in Dividends Signal the Future or the Past? Journal of Finance, 52(3), 1007-1034](https://doi.org/10.1111/j.1540-6261.1997.tb02723.x){:target="_blank"}
[^nz]: [Nissim, D., and Ziv, A. (2001). Dividend Changes and Future Profitability. Journal of Finance, 56(6), 2111-2133](https://doi.org/10.1111/0022-1082.00400){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at the end of every year from 1994 to 2024, including the companies that left the index later, with their dividends and declaration dates, annual financial statements, company profiles, earnings release dates and daily prices from FinancialModelingPrep. Dividend years 1995 to 2023 for the test on profits, so the second fiscal year after is at most 2025; declarations from February 1998 to December 2025 for the price reactions; data to 31 December 2025.

**How the series is built:** for every member at the end of the year before, the last regular dividend of a calendar year is set against the last one of the year before, split-adjusted, for companies with the same number of payments in both years at a usual interval of 60 to 200 days. A raise is 10% or more up, a cut 10% or more down, and unchanged within half a percent. The change in net income of each fiscal year is divided by the total assets at the end of the fiscal year before the dividend change, and the year of the change is the fiscal year that ends in that calendar year. That gives 5,737 company-years of 393 companies: 2,139 raises of 10% or more, 2,062 smaller raises, 1,447 unchanged dividends and 89 cuts. The price reaction is the return over the day before, the day of and the day after the declaration minus that of the equally weighted average member, for 30,751 declarations.

**What I did to it:** banks, insurers and real estate companies are left out, because their assets are mostly financial and their profits move with other things. A dividend more than one and a half times the median of its neighbours counts as a special dividend and is left out. The changes in net income are capped at the 1st and 99th percentile. The matched comparison sets each raiser against the companies with an unchanged dividend in the same year and the same fifth of the change in net income in the year of the decision. Averaged year by year over the 29 years, the gap of 10 percentage points in the share whose net income fell has a t-value of -5.8, the next-year change in net income of 0.5% of assets a t-value of 3.2, while the second-year change was close to zero (a t-value of 0.6). The three-day reaction to raises of 10% or more has a t-value of about 7, the gap in returns over the year after of 0.2 percentage points a t-value of 0.2. Tickers whose statements now belong to a later company with the same ticker are left out, and so is the second share class of companies listed twice. A declaration counts as coming with earnings when a release falls between the day before and the day after it.

**Limits:** the test needs a company's dividends and accounts in the data and the same number of payments in both years, so it covers about 135 companies a year in the 1990s and about 270 in the 2020s, and the early years lean towards the companies that survived. Net income includes one-off gains and write-downs, and fiscal years don't always line up with the calendar year of the dividend. The S&P 500 holds large companies only, and the sectors come from the company profiles at the end of the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index members, dividends, statements, earnings dates and prices. The Python button on each chart shows the code and the MCP button a question that returns the data behind it for a few companies.

**Further reading:** Shlomo Benartzi, Roni Michaely and Richard Thaler, [Do Changes in Dividends Signal the Future or the Past?](https://doi.org/10.1111/j.1540-6261.1997.tb02723.x){:target="_blank"} (Journal of Finance, 1997); Gustavo Grullon, Roni Michaely, Shlomo Benartzi and Richard Thaler, [Dividend Changes Do Not Signal Changes in Future Profitability](https://doi.org/10.1086/431438){:target="_blank"} (Journal of Business, 2005), on why the answer depends on how expected profits are modelled; Sudhir Bhattacharya, [Imperfect Information, Dividend Policy, and "The Bird in the Hand" Fallacy](https://doi.org/10.2307/3003330){:target="_blank"} (Bell Journal of Economics, 1979), the first signalling model of dividends. My own tests of the neighbouring ideas: [dividend cuts](/articles/dividend-cut-returns) and [the payout ratio and earnings growth](/articles/payout-ratio-earnings-growth).

{% include ft-charts-script.html %}
