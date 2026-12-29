---
title: "Corporate Leverage Tested: Debt Barely Followed Interest Rates"
seo_title: "Corporate Leverage History: S&P 500 Debt to Assets, 1990-2025"
date: 2036-08-05 15:00:00 +0200
last_modified_at: 2036-08-05
permalink: /articles/corporate-leverage-history
excerpt: "The typical S&P 500 company outside finance owed about 19% of its assets before the 2008 crisis and 31% at the peak in 2017. Year by year its debt barely followed bond yields, and the rate rises of 2022 didn't bring it down."
description: "Corporate leverage of S&P 500 companies from 1990 to 2025: debt to assets across rate cycles, the rise after the 2008 crisis, and why higher rates didn't cut it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "When money is cheap, companies borrow more, and when it gets expensive they should pay some of it back. The balance sheets of S&P 500 companies from 1990 to 2025 show a far looser link than that."
key_points:
  - "The typical S&P 500 company outside finance owed about 19% of its assets from 2004 to 2007, 31% at the peak in 2017 and about 28% from 2021 to 2025, with leases left out."
  - "Year by year the debt share didn't follow corporate bond yields: it fell back from 2017 while yields went to their lows, and stayed put after the rate rises of 2022, when debt and assets grew at the same pace."
  - "A company's own past said more than the rate: the most indebted fifth of 2000 owed about 44% of its assets that year and still about 41% in 2025."
cover:
  image: /assets/images/articles/corporate-leverage-history/cover.jpg
  alt: "Black and white photograph of a shirtless steelworker sitting on a riveted girder high on the Empire State Building, with the Chrysler Building and the Manhattan skyline behind him."
  credit: "Empire State Building, Lewis Hine, 1930 to 1931, The Metropolitan Museum of Art, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Empire_State_Building_MET_DP106404.jpg"
  position: "50% 45%"
  creator: "Lewis Hine"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the years before the 2008 financial crisis the typical S&P 500 company outside finance, real estate and utilities owed about 19% of its assets in debt. In 2017 it owed 31%, while the yield on corporate bonds rated Baa, the lowest rung of investment grade, had fallen from about 6.5% to about 4%.

Did companies borrow more because money was cheap, and did they pay it back when it got expensive again? Only loosely. The rise came in the years after the crisis, when rates were low, but year by year the debt share didn't follow bond yields. It eased from 2017 while yields fell to their lowest, and when yields went back to about 6% after the rate rises of 2022, companies kept their debt. I use the members of the S&P 500 at the end of every year from 1990 to 2025 and their own balance sheets. The test is about how much companies borrow, not about how hard the debt is to carry, which the [interest coverage test](/articles/interest-coverage-and-rates) covers.

## Companies Owed More After the Financial Crisis

Franco Modigliani and Merton Miller showed in 1958 that, without taxes and costs of going bankrupt, it doesn't matter for a company's value how it is financed.[^mm] Because those taxes and costs do exist, the textbook view is a trade-off: interest is paid before tax, which makes debt attractive, and too much of it raises the risk of financial distress. A company would then aim for a level of debt where the two balance. Stewart Myers later proposed the pecking order: companies use their own cash first, borrow next and issue shares last, so their debt follows how much money they need instead of a target.

The measure here is debt as a share of total assets, so how much of everything a company owns is paid for by lenders. It leaves out lease liabilities, for a reason explained further down, and the typical company is the median, the one in the middle when all are lined up. It fell in the years before the crisis, then climbed for a decade and eased after 2017:

{% capture code_level %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, FixedIncome, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, and the second share class of companies listed twice
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE", "GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1990, 2026)}
tickers = sorted(set().union(*members.values()))

# the debt to assets ratio and the balance sheet of every fiscal year, and the sector of every company
ratios, balance_sheets, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ratios.append(toolkit.ratios.get_debt_to_assets_ratio())
    balance_sheets.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
ratio = fiscal_years(pd.concat(ratios))
balance_sheet = pd.concat(balance_sheets)
debt, leases, assets = (fiscal_years(balance_sheet.xs(item, level=1)).reindex(ratio.index) for item in ["Total Debt", "Capital Lease Obligations", "Total Assets"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

# debt without lease liabilities over total assets
debt = debt - leases.reindex_like(debt).fillna(0)
debt_to_assets = debt / assets

# banks, insurers, real estate companies and utilities are left out
outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = {year: [t for t in names if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                  and t in ratio.index and pd.notna(ratio.at[t, year])] for year, names in members.items()}
same_companies = [t for t in counted[2000] if debt_to_assets.loc[t, 2000:2025].notna().all()]

leverage = pd.DataFrame({
    "Typical company (median)": {year: debt_to_assets.loc[names, year].median() for year, names in counted.items()},
    "All companies together": {year: debt.loc[names, year].sum() / assets.loc[names, year].sum() for year, names in counted.items()},
    "The members of 2000": {year: debt_to_assets.loc[same_companies, year].median() for year in range(2000, 2026)},
})

# Moody's Baa corporate bond yield in December of every year
fixed_income = FixedIncome(start_date="1990-01-01", end_date="2025-12-31")

baa = fixed_income.get_moodys_corporate_bond_yields(period="monthly")["Baa"]
baa.index = baa.index.astype(str)
baa_december = pd.Series({int(month[:4]): value for month, value in baa.items() if month.endswith("-12")})
```
{% endcapture %}
{% include ft-chart.html id="clv-level" src="/assets/data/article-charts.json" label="Median and total debt without leases over total assets of S&P 500 members outside finance, real estate and utilities, fiscal years 1990 to 2025, with the Moody's Baa corporate bond yield" code=code_level mcp="What was the debt to assets ratio of McDonald's, Home Depot, 3M, Coca-Cola and Johnson and Johnson in every fiscal year from 2000 to 2025, and the Moody's Baa corporate bond yield in December of every year?" %}

**The typical company owed about 19% of its assets from 2004 to 2007, 31% at the peak in 2017 and about 28% from 2021 to 2025.** In the 1990s it was in between, at about 23%. The fall before the crisis came after the dot-com bust of 2000 to 2002: companies kept borrowing, but their business grew faster than their debt. The later rise came partly in a steady climb from 2011 and partly in one large step in 2015.

The 153 members of 2000 that have accounts in every year to 2025 went the same way, from about a fifth of their assets in the mid-2000s to about a third from 2017, which is the second tab, so the rise doesn't come from a change in who is in the index. All companies added together, where the largest weigh the most, went the same way from a higher level: from about 26% of their assets in the years before the crisis to 32% in 2017.

## Debt Didn't Follow Bond Yields Year by Year

If cheap money is what makes companies borrow, the debt share should rise in the years bond yields fall and drop in the years they rise. To check that, I took the change of every company's debt share from one year to the next and compared the median change with the change in the Baa yield over the same year. Each point is a year:

{% capture code_rates %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, FixedIncome, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, and the second share class of companies listed twice
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE", "GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1990, 2026)}
tickers = sorted(set().union(*members.values()))

ratios, balance_sheets, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ratios.append(toolkit.ratios.get_debt_to_assets_ratio())
    balance_sheets.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
ratio = fiscal_years(pd.concat(ratios))
balance_sheet = pd.concat(balance_sheets)
debt, leases, assets = (fiscal_years(balance_sheet.xs(item, level=1)).reindex(ratio.index) for item in ["Total Debt", "Capital Lease Obligations", "Total Assets"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
debt_to_assets = (debt - leases.reindex_like(debt).fillna(0)) / assets

outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = {year: [t for t in names if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                  and t in ratio.index and pd.notna(ratio.at[t, year])] for year, names in members.items()}

# the median change of each member's debt over assets from one fiscal year to the next
change = {}
for year in range(1991, 2026):
    names = [t for t in counted[year] if pd.notna(debt_to_assets.at[t, year - 1]) and pd.notna(debt_to_assets.at[t, year])]
    change[year] = (debt_to_assets.loc[names, year] - debt_to_assets.loc[names, year - 1]).median()

# the change in the Moody's Baa yield from December to December
fixed_income = FixedIncome(start_date="1990-01-01", end_date="2025-12-31")

baa = fixed_income.get_moodys_corporate_bond_yields(period="monthly")["Baa"]
baa.index = baa.index.astype(str)
baa_december = pd.Series({int(month[:4]): value for month, value in baa.items() if month.endswith("-12")})

years = pd.DataFrame({"Change in the Baa yield": baa_december.diff(), "Change in debt over assets": pd.Series(change)}).loc[1991:2025]
correlation = years.corr().iloc[0, 1]
```
{% endcapture %}
{% include ft-chart.html id="clv-rates" src="/assets/data/article-charts.json" label="Median yearly change in debt over assets of S&P 500 members against the change in the Moody's Baa corporate bond yield, 1991 to 2025" code=code_rates mcp="What was the Moody's Baa corporate bond yield in December of every year from 1990 to 2025, and the debt to assets ratio of McDonald's, 3M and Coca-Cola in the same years?" %}

**In the 20 years the Baa yield fell, the typical debt share didn't rise: on average it went down by a fraction of a percentage point.** In the 15 years the yield rose it hardly changed. If anything the points lean the other way, with more debt in years of rising yields, but that tilt is weak enough to be chance, also when the change in yields of the year before is used.

The two largest rises show why. In 2008, the year of the financial crisis, the Baa yield jumped by almost 2 percentage points and the typical debt share rose by almost a percentage point with it. In 2015 yields were rising too, and the typical share went up by 2 percentage points, the largest step in the data. That was the year companies such as McDonald's and 3M borrowed billions of dollars while they bought back billions of their own shares, which I tested in the article on [buybacks and the share count](/articles/buyback-yield-history). My reading is that borrowing followed what companies wanted to do with the money more than what it cost that year, although the data shows the timing and not the reason.

## Debt Outgrew the Companies After the Crisis

Over longer stretches the picture is a little clearer, though not for every period of falling rates. A debt share rises when debt grows faster than assets, so splitting each period into those two parts shows where the change came from. I followed the members at the start of each period, also after they left the index:

{% capture code_periods %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, and the second share class of companies listed twice
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE", "GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1990, 2026)}
tickers = sorted(set().union(*members.values()))

ratios, balance_sheets, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ratios.append(toolkit.ratios.get_debt_to_assets_ratio())
    balance_sheets.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
ratio = fiscal_years(pd.concat(ratios))
balance_sheet = pd.concat(balance_sheets)
debt, leases, assets = (fiscal_years(balance_sheet.xs(item, level=1)).reindex(ratio.index) for item in ["Total Debt", "Capital Lease Obligations", "Total Assets"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
debt = debt - leases.reindex_like(debt).fillna(0)

outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = {year: [t for t in names if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                  and t in ratio.index and pd.notna(ratio.at[t, year])] for year, names in members.items()}

# the median yearly growth of debt and of assets of the members at the start of each period
growth = {}
for start, end in [(2000, 2007), (2007, 2012), (2012, 2021), (2021, 2025)]:
    names = [t for t in counted[start] if all(pd.notna(debt.at[t, y]) and pd.notna(assets.at[t, y]) for y in (start, end)) and debt.at[t, start] > 0]
    growth[f"{start} to {end}"] = {
        "Debt": ((debt.loc[names, end] / debt.loc[names, start]) ** (1 / (end - start)) - 1).median(),
        "Assets": ((assets.loc[names, end] / assets.loc[names, start]) ** (1 / (end - start)) - 1).median(),
    }
growth = pd.DataFrame(growth).T
```
{% endcapture %}
{% include ft-chart.html id="clv-periods" src="/assets/data/article-charts.json" label="Median yearly growth of debt and of total assets of S&P 500 members over 2000 to 2007, 2007 to 2012, 2012 to 2021 and 2021 to 2025" code=code_periods mcp="By how much did the total debt and the total assets of McDonald's, Home Depot, 3M, Coca-Cola and Johnson and Johnson grow per year from fiscal 2012 to 2021, and from 2021 to 2025?" %}

**From 2012 to 2021 the typical company's debt grew by about 8% a year and its assets by about 5%.** From 2007 to 2012 debt also grew faster than assets. Those were the years the Federal Reserve kept its policy rate close to zero for most of the time, which fits the textbook view. But from 2000 to 2007 yields fell too, from about 8% to under 7%, and there assets grew faster than debt, so the debt share fell.

After 2021 the two grew at about the same pace, between 3% and 4% a year, while the Fed raised its rate from near zero in March 2022 to above 5% by the summer of 2023. The debt share had stopped rising years before that, and the higher rates didn't make companies pay back what they had borrowed in the cheap years. Part of the reason is that much of that debt was fixed for years at the old, low rates, so the higher yields reached a company only when a bond came due.

## A Company's Own Past Said More Than the Rate

Rates changed the level for all companies a little. What a company borrowed depended far more on the company itself. To see that, I split the members of 2000 into five equal groups, from the least to the most indebted, and followed each group for 25 years:

{% capture code_persist %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, and the second share class of companies listed twice
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE", "GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1990, 2026)}
tickers = sorted(set().union(*members.values()))

ratios, balance_sheets, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ratios.append(toolkit.ratios.get_debt_to_assets_ratio())
    balance_sheets.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
ratio = fiscal_years(pd.concat(ratios))
balance_sheet = pd.concat(balance_sheets)
debt, leases, assets = (fiscal_years(balance_sheet.xs(item, level=1)).reindex(ratio.index) for item in ["Total Debt", "Capital Lease Obligations", "Total Assets"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
debt_to_assets = (debt - leases.reindex_like(debt).fillna(0)) / assets

outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = {year: [t for t in names if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                  and t in ratio.index and pd.notna(ratio.at[t, year])] for year, names in members.items()}

# five equal groups on the debt over assets of fiscal 2000, each company kept in its group as long as it has accounts
start = debt_to_assets.loc[counted[2000], 2000]
fifth = pd.qcut(start.rank(method="first"), 5, labels=False)
groups = {"Least indebted fifth of 2000": 0, "Middle fifth": 2, "Most indebted fifth": 4}
persistence = pd.DataFrame({name: debt_to_assets.loc[fifth[fifth == group].index, 2000:2025].median() for name, group in groups.items()})
```
{% endcapture %}
{% include ft-chart.html id="clv-persist" src="/assets/data/article-charts.json" label="Median debt without leases over total assets of the least, middle and most indebted fifth of the S&P 500 members of fiscal 2000, followed to 2025" code=code_persist mcp="What was the debt to assets ratio of Microsoft, Apple, Ford, Kroger and Altria in every fiscal year from 2000 to 2025?" %}

**The most indebted fifth of 2000 owed about 44% of its assets that year and still about 41% in 2025.** It stayed the most indebted group in every year, through the crisis, the years of cheap money and the rate rises. The least indebted fifth started with almost no debt and ended at about 22%, and the middle fifth went from about 26% to 33%.

So the groups came closer together, but the order lasted. A company with a lot of debt in one year usually still had a lot ten years later. The trade-off view expects something like this when companies keep a target that fits their business, and the pecking order when they borrow only as far as their own cash falls short. The data can't tell those two apart, but it shows that the company's own history is the better guide to its debt. Which businesses carry the most debt, and what it does to the risk of their shares, is the subject of the [Modigliani-Miller test](/articles/modigliani-miller-theorem-test).

## Leases Make the Debt Look Higher, and Cash Moves the Baseline

The debt share has two traps, and both change how the rise reads. The first is accounting. From fiscal 2019 the US lease standard put operating leases on the balance sheet, such as the rent a retailer pays for its shops, and the data counts them as debt. With them the typical company's debt share jumped in a single year, while nothing had changed in what companies borrowed:

{% capture code_leases %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# tickers whose statements now belong to a later company with the same ticker, and the second share class of companies listed twice
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE", "GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_UNTIL = {"AAL": 1996, "ATI": 1999, "CE": 2003}

members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1990, 2026)}
tickers = sorted(set().union(*members.values()))

ratios, balance_sheets, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ratios.append(toolkit.ratios.get_debt_to_assets_ratio())
    balance_sheets.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
ratio = fiscal_years(pd.concat(ratios))
balance_sheet = pd.concat(balance_sheets)
debt, leases, cash, assets = (fiscal_years(balance_sheet.xs(item, level=1)).reindex(ratio.index)
                              for item in ["Total Debt", "Capital Lease Obligations", "Cash and Short Term Investments", "Total Assets"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
without_leases = debt - leases.reindex_like(debt).fillna(0)

outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = {year: [t for t in names if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                  and t in ratio.index and pd.notna(ratio.at[t, year])] for year, names in members.items()}

# the debt to assets ratio with leases, without them, and without them net of cash and short-term investments
traps = pd.DataFrame({
    "With leases": {year: ratio.loc[names, year].median() for year, names in counted.items()},
    "Without leases": {year: (without_leases / assets).loc[names, year].median() for year, names in counted.items()},
    "Debt minus cash": {year: ((without_leases - cash) / assets).loc[names, year].median() for year, names in counted.items()},
})
```
{% endcapture %}
{% include ft-chart.html id="clv-leases" src="/assets/data/article-charts.json" label="Median debt over total assets of S&P 500 members with and without lease liabilities, fiscal years 2010 to 2025, and without leases gross and net of cash, 1990 to 2025" code=code_leases mcp="What were the total debt, capital lease obligations, cash and short-term investments and total assets of Home Depot, McDonald's, Walmart, Target and Coca-Cola in every fiscal year from 2015 to 2025?" %}

**With leases the typical debt share went from 30% in 2018 to 33% in 2019, and without them it fell slightly, to 29%.** A screen that compares debt ratios across the change, or a chart of debt to assets from a database that counts leases, shows a rise in borrowing that is only a new accounting rule. That is why every number in this article leaves them out.

The second trap is cash. Companies built up far more cash after the dot-com bust, about a tenth of their assets against under 3% in the 1990s, as the [corporate cash holdings test](/articles/corporate-cash-holdings) shows. Take that cash off the debt, which is the second tab, and the mid-2000s low looks even lower: about 10% of assets net of cash, against about 20% in the 1990s and again from 2021 to 2025. So against the 1990s the net debt of the typical company didn't rise at all, while against the years before the crisis it doubled. The rise after the crisis came on top of the cash, and which baseline is used decides whether companies look more indebted.

Two smaller points are worth keeping in mind. Until 2004 at most two thirds of the members have accounts in the data, and in 1990 fewer than half, so the 1990s rest on fewer companies. The 153 companies with accounts in every year from 2000 show the same rise, which suggests the gaps don't create it. And the S&P 500 holds only the largest companies, which find lenders most easily.

## What This Means for a Leverage Assumption

The textbook view that cheaper debt makes companies borrow more fits the years after the 2008 crisis, when the typical company's debt share went from about a fifth of its assets to 31% in 2017 with rates close to their lows. It doesn't fit every period: before the crisis yields fell and the debt share fell with them, and from 2017 it eased while yields went lower still. Four years of higher rates from 2022 left the debt share where it was, so a model that moves leverage with every change in rates goes against what companies did. Higher rates still reach borrowers through their interest bills, which rise as old bonds are refinanced, and that shows up in the interest coverage of a company rather than in its debt share.

For a single company the best starting point is its own history and that of peers in the same business, since the most indebted companies of 2000 were still the most indebted 25 years later. Next to that, compare debt ratios without leases from fiscal 2019, and look at the cash beside the debt and name the baseline, because net of cash the typical company owed as much as in the 1990s and twice as much as before the crisis. What would change this reading is a long period of high rates in which companies do pay debt down, which is the series to watch next to the yield on corporate bonds.

[^mm]: [Modigliani, F., and Miller, M. H. (1958). The Cost of Capital, Corporation Finance and the Theory of Investment. American Economic Review, 48(3), 261-297](https://www.aeaweb.org/aer/top20/48.3.261-297.pdf){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at the end of every year from 1990 to 2025, with the companies that left the index later, and their annual financial statements and company profiles from FinancialModelingPrep. Moody's seasoned Baa corporate bond yield, monthly, from the Federal Reserve Bank of St. Louis (FRED). Fiscal years 1990 to 2025, data to 31 December 2025.

**How the series is built:** debt is total debt, short and long term, minus the capital lease obligations line, over total assets at the end of the fiscal year. A fiscal year is labelled with the calendar year that holds most of it. The typical company is the median of the members of each year with accounts; all companies together is their debt added up over their assets added up. The yearly change is the median of each company's change, over the members with accounts in both years. Period growth is the compounded yearly growth of debt and of assets of each company that was a member at the start, had debt then and has accounts at the end, and the median of those. The fifths are formed on fiscal 2000 and each company stays in its group as long as it has accounts.

**What I did to it:** banks, insurers, health insurers, real estate companies and utilities are left out, because debt is part of their business or set by a regulator. Tickers that FinancialModelingPrep gives to a later company, such as GAP, whose statements belong to The Gap rather than the Great Atlantic & Pacific Tea Company that was a member until 1999, are left out, and so is the second share class of companies listed twice. The Baa yield is taken in December of every year. The correlation between the yearly changes is 0.30 over 1991 to 2025, with a p-value of 0.08, so it can't be told apart from chance; with the change in yields of the year before it is 0.09.

**Limits:** until 2004 at most two thirds of the members have accounts in the data, and in 1990 fewer than half. Fiscal 2025 counts 313 companies, because those whose fiscal year 2025 ends in 2026 have no 2025 figure yet in the data. The measure is book debt over book assets: it says nothing about when the debt is due, at which rate, or how its market value moved. The S&P 500 holds large companies only, and the sectors come from the company profiles at the end of the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which calculates the [debt to assets ratio](/projects/financetoolkit/docs/ratios) from the statements and retrieves the Moody's yields. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Franco Modigliani and Merton Miller, [The Cost of Capital, Corporation Finance and the Theory of Investment](https://www.aeaweb.org/aer/top20/48.3.261-297.pdf){:target="_blank"} (American Economic Review, 1958). My own tests of the neighbouring ideas: [the Modigliani-Miller theorem](/articles/modigliani-miller-theorem-test), [interest coverage and rates](/articles/interest-coverage-and-rates), [the cost of capital](/articles/cost-of-capital-history) and [corporate cash holdings](/articles/corporate-cash-holdings).

{% include ft-charts-script.html %}
