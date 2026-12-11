---
title: "The January Effect"
seo_title: "January Effect in Stocks: Tested From 1927 to 2024"
date: 2027-02-04 15:00:00 +0100
last_modified_at: 2027-02-04
permalink: /articles/january-effect
excerpt: "The smallest tenth of US shares returned 7.2% in the average January between 1926 and 2024, against 1.0% for the largest. The S&P 500 rose 1.2% in the average January and 0.6% in other months, a gap the data can't tell apart from chance."
description: "The January effect tested from 1927 to 2024: the smallest US shares beat the largest by 9.1% in the average January before 1977 and by 3.2% after, with no effect in the S&P 500."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Stocks are said to do well in January. In the S&P 500 the month was good but not special. The effect sat in the smallest US companies, and it shrank after Rozeff and Kinney published it in 1976."
key_points:
  - "From 1928 to 2024 the S&P 500 rose 1.2% in the average January and 0.6% in the average other month, a difference with a t-value of 1.2. January ranks fourth of the twelve months."
  - "The smallest tenth of US shares beat the largest by 9.1% in the average January from 1927 to 1976, and by 3.2% from 1977 to 2024. In the other months the gap was close to zero."
  - "The limit is who could earn it: from 1988 to 2024 the Russell 2000 did no better than the S&P 500 in January, and in seven of eight stock indices January ranked seventh or lower."
cover:
  image: /assets/images/articles/january-effect/cover.jpg
  alt: "Painting of hunters and their dogs walking down a snowy hill in winter, with bare trees, a village and people skating on frozen ponds in the valley below, and jagged mountains in the distance."
  credit: "The Hunters in the Snow (Winter), Pieter Bruegel the Elder, 1565, public domain (Kunsthistorisches Museum Vienna, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_Bruegel_the_Elder_-_Hunters_in_the_Snow_(Winter)_-_Google_Art_Project.jpg"
  position: "50% 55%"
  creator: "Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between July 1926 and December 2024 the smallest tenth of US companies returned 7.2% in the average January, against 1.0% for the largest tenth. In the other eleven months the two were almost level, at 0.8% and 0.9% a month.

Do stocks earn more in January? Large ones hardly did: the S&P 500 rose 1.2% in the average January and 0.6% in the average other month, a gap that 97 years of data can't tell apart from chance. Small companies did, and by a wide margin, but that gap fell from 9.1% in the average January before 1977 to 3.2% after it, and it was close to zero from 2010. This matters because a seasonal pattern that holds would change how a professional times rebalancing, reads a January rally or builds a small-cap backtest. I use the month-end prices of the S&P 500 from 1928, Kenneth French's daily returns of US shares sorted on size from July 1926, and seven other stock indices from the 1960s to the 1990s, all to December 2024.

## The S&P 500 Rose 1.2% in the Average January

The idea is old. [Sidney Wachtel](https://doi.org/10.1086/232617){:target="_blank"} noticed in 1942 that US stocks tended to rise from December into January, and [Michael Rozeff and William Kinney](https://doi.org/10.1016/0304-405X(76)90028-3){:target="_blank"} tested it properly in the Journal of Financial Economics of October 1976. On an equal-weighted index of New York Stock Exchange shares from 1904 to 1974 they found January returns far above those of any other month. If the market as a whole has a January effect, the S&P 500 should show it. The average price return of the index in each calendar month, and January minus the other months per decade:

{% capture code_sp500 %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-01", end_date="2024-12-31")

historical = toolkit.get_historical_data(period="monthly")
returns = historical["Close"]["^GSPC"].pct_change().loc["1928-01":"2024-12"]

# the average return per calendar month, and January against the other eleven months
per_month = returns.groupby(returns.index.month).mean()
january = returns[returns.index.month == 1]
other_months = returns[returns.index.month != 1]
t_value = (january.mean() - other_months.mean()) / np.sqrt(january.var() / len(january) + other_months.var() / len(other_months))
share_of_januaries_up = (january > 0).mean()

# January minus the other months per decade
per_decade = returns.groupby(returns.index.year // 10 * 10).apply(
    lambda r: r[r.index.month == 1].mean() - r[r.index.month != 1].mean()
)
```
{% endcapture %}
{% include ft-chart.html id="je-sp500" src="/assets/data/article-charts.json" label="Average return of the S&P 500 per calendar month, January 1928 to December 2024, and January minus the other months per decade" code=code_sp500 mcp="What was the average return of the S&P 500 index ^GSPC in each calendar month between December 1927 and December 2024, based on the Close price?" %}

**Over the 97 Januaries from 1928 to 2024 the S&P 500 rose 1.2% on average, against 0.6% in the average other month.** That difference has a t-value of 1.2, well short of the usual bar of 2. January ranks fourth of the twelve months, behind July, April and December, and the index rose in 62% of Januaries.

The decades don't help the case either. January beat the other months by 2.5 percentage points in the 1980s and trailed them by 1.8 points in the 2000s. For a portfolio that looks like the market, January was a good month on average, and so were several others.

## The Smallest Companies Earned It in January

Rozeff and Kinney used an equal-weighted index, which gives a tiny company the same weight as a giant and so leans towards small shares. [Donald Keim](https://doi.org/10.1016/0304-405X(83)90025-9){:target="_blank"} showed in 1983 that the January returns were concentrated in small companies. The average return per calendar month of the smallest and the largest tenth of US shares by market value:

{% capture code_size %}
```python
# pip install financetoolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's portfolios formed on size (the value-weighted returns come first in the file)
size = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "Portfolios_Formed_on_ME_daily_CSV.zip")
deciles = monthly(size[~size.index.duplicated(keep="first")].loc[:"2024-12-31"])
smallest, largest = deciles["Lo 10"], deciles["Hi 10"]

# the average return per calendar month of the smallest and the largest tenth
per_month_smallest = smallest.groupby(smallest.index.month).mean()
per_month_largest = largest.groupby(largest.index.month).mean()

# the share of the gap between the two that came in January
gap = smallest - largest
share_in_january = gap[gap.index.month == 1].sum() / gap.sum()
```
{% endcapture %}
{% include ft-chart.html id="je-size" src="/assets/data/article-charts.json" label="Average return per calendar month of the smallest and the largest tenth of US shares by market value, July 1926 to December 2024" code=code_size mcp="What was the average return per calendar month of the Russell 2000 index ^RUT and of the S&P 500 index ^GSPC between January 1988 and December 2024, based on the Close price?" %}

**The smallest tenth of US shares returned 7.2% in the average January, against 1.0% for the largest tenth.** No other month comes close: the next best for small shares is July at 2.0%. Over the other eleven months the small companies averaged 0.8% a month and the large ones 0.9%, so the whole lead of small shares over large ones in this data came from January.

In the United States, then, the January effect was mostly something that happened to small companies, and for a large part the size effect was something that happened in January. Marc Reinganum tested the usual explanation in [The Anomalous Stock Market Behavior of Small Firms in January](https://doi.org/10.1016/0304-405X(83)90029-6){:target="_blank"} (1983): investors sell their losers in December for the tax loss and buy back in January. He found that tax-loss selling explains part of the pattern, but small companies that had no losses to sell also rose in January.

## After 1976 the January Gap Shrank to a Third

If investors read Rozeff and Kinney and traded on it, the gap should have narrowed after 1976. The January return of the smallest tenth minus the largest per decade, and its average before and after the article next to the other months:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


def t_value(returns):
    return returns.mean() / (returns.std() / np.sqrt(len(returns)))


size = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "Portfolios_Formed_on_ME_daily_CSV.zip")
deciles = monthly(size[~size.index.duplicated(keep="first")].loc[:"2024-12-31"])
gap = deciles["Lo 10"] - deciles["Hi 10"]
january_gap = gap[gap.index.month == 1]

# the January gap per decade
per_decade = january_gap.groupby(january_gap.index.year // 10 * 10).mean()

# before and after Rozeff and Kinney's article of October 1976
periods = {}
for start, end in [("1927", "1976"), ("1977", "2024"), ("2000", "2024"), ("2010", "2024")]:
    january = january_gap.loc[start:end]
    other = gap.loc[f"{start}-01":end]
    periods[f"{start} to {end}"] = {
        "January": january.mean(),
        "t-value": t_value(january),
        "Share of Januaries with a positive gap": (january > 0).mean(),
        "Other months": other[other.index.month != 1].mean(),
    }
periods = pd.DataFrame(periods).T

# the average January gap without the 1930s and 1940s
without_1930s_and_1940s = january_gap[(january_gap.index.year < 1930) | (january_gap.index.year >= 1950)].mean()
```
{% endcapture %}
{% include ft-chart.html id="je-periods" src="/assets/data/article-charts.json" label="January return of the smallest tenth of US shares minus the largest tenth per decade, and before and after October 1976, January 1927 to January 2024" code=code_periods mcp="What was the average return per calendar month of the Russell 2000 index ^RUT and of the S&P 500 index ^GSPC between January 2010 and December 2024, based on the Close price?" %}

**From 1927 to 1976 the smallest tenth beat the largest by 9.1% in the average January, and from 1977 to 2024 by 3.2%.** In the 50 Januaries before the article the small companies came out ahead 88% of the time, with a t-value of 6.8. In the 48 after it they were ahead 69% of the time, with a t-value of 4.0, which is still far from zero.

The decades show the slide. The gap was 13.4% in the 1930s and 9.6% in the 1970s, then between 2.8% and 5.3% in the three decades after 1980, and 0.3% in the 2010s. From 2010 to 2024 the small companies were ahead in only 7 of 15 Januaries. In the other months of each period the gap stayed close to zero, so what shrank was January itself.

That fits the idea that a published pattern gets traded away, though the data shows the timing, not the cause. Keim's article followed in 1983, and small-cap funds and index products grew in the decades after it, which is my reading of why the gap narrowed.

## Other Markets Showed No January Effect

The sensitivity check is other markets, with data that starts after the effect was known. [Mustafa Gultekin and Bulent Gultekin](https://doi.org/10.1016/0304-405X(83)90044-2){:target="_blank"} found unusually large January returns in most of the major industrial countries they studied, in data that ended in 1979. The average price return in January and in the average other month for eight stock indices, each from its first full month to December 2024:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

indices = ["^GSPC", "^RUT", "^FTSE", "^GDAXI", "^FCHI", "^N225", "^HSI", "^AXJO"]
toolkit = Toolkit(indices, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1920-01-01", end_date="2024-12-31")

historical = toolkit.get_historical_data(period="monthly")
returns = historical["Close"][indices].pct_change().loc[:"2024-12"]
returns["^GSPC"] = returns["^GSPC"].loc["1988-01":]  # the S&P 500 over the same years as the Russell 2000

# January against the other months, and where January ranks among the twelve months
table = {}
for ticker in indices:
    r = returns[ticker].dropna()
    table[ticker] = {
        "January": r[r.index.month == 1].mean(),
        "Other months": r[r.index.month != 1].mean(),
        "Rank of January": r.groupby(r.index.month).mean().rank(ascending=False)[1],
        "First month": r.index[0],
    }
table = pd.DataFrame(table).T

# small minus large in January: the Russell 2000 against the S&P 500, from January 1988
gap = (returns["^RUT"] - returns["^GSPC"]).loc["1988-01":"2024-12"]
russell_minus_sp500_in_january = gap[gap.index.month == 1].mean()
```
{% endcapture %}
{% include ft-chart.html id="je-markets" src="/assets/data/article-charts.json" label="Average return in January and in the other months of eight stock indices, from the first full month of each index to December 2024" code=code_markets mcp="What was the average return per calendar month of the FTSE 100 ^FTSE, the DAX ^GDAXI, the Nikkei 225 ^N225 and the Hang Seng ^HSI from their first available month to December 2024, based on the Close price?" %}

**In six of the eight indices January returned less than the average other month.** The FTSE 100 rose 0.3% in the average January from 1984 against 0.5% in other months, and the DAX 0.6% against 0.9% from 1988. In most of them January ranks eighth of the twelve months. The exceptions are the CAC 40 and the Nikkei 225. The Nikkei rose 1.3% in the average January from 1965 against 0.6% in other months, close to the S&P 500's long-run gap and as easy to put down to chance.

These are large-company indices, so they test the market-wide claim and not the small-company one. On that claim the answer outside the United States matches the S&P 500: in the decades after Gultekin and Gultekin, January was an ordinary month.

## The Small-Cap January Lived in Shares Few Could Trade

The first trap is the size of the companies. The smallest tenth in French's data holds the tiniest listed US companies, far below the ones in a small-cap index. From January 1988 to December 2024 that tenth beat the largest by 2.8% in the average January. Over the same years the Russell 2000 returned 0.05% less than the S&P 500 in the average January. In the chart of eight indices above, the Russell 2000 rose 0.6% in the average January and 0.8% in other months. An investor who held the usual small-cap index got none of the effect.

The second trap is timing. Keim found that much of the January return came in the first days of the year. The average daily return of the smallest tenth minus the largest, added up from the fifth-last trading day of December to the 20th trading day of January:

{% capture code_days %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

size = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "Portfolios_Formed_on_ME_daily_CSV.zip")
daily = size[~size.index.duplicated(keep="first")].loc[:"2024-12-31"]
gap = daily["Lo 10"] - daily["Hi 10"]

# the gap on the last five trading days of December and the first 20 of January, per year
path = {}
for year in range(1927, 2025):
    december = gap.loc[f"{year - 1}-12"].tail(5)
    january = gap.loc[f"{year}-01"].head(20)
    path[year] = pd.Series(list(december.values) + list(january.values), index=list(range(-5, 0)) + list(range(1, len(january) + 1)))
path = pd.DataFrame(path).T

# the sum of the average daily gaps before and after 1976, and the share of January in its first five days
for start, end in [(1927, 1976), (1977, 2024)]:
    years = path.loc[start:end]
    cumulative = years.mean().cumsum()
    first_five_days = years[[1, 2, 3, 4, 5]].sum(axis=1).mean() / years[[d for d in years.columns if d > 0]].sum(axis=1).mean()
    print(start, end, cumulative.iloc[-1], first_five_days)
```
{% endcapture %}
{% include ft-chart.html id="je-days" src="/assets/data/article-charts.json" label="Sum of the average daily return of the smallest minus the largest tenth of US shares around the turn of the year, Januaries of 1927 to 1976 and of 1977 to 2024" code=code_days mcp="What were the daily returns of the Russell 2000 index ^RUT and of the S&P 500 index ^GSPC in the last five trading days of December 2023 and the first ten trading days of January 2024?" %}

**In both periods more than half of the January gap came in the first five trading days of the year: 58% before 1977 and 56% after.** The lines climb steeply in the first week and flatten after. These are the days when the spreads between bid and ask prices of tiny shares are wide and trading is thin, so a return measured from closing prices overstates what a buyer could have earned.

The third trap is a few decades carrying the average. The 1930s and 1940s had January gaps of 13.4% and 11.9%. Without those 20 years the average January gap from 1927 to 2024 falls from 6.2% to 4.6%. That is still large, but most of it comes from the years before the effect was widely known.

## What This Means for a Seasonal Assumption

For the market as a whole, in the United States since 1928 and in seven other indices since the 1960s to the 1990s, January was an average month. For the smallest US companies it was by far the best month of the year, though the gap shrank from 9.1% to 3.2% after Rozeff and Kinney's article and was close to zero from 2010 to 2024.

A January rally in a broad index therefore says little on its own, because the month had no edge there. Next to that, a small-cap backtest that compounds from closing prices should be checked with January and the first trading days left out, because that is where the return and the trading costs of tiny shares are both concentrated. A size premium in a cost of equity also partly assumes a calendar pattern that the investable small-cap index did not show from 1988 to 2024.

The series to watch is the January return of the smallest tenth minus the largest, next to the same gap in an index that can be bought. If the two come together again, the effect is back in a form an investor can use. The test can't say why the pattern faded, and it covers price returns of large-company indices outside the United States, not their small companies.

### Data and method

**Source:** the S&P 500 month-end prices from January 1928 to December 2024, and those of the Russell 2000, FTSE 100, DAX, CAC 40, Nikkei 225, Hang Seng and S&P/ASX 200 from their first full month, via Yahoo Finance, where the Finance Toolkit takes the histories that go back further than FinancialModelingPrep's. The daily returns of the [portfolios formed on size](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"} from the Kenneth French Data Library, July 1926 to December 2024.

**How the series is built:** the index returns are month-end price changes in each index's own currency, without dividends. French sorts all shares on the NYSE, AMEX and NASDAQ on market value at the end of each June, with the breakpoints of the tenths taken from NYSE shares, and the portfolios are value-weighted with dividends included.

**What I did to it:** I compounded French's daily returns into calendar months and took the smallest tenth minus the largest. I split the data at the start of 1977, the first January after Rozeff and Kinney's article of October 1976. For the eight indices I compared the average January with the average of the other eleven months, with the S&P 500 from 1988 to match the Russell 2000. For the turn of the year I added up the average daily gap from the fifth-last trading day of December to the 20th trading day of January.

**Limits:** the returns are before costs and taxes, and the smallest tenth holds shares that were expensive to trade. The t-values use plain standard errors. The index histories outside the United States are 32 to 59 years long, and price returns leave out dividends, which don't change the comparison between months much. French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads index prices and French's files directly ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the per-month averages of the indices, because French's portfolios are not available through the MCP server.

**Further reading:** Michael Rozeff and William Kinney, [Capital Market Seasonality: The Case of Stock Returns](https://doi.org/10.1016/0304-405X(76)90028-3){:target="_blank"} (Journal of Financial Economics, 1976). Donald Keim, [Size-Related Anomalies and Stock Return Seasonality: Further Empirical Evidence](https://doi.org/10.1016/0304-405X(83)90025-9){:target="_blank"} (Journal of Financial Economics, 1983). Mustafa Gultekin and Bulent Gultekin, [Stock Market Seasonality: International Evidence](https://doi.org/10.1016/0304-405X(83)90044-2){:target="_blank"} (Journal of Financial Economics, 1983).

{% include ft-charts-script.html %}
