---
title: "Goodwill Impairments Tested: The Shares Fell First"
seo_title: "Goodwill Impairments of S&P 500 Companies, 2010-2025"
date: 2036-08-19 15:00:00 +0200
last_modified_at: 2036-08-19
permalink: /articles/goodwill-impairments
excerpt: "S&P 500 companies outside finance wrote off more than $530 billion of goodwill from 2010 to 2025. Those that wrote off a tenth or more had trailed the index by about a third in the two years before the charge was filed."
description: "Goodwill impairments of S&P 500 companies from 2010 to 2025: how much was written off, how the shares moved before and after, and why most falls brought no charge."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "A goodwill write-down is a company saying that an acquisition is worth less than it paid. The share prices of S&P 500 companies show how late that usually comes."
key_points:
  - "Outside finance and real estate, goodwill was about 12% of the typical S&P 500 company's assets in 2006 and about 17% in 2025, and each year about one company in seven with goodwill wrote some of it off."
  - "Companies that wrote off a tenth or more of their goodwill had trailed the S&P 500 by about a third over the two years before the charge was first filed, against 3% for companies without a charge."
  - "In the year after the filing they fell another 5 points behind, a gap that could be chance, and of the companies whose shares trailed the index by 30% or more, about three in four booked no large charge."
cover:
  image: /assets/images/articles/goodwill-impairments/cover.jpg
  alt: "Coloured print of a crowded auction room at Christie's in London around 1808, with the auctioneer at his rostrum, bidders on benches and paintings hung up to the skylight."
  credit: "Auction Room, Christie's, Thomas Rowlandson and Augustus Charles Pugin, The Microcosm of London, 1808, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Microcosm_of_London_Plate_006_-_Auction_Room,_Christie%27s_(colour).jpg"
  position: "50% 70%"
  creator: "Thomas Rowlandson and Augustus Charles Pugin"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 30 October 2018 General Electric wrote off $22 billion of goodwill, almost all of it in the power business it had expanded three years before by buying the energy business of Alstom. By then its shares had lost more than three fifths of their value in two years.

Is a goodwill write-down news, or does it only confirm what the share price already showed? For S&P 500 companies outside finance from 2010 to 2025 it mostly confirmed it. Companies that wrote off a tenth or more of their goodwill had fallen about a third behind the index in the two years before the charge was filed, and they fell only a little further behind after it. That matters because goodwill grew into a large part of what companies own on paper, and the write-down is the only point where the accounts admit that an acquisition was worth less than its price. I use the members of the S&P 500 in every year, the charges they reported to the SEC and their monthly total returns.

## Goodwill Grew to About a Sixth of Company Assets

Goodwill is the part of a purchase price that is paid above the value of everything the buyer can name and count: the factories, the patents, the brands, the customer lists. Since 2002, under the US standard FAS 142, it is no longer written off a little each year. It stays on the balance sheet at its price and is tested at least once a year, and only when the business it belongs to is worth less than its book value does the company take a charge, the impairment.[^fas142]

Without the yearly write-off goodwill only grows with each new deal. For the typical company in the index it went from about an eighth of its assets to almost a fifth:

{% capture code_share %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# tickers whose statements now belong to a later company with the same ticker, and the second share class of companies listed twice
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE", "GOOG", "FOX", "NWS", "DISCK"]

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every year, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(2006, 2026)}
tickers = sorted(set().union(*members.values()))

balance_sheets, profiles = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker=None)
    profiles.append(toolkit.get_profile())
balance_sheet = pd.concat(balance_sheets)
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
goodwill, assets = (balance_sheet.xs(item, level=1).rename(columns=lambda c: int(str(c))) for item in ["Goodwill", "Total Assets"])

# banks, insurers and real estate companies are left out
finance = set(profile.columns[profile.loc["Sector"].isin(["Financial Services", "Real Estate"])]) | set(LEFT_OUT)

share = {}
for year, names in members.items():
    names = [t for t in names if t not in finance and t in assets.index and assets.at[t, year] > 0]
    share[year] = {
        "Typical company (median)": (goodwill.loc[names, year].fillna(0) / assets.loc[names, year]).median(),
        "All companies together": goodwill.loc[names, year].sum() / assets.loc[names, year].sum(),
        "Goodwill in dollars": goodwill.loc[names, year].sum(),
    }
share = pd.DataFrame(share).T
```
{% endcapture %}
{% include ft-chart.html id="gwi-share" src="/assets/data/article-charts.json" label="Goodwill over total assets of S&P 500 members outside finance and real estate, median and all together, and goodwill in dollars, fiscal years 2006 to 2025" code=code_share mcp="What were the goodwill and the total assets of AT&T, Kraft Heinz, Medtronic, Comcast and Johnson and Johnson in every fiscal year from 2006 to 2025?" %}

**For the typical company goodwill was about 12% of its assets in 2006 and about 17% in 2025, with a peak of almost 19% in 2018.** Most of the rise came in the few years from 2015, a period of large takeovers. Added up, it went from about $1 trillion to $3.4 trillion in 2024, partly because more companies have accounts in the data in the later years.

So a sixth of what the typical large company owns on paper is the extra it once paid for other companies. That is not a sign of trouble in itself: a buyer pays for a business that earns more than its separate assets, and goodwill is how the accounts keep that price. But the number in the balance sheet says what was paid, not what the business is worth later, and apart from selling or spinning off a business, only the impairment test brings it down.

## About One Company in Seven Writes Some Off Each Year

The test runs every year, and most years most companies pass it. Of the members with goodwill, a minority booked a write-down in any year, and in some years far more than in others:

{% capture code_yearly %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# tickers whose statements now belong to a later company with the same ticker, and the second share class of companies listed twice
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE", "GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_UNTIL = {"TMUS": 2012}  # the member until the 2013 merger was MetroPCS

discovery = Discovery(api_key=API_KEY)

members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(2010, 2026)}
tickers = sorted(set().union(*members.values()))

# the goodwill impairment charge of every fiscal year as first reported to the SEC, with the goodwill at the start of the year
impairments, profiles = [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2009-01-01", end_date="2025-12-31", benchmark_ticker=None)
    impairments.append(toolkit.get_goodwill_impairments())
    profiles.append(toolkit.get_profile())
impairments = pd.concat(impairments)
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
charge, goodwill_before = (impairments.xs(item, level=1).rename(columns=lambda c: int(str(c))) for item in ["Goodwill Impairment", "Goodwill at Start"])

finance = set(profile.columns[profile.loc["Sector"].isin(["Financial Services", "Real Estate"])]) | set(LEFT_OUT)

yearly = {}
for year, names in members.items():
    names = [t for t in names if t not in finance and year > LEFT_OUT_UNTIL.get(t, 0) and t in charge.index and (goodwill_before.at[t, year] > 0 or charge.at[t, year] > 0)]
    year_charges = charge.loc[names, year].fillna(0)
    yearly[year] = {
        "Companies with a write-down": (year_charges > 0).mean(),
        "Written down in dollars": year_charges.sum(),
        "Share of goodwill written down": year_charges.sum() / goodwill_before.loc[names, year].sum(),
    }
yearly = pd.DataFrame(yearly).T

# the ten largest charges of 2010 to 2025
largest = pd.concat({year: charge.loc[[t for t in names if t not in finance and year > LEFT_OUT_UNTIL.get(t, 0) and t in charge.index], year] for year, names in members.items()}).nlargest(10)
```
{% endcapture %}
{% include ft-chart.html id="gwi-yearly" src="/assets/data/article-charts.json" label="Share of S&P 500 members with goodwill that booked a goodwill impairment, and the charges in billions of dollars, fiscal years 2010 to 2025" code=code_yearly mcp="What goodwill impairment charges did AT&T, General Electric, Fidelity National Information Services, Baker Hughes and Walgreens Boots Alliance report in every fiscal year from 2010 to 2025, and what was their goodwill at the start of each year?" %}

**In the average year about one company in seven with goodwill wrote some of it off, and in 2020, the year of the pandemic and the collapse in the oil price, one in five did.** The fewest came the year after, in 2021, when the economy and share prices recovered. Added up, these companies wrote off more than $530 billion from 2010 to 2025, on average about 1.4% of the goodwill they held at the start of each year.

The waves follow the business cycle more than the calendar of the test. In 2020 oil service companies such as Baker Hughes wrote off most of the goodwill of their earlier mergers. In 2022, as interest rates rose and share prices fell, AT&T wrote off $25 billion and the payments company Fidelity National Information Services $18 billion. Those two years and 2018, the year of General Electric, account for more than two fifths of all the dollars.

## The Shares Had Fallen Well Before the Charge

If the write-down is news, the share price should drop when it is announced. If it only confirms what investors already knew, the share price should have fallen before. Li, Shroff, Venkataraman and Zhang found in 2011 that investors and analysts did lower their expectations when a loss was announced, and that the effect was smaller after FAS 142.[^li] To test it on the S&P 500, I took every company that was a member two years before the year of a charge, and followed its total return against the index from two years before the first filing that showed the charge to a year after it:

{% capture code_path %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# tickers whose statements now belong to a later company with the same ticker, and the second share class of companies listed twice
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE", "GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_UNTIL = {"TMUS": 2012}  # the member until the 2013 merger was MetroPCS

discovery = Discovery(api_key=API_KEY)

members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(2008, 2025)}
tickers = sorted(set().union(*members.values()))

impairments, prices, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2006-01-01", end_date="2025-12-31", benchmark_ticker="SPY")
    impairments.append(toolkit.get_goodwill_impairments())
    prices.append(toolkit.get_historical_data(period="monthly"))
    profiles.append(toolkit.get_profile())
impairments = pd.concat(impairments)
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
charge, goodwill_before, first_filed = (impairments.xs(item, level=1).rename(columns=lambda c: int(str(c)))
                                        for item in ["Goodwill Impairment", "Goodwill at Start", "First Filed"])

# the monthly total return of each company above the S&P 500, in logs so the months add up
returns = pd.concat([p["Return"] for p in prices], axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
returns = returns.where(returns > -0.99)  # a loss of everything in one month is a data error
excess = np.log1p(returns.drop(columns="Benchmark")).sub(np.log1p(returns["Benchmark"]), axis=0)
excess.index = excess.index.to_timestamp()

finance = set(profile.columns[profile.loc["Sector"].isin(["Financial Services", "Real Estate"])]) | set(LEFT_OUT)

# members two years before the fiscal year, with goodwill at its start: a write-down of a tenth or more, a smaller one, or none
events = []
for year in range(2010, 2025):
    for t in [t for t in members[year - 2] if t not in finance and year > LEFT_OUT_UNTIL.get(t, 0) and t in charge.index and goodwill_before.at[t, year] > 0]:
        amount = charge.at[t, year]
        group = "No write-down" if not amount > 0 else "Wrote off a tenth or more" if amount / goodwill_before.at[t, year] >= 0.1 else "Wrote off less"
        # the first filing that showed the charge, or the 10-K for a year without one
        month = pd.Timestamp(first_filed.at[t, year]).to_period("M").to_timestamp()
        path = excess[t].reindex([month + pd.DateOffset(months=k) for k in range(-23, 14)]) if t in excess else pd.Series(np.nan, index=range(37))
        row = dict(zip(range(-23, 14), path.to_numpy()))
        row.update(year=year, group=group)
        events.append(row)
events = pd.DataFrame(events)

# each month averaged within each year first, then over the years, added up from 24 months before
monthly = events.groupby(["group", "year"]).mean().groupby(level=0).mean()
path = np.exp(monthly.cumsum(axis=1)) - 1
```
{% endcapture %}
{% include ft-chart.html id="gwi-path" src="/assets/data/article-charts.json" label="Cumulative total return of S&P 500 members against the S&P 500 from 24 months before to 13 months after the first filing with a goodwill impairment, by size of the write-down, fiscal years 2010 to 2024" code=code_path mcp="What were the monthly total returns of General Electric, AT&T and SPY from October 2016 to October 2019, and the goodwill impairment charges of General Electric and AT&T in every fiscal year from 2016 to 2022?" %}

**Companies that wrote off a tenth or more of their goodwill had trailed the S&P 500 by about a third over the two years before the filing, while companies without a write-down trailed it by 3%.** The fall had started early: in the first of those two years they were already about 15 points behind. The two-year gap came in every one of the 15 years, so it is far too large and too regular to be chance. Smaller write-downs came after a smaller fall, about 11% behind the index.

Around the filing itself, from the month before to the month after, the large write-downs lost about 3 points more than the rest. Over the following twelve months they fell another 5 points behind, but that gap came in 11 of the 15 years and is small enough to be chance. Investors did lower their expectations, as the 2011 study found, but most of the bad news was in the price long before the accounts showed it. The same study found that a write-down came before weaker profits in later years, which this test of share prices doesn't cover. Kraft Heinz shows what else can come with a charge. Its shares lost 27% the day after it wrote down $15.4 billion of brands and goodwill in February 2019, but the same results cut the dividend and disclosed an SEC investigation, as told in the [Kraft Heinz article](/articles/kraft-heinz-write-down-2019).

## Most Falling Shares Brought No Write-Down

The reverse doesn't hold. A large fall in the share price was a warning, but most companies that fell far behind the index booked no large charge that year or the next. Ramanna and Watts studied companies whose market value suggested their goodwill was impaired. Their evidence fitted managers using the room the test gives them in their own interest, and didn't confirm that they used it to pass on what they knew.[^rw] Among members whose goodwill was at least a tenth of their assets, the chance of a large write-down rose with the size of the fall, but it stayed below half:

{% capture code_laggards %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# tickers whose statements now belong to a later company with the same ticker, and the second share class of companies listed twice
LEFT_OUT = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI", "MD", "MEI", "MMI", "NL",
            "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN", "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE", "GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_UNTIL = {"TMUS": 2012}  # the member until the 2013 merger was MetroPCS

discovery = Discovery(api_key=API_KEY)

members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(2008, 2025)}
tickers = sorted(set().union(*members.values()))

impairments, prices, profiles = [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="2006-01-01", end_date="2025-12-31", benchmark_ticker="SPY")
    impairments.append(toolkit.get_goodwill_impairments())
    prices.append(toolkit.get_historical_data(period="monthly"))
    profiles.append(toolkit.get_profile())
impairments = pd.concat(impairments)
profile = pd.concat(profiles, axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
charge, goodwill_before, assets_before, period_end = (impairments.xs(item, level=1).rename(columns=lambda c: int(str(c)))
                                                      for item in ["Goodwill Impairment", "Goodwill at Start", "Assets at Start", "Period End"])

returns = pd.concat([p["Return"] for p in prices], axis=1).pipe(lambda t: t.loc[:, ~t.columns.duplicated()])
returns = returns.where(returns > -0.99)
excess = np.log1p(returns.drop(columns="Benchmark")).sub(np.log1p(returns["Benchmark"]), axis=0)
excess.index = excess.index.to_timestamp()

finance = set(profile.columns[profile.loc["Sector"].isin(["Financial Services", "Real Estate"])]) | set(LEFT_OUT)
large = (charge / goodwill_before >= 0.1)

# members with goodwill of at least a tenth of their assets: the return against the S&P 500 over the two years to the end
# of the fiscal year, and whether they wrote off a tenth or more of their goodwill that year or the next
rows = []
for year in range(2010, 2025):
    for t in [t for t in members[year - 2] if t not in finance and year > LEFT_OUT_UNTIL.get(t, 0) and t in charge.index
              and goodwill_before.at[t, year] >= 0.1 * assets_before.at[t, year]]:
        end = pd.Timestamp(period_end.at[t, year]).to_period("M").to_timestamp()
        two_years = excess[t].reindex([end - pd.DateOffset(months=k) for k in range(24)])
        if two_years.notna().all() and year + 1 in charge.columns:
            rows.append({"return": np.exp(two_years.sum()) - 1, "write_down": bool(large.at[t, year] or large.at[t, year + 1])})
rows = pd.DataFrame(rows)

buckets = pd.cut(rows["return"], [-1, -0.5, -0.3, -0.15, 0, np.inf],
                 labels=["More than 50% behind", "30% to 50% behind", "15% to 30% behind", "Up to 15% behind", "Ahead of the index"])
wrote_down = rows.groupby(buckets, observed=False)["write_down"].mean()
```
{% endcapture %}
{% include ft-chart.html id="gwi-laggards" src="/assets/data/article-charts.json" label="Share of S&P 500 members that wrote off a tenth or more of their goodwill in that fiscal year or the next, by their total return against the S&P 500 over the two years to its end, fiscal years 2010 to 2024" code=code_laggards mcp="What were the goodwill impairment charges and the goodwill at the start of the year of Intel, Walgreens Boots Alliance, Paramount, Dollar Tree and Baxter in every fiscal year from 2015 to 2025, and their yearly total returns against SPY?" %}

**Of the companies whose shares fell 30% or more behind the index over two years, about one in four wrote off a tenth or more of its goodwill that year or the next.** Among those more than half behind it was a little under half. Of the companies that beat the index, 3% did.

That is the first trap of the measure. A company that books no write-down may still have paid too much. A falling share price doesn't prove the goodwill is impaired, because the test compares a business unit with its own book value, and a company can lose a lot of market value while still trading above the book value of its parts. But the timing and size of the charge are partly the company's choice. An analyst who waits for the write-down before marking down an acquisition will usually be late, and sometimes will never get the signal.

## A Few Giants Carry the Dollar Totals

The second trap is in the totals. Ten charges, out of about 700 in the 16 years, make up about a quarter of all the dollars written off: AT&T twice, General Electric, Fidelity National Information Services, Baker Hughes, Hewlett-Packard's $14 billion on EDS and Autonomy in 2012, Walgreens Boots Alliance, Warner Bros. Discovery, Schlumberger and Comcast. A year with one of them looks like a wave of write-downs when it was one company. That is why the share of companies that wrote something off is the better measure of how widespread the losses were, and the dollar total a measure of how large the worst deals were.

The return result doesn't hang on those giants or on one sector. Without the energy companies, which wrote off goodwill in both oil collapses, the large write-downs still trailed by about a third in the two years before. Without 2020 it is the same, and it holds for 2010 to 2017 as well as for 2018 to 2024. The larger the write-down, the larger the fall before it: companies that wrote off half their goodwill or more had trailed the index by about half. What does change is the year after. Without energy the further lag shrinks to 3 points, which is one more reason not to read too much into it.

A last point is the definition. These are goodwill charges only, as the companies first reported them. Many deals also leave brands and customer lists on the balance sheet, and their write-downs come on top: Hewlett-Packard's charge of 2012 was $18 billion with those included, and Kraft Heinz's $15 billion of 2019 was more than half brands, with $7 billion of goodwill.

## What This Means for an Equity Analyst

The textbook view holds: a goodwill write-down is bad news, and it says that an acquisition earned less than its price. But on the S&P 500 from 2010 to 2025 the news came late. Companies that wrote off a tenth or more of their goodwill had already fallen about a third behind the index over the two years before, and after the filing they trailed by only a few points more, a gap that could be chance. The charge itself costs no cash. The cash was spent on the deal years before, and the write-down is when the accounts catch up with the share price.

For a single company, read the goodwill against the price paid and the business it belongs to, not against the write-down history. Watch the gap between the market value and the book value, the results of the units that hold the goodwill, and any unit whose fair value was close to its book value at the last test, which companies disclose in their 10-K. A charge still matters for the balance sheet: it lowers the equity at once, which raises leverage and the return on equity of the years after, and it can trip a covenant. What would change this reading is a period in which large write-downs come before the share price falls, which is the test to rerun as the data grows.

[^fas142]: [Financial Accounting Standards Board (2001). Statement of Financial Accounting Standards No. 142, Goodwill and Other Intangible Assets](https://storage.fasb.org/fas142.pdf){:target="_blank"}
[^li]: [Li, Z., Shroff, P. K., Venkataraman, R., and Zhang, I. X. (2011). Causes and consequences of goodwill impairment losses. Review of Accounting Studies, 16(4), 745-778](https://doi.org/10.1007/s11142-011-9167-2){:target="_blank"}
[^rw]: [Ramanna, K., and Watts, R. L. (2012). Evidence on the use of unverifiable estimates in required goodwill impairment. Review of Accounting Studies, 17(4), 749-780](https://doi.org/10.1007/s11142-012-9188-5){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at the end of every year from 2006 to 2025, with the companies that left the index later, their annual balance sheets, company profiles and monthly total returns from FinancialModelingPrep, and SPY as the S&P 500. The goodwill impairment charges come from the companies' own filings with the SEC, read from the XBRL company facts of EDGAR. Fiscal years 2006 to 2025, data to 31 December 2025.

**How the series is built:** a charge is the goodwill impairment loss of a fiscal year as first reported in the company's 10-K, or the combined goodwill and intangible asset impairment where a company reports only that line (about 3% of the dollars). Where a company reports the charge only for a quarter, the quarters are added up, but only when the goodwill balance fell by about as much. A fiscal year is labelled with the calendar year in which it ends, so a year that ends in January 2025 counts as 2025. The event month is the month of the first 10-Q or 10-K that showed the charge, and the returns are total returns above SPY, in logs so that months add up, averaged within each fiscal year and then over the years.

**What I did to it:** banks, insurers and real estate companies are left out. Signs are made positive, because some early filings report the charge with a minus sign, and a charge larger than the goodwill there was, or a quarterly figure that the goodwill balance doesn't confirm, is treated as a tagging error and left out. Tickers that FinancialModelingPrep gives to a later company with the same ticker are left out, and so is the second share class of companies listed twice. Over the two years before the filing the gap between large write-downs and companies without one has a t-value of -11.9 over the 15 years, and over the year after the filing -1.9.

**Limits:** the filings are tagged in XBRL only from about 2009, and for fewer companies in the early years, so the charges start in fiscal 2010 and the wave after the 2008 crisis is missing. A few companies report the charge only inside a wider line, such as AT&T's $4.4 billion of 2024, and count as having none. Paramount is missing from the member lists. The largest falls in goodwill without a charge are spin-offs and sales, such as the split of Hewlett-Packard in 2015 and the spin-off of GE HealthCare in 2023. The S&P 500 holds large companies only, the event sample starts with the members two years before the charge, and a company that stopped trading drops out of the months after.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which retrieves the index members, the balance sheets and the returns and reads the goodwill impairments from the SEC filings. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Karthik Ramanna and Ross Watts, [Evidence on the use of unverifiable estimates in required goodwill impairment](https://doi.org/10.1007/s11142-012-9188-5){:target="_blank"} (Review of Accounting Studies, 2012), and Zining Li and co-authors, [Causes and consequences of goodwill impairment losses](https://doi.org/10.1007/s11142-011-9167-2){:target="_blank"} (Review of Accounting Studies, 2011). My own tests of the neighbouring ideas: [price-to-book and value](/articles/price-to-book-returns), [the investment factor](/articles/investment-factor-cma) and [corporate leverage](/articles/corporate-leverage-history), and the company stories of [General Electric](/articles/general-electric-decline) and [Kraft Heinz](/articles/kraft-heinz-write-down-2019).

{% include ft-charts-script.html %}
