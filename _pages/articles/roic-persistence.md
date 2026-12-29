---
title: "ROIC Persistence Tested: A Third of the Lead Lasted"
seo_title: "How Persistent Is ROIC? S&P 500 Companies, 2000-2024"
date: 2036-09-02 15:00:00 +0200
last_modified_at: 2036-09-02
permalink: /articles/roic-persistence
excerpt: "S&P 500 companies with the highest return on their capital earned about 25% on it in the year they were ranked and about 15% ten years later, still more than the typical company. About a third of their lead lasted."
description: "How persistent is ROIC? S&P 500 companies ranked on return on invested capital from 2000 to 2014 and followed for ten years: how much of a high return lasted, and why it faded."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Competition should wear down a high return on capital until it is no better than anyone else's. In the accounts of S&P 500 companies the leaders kept about a third of their lead after ten years, because their capital grew faster than their profit."
key_points:
  - "S&P 500 companies with the highest return on their capital earned about 25% on it in the year they were ranked and about 15% ten years later, while a typical company earned about 11%. About a third of their lead lasted."
  - "About a third of these leaders were still among the top fifth of the index ten years later, so a high return was more than luck."
  - "Their profit kept growing as fast as that of a typical company. The return fell because the capital they put to work grew faster, partly through acquisitions."
  - "The starting year decides a lot: the leaders of 2004 and 2005 kept none of their lead, those of 2013 more than half."
cover:
  image: /assets/images/articles/roic-persistence/cover.jpg
  alt: "Watercolour of an old brick manor house with tall chimneys behind a moat, reached by a low arched bridge, with a man sitting at the water's edge and trees under a grey sky."
  credit: "A Moated House, Cornelius Varley, Yale Center for British Art, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Cornelius_Varley_-_A_Moated_House_-_B1975.4.1784_-_Yale_Center_for_British_Art.jpg"
  position: "50% 45%"
  creator: "Cornelius Varley"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the year they were ranked, the typical company in the top fifth of the S&P 500 outside finance earned about 25% on its capital. Ten years later the same group earned about 15%, while a company in the middle earned about 11%.

Do high returns on capital last? For S&P 500 companies they partly did: over ten years the leaders kept about a third of their lead. Their profit kept rising, but the capital they used grew faster. That matters for every valuation, because a company is worth more than the capital it uses only for as long as it earns more on that capital than investors ask for. I ranked the members of the S&P 500 on their return on capital in every year from 2000 to 2014 and followed each group through its accounts for ten years. The test is about how profitable the companies were, not about the returns on their shares.

## High Returns Faded, but Not to the Middle

Economists expect a high return on capital to attract competitors, who copy the product, cut the price and so bring the return down to normal. Eugene Fama and Kenneth French put it as "a strong presumption in economics that, in a competitive environment, profitability is mean reverting", and found it in the accounts of US companies: profitability moved back towards the average, and faster from below than from above.[^ff] Their estimates are about the move from one year to the next. The question here is how much of a high return is left after ten years.

The measure is the return on invested capital, or ROIC: the return a company earns on all the money put into the business, by shareholders and lenders together. Every year I split the companies into five equal groups from the highest ROIC to the lowest, kept each group the same for ten years and followed its typical (median) company. The highest fifth lost a little of its lead every year:

{% capture code_fade %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(2000, 2025)}
tickers = sorted(set().union(*members.values()))

# the return on invested capital of every fiscal year, the balance sheets and the sector of every company
ratios, balance_sheets, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ratios.append(toolkit.ratios.get_return_on_invested_capital())
    balance_sheets.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
roic = fiscal_years(pd.concat(ratios))
balance_sheet = pd.concat(balance_sheets)
equity, debt, goodwill = (fiscal_years(balance_sheet.xs(item, level=1)).reindex(index=roic.index, columns=roic.columns) for item in ["Total Equity", "Total Debt", "Goodwill"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

# invested capital is equity plus debt, averaged over the fiscal year; years where it is zero or below are left out
capital = (equity + debt + (equity + debt).shift(1, axis=1)) / 2
roic = roic.where(capital > 0)

# banks, insurers, real estate companies and utilities are left out
outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = lambda year: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                        and t in roic.index and pd.notna(roic.at[t, year])]

# every year from 2000 to 2014 the members are ranked into fifths on that year's ROIC, 5 the highest
fifths = {year: pd.qcut(roic.loc[counted(year), year].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int) for year in range(2000, 2015)}

# the median ROIC of each fifth in the year of the ranking and the ten years after it, averaged over the 15 rankings
paths = pd.DataFrame({(year, q): [roic.loc[f[f == q].index, year + k].median() for k in range(11)] for year, f in fifths.items() for q in range(1, 6)}).T
paths = paths.groupby(level=1).mean().rename(index={5: "Highest fifth", 4: "Second fifth", 3: "Middle fifth", 2: "Fourth fifth", 1: "Lowest fifth"})
```
{% endcapture %}
{% include ft-chart.html id="rop-fade" src="/assets/data/article-charts.json" label="Median return on invested capital of the highest, middle and lowest fifth of S&P 500 members outside finance in the ten years after each ranking, rankings 2000 to 2014" code=code_fade mcp="What was the return on invested capital of AutoZone, Sherwin-Williams, Gilead Sciences, Colgate-Palmolive and Exxon Mobil in every fiscal year from 2005 to 2025?" %}

**The highest fifth's return fell from about 25% to about 15% in ten years, while that of the middle fifth hardly changed.** So a little more than a third of the lead was left after ten years. The weakest companies moved the other way and recovered most of their gap, partly because some of them were coming back from a loss.

That fits the textbook view, but the fade was slow and it didn't go all the way. After ten years the typical leader still earned clearly more on its capital than the typical company.

## A Third of the Leaders Were Still on Top

The typical company doesn't show how the rest of the group did, so I also looked at where each leader ended up in the ranking of the whole index ten years later. If a high ROIC said nothing about the future, a fifth of the leaders would land in each group. They were spread far from evenly:

{% capture code_later %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(2000, 2025)}
tickers = sorted(set().union(*members.values()))

# the return on invested capital of every fiscal year, the balance sheets and the sector of every company
ratios, balance_sheets, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ratios.append(toolkit.ratios.get_return_on_invested_capital())
    balance_sheets.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
roic = fiscal_years(pd.concat(ratios))
balance_sheet = pd.concat(balance_sheets)
equity, debt, goodwill = (fiscal_years(balance_sheet.xs(item, level=1)).reindex(index=roic.index, columns=roic.columns) for item in ["Total Equity", "Total Debt", "Goodwill"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

# invested capital is equity plus debt, averaged over the fiscal year; years where it is zero or below are left out
capital = (equity + debt + (equity + debt).shift(1, axis=1)) / 2
roic = roic.where(capital > 0)

# banks, insurers, real estate companies and utilities are left out
outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = lambda year: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                        and t in roic.index and pd.notna(roic.at[t, year])]

# every year from 2000 to 2014 the members are ranked into fifths on that year's ROIC, 5 the highest
fifths = {year: pd.qcut(roic.loc[counted(year), year].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int) for year in range(2000, 2015)}

import numpy as np

# where each company of the highest and the lowest fifth stood in the ranking of the index members ten years later
places = {5: [], 1: []}
for year, f in fifths.items():
    cuts = roic.loc[counted(year + 10), year + 10].quantile([0.2, 0.4, 0.6, 0.8]).values
    for q in places:
        for t in f[f == q].index:
            value = roic.at[t, year + 10]
            places[q].append("No ROIC that year" if pd.isna(value) else int(np.searchsorted(cuts, value)) + 1)
later = {q: pd.Series(p).value_counts(normalize=True) for q, p in places.items()}
```
{% endcapture %}
{% include ft-chart.html id="rop-later" src="/assets/data/article-charts.json" label="Where the companies of the highest and the lowest ROIC fifth of S&P 500 members stood in the ranking ten fiscal years later, rankings 2000 to 2014" code=code_later mcp="What was the return on invested capital of Colgate-Palmolive, Sherwin-Williams, Gilead Sciences, Hershey and 3M in fiscal 2005 and in fiscal 2015?" %}

**About a third of the companies in the highest fifth were still in the highest fifth ten years later.** That is well above the fifth that chance would give, and the weakest companies mirror it: about a third of them were still at the bottom.

Two checks say this isn't one lucky year or one lucky sector. Ranking companies on their average ROIC over three years instead of one leaves about the same third of the lead, and so does ranking them only against companies in their own sector. So a high return also said something about the company itself, apart from its sector. Whether that was a lasting advantage or a company that simply took longer to be caught up with, the accounts can't tell.

## Profits Kept Growing, Capital Grew Faster

If competitors bring a high return down by squeezing the leader's profit, the profit should fall. For the leaders as a group it didn't. A return is profit divided by capital, so I looked at how each of the two grew in the ten years after the ranking, against the middle fifth:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(2000, 2025)}
tickers = sorted(set().union(*members.values()))

# the return on invested capital of every fiscal year, the balance sheets and the sector of every company
ratios, balance_sheets, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ratios.append(toolkit.ratios.get_return_on_invested_capital())
    balance_sheets.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
roic = fiscal_years(pd.concat(ratios))
balance_sheet = pd.concat(balance_sheets)
equity, debt, goodwill = (fiscal_years(balance_sheet.xs(item, level=1)).reindex(index=roic.index, columns=roic.columns) for item in ["Total Equity", "Total Debt", "Goodwill"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

# invested capital is equity plus debt, averaged over the fiscal year; years where it is zero or below are left out
capital = (equity + debt + (equity + debt).shift(1, axis=1)) / 2
roic = roic.where(capital > 0)

# banks, insurers, real estate companies and utilities are left out
outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = lambda year: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                        and t in roic.index and pd.notna(roic.at[t, year])]

# every year from 2000 to 2014 the members are ranked into fifths on that year's ROIC, 5 the highest
fifths = {year: pd.qcut(roic.loc[counted(year), year].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int) for year in range(2000, 2015)}

# operating profit after tax is ROIC times invested capital
nopat = roic * capital
average_goodwill = (goodwill.fillna(0) + goodwill.fillna(0).shift(1, axis=1)) / 2

# each company's profit and capital in the tenth year over the year of the ranking, and goodwill as a share of its capital
rows = []
for year, f in fifths.items():
    for q in (5, 3):
        names = [t for t in f[f == q].index if pd.notna(roic.at[t, year + 10])]
        rows.append({"fifth": q, "Operating profit after tax": (nopat.loc[names, year + 10] / nopat.loc[names, year]).median(),
                     "Invested capital": (capital.loc[names, year + 10] / capital.loc[names, year]).median(),
                     "Goodwill share at the start": (average_goodwill.loc[names, year] / capital.loc[names, year]).median(),
                     "Goodwill share ten years later": (average_goodwill.loc[names, year + 10] / capital.loc[names, year + 10]).median()})
growth = pd.DataFrame(rows).groupby("fifth").mean()
```
{% endcapture %}
{% include ft-chart.html id="rop-growth" src="/assets/data/article-charts.json" label="Median growth of operating profit after tax and of invested capital over the ten years after each ranking, highest and middle ROIC fifth of S&P 500 members outside finance, rankings 2000 to 2014" code=code_growth mcp="What were the operating income, total equity, total debt and goodwill of Colgate-Palmolive, Hershey, Exxon Mobil, Sherwin-Williams and 3M in every fiscal year from 2005 to 2015?" %}

**The leaders' profit grew by about half in ten years, as the middle fifth's did, but their capital more than doubled, much faster than the middle fifth's.** So the return fell because the capital grew faster than the profit. A company that earns a high return has every reason to invest more, and on average the new money earned less than the old business had.

Part of the new capital came from acquisitions. Goodwill, the part of a purchase price paid above the value of what was bought, grew from about a tenth of the leaders' capital to more than a fifth. A company that buys a rival at a full price takes on its profit and also the price paid for it, so the return on the combined capital comes out lower even when the business does as well as before.

## Where It Misleads: The Starting Year Decides a Lot

The third that lasted is an average over the 15 starting years from 2000 to 2014, and those years differ far more than the average suggests:

{% capture code_start %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, the second share class of companies listed twice, and two financial companies without a profile
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE",
            "GOOG", "FOX", "NWS", "DISCK", "ETFC", "LM"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(2000, 2025)}
tickers = sorted(set().union(*members.values()))

# the return on invested capital of every fiscal year, the balance sheets and the sector of every company
ratios, balance_sheets, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ratios.append(toolkit.ratios.get_return_on_invested_capital())
    balance_sheets.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
roic = fiscal_years(pd.concat(ratios))
balance_sheet = pd.concat(balance_sheets)
equity, debt, goodwill = (fiscal_years(balance_sheet.xs(item, level=1)).reindex(index=roic.index, columns=roic.columns) for item in ["Total Equity", "Total Debt", "Goodwill"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

# invested capital is equity plus debt, averaged over the fiscal year; years where it is zero or below are left out
capital = (equity + debt + (equity + debt).shift(1, axis=1)) / 2
roic = roic.where(capital > 0)

# banks, insurers, real estate companies and utilities are left out
outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = lambda year: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                        and t in roic.index and pd.notna(roic.at[t, year])]

# every year from 2000 to 2014 the members are ranked into fifths on that year's ROIC, 5 the highest
fifths = {year: pd.qcut(roic.loc[counted(year), year].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int) for year in range(2000, 2015)}

# the gap between the highest and the middle fifth ten years after each ranking, as a share of the gap in the year of the ranking
lead_left = {}
for year, f in fifths.items():
    top, middle = f[f == 5].index, f[f == 3].index
    gap = lambda y: roic.loc[top, y].median() - roic.loc[middle, y].median()
    lead_left[year] = gap(year + 10) / gap(year)
lead_left = pd.Series(lead_left)
```
{% endcapture %}
{% include ft-chart.html id="rop-start" src="/assets/data/article-charts.json" label="Gap in median ROIC between the highest and the middle fifth of S&P 500 members ten years after each ranking, as a share of the gap in the year of the ranking, rankings 2000 to 2014" code=code_start mcp="What was the return on invested capital of Exxon Mobil, ConocoPhillips, EOG Resources, Nucor and Freeport-McMoRan in every fiscal year from 2005 to 2015?" %}

**The leaders of 2004 and 2005 kept nothing of their lead after ten years, while those of 2013 kept more than half.** In 2005 a fifth of the leaders were energy companies, on top while oil prices climbed before the financial crisis, and after oil more than halved from the middle of 2014 several of them earned less than nothing on their capital. That explains only part of it, because the leaders of 2004 had few energy companies among them and ended level with the middle fifth anyway. The starting years also overlap in time, so the 15 bars are not 15 separate tests.

The accounting moves the answer too. Without goodwill in the capital, the leaders keep almost half of their lead instead of a little over a third, so acquisitions explain part of the fade. Leases have a similar effect, but that one is an accounting change: US rules put the rent of shops and offices on the balance sheet from 2019, so a return compared from before 2019 to after it needs the leases taken out first.

The data has a gap of its own: in 2000 about two in five of the companies have no usable ROIC, many of them companies that disappeared later. Where the data is most complete, from 2010, the leaders keep a little under half of their lead, so the fade is no faster there.

## What This Means for a Valuation Fade Assumption

The textbook view that a high return on capital fades holds in the data, though the data shows the fade and not what caused it. What the accounts add is how fast: the leaders gave up about half of their lead in seven to eight years, and after ten they still earned clearly more than the typical company. A valuation that lets a high return fall to the average within five years assumes a faster fade than the typical leader had, and one that keeps it where it is for ten years assumes none at all.

Next to that, the reason for the fade matters as much as the speed. For these companies the profit kept growing and the return fell because the capital grew faster, a good part of it through acquisitions. My reading is that a forecast of a leader's return is mostly a forecast of what it will do with its cash: pay it out, invest it at the old rate or buy growth at a full price. The two signs to watch are capital growing faster than profit and a rising share of goodwill. None of this says that the shares of high-ROIC companies earn more, because a share price can already hold a lasting return, which is what the tests of [gross profitability](/articles/gross-profitability-premium) and [the quality factor](/articles/quality-factor-returns) look at.

[^ff]: [Fama, E. F., and French, K. R. (2000). Forecasting Profitability and Earnings. Journal of Business, 73(2), 161-175](https://doi.org/10.2139/ssrn.40660){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at the end of every year from 2000 to 2024, with the companies that left the index later, and their annual financial statements and company profiles from FinancialModelingPrep. Rankings on fiscal years 2000 to 2014, each followed for ten fiscal years to 2024, data to 31 December 2025.

**How the series is built:** ROIC is operating income taxed at the effective tax rate (income tax expense over income before tax, between 0 and 1, and 0 in a year with a pre-tax loss) over the average of equity plus debt at the start and the end of the fiscal year. A fiscal year is labelled with the calendar year that holds most of it. Every year the members with a ROIC are ranked into five equal groups, each group keeps its companies for ten years, and a line is the median of the group in each year after the ranking, averaged over the 15 rankings. The place ten years later is set against the ROIC of the index members of that year. The growth of profit and of capital is the median of each company's tenth-year level over its level in the year of the ranking, for companies with accounts in both years.

**What I did to it:** banks, insurers, health insurers, real estate companies and utilities are left out, because their capital is set by regulators or is part of the business. Years in which equity plus debt is zero or below, mostly after large buybacks, are left out, since a return on no capital means nothing. Tickers that FinancialModelingPrep gives to a later company with the same ticker are left out, and so is the second share class of companies listed twice. The rankings stop in 2014 because the data held no fiscal 2025 accounts for about one company in seven, mostly those whose fiscal year ends in the first months of 2026. The checks: ranked on the three-year average ROIC 35% of the lead is left after ten years, ranked within sectors 40%, without energy companies 40%, without goodwill 45%, without lease liabilities 46%, rankings from 2005 37% and rankings from 2010 47%, against 37% in the main result. Without energy companies the leaders of 2005 keep 12% of their lead and those of 2004 none.

**Limits:** in 2000 about 43% of the members outside finance have no usable ROIC in the data, in 2005 about 32% and in 2010 about 16%, and the companies whose accounts end drop out of their group, so the groups lean towards the companies that survived. No ROIC ten years later covers ended accounts in about six cases out of seven, and otherwise a gap in the data (Johnson & Johnson in fiscal 2014 and 2015, where equity is missing) or equity plus debt at zero or below. The measure uses book capital, which leaves out what was spent on research and brands, so companies that invest mostly through their income statement show a higher ROIC than the economics would give them. The S&P 500 holds large companies only, and the sectors come from the company profiles at the end of the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which calculates the [return on invested capital](/projects/financetoolkit/docs/ratios/return-on-invested-capital-roic) from the statements. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Eugene Fama and Kenneth French, [Forecasting Profitability and Earnings](https://doi.org/10.2139/ssrn.40660){:target="_blank"} (Journal of Business, 2000). My own tests of the neighbouring ideas: [profit margins and mean reversion](/articles/profit-margins-mean-reversion), [gross profitability](/articles/gross-profitability-premium), [the quality factor](/articles/quality-factor-returns) and [goodwill impairments](/articles/goodwill-impairments).

{% include ft-charts-script.html %}
