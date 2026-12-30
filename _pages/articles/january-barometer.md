---
title: "The January Barometer"
seo_title: "January Barometer Tested: S&P 500 From 1928 to 2025"
date: 2037-01-06 15:00:00 +0100
last_modified_at: 2037-01-06
permalink: /articles/january-barometer
excerpt: "Since 1950 the January barometer called the S&P 500's year right in 74% of years, exactly as often as saying 'up' every year. A down January came before weak years from 1950 to 2005, but not before 1950, not since 2006 and not in other markets."
description: "The January barometer tested on the S&P 500 from 1928 to 2025 and in twelve markets: no better than always saying up, and cash after a down January cost return."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "As January goes, so goes the year, according to an old market saying. Its record looks impressive until you compare it with the simplest forecast there is."
key_points:
  - "From 1950 to 2025 the January barometer called the S&P 500's year right in 74% of years, exactly as often as saying 'up' every year, and for February to December it was right less often (68% against 76%)."
  - "From 1950 to 2005 the S&P 500 rose 12.7% from February to December after an up January and fell 0.9% after a down one, but before 1950, since 2006 and in twelve other markets the gap could simply be chance."
  - "After a down January the US market still beat Treasury bills over the rest of the year in about half of the years, and moving to bills after one earned 9.3% a year from 1928 to 2025 against 10.0% for staying invested."
cover:
  image: /assets/images/articles/january-barometer/cover.jpg
  alt: "Engraving of the two-faced Roman god Janus in profile, one face looking left and one looking right, wearing a laurel wreath, inside a round medallion framed by ornamental strapwork."
  credit: "Bust of Janus, Philip Galle, 1573, CC0 (The Metropolitan Museum of Art, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Bust_of_Janus_surrounded_by_strapwork,_from_the_series_%27Deorum_dearumque,%27_a_set_of_images_of_deities_after_coins_in_the_collection_of_Abraham_Ortelius_MET_DP828766.jpg"
  position: "50% 45%"
  creator: "Philip Galle"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

From 1950 to 2025 the S&P 500 moved the same way in January as over the full year in 74% of years. The index rose in 74% of those years as well, so a forecaster who said "up" every year without looking at January was right just as often.

Does January tell you where the stock market goes for the rest of the year? For the S&P 500 it did for about half a century, from 1950 to 2005, when a down January came before a flat rest of the year on average. Before 1950, since 2006 and in twelve other stock markets the pattern could simply be chance, and an investor who moved to cash after a down January earned less over the century than one who stayed invested.

The textbook says that shares pay a reward for their risk over cash, and that a pattern everyone can see should not keep working. This test is about whether January's move says something about the following eleven months. It doesn't question that shares pay off: after down Januaries they still rose on average and still beat cash. I use the month-end prices of the S&P 500 from 1928, Robert Shiller's monthly data from 1871, twelve other stock indices from as far back as Yahoo Finance has them and Kenneth French's US market returns from 1926, all to December 2025.

## Saying "Up" Every Year Did as Well

The January barometer comes from Yale Hirsch, who devised it in 1972 for his Stock Trader's Almanac: when the S&P 500 rises in January, the year will be up, and when it falls, the year will be down. The Almanac reports an accuracy of about 86% since 1950, counting only what it calls major errors and leaving out flat years.[^almanac] Counting every year, and setting the barometer against a forecast that always says "up":

{% capture code_calls %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# Yahoo Finance has the index from December 1927, further back than FinancialModelingPrep
toolkit = Toolkit(["^GSPC"], start_date="1927-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="monthly")
close = historical["Close"]

# January's change, the change from the end of January to the end of December, and the full year
rows = []
for year in range(1928, 2026):
    december, january, end = close.loc[f"{year - 1}-12"], close.loc[f"{year}-01"], close.loc[f"{year}-12"]
    rows.append((year, january / december - 1, end / january - 1, end / december - 1))
years = pd.DataFrame(rows, columns=["Year", "January", "Rest", "Full year"]).set_index("Year")

# how often the barometer called it right, against saying "up" every year
for start in [1928, 1950]:
    x = years.loc[start:]
    signal = x["January"] > 0
    print(
        start,
        "full year", (signal == (x["Full year"] > 0)).mean(), (x["Full year"] > 0).mean(),
        "February to December", (signal == (x["Rest"] > 0)).mean(), (x["Rest"] > 0).mean(),
    )
```
{% endcapture %}
{% include ft-chart.html id="jbm-calls" src="/assets/data/article-charts.json" label="Share of years in which the S&P 500's January matched the full year or February to December, against saying up every year, 1928 to 2025" code=code_calls mcp="Using the monthly closing prices of the S&P 500 index ^GSPC from Yahoo Finance between December 1927 and December 2025, in what share of years did the sign of the January return match the sign of the full-year return and of the February to December return, and in what share of years did the index rise?" %}

**Since 1950 the barometer called the full year right in 74% of years, the same as saying "up" every year.** From 1928 it did a little better than that, 70% against 67%.

Part of that record comes for free. The full year includes January, so a January rise of a few percent already pushes the year towards a gain, and the barometer is partly forecasting itself. For the eleven months it is meant to predict, February to December, it was right in 68% of years since 1950, while saying "up" every year was right in 76%. The Almanac's higher figure comes from setting aside the years the index ended close to where it started, which are exactly the years where a call is hardest.

## From 1950 to 2005 a Down January Came Before a Flat Year

A forecast can be right less often and still be useful, if the years it warns about turn out much worse. In the S&P 500 that held from 1950 to 2005, and not in the years around it:

{% capture code_periods %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1927-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
close = toolkit.get_historical_data(period="monthly")["Close"]

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float)


def by_year(prices, first, last, rest_from=1):
    """January's change and the change from the end of month rest_from to the end of December."""
    rows = []
    for year in range(first, last + 1):
        december, january = prices.loc[f"{year - 1}-12"], prices.loc[f"{year}-01"]
        start_rest, end = prices.loc[f"{year}-{rest_from:02d}"], prices.loc[f"{year}-12"]
        rows.append((year, january / december - 1, end / start_rest - 1))
    return pd.DataFrame(rows, columns=["Year", "January", "Rest"]).set_index("Year")


def after_up_and_down(years):
    up = years["January"] > 0
    return years["Rest"][up].mean(), years["Rest"][~up].mean()


sp = by_year(close, 1928, 2025)
for first, last in [(1928, 2025), (1950, 2005), (1928, 1949), (1950, 1971), (1972, 2005), (2006, 2025)]:
    print(first, last, after_up_and_down(sp.loc[first:last]))

# Shiller's prices are monthly averages, so his rest of the year starts at the end of February
early = by_year(shiller["Price"], 1872, 1927, rest_from=2)
for first, last in [(1872, 1899), (1900, 1927), (1872, 1927)]:
    print(first, last, after_up_and_down(early.loc[first:last]))
```
{% endcapture %}
{% include ft-chart.html id="jbm-periods" src="/assets/data/article-charts.json" label="Average price change of the S&P 500 from February to December after up and down Januaries per period, 1928 to 2025, and in Shiller's data, 1872 to 1927" code=code_periods mcp="Using the monthly closing prices of the S&P 500 index ^GSPC from Yahoo Finance between December 1927 and December 2025, what was the average return from the end of January to the end of December in years when January rose and in years when it fell, for 1928 to 1949, 1950 to 1971, 1972 to 2005 and 2006 to 2025?" %}

**From 1950 to 2005 the S&P 500 rose 12.7% from February to December after an up January and fell 0.9% after a down one, a gap too large to be chance.** Measured over all the years from 1928 to 2025 the gap is smaller and could simply be chance, because in the 22 years before 1950 it ran the other way and after 2005 it almost disappeared.

So the result rests on where the count starts, and 1950 is where the Almanac starts it. After 1972, when the barometer was published, it kept working for three decades. In 2006 [Michael Cooper, John McConnell and Alexei Ovtchinnikov](https://doi.org/10.1016/j.jfineco.2006.03.001){:target="_blank"} published an academic test that found January's return helped predict the rest of the year, and from then on the gap almost disappeared: the market rose about 11% after an up January and 9% after a down one. Nine down Januaries are too few to say it is gone for good, but they are also no support for it.

Shiller's data adds the years before 1928, which played no part in how the barometer was found. From 1872 to 1927 the rest of the year after a down January was a little negative, and after an up one a few percent higher, but the difference could simply be chance and only shows up in the second half of that period.

## January Was One of Twelve Tries

If January really carries information about the year ahead, it should do better than any other month as a signal. Doing the same test for every month, the eleven months after a month that rose against those after a month that fell:

{% capture code_months %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1927-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="monthly")
returns = historical["Close"].pct_change().loc["1928-01":"2025-12"]

# the compounded return over the eleven months after each month
next_eleven = np.expm1(np.log1p(returns)[::-1].rolling(11).sum()[::-1].shift(-1))

for start in ["1928-01", "1950-01"]:
    gaps = {}
    for month in range(1, 13):
        selected = (returns.index.month == month) & (returns.index >= pd.Period(start, freq="M")) & next_eleven.notna()
        signal, after = returns[selected], next_eleven[selected]
        gaps[month] = after[signal > 0].mean() - after[signal <= 0].mean()
    print(start, pd.Series(gaps).round(3).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="jbm-months" src="/assets/data/article-charts.json" label="Average S&P 500 price change over the eleven months after a month that rose minus after a month that fell, per calendar month, 1928 to 2025 and 1950 to 2025" code=code_months mcp="Using the monthly closing prices of the S&P 500 index ^GSPC from Yahoo Finance between December 1927 and December 2025, for each calendar month, what was the average return over the following eleven months after the month rose minus after it fell?" %}

**From 1928 a rise in April said as much about the next eleven months as a rise in January: about 7 percentage points against 6.** Since 1950 January leads the twelve months by a wide margin, which is the period the barometer was built on.

That lead is less special than it looks. With twelve months to choose from, one of them is bound to look like a good signal in hindsight, and January was picked because it had worked in the years people had looked at. Most other months show a small positive gap too, which fits a simpler reading: a good month tends to come in a good stretch for the market, whichever month it is. That is my reading; the data shows the gaps, not why they are there.

## Other Markets Showed No Barometer

A real pattern in how investors behave should show up outside the US as well. In twelve other stock markets, from Toronto to Sydney, each over all the years Yahoo Finance has for it:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

indices = ["^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^AEX", "^SSMI", "^IBEX", "^N225", "^HSI", "^KS11", "^BSESN", "^AXJO"]
toolkit = Toolkit(indices, start_date="1960-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="monthly")

results = {}
for index in indices:
    close = historical["Close"][index].dropna()
    rows = []
    for year in range(close.index[0].year + 1, 2026):
        december, january, end = close.loc[f"{year - 1}-12"], close.loc[f"{year}-01"], close.loc[f"{year}-12"]
        rows.append((january / december - 1, end / january - 1))
    years = pd.DataFrame(rows, columns=["January", "Rest"])
    up = years["January"] > 0
    results[index] = {
        "Gap": years["Rest"][up].mean() - years["Rest"][~up].mean(),
        "Called right": (up == (years["Rest"] > 0)).mean(),
        "Always up": (years["Rest"] > 0).mean(),
    }
results = pd.DataFrame(results).T.sort_values("Gap")
```
{% endcapture %}
{% include ft-chart.html id="jbm-markets" src="/assets/data/article-charts.json" label="February to December price change after an up January minus after a down January in twelve stock indices, from each index's first full year to 2025" code=code_markets mcp="Using the monthly closing prices from Yahoo Finance of the FTSE 100 ^FTSE, the DAX ^GDAXI, the Nikkei 225 ^N225, the S&P/TSX ^GSPTSE and the S&P/ASX 200 ^AXJO up to December 2025, what was the average return from the end of January to the end of December after a January rise and after a January fall?" %}

**In seven of the twelve markets the rest of the year did better after an up January, and in none of them was the gap more than chance.** It went the other way most clearly in India and Australia.

As a forecast it did worse still. In no market did the sign of January call February to December right more often than simply saying "up" every year, and in Spain it tied. That matches [Martin Bohl and Christian Salm](https://doi.org/10.1080/13518470903037953){:target="_blank"}, who tested 19 markets and found the pattern held up in only two of them. Most of these histories start in the 1980s or 1990s, when the S&P 500 still showed the gap, so the other markets had the same chance to show it and didn't.

## Moving to Cash After a Down January Did Not Pay

Someone who acts on a down January sells and holds cash until the end of the year, so the test that counts for them is the market against Treasury bills, short-term loans to the US government that pay close to the interest rate of the day. After a down January shares still came out ahead of bills about as often as not:

{% capture code_cash %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the signal: did the S&P 500 fall in January?
close = toolkit.get_historical_data(period="monthly")["Close"]
signal = {year: close.loc[f"{year}-01"] > close.loc[f"{year - 1}-12"] for year in range(1928, 2026)}

# Kenneth French's daily US market return above Treasury bills, and the bill rate, compounded to months
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
month = factors.index.asfreq("M")
market = (1 + factors["Mkt-RF"] + factors["RF"]).groupby(month).prod() - 1
bills = (1 + factors["RF"]).groupby(month).prod() - 1

rows = []
for year in range(1928, 2026):
    m, b = market.loc[str(year)], bills.loc[str(year)]
    rest, rest_bills = (1 + m.iloc[1:]).prod() - 1, (1 + b.iloc[1:]).prod() - 1
    held = (1 + m.iloc[0]) * (1 + rest) - 1
    switched = (1 + m.iloc[0]) * (1 + (rest if signal[year] else rest_bills)) - 1
    # an assumed cost of 0.25% per switch, out at the end of January and back in at the end of December
    after_costs = (1 + m.iloc[0]) * (1 + (rest if signal[year] else rest_bills - 0.005)) - 1
    rows.append((year, signal[year], rest - rest_bills, held, switched, after_costs))
years = pd.DataFrame(rows, columns=["Year", "Up January", "Above bills", "Held", "Bills after a down January", "After costs"]).set_index("Year")

for start in [1928, 1950, 2006]:
    x = years.loc[start:]
    beat_bills = (x["Above bills"][~x["Up January"]] > 0).mean()
    per_year = (1 + x[["Held", "Bills after a down January", "After costs"]]).prod() ** (1 / len(x)) - 1
    growth = (1 + x[["Held", "Bills after a down January"]]).cumprod()
    print(start, beat_bills, per_year.round(4).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="jbm-cash" src="/assets/data/article-charts.json" label="Growth of 1 dollar in the US stock market held all year and with Treasury bills from February to December after a down January, 1927 to 2025" code=code_cash mcp="Using Kenneth French's US market return and one-month Treasury bill rate (daily, compounded to months) and the January return of the S&P 500 index ^GSPC from Yahoo Finance, what was the yearly return from 1928 to 2025 of holding the market all year, against holding bills from February to December in years when the S&P 500 fell in January?" %}

**From 1928 to 2025 moving to bills after a down January earned 9.3% a year, against 10.0% for staying in the market all year.** After down Januaries the market still beat bills over the rest of the year in 54% of the years, so the rule gave up the stock market's return in many years where it was there to be had.

Two years show both sides of the rule. In 1974, during the bear market that followed the oil embargo, a small January loss came before a fall of almost 30%, and the rule was out of it. In 2009 January fell 8.6%, the rule held bills, and from its low in March the market recovered to end the year about a third higher than at the end of January.

Since 1950, the period the barometer fits best, switching earned the same 11.6% a year as staying invested, with smaller swings from year to year. That is the best case, because the start year was chosen with the result in view. After an assumed cost for selling and buying back, the rule fell slightly behind, and from 2006 to 2025 it earned about 7% a year against 11% for staying invested, with taxes on the sales still to come.

## What This Means for a Market Outlook

The January barometer looks accurate mainly because the stock market rises in most years and because January is part of the year it forecasts. In the S&P 500 from 1950 to 2005 a down January did come before weak years, but the same test before 1950, after 2006, for the other months and in twelve other markets gives a gap that could simply be chance. For a professional it is no reason to change an allocation or a return assumption after the first month of the year: shares still beat cash on average after a down January, and acting on the signal cost return over the century. The figure to watch is the gap in the rest of the year after down Januaries in each new decade, and whether it ever comes back to what it was before 2006.

[^almanac]: [Jeffrey Hirsch and Christopher Mistal, The Incredible January Barometer: Only 11 Major Errors in 82 Years, Stock Trader's Almanac, 9 January 2020](https://www.stocktradersalmanac.com/Alert/20200109.aspx){:target="_blank"}

### Data and method

**Source:** the S&P 500 month-end prices from December 1927 to December 2025 and those of the S&P/TSX, FTSE 100, DAX, CAC 40, AEX, SMI, IBEX 35, Nikkei 225, Hang Seng, KOSPI, Sensex and S&P/ASX 200 from the first month Yahoo Finance has for each, via Yahoo Finance, which goes back further for these indices than FinancialModelingPrep. Robert Shiller's [U.S. stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, December 1871 to December 1927. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, January 1928 to December 2025.

**How the series is built:** the index returns are month-end price changes in each index's own currency, without dividends, apart from the DAX, which reinvests them. Shiller's prices are monthly averages of daily closes. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** for each year I took January's price change (end of December to end of January) and the change from the end of January to the end of December, and compared the second after Januaries that rose and fell, with a t-value that allows for different variances; I call a gap too large to be chance from a t-value of 2. The t-values are in the charts' notes. A call is right when January and the period after it moved the same way. I split the S&P 500 at 1950 (the start of the Almanac's count), 1972 (the year the barometer was devised) and 2006 (Cooper, McConnell and Ovtchinnikov's article). For Shiller's data I measured the rest of the year from the end of February, because his monthly averages carry part of a January move into February. For every other calendar month I used the eleven months after it, which overlap from one year to the next. For cash I compounded French's daily returns into months, held bills from February to December after a fall of the S&P 500 in January, and assumed a cost of 0.25% per switch, which is not a measured cost.

**Limits:** 98 years in the S&P 500, 56 before 1928 in Shiller's data and 28 to 60 per market are few, and since 2006 there were only nine down Januaries. The start year, the month and the signal were all chosen after others had looked at the data, so the best periods are a best case. Index returns are before costs and taxes. French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices, Shiller's data and French's files ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Michael Cooper, John McConnell and Alexei Ovtchinnikov, [The Other January Effect](https://doi.org/10.1016/j.jfineco.2006.03.001){:target="_blank"} (Journal of Financial Economics, 2006). Martin Bohl and Christian Salm, [The Other January Effect: International Evidence](https://doi.org/10.1080/13518470903037953){:target="_blank"} (European Journal of Finance, 2010). For the month itself rather than the year after it, [the January effect](/articles/january-effect) in US shares, and the weakest month of the S&P 500 in [the September effect](/articles/september-effect).

{% include ft-charts-script.html %}
