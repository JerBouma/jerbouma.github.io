---
title: "ROE Mean Reversion Tested: Leaders Faded, the Spread Didn't"
seo_title: "Does ROE Mean Revert? S&P 500 Companies, 2000-2024"
date: 2036-09-16 15:00:00 +0200
last_modified_at: 2036-09-16
permalink: /articles/roe-mean-reversion
excerpt: "S&P 500 companies with the highest return on equity earned about 36% in the year they were ranked and about 26% ten years later. Their lead faded slowly, but the companies did not end up closer together, because new leaders kept taking the places of the old ones."
description: "Does return on equity mean revert? S&P 500 companies ranked on ROE from 2000 to 2014 and followed for ten years: how fast high and low ROE faded, and why the spread did not."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "In 1933 a statistician thought he had proved that companies drift towards mediocrity, and a reviewer showed it was an illusion of the method. The accounts of S&P 500 companies show what is real in it for return on equity."
key_points:
  - "The fifth of S&P 500 companies outside finance with the highest return on equity earned about 36% in the year they were ranked and about 26% ten years later, while the middle fifth stayed at about 17%. Less than half of their lead was left."
  - "A low return recovered faster than a high one faded: in the first year the lowest fifth closed more than a quarter of its gap to the typical company, while the leaders lost about a tenth of their lead."
  - "The companies did not end up closer together. Old leaders slipped back and new ones took their places, and the gap between the company a quarter from the top and the one a quarter from the bottom widened from about 15 to about 24 percentage points."
cover:
  image: /assets/images/articles/roe-mean-reversion/cover.jpg
  alt: "Etching of a bookkeeper with a moustache bent over a large open ledger on a slanted desk, writing with a pen under a hanging lamp, with an inkwell and a quill beside him."
  credit: "Bookkeeper bent over his work, attributed to Léon Abry, 1881, Rijksmuseum, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Boekhouder_over_zijn_werk_gebogen,_RP-P-1909-1480.jpg"
  position: "50% 45%"
  creator: "Léon Abry"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

Return on equity, or ROE, is what a company earns in a year on the money its shareholders have in it. The typical company in the fifth of the S&P 500 outside finance with the highest ROE earned about 36% in the year it was ranked. Ten years later the same companies still earned about 26%, while the companies in the middle of the ranking stayed at about 17%.

Does a high return on equity fade? For these companies it did, but slowly. After ten years less than half of the leaders' lead over the typical company was left, and the companies at the bottom caught up faster than the leaders fell back. Even so, the companies didn't end up closer together, because new leaders took the places of the old ones. That matters for valuation, since the price of a share against its book value rests on how long its return on equity stays above what investors ask for. I rank the members of the S&P 500 on their return on equity in every year from 2000 to 2014 and follow each group through its accounts for ten years, to 2024. The test looks at the profitability of the companies only and says nothing about the returns on their shares.

## High Returns Faded Slowly, Low Ones Recovered Fast

Economists expect a high return to draw in competitors, and a low one to push a company to cut costs, sell what loses money or be taken over, so both should drift back towards normal. Eugene Fama and Kenneth French found exactly that in the accounts of US companies, and they found it faster for companies below the average and for those furthest from it.[^ff]

Every year I split the companies into five equal groups, from the highest ROE to the lowest, and follow how far each group stays above or below the typical company. The leaders wore down their lead year by year, while the laggards made up much of their gap within two years:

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

# the return on equity and on assets of every fiscal year, the balance sheets and the sector of every company
returns_on_equity, returns_on_assets, balance_sheets, profiles = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None)
    returns_on_equity.append(toolkit.ratios.get_return_on_equity())
    returns_on_assets.append(toolkit.ratios.get_return_on_assets())
    balance_sheets.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
roe = fiscal_years(pd.concat(returns_on_equity))
roa = fiscal_years(pd.concat(returns_on_assets)).reindex(index=roe.index, columns=roe.columns)
balance_sheet = pd.concat(balance_sheets)
equity, assets = (fiscal_years(balance_sheet.xs(item, level=1)).reindex(index=roe.index, columns=roe.columns) for item in ["Total Shareholder Equity", "Total Assets"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

# a return on equity counts only when the equity is above zero at the start and the end of the fiscal year
roe = roe.where((equity > 0) & (equity.shift(1, axis=1) > 0))
roa = roa.where(assets > 0)

# banks, insurers, real estate companies and utilities are left out
outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = lambda year, table=roe: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                                   and t in table.index and pd.notna(table.at[t, year])]
median = lambda table, year: table.loc[counted(year, table), year].median()

# every year the members are ranked into fifths on that year's return on equity, 5 the highest
fifths = {year: pd.qcut(roe.loc[counted(year), year].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int) for year in range(2000, 2025)}

# the median of each fifth minus the median of all members in the ten years after each ranking from 2000 to 2014, averaged over the 15 rankings
gaps = pd.DataFrame({(year, q): [roe.loc[fifths[year][fifths[year] == q].index, year + k].median() - median(roe, year + k) for k in range(11)]
                     for year in range(2000, 2015) for q in (1, 3, 5)}).T.groupby(level=1).mean()

# the gap that is left, as a share of the gap in the year of the ranking
gap_left = gaps.div(gaps[0], axis=0).loc[[5, 1]].rename(index={5: "Highest fifth", 1: "Lowest fifth"})

# the median return on equity of the highest, middle and lowest fifth
levels = pd.DataFrame({(year, q): [roe.loc[fifths[year][fifths[year] == q].index, year + k].median() for k in range(11)]
                       for year in range(2000, 2015) for q in (1, 3, 5)}).T.groupby(level=1).mean().rename(index={5: "Highest fifth", 3: "Middle fifth", 1: "Lowest fifth"})
```
{% endcapture %}
{% include ft-chart.html id="rmr-fade" src="/assets/data/article-charts.json" label="Gap between the median return on equity of the highest and lowest fifth of S&P 500 members outside finance and that of all members, as a share of the gap in the year of the ranking, rankings 2000 to 2014" code=code_fade mcp="What was the return on equity of AutoZone, Colgate-Palmolive, Apple, Exxon Mobil and Boeing in every fiscal year from 2000 to 2025?" %}

**In the first year the lowest fifth closed more than a quarter of its gap, while the leaders lost only about a tenth of their lead.** A company far below the rest has the strongest reasons to change. At the top the fade was slow: half of the leaders' lead was gone only after seven to eight years, which points to an advantage that lasted for years, and ten years on the typical leader still earned well above the middle fifth.

## A Lucky Year Explains Little of the Fade

There is an old trap in this kind of test. In 1933 Horace Secrist, an economist at Northwestern University, published The Triumph of Mediocrity in Business. He grouped firms on their results in one year, saw the best and the worst converge in the years after, and read that as a law of competition. Harold Hotelling, reviewing the book, pointed out that this follows from the method. A group picked for its extreme results includes firms that simply had a lucky or an unlucky year, and if the firms were ranked on their last year and followed backwards, they would seem to drift apart instead.[^hot]

Ranking the same companies over the same ten years once on the first year and once on the last shows the trap at work:

{% capture code_back %}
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

# the return on equity and on assets of every fiscal year, the balance sheets and the sector of every company
returns_on_equity, returns_on_assets, balance_sheets, profiles = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None)
    returns_on_equity.append(toolkit.ratios.get_return_on_equity())
    returns_on_assets.append(toolkit.ratios.get_return_on_assets())
    balance_sheets.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
roe = fiscal_years(pd.concat(returns_on_equity))
roa = fiscal_years(pd.concat(returns_on_assets)).reindex(index=roe.index, columns=roe.columns)
balance_sheet = pd.concat(balance_sheets)
equity, assets = (fiscal_years(balance_sheet.xs(item, level=1)).reindex(index=roe.index, columns=roe.columns) for item in ["Total Shareholder Equity", "Total Assets"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

# a return on equity counts only when the equity is above zero at the start and the end of the fiscal year
roe = roe.where((equity > 0) & (equity.shift(1, axis=1) > 0))
roa = roa.where(assets > 0)

# banks, insurers, real estate companies and utilities are left out
outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = lambda year, table=roe: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                                   and t in table.index and pd.notna(table.at[t, year])]
median = lambda table, year: table.loc[counted(year, table), year].median()

# every year the members are ranked into fifths on that year's return on equity, 5 the highest
fifths = {year: pd.qcut(roe.loc[counted(year), year].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int) for year in range(2000, 2025)}

# for every year from 2000 to 2014, the members with a return on equity in that year and ten years later, ranked into fifths twice: on the first year and on the last
ranked = {}
for year in range(2000, 2015):
    sample = [t for t in counted(year) if pd.notna(roe.at[t, year + 10])]
    for name, ranked_on in (("Ranked at the start", year), ("Ranked at the end", year + 10)):
        groups = pd.qcut(roe.loc[sample, ranked_on].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
        for q in (1, 5):
            # the median of the fifth minus the median of all members in each of the ten years
            ranked[(name, year, q)] = [roe.loc[groups[groups == q].index, year + k].median() - median(roe, year + k) for k in range(11)]
both_ways = pd.DataFrame(ranked).T.groupby(level=[0, 2]).mean()
```
{% endcapture %}
{% include ft-chart.html id="rmr-backward" src="/assets/data/article-charts.json" label="Median return on equity of the highest and lowest fifth of S&P 500 members outside finance minus the median of all members, ranked at the start and followed forward, or ranked at the end and followed back" code=code_back mcp="What was the return on equity of McDonald's, Gilead Sciences, Lockheed Martin, Texas Instruments and Pfizer in every fiscal year from 2005 to 2024?" %}

**Ranked on their last year, the leaders had been only about 6 percentage points ahead of the typical company ten years earlier, and ended about 28 points ahead.** Read on its own, that says high returns grow ever higher, just as the forward ranking seems to say that everything ends in the middle. A ranking on one year picks up companies whose return in that year is out of line with their usual level, and those companies move back towards it in both directions of time.

That explains little of the slow fade at the top, though. Ranked on their average over three years instead of one, the leaders kept only slightly more of their lead after ten years.

## The Spread Across Companies Grew Wider

If every company moved towards the middle, the companies would end up closer together, which is what Secrist took his tables to prove. The test for that is how far apart the companies are in each year. Here that is the return of the member a quarter from the top minus that of the member a quarter from the bottom, so the few extremes at either end don't move it:

{% capture code_spread %}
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

# the return on equity and on assets of every fiscal year, the balance sheets and the sector of every company
returns_on_equity, returns_on_assets, balance_sheets, profiles = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None)
    returns_on_equity.append(toolkit.ratios.get_return_on_equity())
    returns_on_assets.append(toolkit.ratios.get_return_on_assets())
    balance_sheets.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
roe = fiscal_years(pd.concat(returns_on_equity))
roa = fiscal_years(pd.concat(returns_on_assets)).reindex(index=roe.index, columns=roe.columns)
balance_sheet = pd.concat(balance_sheets)
equity, assets = (fiscal_years(balance_sheet.xs(item, level=1)).reindex(index=roe.index, columns=roe.columns) for item in ["Total Shareholder Equity", "Total Assets"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

# a return on equity counts only when the equity is above zero at the start and the end of the fiscal year
roe = roe.where((equity > 0) & (equity.shift(1, axis=1) > 0))
roa = roa.where(assets > 0)

# banks, insurers, real estate companies and utilities are left out
outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = lambda year, table=roe: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                                   and t in table.index and pd.notna(table.at[t, year])]
median = lambda table, year: table.loc[counted(year, table), year].median()

# every year the members are ranked into fifths on that year's return on equity, 5 the highest
fifths = {year: pd.qcut(roe.loc[counted(year), year].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int) for year in range(2000, 2025)}

# the return of the member a quarter from the top minus that of the member a quarter from the bottom, every fiscal year
spread = lambda table, year: table.loc[counted(year, table), year].quantile(0.75) - table.loc[counted(year, table), year].quantile(0.25)
spreads = pd.DataFrame({"Return on equity": [spread(roe, year) for year in range(2000, 2025)],
                        "Return on assets": [spread(roa, year) for year in range(2000, 2025)]}, index=range(2000, 2025))
```
{% endcapture %}
{% include ft-chart.html id="rmr-spread" src="/assets/data/article-charts.json" label="Return on equity and return on assets of the S&P 500 member a quarter from the top minus that of the member a quarter from the bottom, members outside finance, fiscal years 2000 to 2024" code=code_spread mcp="What were the return on equity and the return on assets of Apple, Microsoft, Procter & Gamble, Exxon Mobil, Ford and Pfizer in every fiscal year from 2000 to 2024?" %}

**That gap in return on equity averaged about 15 percentage points from 2000 to 2014 and about 24 points from 2020 to 2024.** Individual companies moved back towards the middle while others moved away from it, and only about a third of the leaders of a given year were still in the highest fifth ten years later. Mean reversion changed who led, and the field as a whole grew wider.

The same gap in return on assets, the net income over everything a company owns, widened far less. So most of the wider spread in ROE sits in the equity. My reading is that buybacks and borrowing explain it, since a company that buys back its shares or borrows more has less equity under the same profit. The data shows the gap, but it can't show the cause.

## Where It Misleads: Leverage Held Up the Lead

Return on equity can be split in two: the return on assets, and the assets a company holds for every dollar of equity, which is its leverage. A company can raise its ROE by earning more on its assets or by putting less equity under them. In the year of the ranking about four fifths of the leaders' lead came from a higher return on assets. Over the next ten years that part faded, while their leverage rose further above that of the typical company:

{% capture code_lev %}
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

# the return on equity and on assets of every fiscal year, the balance sheets and the sector of every company
returns_on_equity, returns_on_assets, balance_sheets, profiles = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None)
    returns_on_equity.append(toolkit.ratios.get_return_on_equity())
    returns_on_assets.append(toolkit.ratios.get_return_on_assets())
    balance_sheets.append(toolkit.get_balance_sheet_statement())
    profiles.append(toolkit.get_profile())
fiscal_years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1).T.groupby(level=0).last().T
roe = fiscal_years(pd.concat(returns_on_equity))
roa = fiscal_years(pd.concat(returns_on_assets)).reindex(index=roe.index, columns=roe.columns)
balance_sheet = pd.concat(balance_sheets)
equity, assets = (fiscal_years(balance_sheet.xs(item, level=1)).reindex(index=roe.index, columns=roe.columns) for item in ["Total Shareholder Equity", "Total Assets"])
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

# a return on equity counts only when the equity is above zero at the start and the end of the fiscal year
roe = roe.where((equity > 0) & (equity.shift(1, axis=1) > 0))
roa = roa.where(assets > 0)

# banks, insurers, real estate companies and utilities are left out
outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = lambda year, table=roe: [t for t in members[year] if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                                   and t in table.index and pd.notna(table.at[t, year])]
median = lambda table, year: table.loc[counted(year, table), year].median()

# every year the members are ranked into fifths on that year's return on equity, 5 the highest
fifths = {year: pd.qcut(roe.loc[counted(year), year].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int) for year in range(2000, 2025)}

# total assets over shareholders' equity, the equity multiplier of a DuPont analysis
multiplier = (assets / equity).where(equity > 0)
leverage = pd.DataFrame({
    "Highest fifth": pd.DataFrame({year: [multiplier.loc[fifths[year][fifths[year] == 5].index, year + k].median() for k in range(11)] for year in range(2000, 2015)}).mean(axis=1),
    "All members": pd.DataFrame({year: [multiplier.loc[counted(year + k), year + k].median() for k in range(11)] for year in range(2000, 2015)}).mean(axis=1)})

# the lead of the highest fifth over the median of all members, in return on equity and in return on assets, as a share of the lead in the year of the ranking
lead = lambda table: pd.DataFrame({year: [table.loc[fifths[year][fifths[year] == 5].index, year + k].median() - median(table, year + k) for k in range(11)]
                                   for year in range(2000, 2015)}).mean(axis=1)
lead_left = pd.DataFrame({"Return on equity": lead(roe) / lead(roe)[0], "Return on assets": lead(roa) / lead(roa)[0]})
```
{% endcapture %}
{% include ft-chart.html id="rmr-leverage" src="/assets/data/article-charts.json" label="Median total assets over shareholders' equity of the highest and middle fifth on return on equity, and the share of the highest fifth's lead in return on equity and in return on assets left after the ranking, S&P 500 members outside finance ranked from 2000 to 2014" code=code_lev mcp="What were the return on equity, the return on assets and the equity multiplier of AutoZone, McDonald's, Colgate-Palmolive, Yum! Brands and Boeing in every fiscal year from 2005 to 2025?" %}

**Less than a fifth of the leaders' lead in return on assets was left after ten years, against less than half of their lead in return on equity.** Ten years on, most of what was left of their lead in ROE came from leverage, and a forecast that fades ROE without asking where it comes from mixes the two.

The leaders who went furthest drop out of the test altogether. About one in ten had equity of zero or below ten years after the ranking, among them AutoZone, McDonald's and Yum! Brands after years of buybacks, and Boeing after buybacks and the losses of the 737 MAX years. A return on negative equity means nothing, so these companies leave the medians, even though they earned about twice as much on their assets as the typical member. A study of ROE loses the companies with the most debt without saying so.

The period matters too. The leaders ranked from 2008 on kept more of their lead than those ranked before the financial crisis, and so did the leaders without energy companies, whose returns followed the price of oil.

## What This Means for an ROE Fade Assumption

Mean reversion in return on equity is real, but for the leaders it is slow and incomplete. A valuation that lets a high ROE fall back to the average within a few years assumes a faster fade than these companies showed, and one that holds it flat assumes too little. In the accounts of S&P 500 companies from 2000 to 2024, half of the leaders' lead was gone after seven to eight years, while a low ROE recovered much faster.

A few checks make that assumption sharper. Rank on several years, since a single year carries its own luck. Split ROE into its return on assets and its leverage, as in a [DuPont analysis](/articles/dupont-analysis-roe): the lead in return on assets faded to less than a fifth of its size, the part from leverage lasted, and it stops at zero equity. And don't treat the median of a sector as a target every company reaches, since the gap between companies stayed wide and new leaders kept taking the places of the old ones. For the same question with the return on all capital, see [ROIC persistence](/articles/roic-persistence).

[^ff]: [Fama, E. F., and French, K. R. (2000). Forecasting Profitability and Earnings. Journal of Business, 73(2), 161-175](https://doi.org/10.1086/209638){:target="_blank"}
[^hot]: [Hotelling, H. (1933). Review of The Triumph of Mediocrity in Business, by Horace Secrist. Journal of the American Statistical Association, 28(184), 463-465](https://doi.org/10.2307/2278144){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at the end of every year from 2000 to 2024, with the companies that left the index later, and their annual financial statements and company profiles from FinancialModelingPrep. Rankings on fiscal years 2000 to 2014, each followed for ten fiscal years to 2024, data to 31 December 2025.

**How the series is built:** return on equity is the net income attributable to the shareholders over the average of their equity at the start and the end of the fiscal year, without minority interests; return on assets is the net income over the average total assets. A fiscal year is labelled with the calendar year that holds most of it. Every year the members with an ROE are ranked into five equal groups, each group keeps its companies for ten years, and a line is the median of the group minus the median of all members in that year, averaged over the 15 rankings. The backward view takes, for every year from 2000 to 2014, the members with an ROE in that year and ten years later, and ranks them once on the first year and once on the last. The one-year rate of mean reversion is one minus the slope of a fit of each company's gap to the median in the next year on its gap in this year, with gaps capped at 50 percentage points.

**What I did to it:** banks, insurers, health insurers, real estate companies and utilities are left out, because their equity is set by regulators or is part of the business. Years in which the equity is zero or below at the start or the end of the fiscal year are left out of ROE, since a return on no equity means nothing. Tickers that FinancialModelingPrep gives to a later company with the same ticker are left out, and so is the second share class of companies listed twice. The rankings stop in 2014 because the data held fiscal 2025 accounts for about 80% of the members against about 92% for 2024, the gap mostly companies whose fiscal year ends in the first months of 2026. The checks: ranked on the three-year average ROE about 45% of the lead is left after ten years, measured from the first year after the ranking 46%, without energy companies 49%, rankings from 2000 to 2007 31% and from 2008 to 2014 50%, against 41% in the main result.

**Limits:** in 2000 about 43% of the members outside finance have no usable ROE in the data, in 2005 about 32% and in 2010 about 17%, and the companies whose accounts end drop out of their group, so the groups lean towards the companies that survived. Companies with negative equity drop out as well, about 9% of the leaders after ten years. The measure uses book equity, which leaves out what was spent on research and brands and shrinks with every buyback. The S&P 500 holds large companies only, and the sectors come from the company profiles at the end of the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which calculates the [return on equity](/projects/financetoolkit/docs/ratios/return-on-equity-roe) and the return on assets from the statements. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Eugene Fama and Kenneth French, [Forecasting Profitability and Earnings](https://doi.org/10.1086/209638){:target="_blank"} (Journal of Business, 2000); Doron Nissim and Stephen Penman, [Ratio Analysis and Equity Valuation: From Research to Practice](https://doi.org/10.1023/A:1011338221623){:target="_blank"} (Review of Accounting Studies, 2001), on how ROE and its parts move over time; Harold Hotelling's [review of The Triumph of Mediocrity in Business](https://doi.org/10.2307/2278144){:target="_blank"} (Journal of the American Statistical Association, 1933). My own tests of the neighbouring ideas: [ROIC persistence](/articles/roic-persistence), [profit margins and mean reversion](/articles/profit-margins-mean-reversion) and [the quality factor](/articles/quality-factor-returns).

{% include ft-charts-script.html %}
