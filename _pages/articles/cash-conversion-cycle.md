---
title: "The Cash Conversion Cycle: Does a Shorter One Pay?"
seo_title: "Cash Conversion Cycle Tested on the S&P 500 Since 1998"
date: 2028-06-29 15:00:00 +0200
last_modified_at: 2028-06-29
permalink: /articles/cash-conversion-cycle
excerpt: "From 1998 to 2024 a typical S&P 500 retailer had its cash tied up for about 37 days, half as long as a manufacturer. A shorter cycle went with higher profit in the same year, but it earned shareholders nothing extra."
description: "The cash conversion cycle tested on S&P 500 companies from 1998 to 2024: retailers against manufacturers, profitability within a company, share returns and the traps."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "The cash conversion cycle counts the days a company's cash sits in stock and unpaid invoices. I measured it for the largest US companies to see how retailers and manufacturers differ, and whether a short one pays."
key_points:
  - "From 1998 to 2024 a typical S&P 500 retailer had its cash tied up for about 37 days and a machinery or aerospace maker for about 78. Both held their stock for about 69 days, but retailers are paid at the till."
  - "Companies that shortened their cycle most in a year saw their return on assets rise by about 0.6 percentage points that year. A year later the gap was small enough to be chance."
  - "Sorting the S&P 500 on the cycle earned no extra return: the shortest fifth beat the longest by 0.1 percentage points a year, a gap that could simply be chance."
cover:
  image: /assets/images/articles/cash-conversion-cycle/cover.jpg
  alt: "A black and white photograph of women in long skirts filling sacks of rice at machines under large hoppers in a warehouse."
  credit: "Automatic machines in the grocery department, Sears, Roebuck & Co., Chicago, stereograph, between about 1893 and 1920, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Automatic_machines_in_the_grocery_department,_by_Sears,_Roebuck_%26_Co.,_c._1893-1920,_from_the_Digital_Commonwealth_-_1_commonwealth_nk322r11t.jpg"
  position: "50% 45%"
  creator: "Sears, Roebuck & Co."
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1998 to 2024 a typical retailer in the S&P 500 had its cash tied up for about 37 days between paying for its goods and getting the money from its customers. A typical maker of machinery, aircraft or electrical equipment took about 78 days, twice as long. That number of days is the cash conversion cycle, which Verlyn Richards and Eugene Laughlin proposed in 1980 as a way to judge a company's liquidity by how fast its working capital turns back into cash.[^rl]

Does a shorter cycle pay? Two well-known studies say it does: Marc Deloof found that Belgian companies with fewer days of stock and unpaid invoices were more profitable, and Baolian Wang found that US shares with the shortest cycles earned more than those with the longest. In the largest US companies, the first holds within a company in the same year, and the second didn't show up at all. Across companies the longest cycles belonged to some of the most profitable sectors, but that says more about the type of business than about how well it is run.

The cycle matters because every day of it has to be financed, by the shareholders, by a bank or, when the cycle is negative, by the suppliers. I used the yearly accounts of about 540 companies that were in the S&P 500 at some point from 1998 to 2024, including those that later left it. Banks, insurers and real estate are left out, as their balance sheets work differently.

## Retailers Are Paid at the Till

The cycle has three parts. Days of inventory count how long goods sit in stock before they are sold. Days of sales outstanding count how long customers take to pay. Days of payables count how long the company itself takes to pay its suppliers. The cycle is the first two added up, minus the third.

Retailers and manufacturers held their goods for about as long, and the difference came at the other end:

{% capture code_groups %}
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

# the cash conversion cycle, its three parts, the return on assets, the sector and the industry of every company
names = ["ccc", "dio", "dso", "dpo", "roa"]
frames, profiles = {name: [] for name in names}, []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    frames["ccc"].append(toolkit.ratios.get_cash_conversion_cycle())
    frames["dio"].append(toolkit.ratios.get_days_of_inventory_outstanding())
    frames["dso"].append(toolkit.ratios.get_days_of_sales_outstanding())
    frames["dpo"].append(toolkit.ratios.get_days_of_accounts_payable_outstanding())
    frames["roa"].append(toolkit.ratios.get_return_on_assets())
    profiles.append(toolkit.get_profile().loc[["Sector", "Industry"]].T)


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


part = {name: by_year(pd.concat(frames[name])) for name in names}
profile = pd.concat(profiles)
profile = profile[~profile.index.duplicated()]


def get(name, ticker, year):
    frame = part[name]
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


retail_industries = ["Apparel - Retail", "Auto - Dealerships", "Department Stores", "Discount Stores", "Grocery Stores", "Home Improvement", "Specialty Retail"]
manufacturing_industries = ["Industrial - Machinery", "Aerospace & Defense", "Electrical Equipment & Parts", "Manufacturing - Tools & Accessories", "Auto - Parts"]

# every fiscal year from 1998 for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(1998, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        sector = profile["Sector"].get(ticker)
        if not isinstance(sector, str) or sector in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, "Sector": sector, "Industry": profile["Industry"].get(ticker),
                     **{name: get(name, ticker, year) for name in names}, "roa_next": get("roa", ticker, year + 1)})
study = pd.DataFrame(rows).replace([np.inf, -np.inf], np.nan).dropna(subset=["ccc", "dio", "dso", "dpo"])

# retailers (without the marketplaces eBay and Etsy) may report no receivables, as many sell for cash; the others must report them
retail = study["Industry"].isin(retail_industries) & ~study["Ticker"].isin(["EBAY", "ETSY"])
study = study[(study["dpo"] > 0) & ((study["dso"] > 0) | retail)].copy()
study["Group"] = np.where(retail[study.index], "Retailers", np.where(study["Industry"].isin(manufacturing_industries), "Manufacturers", None))


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1

# the median days of each part for retailers and manufacturers, and the median cycle by sector
groups = study.dropna(subset=["Group"])
by_group = groups.groupby("Group")[["dio", "dso", "dpo", "ccc"]].median()
by_sector = study.groupby("Sector")["ccc"].median().sort_values(ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="ccc-groups" src="/assets/data/article-charts.json" label="Median days of inventory, sales outstanding and payables, and the cash conversion cycle, of S&P 500 retailers and industrial manufacturers, and the median cycle by sector, fiscal years 1998 to 2024" code=code_groups mcp="For the S&P 500 members from 1998 to 2024, including companies that left the index later and leaving out financial companies and real estate, give the cash conversion cycle and the days of inventory, sales and payables outstanding from the yearly accounts. Then give the median of each over all company-years for the retailers (discount, department, apparel, grocery, home improvement and specialty stores and car dealers, without eBay and Etsy) and for the manufacturers of machinery, aerospace and defence, electrical equipment, tools and car parts, and the median cycle per sector." %}

**Both held about 69 days of stock, but a retailer waited about 5 days for its money and a manufacturer about 58.** Shoppers pay at the till or by card, while a machinery maker sends an invoice to another company and waits two months for it to be paid. Retailers also paid their own suppliers a week sooner, yet they still came out at half the cycle.

The sectors range much further. The typical healthcare company had a cycle of about 95 days, as drug and device makers keep months of stock, while energy companies and communication services, which include telecoms and the large internet companies, were at about 10 days. A cycle only means something next to companies that sell the same way.

## Retailers Shortened Their Cycle, Manufacturers Did Not

From 1998 to 2024 the retailers' cycle shortened by more than half, while the manufacturers' ended close to where it began:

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

# the cash conversion cycle, its three parts, the return on assets, the sector and the industry of every company
names = ["ccc", "dio", "dso", "dpo", "roa"]
frames, profiles = {name: [] for name in names}, []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    frames["ccc"].append(toolkit.ratios.get_cash_conversion_cycle())
    frames["dio"].append(toolkit.ratios.get_days_of_inventory_outstanding())
    frames["dso"].append(toolkit.ratios.get_days_of_sales_outstanding())
    frames["dpo"].append(toolkit.ratios.get_days_of_accounts_payable_outstanding())
    frames["roa"].append(toolkit.ratios.get_return_on_assets())
    profiles.append(toolkit.get_profile().loc[["Sector", "Industry"]].T)


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


part = {name: by_year(pd.concat(frames[name])) for name in names}
profile = pd.concat(profiles)
profile = profile[~profile.index.duplicated()]


def get(name, ticker, year):
    frame = part[name]
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


retail_industries = ["Apparel - Retail", "Auto - Dealerships", "Department Stores", "Discount Stores", "Grocery Stores", "Home Improvement", "Specialty Retail"]
manufacturing_industries = ["Industrial - Machinery", "Aerospace & Defense", "Electrical Equipment & Parts", "Manufacturing - Tools & Accessories", "Auto - Parts"]

# every fiscal year from 1998 for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(1998, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        sector = profile["Sector"].get(ticker)
        if not isinstance(sector, str) or sector in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, "Sector": sector, "Industry": profile["Industry"].get(ticker),
                     **{name: get(name, ticker, year) for name in names}, "roa_next": get("roa", ticker, year + 1)})
study = pd.DataFrame(rows).replace([np.inf, -np.inf], np.nan).dropna(subset=["ccc", "dio", "dso", "dpo"])

# retailers (without the marketplaces eBay and Etsy) may report no receivables, as many sell for cash; the others must report them
retail = study["Industry"].isin(retail_industries) & ~study["Ticker"].isin(["EBAY", "ETSY"])
study = study[(study["dpo"] > 0) & ((study["dso"] > 0) | retail)].copy()
study["Group"] = np.where(retail[study.index], "Retailers", np.where(study["Industry"].isin(manufacturing_industries), "Manufacturers", None))


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1

# the median cycle per fiscal year for retailers, manufacturers and all members
groups = study.dropna(subset=["Group"])
trend = groups.groupby(["Year", "Group"])["ccc"].median().unstack()
trend["All members"] = study.groupby("Year")["ccc"].median()
```
{% endcapture %}
{% include ft-chart.html id="ccc-trend" src="/assets/data/article-charts.json" label="Median cash conversion cycle of S&P 500 retailers, industrial manufacturers and all non-financial members by fiscal year, 1998 to 2024" code=code_trend mcp="For the S&P 500 members from 1998 to 2024, including companies that left the index later and leaving out financial companies and real estate, give the cash conversion cycle from the yearly accounts, and per fiscal year the median for the retailers, for the manufacturers of machinery, aerospace and defence, electrical equipment, tools and car parts, and for all members." %}

**From 1998 to 2024 the typical retailer's cycle fell from about 49 days to about 23, and the typical manufacturer's went from about 87 days to 85.** Across all members the median hardly moved, from about 49 days to 43.

The retailers' cycle shortened slowly until 2019, when it was about 31 days. In 2021, when spending on goods jumped and [supply chains could not keep up](/articles/supply-chain-crisis-2021), they sold their stock faster than they could replace it, and the typical cycle fell to about 9 days before settling in the low twenties. Manufacturers went the other way. They built up stock during and after the shortages, and their cycle lengthened from about 64 days in 2017 to 85 in 2024. That is my reading of the timing; the data shows the days, not the reason.

## A Shorter Cycle Goes With Higher Profit in the Same Company

Deloof studied about 1,000 large Belgian companies from 1992 to 1996 and concluded that managers can raise profitability by cutting the days of receivables and inventory, and that less profitable companies wait longer to pay their bills.[^deloof] To test it I used the return on assets, the yearly profit on each dollar of a company's assets.

Comparing companies with each other turns the picture around. The fifth with the longest cycle earned about 7.8% on its assets, against about 5.7% for the fifth with the shortest, which is mostly a matter of sector: drugmakers have long cycles and high margins. Within each sector the gap shrinks to less than a percentage point. The fair test follows the same company from year to year, and there the textbook link shows up clearly:

{% capture code_profit %}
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

# the cash conversion cycle, its three parts, the return on assets, the sector and the industry of every company
names = ["ccc", "dio", "dso", "dpo", "roa"]
frames, profiles = {name: [] for name in names}, []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    frames["ccc"].append(toolkit.ratios.get_cash_conversion_cycle())
    frames["dio"].append(toolkit.ratios.get_days_of_inventory_outstanding())
    frames["dso"].append(toolkit.ratios.get_days_of_sales_outstanding())
    frames["dpo"].append(toolkit.ratios.get_days_of_accounts_payable_outstanding())
    frames["roa"].append(toolkit.ratios.get_return_on_assets())
    profiles.append(toolkit.get_profile().loc[["Sector", "Industry"]].T)


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


part = {name: by_year(pd.concat(frames[name])) for name in names}
profile = pd.concat(profiles)
profile = profile[~profile.index.duplicated()]


def get(name, ticker, year):
    frame = part[name]
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


retail_industries = ["Apparel - Retail", "Auto - Dealerships", "Department Stores", "Discount Stores", "Grocery Stores", "Home Improvement", "Specialty Retail"]
manufacturing_industries = ["Industrial - Machinery", "Aerospace & Defense", "Electrical Equipment & Parts", "Manufacturing - Tools & Accessories", "Auto - Parts"]

# every fiscal year from 1998 for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(1998, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        sector = profile["Sector"].get(ticker)
        if not isinstance(sector, str) or sector in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, "Sector": sector, "Industry": profile["Industry"].get(ticker),
                     **{name: get(name, ticker, year) for name in names}, "roa_next": get("roa", ticker, year + 1)})
study = pd.DataFrame(rows).replace([np.inf, -np.inf], np.nan).dropna(subset=["ccc", "dio", "dso", "dpo"])

# retailers (without the marketplaces eBay and Etsy) may report no receivables, as many sell for cash; the others must report them
retail = study["Industry"].isin(retail_industries) & ~study["Ticker"].isin(["EBAY", "ETSY"])
study = study[(study["dpo"] > 0) & ((study["dso"] > 0) | retail)].copy()
study["Group"] = np.where(retail[study.index], "Retailers", np.where(study["Industry"].isin(manufacturing_industries), "Manufacturers", None))


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1

# the median return on assets by fifth on the cycle, across all members and within each sector
across = study.dropna(subset=["roa"]).copy()
across["Fifth"] = across.groupby("Year")["ccc"].transform(fifths)
all_members = across.groupby(["Year", "Fifth"])["roa"].median().unstack().mean()
across["Sector fifth"] = across.groupby(["Year", "Sector"])["ccc"].transform(lambda values: fifths(values) if len(values) >= 5 else np.nan)
within_sector = across.dropna(subset=["Sector fifth"]).groupby(["Year", "Sector fifth"])["roa"].median().unstack().mean()

# the same company: fifths on the change in its cycle over the year, and the change in its return on assets that year and the next
across["Cycle change"] = [get("ccc", t, y) - get("ccc", t, y - 1) for t, y in zip(across["Ticker"], across["Year"])]
across["Return on assets change"] = [get("roa", t, y) - get("roa", t, y - 1) for t, y in zip(across["Ticker"], across["Year"])]
across["Change next year"] = across["roa_next"] - across["roa"]
change = across.replace([np.inf, -np.inf], np.nan).dropna(subset=["Cycle change", "Return on assets change"])
change["Change fifth"] = change.groupby("Year")["Cycle change"].transform(fifths)
same_year = change.groupby(["Year", "Change fifth"])["Return on assets change"].median().unstack().mean()
next_year = change.dropna(subset=["Change next year"]).groupby(["Year", "Change fifth"])["Change next year"].median().unstack().mean()
```
{% endcapture %}
{% include ft-chart.html id="ccc-profit" src="/assets/data/article-charts.json" label="Change in return on assets in the same and the next fiscal year by fifth on the change in the cash conversion cycle, and median return on assets by fifth on the cycle, S&P 500 non-financial members, fiscal years 1998 to 2024" code=code_profit mcp="For the S&P 500 members from 1998 to 2024, including companies that left the index later and leaving out financial companies and real estate, give the cash conversion cycle and the return on assets from the yearly accounts. Each year, sort the members into five equal groups on the change in their cycle over the year and give per group the median change in return on assets in that year and the next. Then sort them each year into five groups on the cycle itself, across all members and within each sector, and give the median return on assets per group." %}

**Companies that shortened their cycle the most in a year saw their return on assets rise by about 0.6 percentage points that year, and those that lengthened it the most saw it fall by about as much.** That difference is too large to be chance. A year later, though, the gap was small and could simply be chance.

So a shorter cycle and a higher profit come together, and the data can't say that cutting days raises profit later. My reading is that a good year does both: sales rise, stock leaves the shelves faster and the profit goes up. A bad year runs the other way, which is also how Deloof read his finding on payables.

## The Market Paid Nothing Extra for a Short Cycle

Wang found that buying the tenth of US shares with the shortest cycles and selling the tenth with the longest earned 5% to 7% a year more than a standard risk model explains, and that the effect remains in large companies.[^wang] To test it on the S&P 500, I sorted the members each year into five groups on their cycle and measured their return over the year from 1 May after the accounts, against the average member. The shortest cycles did no better than the longest:

{% capture code_returns %}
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

# the cash conversion cycle, its three parts, the return on assets, the sector and the industry of every company
names = ["ccc", "dio", "dso", "dpo", "roa"]
frames, profiles = {name: [] for name in names}, []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    frames["ccc"].append(toolkit.ratios.get_cash_conversion_cycle())
    frames["dio"].append(toolkit.ratios.get_days_of_inventory_outstanding())
    frames["dso"].append(toolkit.ratios.get_days_of_sales_outstanding())
    frames["dpo"].append(toolkit.ratios.get_days_of_accounts_payable_outstanding())
    frames["roa"].append(toolkit.ratios.get_return_on_assets())
    profiles.append(toolkit.get_profile().loc[["Sector", "Industry"]].T)


def by_year(frame):
    frame = frame[~frame.index.duplicated()]
    frame.columns = [int(str(year)) for year in frame.columns]
    return frame


part = {name: by_year(pd.concat(frames[name])) for name in names}
profile = pd.concat(profiles)
profile = profile[~profile.index.duplicated()]


def get(name, ticker, year):
    frame = part[name]
    return frame.at[ticker, year] if ticker in frame.index and year in frame.columns else np.nan


retail_industries = ["Apparel - Retail", "Auto - Dealerships", "Department Stores", "Discount Stores", "Grocery Stores", "Home Improvement", "Specialty Retail"]
manufacturing_industries = ["Industrial - Machinery", "Aerospace & Defense", "Electrical Equipment & Parts", "Manufacturing - Tools & Accessories", "Auto - Parts"]

# every fiscal year from 1998 for the members at the end of April of the next year, outside financial companies and real estate
rows = []
for year in range(1998, 2025):
    for ticker in members.get(f"{year + 1}-04", set()):
        sector = profile["Sector"].get(ticker)
        if not isinstance(sector, str) or sector in ["", "Financial Services", "Real Estate"]:
            continue
        rows.append({"Ticker": ticker, "Year": year, "Sector": sector, "Industry": profile["Industry"].get(ticker),
                     **{name: get(name, ticker, year) for name in names}, "roa_next": get("roa", ticker, year + 1)})
study = pd.DataFrame(rows).replace([np.inf, -np.inf], np.nan).dropna(subset=["ccc", "dio", "dso", "dpo"])

# retailers (without the marketplaces eBay and Etsy) may report no receivables, as many sell for cash; the others must report them
retail = study["Industry"].isin(retail_industries) & ~study["Ticker"].isin(["EBAY", "ETSY"])
study = study[(study["dpo"] > 0) & ((study["dso"] > 0) | retail)].copy()
study["Group"] = np.where(retail[study.index], "Retailers", np.where(study["Industry"].isin(manufacturing_industries), "Manufacturers", None))


def fifths(values):
    return pd.qcut(values.rank(method="first"), 5, labels=False) + 1

# the daily returns of every company, with dividends
returns = []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1987-01-01", end_date="2025-12-31", benchmark_ticker=None)
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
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

# the return over the year from 1 May after the fiscal year, against the average member
excess = {}
for ticker, year in zip(study["Ticker"], study["Year"]):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    if year > 2023 or ticker not in returns.columns or returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
        continue
    own = (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1
    excess[(ticker, year)] = own - ((1 + average.iloc[i : i + 252]).prod() - 1)
priced = study.assign(Excess=[excess.get(key, np.nan) for key in zip(study["Ticker"], study["Year"])]).dropna(subset=["Excess"])

# the average return per fifth on the cycle, and the shortest minus the longest fifth each year
priced["Fifth"] = priced.groupby("Year")["ccc"].transform(fifths)
by_fifth = priced.groupby(["Year", "Fifth"])["Excess"].mean().unstack()
shortest_minus_longest = by_fifth[1] - by_fifth[5]
```
{% endcapture %}
{% include ft-chart.html id="ccc-returns" src="/assets/data/article-charts.json" label="Return in the year after the accounts by fifth on the cash conversion cycle, against the equally weighted average member, and the shortest minus the longest fifth each year, S&P 500 non-financial members, fiscal years 1998 to 2023" code=code_returns mcp="For the S&P 500 members from 1998 to 2023, including companies that left the index later and leaving out financial companies and real estate, take the cash conversion cycle from the yearly accounts. Each year, sort the members into five equal groups on it and give per group the average total return over the year from 1 May of the next year minus that of the equally weighted average member, and the shortest minus the longest group for each year." %}

**The fifth with the shortest cycle earned 0.1 percentage points a year more than the fifth with the longest, a gap that could simply be chance.** The shortest fifth came out ahead in 11 of the 26 years, and the lead it had for the accounts up to 2010 turned into a loss of about the same size after that. Sorting into tenths, as Wang did, or within each sector gives the same answer.

The sort, the benchmark and the set of companies differ from Wang's: this test covers only S&P 500 members, compares yearly returns with the average member and doesn't adjust for other risk factors. It doesn't overturn his result, but among S&P 500 members over these years the spread didn't show up.

## A Long Cycle Can Be a Loan Book or a Grounded Plane

The cycle is a ratio of three balance sheet items, and each can be something other than what the formula assumes. Two of the largest US companies ran their cycles far below zero for most of these years, and two others far above:

{% capture code_traps %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL", "AMZN", "CAT", "BA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1996-01-01", end_date="2025-12-31", benchmark_ticker=None)

cycle = toolkit.ratios.get_cash_conversion_cycle()
cycle = cycle.loc[:, "1998":"2024"]
```
{% endcapture %}
{% include ft-chart.html id="ccc-traps" src="/assets/data/article-charts.json" label="Cash conversion cycle of Apple, Amazon, Caterpillar and Boeing, fiscal years 1998 to 2024" code=code_traps mcp="Give the cash conversion cycle of Apple, Amazon, Caterpillar and Boeing from the yearly accounts for 1998 to 2024." %}

**Apple's cycle was about minus 73 days in 2024 and Boeing's about plus 398.** A negative cycle means suppliers finance the business: Apple holds little stock and pays for its components long after its customers have paid it. That cash comes back out when sales shrink, so a negative cycle is a source of funding that can turn. Next to that, some companies stretch their payables through supplier finance, in which a bank pays the supplier early and the company pays the bank later, which lengthens the days to pay without changing the business.

Caterpillar's cycle of about 184 days is long because its receivables include the loans its finance arm makes to the customers who buy its machines. Boeing's cycle was about 44 days in 2008. After the 737 MAX was grounded in 2019, following two crashes, [it kept building planes it could not deliver](/articles/boeing-737-max-grounding), and those sat in its inventory.

How retailers are counted changes the number a little. About one in five retail company-years shows no receivables at all, as many retailers are paid in cash or by card. Counting only the retailers that do report receivables, their median cycle is about 33 days instead of 37, which makes the gap with manufacturers slightly larger.

## What This Means for a Working Capital Analysis

The textbook says that cash tied up in stock and unpaid invoices has to be financed, so a shorter cycle frees cash, and that well-run working capital goes with higher profit. The data for the largest US companies agrees within a company: the years in which the cycle shortened were the years in which profit rose. Across companies the cycle mostly measures the type of business, which is why the sectors with the longest cycles were not the least profitable.

For an analyst, my reading is that the cycle is best compared within a sector and against the company's own past, and read as a description of the year it covers. A cycle that lengthens because stock piles up while sales slow is a warning about that year. A long cycle should be checked for a finance arm or undelivered products before it is read as slow collection or excess stock. A short or negative one shows who finances the business, and supplier finance can make it look shorter than the trade terms are. And in the S&P 500 from 1999 to 2025, the shares of the companies with the shortest cycles earned no more than the rest.

[^rl]: [Richards, V. D., and Laughlin, E. J. (1980). A Cash Conversion Cycle Approach to Liquidity Analysis. Financial Management, 9(1)](https://doi.org/10.2307/3665310){:target="_blank"}
[^deloof]: [Deloof, M. (2003). Does Working Capital Management Affect Profitability of Belgian Firms? Journal of Business Finance & Accounting, 30(3-4), 573-588](https://doi.org/10.1111/1468-5957.00008){:target="_blank"}
[^wang]: [Wang, B. (2019). The Cash Conversion Cycle Spread. Journal of Financial Economics, 133(2), 472-497](https://doi.org/10.1016/j.jfineco.2019.02.008){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from December 1989 to November 2025 come from the dated index changes published by FinancialModelingPrep, as do the yearly financial statements, the company sectors and industries, and the daily prices, adjusted for splits and dividends. Data to 31 December 2025.

**How the series is built.** Days of inventory are the average of the inventory at the start and end of the year over the cost of goods sold, times 365; days of sales outstanding are the average receivables over revenue, times 365; days of payables are the average payables over the cost of goods sold, times 365. The cash conversion cycle is the days of inventory plus the days of sales outstanding minus the days of payables. A company counts for a fiscal year when it was a member at the end of April of the next year, when almost every annual report is out. Financial companies and real estate are left out. Retailers are the members in the retail industries of the company profiles without the marketplaces eBay and Etsy (36 companies); manufacturers are those in machinery, aerospace and defence, electrical equipment, tools and car parts (54 companies).

**What I did to it.** The test starts with fiscal 1998, because before that the receivables are missing for about a third of the members. A company-year needs reported payables, and reported receivables except for retailers, where none is often the real figure. That leaves 8,249 company-years of 540 companies, between 195 and 399 a year. Every figure is a median over the members of the year, or over all company-years for the groups and sectors. The fifths are formed each year and the median or average per fifth is averaged over the years. In the same company, the fifth that shortened its cycle most minus the fifth that lengthened it most is 1.19 percentage points of return on assets in the same year (t-value 6.4) and 0.23 in the next year (t-value 1.6). Across all members the shortest minus the longest fifth is -2.1 percentage points (t-value -8.0) and within sectors -0.7 (t-value -2.2). The return over the year from 1 May is set against the equally weighted average member over the same days; the shortest minus the longest fifth is +0.1 percentage points a year (t-value 0.0), +2.2 for the accounts of 1998 to 2010 and -2.0 for 2011 to 2023, +0.7 for tenths (t-value 0.3) and -0.2 within sectors (t-value -0.1). Price errors are removed as in the [lottery stocks article](/articles/lottery-stocks-skewness).

**Limits.** Each company's profile gives one sector and industry for all years, so a company that changed its business carries its later label throughout. The year-end balances of retailers, many of which close their year in late January, catch their stock at its lowest. Receivables of companies with a finance arm include customer loans. Many members of the late 1990s have no accounts in the data, so those years rest on the companies that survived. The test covers large US companies only.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the [cash conversion cycle](/projects/financetoolkit/docs/ratios/cash-conversion-cycle) and its three parts, the return on assets, the company profiles and the daily prices. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Richards, V. D., and Laughlin, E. J. (1980). [A Cash Conversion Cycle Approach to Liquidity Analysis](https://doi.org/10.2307/3665310){:target="_blank"}. Financial Management, 9(1).
- Deloof, M. (2003). [Does Working Capital Management Affect Profitability of Belgian Firms?](https://doi.org/10.1111/1468-5957.00008){:target="_blank"}. Journal of Business Finance & Accounting, 30(3-4), 573-588.
- Wang, B. (2019). [The Cash Conversion Cycle Spread](https://doi.org/10.1016/j.jfineco.2019.02.008){:target="_blank"}. Journal of Financial Economics, 133(2), 472-497.

{% include ft-charts-script.html %}
