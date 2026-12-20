---
title: "Did the Dogs of the Dow Beat the Dow?"
seo_title: "Dogs of the Dow Returns Tested From 2000 to 2025"
date: 2028-10-19 15:00:00 +0200
last_modified_at: 2028-10-19
permalink: /articles/dogs-of-the-dow
excerpt: "From 2010 to 2025, the ten highest-yielding Dow stocks returned 11.8% a year, against 12.4% for all Dow members. Their lead in the 2000s rests on data that misses three members of that decade."
description: "The Dogs of the Dow tested on the members of the Dow from 2000 to 2025: returns against the Dow, the year before each pick, dividend traps, taxes and survivors."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Buy the ten Dow stocks with the highest dividend yields at the end of the year, hold them for a year, and repeat. It is one of the best-known rules in investing, and simple enough to check member by member."
key_points:
  - "From 2010 to 2025, the years for which the data is close to complete, the ten highest yields returned 11.8% a year, against 12.4% for all members at equal weights and for the Dow fund."
  - "In 20 of 26 years the dogs had lagged the rest of the Dow in the year before they were picked: the rule buys large companies that have fallen out of favour."
  - "The dogs led by about 3 points a year in the 2000s, but that result can't be relied on: three members of that decade, General Motors, Kodak and the old AT&T, have no prices in the data."
cover:
  image: /assets/images/articles/dogs-of-the-dow/cover.jpg
  alt: "A painting of seven dogs playing poker around a green table under a red lamp, while a bulldog passes an ace of clubs under the table to the dog next to it."
  credit: "A Friend in Need, Cassius Marcellus Coolidge, 1903, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:A_Friend_in_Need_1903_C.M.Coolidge.jpg"
  position: "50% 55%"
  creator: "Cassius Marcellus Coolidge"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of 1999 Philip Morris had the highest dividend yield in the Dow Jones Industrial Average, about 8%, after a year in which its shares had lost more than half their value. In 2000, with dividends, they roughly doubled. Picks like that made the Dogs of the Dow famous: at the end of each year, buy the ten Dow members with the highest dividend yields, hold them at equal weights for a year, and repeat.

Did the rule beat the Dow? From 2010 to 2025, the years for which the data is close to complete, it did not. The ten highest yields returned 11.8% a year, against 12.4% for all members held at equal weights, and the same for the fund that follows the Dow. Over the whole stretch from 2000 the dogs were ahead by almost a point a year, but that lead came from the 2000s, a decade for which the data misses three members. The question matters because the rule is the simplest form of buying high-yield, out-of-favour shares, which many income funds do in one way or another. I use the members of the Dow at the end of every year from 1999 and their prices and dividends to 2025. The test covers one rule on thirty large companies over 26 years: it does not question that dividends are a large part of what shares return, or the long-run premium of cheap shares found across thousands of companies.

## A Rule From a 1991 Book

Michael O'Higgins made the rule popular in Beating the Dow, written with John Downes and published in 1991.[^ohiggins] The thinking is that the Dow holds large, established companies that rarely go under. A high yield then usually means a price that has fallen for reasons that pass, and buying the ten highest yields means buying the blue chips that are out of favour and waiting for them to recover.

The academic tests came soon after. Grant McQueen, Kay Shields and Steven Thorley found that from 1946 to 1995 the ten highest yields earned more than all thirty Dow stocks, but not once their higher risk, the extra trading and the tax on their larger dividends were counted.[^mst] Mark Hirschey reached the same verdict for 1961 to 1998: after taxes and trading costs, the dogs did about as well as the Dow.[^hirschey] The textbook reason to doubt the rule is older still. Merton Miller and Franco Modigliani showed in 1961 that, in a market without taxes and trading costs, how a company splits its profit between dividends and reinvestment does not change what its shares are worth.[^mm] A high yield on its own is then no reason to expect a higher return.

I compare the dogs with all members held at equal weights, because the rule also gives each of its ten the same weight. Since 2010 the high yields fell a little short:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# the Dow members at the end of each year, rebuilt from the dated index changes
discovery = Discovery(api_key=API_KEY)
members = {year: list(discovery.get_index_constituents("Dow Jones", date=f"{year}-12-31").index) for year in range(1999, 2025)}

# DowDuPont trades as DD in the price data and the old Alcoa as AA; DuPont is left out before its 2017 merger
renamed = {"DWDP": "DD", "HWM": "AA"}
members = {
    year: [t if (t == "HWM" and year >= 2016) else renamed.get(t, t) for t in names if not (t == "DD" and year < 2017)]
    for year, names in members.items()
}
tickers = sorted(set(sum(members.values(), [])) | {"DIA"})

# prices and dividends from Yahoo Finance, and Walgreens, which is missing from Yahoo Finance, from FinancialModelingPrep
toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
walgreens = Toolkit(["WBA"], api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None)
data = toolkit.get_historical_data(period="daily")
extra = walgreens.get_historical_data(period="daily")
close, adjusted, dividends = (
    data[field].drop(columns="WBA", errors="ignore").join(extra[field].squeeze().rename("WBA"), how="outer")
    for field in ["Close", "Adj Close", "Dividends"]
)
for frame in (close, adjusted, dividends):
    frame.index = frame.index.to_timestamp()
close, dividends = close.replace(0, np.nan), dividends.fillna(0)


def regular_dividend(ticker, year):
    """The latest regular payment of the year times the number of payments, without one-off payments."""
    end = pd.Timestamp(f"{year}-12-31")
    paid = dividends[ticker].loc[end - pd.DateOffset(years=3) : end]
    paid = paid[paid > 0]
    usual = np.array([np.median(paid.values[max(0, i - 8) : i] if i else paid.values[:8]) for i in range(len(paid))])
    regular = paid[(paid.values <= 2 * usual) & (paid.index > end - pd.DateOffset(years=1))]
    return len(regular) * regular.iloc[-1] if len(regular) else 0.0


# each year-end: the ten members with the highest yield, held at equal weights for the next year
year_close = close.groupby(close.index.year).last()
year_total = adjusted.groupby(adjusted.index.year).last()
rows = {}
for year, names in members.items():
    returns = year_total.loc[year + 1] / year_total.loc[year] - 1
    before = year_total.loc[year] / year_total.loc[year - 1] - 1
    yields = pd.Series({t: regular_dividend(t, year) / year_close.at[year, t] for t in names if t in close.columns}, dtype=float)
    yields = yields[yields.notna() & returns.reindex(yields.index).notna()]
    dogs = yields.nlargest(10).index
    rows[year + 1] = {
        "Dogs": returns[dogs].mean(),
        "All members": returns[yields.index].mean(),
        "Dow fund": returns["DIA"],
        "Dogs, year before": before[dogs].mean(),
        "All members, year before": before[yields.index].mean(),
        "Dogs yield": yields[dogs].mean(),
        "All members yield": yields.mean(),
    }
results = pd.DataFrame(rows).T

# growth of $1 from the end of 2009, from when the data is close to complete
growth = (1 + results.loc[2010:, ["Dogs", "All members", "Dow fund"]]).cumprod()
per_year = growth.iloc[-1] ** (1 / len(growth)) - 1
print(growth.iloc[-1].round(2), per_year.round(4))
```
{% endcapture %}
{% include ft-chart.html id="dot-growth" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the ten highest-yielding Dow stocks, all Dow members and the Dow fund, 2009 to 2025" code=code_growth mcp="Which ten members of the Dow Jones Industrial Average had the highest dividend yield on 31 December 2024, and what was the 2025 total return of each of them, of all thirty members and of DIA?" %}

**A dollar in the ten highest yields at the end of 2009 grew to about $6.00 by the end of 2025, against about $6.50 in all members.** The dogs were ahead in 7 of those 16 years, and the gap between them and the rest swung far more from year to year than its small average, so the shortfall could simply be chance. Their returns also swung about as much as those of the whole Dow, so the rule did not buy a calmer ride either.

## The Lead Belonged to the 2000s

The rule's best years came right after the dot-com bubble burst in 2000, when technology shares fell for almost three years:

{% capture code_gap %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# the Dow members at the end of each year, rebuilt from the dated index changes
discovery = Discovery(api_key=API_KEY)
members = {year: list(discovery.get_index_constituents("Dow Jones", date=f"{year}-12-31").index) for year in range(1999, 2025)}

# DowDuPont trades as DD in the price data and the old Alcoa as AA; DuPont is left out before its 2017 merger
renamed = {"DWDP": "DD", "HWM": "AA"}
members = {
    year: [t if (t == "HWM" and year >= 2016) else renamed.get(t, t) for t in names if not (t == "DD" and year < 2017)]
    for year, names in members.items()
}
tickers = sorted(set(sum(members.values(), [])) | {"DIA"})

# prices and dividends from Yahoo Finance, and Walgreens, which is missing from Yahoo Finance, from FinancialModelingPrep
toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
walgreens = Toolkit(["WBA"], api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None)
data = toolkit.get_historical_data(period="daily")
extra = walgreens.get_historical_data(period="daily")
close, adjusted, dividends = (
    data[field].drop(columns="WBA", errors="ignore").join(extra[field].squeeze().rename("WBA"), how="outer")
    for field in ["Close", "Adj Close", "Dividends"]
)
for frame in (close, adjusted, dividends):
    frame.index = frame.index.to_timestamp()
close, dividends = close.replace(0, np.nan), dividends.fillna(0)


def regular_dividend(ticker, year):
    """The latest regular payment of the year times the number of payments, without one-off payments."""
    end = pd.Timestamp(f"{year}-12-31")
    paid = dividends[ticker].loc[end - pd.DateOffset(years=3) : end]
    paid = paid[paid > 0]
    usual = np.array([np.median(paid.values[max(0, i - 8) : i] if i else paid.values[:8]) for i in range(len(paid))])
    regular = paid[(paid.values <= 2 * usual) & (paid.index > end - pd.DateOffset(years=1))]
    return len(regular) * regular.iloc[-1] if len(regular) else 0.0


# each year-end: the ten members with the highest yield, held at equal weights for the next year
year_close = close.groupby(close.index.year).last()
year_total = adjusted.groupby(adjusted.index.year).last()
rows = {}
for year, names in members.items():
    returns = year_total.loc[year + 1] / year_total.loc[year] - 1
    before = year_total.loc[year] / year_total.loc[year - 1] - 1
    yields = pd.Series({t: regular_dividend(t, year) / year_close.at[year, t] for t in names if t in close.columns}, dtype=float)
    yields = yields[yields.notna() & returns.reindex(yields.index).notna()]
    dogs = yields.nlargest(10).index
    rows[year + 1] = {
        "Dogs": returns[dogs].mean(),
        "All members": returns[yields.index].mean(),
        "Dow fund": returns["DIA"],
        "Dogs, year before": before[dogs].mean(),
        "All members, year before": before[yields.index].mean(),
        "Dogs yield": yields[dogs].mean(),
        "All members yield": yields.mean(),
    }
results = pd.DataFrame(rows).T

# each year's return of the ten highest yields minus that of all members
gap = results["Dogs"] - results["All members"]
t_value = gap.loc[2010:].mean() / (gap.loc[2010:].std() / len(gap.loc[2010:]) ** 0.5)
print(gap.round(4), (gap.loc[2010:] > 0).sum(), round(t_value, 2))
```
{% endcapture %}
{% include ft-chart.html id="dot-gap" src="/assets/data/article-charts.json" label="Return of the ten highest-yielding Dow stocks minus all Dow members, each year from 2000 to 2025" code=code_gap mcp="For each year from 2009 to 2024, which ten members of the Dow Jones Industrial Average had the highest dividend yield on the last trading day, and how much more or less did they return at equal weights in the next year than all members?" %}

**From 2000 to 2009 the dogs returned about 5.7% a year, against 2.7% for all members, and were ahead in seven of the ten years.** In the bust the old-economy companies with high yields, a tobacco company, oil companies, industrials and banks, held up far better than the technology shares the Dow had added in 1999.

That decade is also where the data is weakest. Three members of those years have no prices in it: General Motors, which went bankrupt in 2009, Kodak, whose film business was shrinking, and the old AT&T, which SBC bought in 2005. They are left out of the dogs and of the average of all members alike, so the result of the 2000s could be off in either direction: too high in a year one of them would have been a dog, too low in a year it would only have pulled down the rest. With three of thirty companies missing, the lead of that decade can't be relied on.

After 2010 it went the other way. The dogs stayed slightly ahead until 2017, and from 2018 to 2025 they fell behind by about two points a year. The rule kept holding telecoms, oil companies and drugmakers, while much of the Dow's gain came from companies that pay small dividends or none, such as Apple, Microsoft and, from 2024, Nvidia and Amazon. That is my reading of the picks, as the data shows the gap but not its cause. In 2020, the year oil prices collapsed in the pandemic, Exxon Mobil and Chevron were among the dogs and lost about a third and a quarter of their value.

## The Dogs Were Last Year's Laggards

A yield is the dividend divided by the price, so it rises when the price falls. In most years the ten picks had done worse than the rest of the Dow in the year before:

{% capture code_before %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# the Dow members at the end of each year, rebuilt from the dated index changes
discovery = Discovery(api_key=API_KEY)
members = {year: list(discovery.get_index_constituents("Dow Jones", date=f"{year}-12-31").index) for year in range(1999, 2025)}

# DowDuPont trades as DD in the price data and the old Alcoa as AA; DuPont is left out before its 2017 merger
renamed = {"DWDP": "DD", "HWM": "AA"}
members = {
    year: [t if (t == "HWM" and year >= 2016) else renamed.get(t, t) for t in names if not (t == "DD" and year < 2017)]
    for year, names in members.items()
}
tickers = sorted(set(sum(members.values(), [])) | {"DIA"})

# prices and dividends from Yahoo Finance, and Walgreens, which is missing from Yahoo Finance, from FinancialModelingPrep
toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
walgreens = Toolkit(["WBA"], api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None)
data = toolkit.get_historical_data(period="daily")
extra = walgreens.get_historical_data(period="daily")
close, adjusted, dividends = (
    data[field].drop(columns="WBA", errors="ignore").join(extra[field].squeeze().rename("WBA"), how="outer")
    for field in ["Close", "Adj Close", "Dividends"]
)
for frame in (close, adjusted, dividends):
    frame.index = frame.index.to_timestamp()
close, dividends = close.replace(0, np.nan), dividends.fillna(0)


def regular_dividend(ticker, year):
    """The latest regular payment of the year times the number of payments, without one-off payments."""
    end = pd.Timestamp(f"{year}-12-31")
    paid = dividends[ticker].loc[end - pd.DateOffset(years=3) : end]
    paid = paid[paid > 0]
    usual = np.array([np.median(paid.values[max(0, i - 8) : i] if i else paid.values[:8]) for i in range(len(paid))])
    regular = paid[(paid.values <= 2 * usual) & (paid.index > end - pd.DateOffset(years=1))]
    return len(regular) * regular.iloc[-1] if len(regular) else 0.0


# each year-end: the ten members with the highest yield, held at equal weights for the next year
year_close = close.groupby(close.index.year).last()
year_total = adjusted.groupby(adjusted.index.year).last()
rows = {}
for year, names in members.items():
    returns = year_total.loc[year + 1] / year_total.loc[year] - 1
    before = year_total.loc[year] / year_total.loc[year - 1] - 1
    yields = pd.Series({t: regular_dividend(t, year) / year_close.at[year, t] for t in names if t in close.columns}, dtype=float)
    yields = yields[yields.notna() & returns.reindex(yields.index).notna()]
    dogs = yields.nlargest(10).index
    rows[year + 1] = {
        "Dogs": returns[dogs].mean(),
        "All members": returns[yields.index].mean(),
        "Dow fund": returns["DIA"],
        "Dogs, year before": before[dogs].mean(),
        "All members, year before": before[yields.index].mean(),
        "Dogs yield": yields[dogs].mean(),
        "All members yield": yields.mean(),
    }
results = pd.DataFrame(rows).T

# how the dogs did in the year before they were picked, against all members
lag = results["Dogs, year before"] - results["All members, year before"]
lag.index = lag.index - 1  # the year of the return, before the pick at its end
print(lag.round(4), (lag < 0).sum(), results[["Dogs, year before", "All members, year before"]].mean().round(4))
```
{% endcapture %}
{% include ft-chart.html id="dot-before" src="/assets/data/article-charts.json" label="Return of the ten highest-yielding Dow stocks minus all Dow members in the year before they were picked, 1999 to 2024" code=code_before mcp="For each year from 2009 to 2024, which ten members of the Dow Jones Industrial Average had the highest dividend yield on the last trading day, and what was their total return in that same year against that of all members?" %}

**In 20 of the 26 years the dogs had trailed the other members in the year before they were picked, with an average return of about 4% against 11%.** The rule is mostly a bet that last year's laggards among large companies catch up. Dale Domian, David Louton and Charles Mossman found that this was how it worked before the stock market crash of October 1987, and that after it the high yields had often done well in the year before, so the rule was no longer picking real dogs.[^dlm] From 2000 the picks were laggards again, but the catch-up came in some years and not in others.

A high yield is one way to measure a cheap share, next to a low price against earnings or book value. Across thousands of companies, cheap shares did earn more than expensive ones over the long run, as a reward for risks of their own. Ten large companies a year are too few to show that premium reliably, and the Dow is far from a cross-section of the market.

## Where It Misleads: A High Yield Can Be a Falling Price

The yield on a screen uses the dividend of the past year, which the company may be about to cut. At the end of 2008, in the depth of the financial crisis, the ten highest yields averaged close to 7%:

{% capture code_yield %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# the Dow members at the end of each year, rebuilt from the dated index changes
discovery = Discovery(api_key=API_KEY)
members = {year: list(discovery.get_index_constituents("Dow Jones", date=f"{year}-12-31").index) for year in range(1999, 2025)}

# DowDuPont trades as DD in the price data and the old Alcoa as AA; DuPont is left out before its 2017 merger
renamed = {"DWDP": "DD", "HWM": "AA"}
members = {
    year: [t if (t == "HWM" and year >= 2016) else renamed.get(t, t) for t in names if not (t == "DD" and year < 2017)]
    for year, names in members.items()
}
tickers = sorted(set(sum(members.values(), [])) | {"DIA"})

# prices and dividends from Yahoo Finance, and Walgreens, which is missing from Yahoo Finance, from FinancialModelingPrep
toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")
walgreens = Toolkit(["WBA"], api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31", benchmark_ticker=None)
data = toolkit.get_historical_data(period="daily")
extra = walgreens.get_historical_data(period="daily")
close, adjusted, dividends = (
    data[field].drop(columns="WBA", errors="ignore").join(extra[field].squeeze().rename("WBA"), how="outer")
    for field in ["Close", "Adj Close", "Dividends"]
)
for frame in (close, adjusted, dividends):
    frame.index = frame.index.to_timestamp()
close, dividends = close.replace(0, np.nan), dividends.fillna(0)


def regular_dividend(ticker, year):
    """The latest regular payment of the year times the number of payments, without one-off payments."""
    end = pd.Timestamp(f"{year}-12-31")
    paid = dividends[ticker].loc[end - pd.DateOffset(years=3) : end]
    paid = paid[paid > 0]
    usual = np.array([np.median(paid.values[max(0, i - 8) : i] if i else paid.values[:8]) for i in range(len(paid))])
    regular = paid[(paid.values <= 2 * usual) & (paid.index > end - pd.DateOffset(years=1))]
    return len(regular) * regular.iloc[-1] if len(regular) else 0.0


# each year-end: the ten members with the highest yield, held at equal weights for the next year
year_close = close.groupby(close.index.year).last()
year_total = adjusted.groupby(adjusted.index.year).last()
rows = {}
for year, names in members.items():
    returns = year_total.loc[year + 1] / year_total.loc[year] - 1
    before = year_total.loc[year] / year_total.loc[year - 1] - 1
    yields = pd.Series({t: regular_dividend(t, year) / year_close.at[year, t] for t in names if t in close.columns}, dtype=float)
    yields = yields[yields.notna() & returns.reindex(yields.index).notna()]
    dogs = yields.nlargest(10).index
    rows[year + 1] = {
        "Dogs": returns[dogs].mean(),
        "All members": returns[yields.index].mean(),
        "Dow fund": returns["DIA"],
        "Dogs, year before": before[dogs].mean(),
        "All members, year before": before[yields.index].mean(),
        "Dogs yield": yields[dogs].mean(),
        "All members yield": yields.mean(),
    }
results = pd.DataFrame(rows).T

# the average yield of the ten picks and of all members at each year-end
yields = results[["Dogs yield", "All members yield"]]
yields.index = yields.index - 1
print(yields.round(4))
```
{% endcapture %}
{% include ft-chart.html id="dot-yield" src="/assets/data/article-charts.json" label="Average dividend yield of the ten highest-yielding Dow stocks and of all Dow members at each year-end, 1999 to 2024" code=code_yield mcp="What was the dividend yield of each member of the Dow Jones Industrial Average on the last trading day of each year from 2005 to 2012?" %}

**The picks for 2009 included Citigroup, Bank of America and General Electric, which all cut their dividends early that year.** Their yields were high because their prices had collapsed, and the payments behind those yields were about to shrink. Citigroup lost about half its value again in 2009, and the dogs returned about 9% that year against 24% for all members.

What counts as a dividend also moves the result. Price histories book some one-off payments as dividends: Altria's spin-off of Kraft Foods in 2007 shows up as a payment that puts its yield above 30%, and Microsoft's special dividend of 2004 as one of about 12%. I leave out every payment more than twice the usual one. Using the plain yield of the past year instead, which counts such payments and misses cuts made during the year, the rule's return from 2010 falls from 11.8% to 11.3% a year. Holding only the five highest yields instead of ten gives 12.8%, a little more than all members. A small change to the rule moves the result by about a point a year, as much as the gap the rule is meant to win.

Taxes work against the rule. From 2010 the dogs yielded about 1.4 points more than the average member, and at a tax of 15% on dividends that extra income costs about 0.2 points a year, at 30% about 0.4. Next to that, the rule replaced about two of its ten shares each year, with the trading costs and taxed gains that come with it. All returns here are before both.

## What This Means for a Dividend Screen

In the years for which the data is close to complete, the Dogs of the Dow earned about what the Dow earned, with about the same swings. That is what the textbook predicts for a rule built on the dividend yield alone, and what the earlier tests found once risk, costs and taxes were counted. The rule did shine in the early 2000s, when out-of-favour old-economy shares recovered while technology fell, but that decade rests on data that misses three of the thirty members.

For a professional, a high-yield screen of large companies is best read as a list of shares the market has marked down, each of which needs a check of whether the dividend is covered by earnings and cash flow, not as an expected return. At the end of 2008 the highest yields in the Dow belonged to banks and a conglomerate that cut their dividends early the next year. A backtest of such a rule needs every member that ever was in the index, yields cleaned of special dividends and spin-offs, and returns after the tax on the larger dividends. Without those, the result can move by half a point to a point a year, as much as the gap the rule is meant to win.

[^ohiggins]: [Michael O'Higgins with John Downes, Beating the Dow, HarperCollins, 1991](https://openlibrary.org/books/OL2219327M){:target="_blank"}
[^mst]: [Grant McQueen, Kay Shields and Steven R. Thorley, Does the "Dow-10 Investment Strategy" Beat the Dow Statistically and Economically?, Financial Analysts Journal, 1997](https://doi.org/10.2469/faj.v53.n4.2101){:target="_blank"}
[^hirschey]: [Mark Hirschey, The "Dogs of the Dow" Myth, Financial Review, 2000](https://doi.org/10.1111/j.1540-6288.2000.tb01411.x){:target="_blank"}
[^mm]: [Merton H. Miller and Franco Modigliani, Dividend Policy, Growth, and the Valuation of Shares, Journal of Business, 1961](https://doi.org/10.1086/294442){:target="_blank"}
[^dlm]: [Dale L. Domian, David A. Louton and Charles E. Mossman, The Rise and Fall of the "Dogs of the Dow", Financial Services Review, 1998](https://doi.org/10.1016/S1057-0810(99)00007-4){:target="_blank"}

### Data and method

**Source:** the members of the Dow Jones Industrial Average at the end of every year from 1999 to 2024, rebuilt by undoing the dated index changes, newest first, via FinancialModelingPrep (the changes are recorded from 1994). Daily closes, adjusted closes and dividends of the members and of DIA (SPDR Dow Jones Industrial Average ETF Trust) via Yahoo Finance, January 1998 to December 2025, and for Walgreens, which is missing from Yahoo Finance, via FinancialModelingPrep.

**How the series is built:** on the last trading day of each year the members are ranked by dividend yield, and the ten highest are held at equal weights through the next calendar year, with dividends reinvested. Adjusted closes include dividends and spin-offs. All members is every member of the year-end at equal weights. DIA follows the price-weighted Dow and is after its costs.

**What I did to it:** the yield is the latest regular dividend of the year times the number of payments in the year, over the closing price, so a cut late in the year counts. Payments more than twice the median of the eight before are left out as one-off payments (special dividends and spin-offs booked as dividends). The old Alcoa trades under AA in the data, DowDuPont under DD. DuPont is left out before its 2017 merger with Dow, because its dividends and prices before the merger are on different share bases in the data and give it a yield of 11% at the end of 2008. A member that leaves the index during the year stays in the portfolio until the year ends. The yearly gap between the dogs and all members averaged -0.6 points from 2010 to 2025 (t-value -0.3) and 0.7 points from 2000 to 2025 (t-value 0.5).

**Limits:** General Motors (a member to 2009), Kodak and the old AT&T Corp (both to 2004) have no prices and are left out of both portfolios, so the gap of the 2000s could be off in either direction. With DuPont's dividends before the merger scaled down by the break in the series at the merger (a factor of 1.55), it is never among the ten from 2010, and all members return 12.5% a year from 2010 to 2025 instead of 12.4%. Returns are before trading costs and taxes. Sixteen years with complete data are too few to tell a small gap from chance, and the Dow's thirty companies are a narrow slice of the market.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which rebuilds the members of the Dow on past dates and reads their prices and dividends ([Discovery docs](/projects/financetoolkit/docs/discovery)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Grant McQueen, Kay Shields and Steven R. Thorley, [Does the "Dow-10 Investment Strategy" Beat the Dow Statistically and Economically?](https://doi.org/10.2469/faj.v53.n4.2101){:target="_blank"} (Financial Analysts Journal, 1997), the test of the rule from 1946 to 1995 after risk, costs and taxes. Dale L. Domian, David A. Louton and Charles E. Mossman, [The Rise and Fall of the "Dogs of the Dow"](https://doi.org/10.1016/S1057-0810(99)00007-4){:target="_blank"} (Financial Services Review, 1998). [The value premium and its long drought](/articles/value-premium-drawdown), on the wider premium of cheap shares.

{% include ft-charts-script.html %}
