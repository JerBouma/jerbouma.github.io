---
title: "Corporate Cash Holdings Tested: Unsteady Companies Held More"
seo_title: "Corporate Cash Holdings: S&P 500 Companies Tested, 1990-2025"
date: 2036-07-22 15:00:00 +0200
last_modified_at: 2036-07-22
permalink: /articles/corporate-cash-holdings
excerpt: "The typical S&P 500 company outside finance kept under 3% of its assets in cash in the 1990s and about 10% after the 2008 crisis. Companies with the least steady cash flows held about three times as much as the steadiest."
description: "Corporate cash holdings of S&P 500 companies from 1990 to 2025: cash rose from under 3% to about 10% of assets, and unsteady cash flows went with the biggest piles."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Cash earns little, so why would a company keep a tenth of everything it owns in it? The textbook answer is precaution: a company that can't count on its cash flow keeps a buffer so it never has to stop investing."
key_points:
  - "The typical S&P 500 company outside finance, real estate and utilities held under 3% of its assets in cash and short-term investments in the 1990s, about 10% from 2009 to 2013 and about 8% from 2021 to 2025."
  - "Companies whose cash flow moved up and down the most held about 14% of their assets in cash, against about 5% for the steadiest. Compared only with their own sector the gap was smaller, but still more than twice."
  - "Cash flows did not become steadily less reliable over these years, so precaution explains which companies hold cash better than why all of them held more."
cover:
  image: /assets/images/articles/corporate-cash-holdings/cover.jpg
  alt: "Sixteenth-century engraving of a chaotic battle in which armoured money bags, barrels and iron-bound strongboxes fight each other with swords and lances, with coins spilling across the ground."
  credit: "The Fight of the Money-Bags and the Coffers, Pieter van der Heyden after Pieter Bruegel the Elder, about 1558, Harvard Art Museums, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Heyden,_Pieter_van_der_-_Fight_of_the_Money-Bags_and_the_Coffers_-_c._1558_-_hi_res.jpg"
  position: "50% 50%"
  creator: "Pieter van der Heyden after Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In fiscal 2010 the typical S&P 500 company outside finance, real estate and utilities kept 11.4% of its assets in cash and short-term investments. In the 1990s the same measure had averaged under 3%.

Why did companies start to hold so much more cash? The usual answer in finance is precaution, and the data supports the half of it that can be checked across companies: the companies with the least steady cash flows held about three times as much cash as the steadiest, and that held within each sector too. It explains the timing less well, because cash flows did not keep getting less steady while the cash piled up. I use the members of the S&P 500 at the end of every year from 1990 to 2025 and their own accounts.

## Cash Went From 3% to a Tenth of Company Assets

In 1936 John Maynard Keynes named the reasons to hold money instead of something that pays more: to pay the bills that come in, to have it when an opportunity or an emergency comes, and to speculate. For a company the second one, precaution, matters most. A company that runs short of cash must borrow or sell shares at the worst moment, often in a crisis when lenders are scarce, or give up a good investment.

The measure here is simple: cash and short-term investments over total assets, what share of everything a company owns sits in money or close to it. The median, the company in the middle when all are lined up, describes the typical member:

{% capture code_level %}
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

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1990, 2026)}
tickers = sorted(set().union(*members.values()))

# cash and short-term investments over total assets of every fiscal year, and the sector of every company
ratios, profiles = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ratios.append(toolkit.ratios.get_cash_to_assets_ratio())
    profiles.append(toolkit.get_profile())
ratio = pd.concat(ratios).pipe(lambda t: t[~t.index.duplicated()])
ratio.columns = [int(str(c)[:4]) for c in ratio.columns]
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

# banks, insurers, real estate companies and utilities are left out
outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = {year: [t for t in names if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                  and t in ratio.index and pd.notna(ratio.at[t, year])] for year, names in members.items()}

cash_to_assets = pd.DataFrame({
    "Typical company (median)": {year: ratio.loc[names, year].median() for year, names in counted.items()},
    "Average": {year: ratio.loc[names, year].mean() for year, names in counted.items()},
})
```
{% endcapture %}
{% include ft-chart.html id="chd-level" src="/assets/data/article-charts.json" label="Median and average cash and short-term investments over total assets of S&P 500 members outside finance, real estate and utilities, fiscal years 1990 to 2025" code=code_level mcp="What was the cash to assets ratio of Apple, Microsoft, Exxon Mobil, Pfizer and Caterpillar in every fiscal year from 1990 to 2025?" %}

**The typical member held under 3% of its assets in cash in the average year of the 1990s and about 10% from 2009 to 2013.** The rise started after the dot-com bust of 2000 to 2002, when many companies saw their profits and their access to money disappear in the same few months. It jumped again after the financial crisis of 2008, and once more in 2020, when companies drew on their credit lines as the pandemic closed shops and factories. Each of those jumps came during or just after a time when outside money was hard to get, which is what the precaution motive would predict.

The later years went the other way. After the tax law of December 2017, which taxed the profits American companies had kept abroad whether they brought them home or not, the typical cash share fell from 8.6% to 7.6% in a year. The Federal Reserve counted $777 billion brought back to the United States in 2018, a year in which the largest cash holders also bought back far more of their own shares.[^fed] From 2021 to 2025 the typical member held about 8%, still almost three times the level of the 1990s.

The average sits well above the median throughout, because a few companies hold half their assets or more in cash. Those are mostly technology and drug companies, which matters for the next question.

## Companies With Unsteady Cash Flows Held the Most

The research behind the precaution motive is a study by Tim Opler, Lee Pinkowitz, René Stulz and Rohan Williamson of American companies from 1971 to 1994. They found that companies with strong growth prospects and riskier cash flows hold more cash, while the largest companies, with the easiest access to lenders, hold less.[^opsw] A later study by Thomas Bates, Kathleen Kahle and René Stulz asked why the cash share of American companies had roughly doubled since 1980, and found that cash flows had become riskier, companies held less stock and fewer receivables, and spent more on research.[^bks]

To test the first part, I ranked the members every year on how much their cash flow from operations, as a share of their assets, had moved up and down over the five years before. Then I split them into five equal groups, or fifths:

{% capture code_fifths %}
```python
# pip install financetoolkit
import numpy as np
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

# the cash to assets ratio and the cash return on assets (cash flow from operations over total assets) of every fiscal year
ratios, cash_roa, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ratios.append(toolkit.ratios.get_cash_to_assets_ratio())
    cash_roa.append(toolkit.ratios.get_cash_return_on_assets())
    profiles.append(toolkit.get_profile())
years = lambda table: table.pipe(lambda t: t[~t.index.duplicated()]).set_axis([int(str(c)[:4]) for c in table.columns], axis=1)
ratio, cash_roa = years(pd.concat(ratios)), years(pd.concat(cash_roa))
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
sector = profile.loc["Sector"]

outside = sector.isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = {year: [t for t in names if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                  and t in ratio.index and pd.notna(ratio.at[t, year])] for year, names in members.items()}

# how unsteady the cash flow was: the standard deviation of the cash return on assets over the five fiscal years before
volatility = cash_roa.T.rolling(5, min_periods=4).std().T.shift(1, axis=1)

across, within = {}, {}
for year in range(1994, 2026):
    names = [t for t in counted[year] if t in volatility.index and pd.notna(volatility.at[t, year])]
    unsteady = volatility.loc[names, year]
    across[year] = ratio.loc[names, year].groupby(pd.qcut(unsteady, 5, labels=False)).median()
    # ranked only against companies of the same sector
    rank = unsteady.groupby(sector.reindex(names)).rank(pct=True)
    within[year] = ratio.loc[names, year].groupby(np.minimum(np.ceil(rank * 5) - 1, 4)).median()

fifths = pd.DataFrame({
    "Ranked across the index": pd.DataFrame(across).T.mean(),
    "Ranked within each sector": pd.DataFrame(within).T.mean(),
}).set_axis(["Steadiest fifth", "Second", "Third", "Fourth", "Least steady fifth"])
```
{% endcapture %}
{% include ft-chart.html id="chd-fifths" src="/assets/data/article-charts.json" label="Median cash over total assets of S&P 500 members sorted into fifths on how much their cash flow moved up and down, average of fiscal years 1994 to 2025" code=code_fifths mcp="What was the cash to assets ratio and the cash return on assets of Nvidia, Amgen, Procter and Gamble, Coca-Cola and Union Pacific in every fiscal year from 2005 to 2025?" %}

**Members with the least steady cash flows held about 14% of their assets in cash, against about 5% for the steadiest.** Each step from one fifth to the next adds cash, which is what the precaution motive predicts: the less a company can rely on what comes in, the larger the buffer it keeps.

A sceptic would say this is only the difference between industries: software companies have unsteady cash flows and a lot of cash, railways the opposite. Ranked only against companies of their own sector, the gap is smaller, about 11% against 5%, but it is still more than twice. Within the same industry, the company with the shakier cash flow keeps more cash.

## Every Sector Held More Cash

The index changed a lot over these years. Technology and health care, the two sectors that hold the most cash, together made up about a fifth of the members outside finance in the 1990s and more than a third from 2016 to 2025. That shift alone would raise the typical cash share, but it explains only a small part of it:

{% capture code_sectors %}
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

ratios, profiles = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ratios.append(toolkit.ratios.get_cash_to_assets_ratio())
    profiles.append(toolkit.get_profile())
ratio = pd.concat(ratios).pipe(lambda t: t[~t.index.duplicated()])
ratio.columns = [int(str(c)[:4]) for c in ratio.columns]
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
sector = profile.loc["Sector"]

outside = sector.isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = {year: [t for t in names if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                  and t in ratio.index and pd.notna(ratio.at[t, year])] for year, names in members.items()}


def by_sector(first, last):
    # the median of every sector over all company years of the period, and the share of the company years in each sector
    rows = pd.concat([pd.DataFrame({"Sector": sector.reindex(counted[y]).values, "Cash over assets": ratio.loc[counted[y], y].values}) for y in range(first, last + 1)])
    return rows.groupby("Sector")["Cash over assets"].median(), rows["Sector"].value_counts(normalize=True)


nineties, nineties_weight = by_sector(1990, 1999)
later, later_weight = by_sector(2016, 2025)
sectors = pd.DataFrame({"1990 to 1999": nineties, "2016 to 2025": later}).sort_values("2016 to 2025", ascending=False)

# the sector medians averaged with the weights of the 1990s and of the later years
start, same_mix, end = (nineties_weight * nineties).sum(), (nineties_weight * later).sum(), (later_weight * later).sum()
```
{% endcapture %}
{% include ft-chart.html id="chd-sectors" src="/assets/data/article-charts.json" label="Median cash and short-term investments over total assets of S&P 500 members by sector, fiscal years 1990 to 1999 and 2016 to 2025" code=code_sectors mcp="What was the cash to assets ratio of Caterpillar, Home Depot, Dow, Chevron, Verizon, Johnson and Johnson, Procter and Gamble and Microsoft in fiscal 1995 and fiscal 2025?" %}

**About four fifths of the rise happened within the sectors.** Every sector held more cash from 2016 to 2025 than in the 1990s. Industrials, consumer companies, energy and materials went from about 2% of their assets to between 4% and 10%. Technology, which already held the most, rose the least. Had the index kept the sector mix of the 1990s, the sector medians would still have averaged about 8%, against about 4% in the 1990s and 9% with the later mix.

That matches another finding of Bates, Kahle and Stulz, who saw a steady trend and not the work of a few large companies building up cash. Their data covered all listed American companies, and these are only the largest ones, which in the research hold less cash. The direction is the same.

## The Same Companies Held More, but Their Cash Flows Didn't Get Riskier

Two checks decide how far to trust the rise. The first is whether the companies are the same. An index that swaps old industrial firms for young technology firms could show a rise that no company made. Following only the members of 1995, also after they left the index, gives the same picture:

{% capture code_cohort %}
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

ratios, profiles = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ratios.append(toolkit.ratios.get_cash_to_assets_ratio())
    profiles.append(toolkit.get_profile())
ratio = pd.concat(ratios).pipe(lambda t: t[~t.index.duplicated()])
ratio.columns = [int(str(c)[:4]) for c in ratio.columns]
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])

outside = profile.loc["Sector"].isin(["Financial Services", "Real Estate", "Utilities"]) | (profile.loc["Industry"] == "Medical - Healthcare Plans")
left_out = set(outside[outside].index) | set(LEFT_OUT)
counted = {year: [t for t in names if t not in left_out and not (t in LEFT_OUT_UNTIL and year <= LEFT_OUT_UNTIL[t])
                  and t in ratio.index and pd.notna(ratio.at[t, year])] for year, names in members.items()}

# the members of 1995, followed in every year they report, also after they left the index
cohort = counted[1995]
same_companies = pd.DataFrame({
    "Members of each year": {year: ratio.loc[names, year].median() for year, names in counted.items()},
    "Members of 1995": {year: ratio.reindex(cohort)[year].median() for year in counted},
})
```
{% endcapture %}
{% include ft-chart.html id="chd-cohort" src="/assets/data/article-charts.json" label="Median cash and short-term investments over total assets of the S&P 500 members of each year and of the members of 1995, fiscal years 1990 to 2025" code=code_cohort mcp="What was the cash to assets ratio of General Electric, Boeing, 3M, Merck and Walmart in every fiscal year from 1990 to 2025?" %}

**The members of 1995 went from under 3% of their assets in cash to about 8% within ten years.** So the companies themselves raised their cash, and the rise doesn't only come from new members. Their cash share stayed below that of the index after 2005, which fits the newer members being more often technology and health care companies.

The second check is the explanation itself. If precaution drove the rise over time, cash flows should have become less steady while the cash went up. They did at first: the typical swing in cash flow went up from the mid-1990s to 2003, as the dot-com bust hit profits. But from 2005 to 2015 cash flows became steadier again while companies kept their cash at about a tenth of their assets. The bigger buffers came after shocks and stayed after the shock had passed. That is my reading, as the data shows the timing and not the reason.

## Where It Misleads: Apple's Cash Was Mostly Long-Term

The measure counts cash and investments that mature within a year. Companies with the largest piles often keep most of it in bonds that run longer, which the balance sheet shows elsewhere. Apple is the clearest case:

{% capture code_apple %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2025-12-31")

balance_sheet = toolkit.get_balance_sheet_statement()
cash_to_assets = toolkit.ratios.get_cash_to_assets_ratio()

# cash, short-term and long-term securities over total assets
with_long_term = (balance_sheet.loc["Cash and Short Term Investments"] + balance_sheet.loc["Long Term Investments"]) / balance_sheet.loc["Total Assets"]
```
{% endcapture %}
{% include ft-chart.html id="chd-apple" src="/assets/data/article-charts.json" label="Apple's cash and short-term investments, and with long-term securities, as a share of total assets, fiscal years 2010 to 2025" code=code_apple mcp="What were Apple's cash and short-term investments, long-term investments and total assets in every fiscal year from 2010 to 2025?" %}

**In fiscal 2017 the measure put Apple's cash at about a fifth of its assets, and with its long-term securities it was almost three quarters.** For the typical member the difference is smaller, about two percentage points, but for the companies at the top it changes the picture. A screen on the cash ratio misses the largest holders of all.

Two more traps sit in the data. The early years count only the members whose accounts are in the database, about 150 of the 380 members outside finance in 1990 and almost all of them from 2019. In the years with good coverage, the members whose accounts survive to 2025 had almost the same median as all members, so I don't expect the missing companies to change the rise, but the 1990s rest on fewer companies. And cash is only one side: from the mid-2010s the same companies also borrowed more, so their debt minus their cash, as a share of assets, ended about where it was in the 1990s, with a large cash pile and a lot of debt often on the same balance sheet.

## What This Means for a Credit or Equity Analyst

The precaution motive passes the test that matters for reading one company: the less steady a company's cash flow, the more cash it holds, and that holds against companies of its own sector. A cash share of a tenth of assets at a software company or a drug maker is a buffer that fits its business. The same share at a railway or a food company asks for an explanation. Comparing a company's cash with that of peers with similar cash flow swings is a fairer test than a single rule for every company.

The rise over time is harder to pin on one cause. It came in steps after the bust of 2000 to 2002, the financial crisis and the pandemic, and it eased after the tax law of 2017, when much of the cash held abroad came home. A forecast that holds a company's cash flat through the next time money is hard to borrow goes against all three of those episodes. Next to that, check the long-term securities and the debt beside the cash line before calling a balance sheet cash-rich.

[^opsw]: [Tim Opler, Lee Pinkowitz, René Stulz and Rohan Williamson, The Determinants and Implications of Corporate Cash Holdings, Journal of Financial Economics 52(1), 1999 (NBER Working Paper 6234)](https://www.nber.org/papers/w6234){:target="_blank"}
[^bks]: [Thomas W. Bates, Kathleen M. Kahle and René M. Stulz, Why Do U.S. Firms Hold So Much More Cash than They Used To?, Journal of Finance 64(5), 2009 (NBER Working Paper 12534)](https://www.nber.org/papers/w12534){:target="_blank"}
[^fed]: [Michael Smolyansky, Gustavo Suarez and Alexandra Tabova, U.S. Corporations' Repatriation of Offshore Profits: Evidence from 2018, FEDS Notes, Federal Reserve Board, 6 August 2019](https://www.federalreserve.gov/econres/notes/feds-notes/us-corporations-repatriation-of-offshore-profits-20190806.htm){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at the end of every year from 1990 to 2025, with the companies that left the index later, and their annual financial statements and company profiles from FinancialModelingPrep. Fiscal years 1990 to 2025, data to 31 December 2025.

**How the series is built:** the cash ratio is cash, cash equivalents and short-term investments over total assets at the end of the fiscal year. A fiscal year is labelled with the calendar year that holds most of it. How steady a cash flow was is the standard deviation of cash flow from operations over total assets in the five fiscal years before, with at least four years of data. The fifths are formed every year from 1994 and the median of each fifth is averaged over the years. The sector split compares the median of each sector over all company years of 1990 to 1999 and of 2016 to 2025, averaged with the sector weights of either period.

**What I did to it:** banks, insurers, health insurers, real estate companies and utilities are left out, because cash and securities are part of their business. Tickers that FinancialModelingPrep gives to a later company, such as GAP, whose statements belong to The Gap rather than the Great Atlantic & Pacific Tea Company that was a member until 1999, are left out, and so is the second share class of companies listed twice. Fiscal 2025 counts 313 companies, because those whose fiscal year 2025 ends in 2026 have no figure yet; without them the 2024 median barely changes.

**Limits:** before 2005 fewer than two thirds of the members have accounts in the data, and before 1998 fewer than half. The S&P 500 holds large companies only, which hold less cash than smaller listed companies. The sectors come from the company profiles at the end of the data. The measure leaves out long-term securities and says nothing about where the cash is held, at home or abroad.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which calculates the [cash to assets ratio and the cash return on assets](/projects/financetoolkit/docs/ratios) from the statements. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Tim Opler, Lee Pinkowitz, René Stulz and Rohan Williamson, [The Determinants and Implications of Corporate Cash Holdings](https://www.nber.org/papers/w6234){:target="_blank"} (Journal of Financial Economics, 1999). Thomas W. Bates, Kathleen M. Kahle and René M. Stulz, [Why Do U.S. Firms Hold So Much More Cash than They Used To?](https://www.nber.org/papers/w12534){:target="_blank"} (Journal of Finance, 2009). C. Fritz Foley, Jay C. Hartzell, Sheridan Titman and Garry Twite, [Why Do Firms Hold So Much Cash? A Tax-Based Explanation](https://www.nber.org/papers/w12649){:target="_blank"} (Journal of Financial Economics, 2007). My own tests of the neighbouring ideas: [buybacks and the share count](/articles/buyback-yield-history) and [net share issuance](/articles/net-share-issuance).

{% include ft-charts-script.html %}
