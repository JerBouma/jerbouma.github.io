---
title: "Have Stock Markets Moved Closer Together Since 1970?"
seo_title: "Global Stock Market Correlation: 14 Markets Since 1970 Tested"
date: 2032-06-15 15:00:00 +0200
last_modified_at: 2028-08-31
permalink: /articles/global-stock-correlation
excerpt: "Fourteen developed stock markets have moved more than twice as closely together since 2000 as in the 1970s and 1980s. A spread over all of them still made a portfolio calmer, but the gain was only about a third as large as before."
description: "Global stock market correlation tested on fourteen developed markets from 1970 to 2025 and sixteen countries since 1870: correlations more than doubled, and spreading took off less risk."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "In 1974 Bruno Solnik asked why investors didn't spread their money over countries, when national stock markets moved so differently. I checked how much of that difference was left after fifty years of open borders."
key_points:
  - "Fourteen developed stock markets moved more than twice as closely together after 2000 as in the 1970s and 1980s, closer than at any time in 150 years of data."
  - "Spreading money over all fourteen still made the swings smaller in every decade, but by about 13% after 2000 against about 40% in the 1970s and 1980s."
  - "The rise shows up in calm months too, so it isn't only crashes. The test says nothing about returns over decades, which still differed a lot from country to country."
cover:
  image: /assets/images/articles/global-stock-correlation/cover.jpg
  alt: "Photograph of the half-lit Earth rising above the grey, cratered horizon of the Moon against a black sky."
  credit: "Earthrise, Bill Anders, Apollo 8, 24 December 1968, NASA, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:NASA-Apollo8-Dec24-Earthrise.jpg"
  position: "50% 40%"
  creator: "NASA / Bill Anders"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
In the 1970s the stock markets of Finland and the United States hardly moved together: a good month on Wall Street said almost nothing about a month in Helsinki. In the ten years to 2025 the two moved closely together.

Have the world's stock markets moved closer together? In developed markets they have, by a lot, and since 2000 they have been closer than at any earlier time in the 150 years of data I could find. Spreading money over countries still made a portfolio calmer in every decade, as theory says it should, but since 2000 it has reduced the swings by only about a third as much as in the 1970s and 1980s. That matters for anyone who sets an allocation or a risk budget with figures from an older sample. The test is about how markets move from month to month, not about what they return over decades, which still differs a lot between countries. I use the OECD's monthly share price indices of fourteen developed countries from 1970 to 2025 and the yearly stock returns of sixteen countries in the Jordà-Schularick-Taylor Macrohistory Database from 1870 to 2020.

## Most Markets Now Move in Step With Wall Street

Harry Markowitz showed in 1952 that holdings which don't move in step make a portfolio less risky than its parts.[^markowitz] Bruno Solnik carried the idea across borders in 1974, in a paper with the title "Why Not Diversify Internationally Rather Than Domestically?"[^solnik] Countries had their own business cycles, interest rates and politics, so their stock markets went their own way, and a portfolio of several countries should swing much less than the market of a single country. The same argument says the benefit should shrink as economies trade more and money crosses borders more freely.

How closely two markets move together is measured by their correlation. A correlation of 1 means they move in step every month, and 0 that they move independently of each other. Measured that way, every one of the other thirteen markets has moved closer to Wall Street since Solnik wrote:

{% capture code_us %}
```python
# pip install financetoolkit
from financetoolkit import Economics

markets = [
    "Australia", "Austria", "Canada", "Finland", "France", "Germany", "Ireland",
    "Italy", "Japan", "Netherlands", "Sweden", "Switzerland", "United Kingdom", "United States",
]

economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

# monthly share price indices of the OECD, each in its own currency
prices = economics.get_share_prices(period="monthly")[markets].astype(float)
prices.index = prices.index.astype(str)
returns = prices.pct_change(fill_method=None)

# correlation of each market's monthly returns with the United States, in two periods
first = returns.loc["1970":"1979"].corr()["United States"].drop("United States")
last = returns.loc["2016":"2025"].corr()["United States"].drop("United States")

# the decade before Solnik's paper: the thirteen markets with data from 1960
sixties = [market for market in markets if prices[market].loc["1959-12":"1969-12"].notna().all()]
matrix = returns.loc["1960":"1969", sixties].corr()
pairs = [matrix.iloc[i, j] for i in range(len(sixties)) for j in range(i + 1, len(sixties))]
average_sixties = sum(pairs) / len(pairs)
```
{% endcapture %}
{% include ft-chart.html id="gsc-us" src="/assets/data/article-charts.json" label="Correlation of the monthly returns of thirteen stock markets with the US market, 1970 to 1979 and 2016 to 2025" code=code_us mcp="Using the OECD monthly share price indices from 1970 to 2025 for Australia, Austria, Canada, Finland, France, Germany, Ireland, Italy, Japan, the Netherlands, Sweden, Switzerland, the United Kingdom and the United States, what was the correlation of each market's monthly returns with the United States from 1970 to 1979, and from 2016 to 2025?" %}

**In the 1970s the average market had a correlation of about 0.4 with the United States, and in the ten years to 2025 about 0.8.** Canada, Britain and Australia already followed Wall Street in the 1970s, while Finland, Austria and Ireland hardly did. In the later period even Japan, the most independent of the thirteen, moved closely with it.

## The Big Step Came in the 1990s

A comparison of two decades doesn't show when the change came, so I followed the average correlation between all fourteen markets through time, each time measured over the five years before:

{% capture code_rolling %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics

markets = [
    "Australia", "Austria", "Canada", "Finland", "France", "Germany", "Ireland",
    "Italy", "Japan", "Netherlands", "Sweden", "Switzerland", "United Kingdom", "United States",
]

economics = Economics(start_date="1969-01-01", end_date="2025-12-31")

prices = economics.get_share_prices(period="monthly")[markets].astype(float)
prices.index = prices.index.astype(str)
returns = prices.pct_change(fill_method=None).loc["1970-01":"2025-12"]


def average_correlation(block):
    matrix = block.corr().to_numpy()
    return np.nanmean(matrix[np.triu_indices(matrix.shape[0], 1)])


# the average correlation of the 91 pairs over the 60 months to each month
rolling = pd.Series(
    {returns.index[i]: average_correlation(returns.iloc[i - 59 : i + 1]) for i in range(59, len(returns))}
)

# and per decade
decades = {f"{start}s": average_correlation(returns.loc[str(start) : str(start + 9)]) for start in range(1970, 2020, 10)}
```
{% endcapture %}
{% include ft-chart.html id="gsc-rolling" src="/assets/data/article-charts.json" label="Average correlation of the monthly returns of fourteen developed stock markets over the 60 months to each month, 1974 to 2025" code=code_rolling mcp="Using the OECD monthly share price indices from 1970 to 2025 for Australia, Austria, Canada, Finland, France, Germany, Ireland, Italy, Japan, the Netherlands, Sweden, Switzerland, the United Kingdom and the United States, what was the average correlation of the monthly returns over all pairs of markets in the 1970s, 1980s, 1990s, 2000s and 2010s?" %}

**The average correlation stayed around 0.3 until about 1990 and then almost doubled during the 1990s.** Western Europe lifted its last capital controls, limits on moving money abroad, in the early 1990s, and the euro came in January 1999. The data shows when the rise came, not which of these caused it.

Crashes push the number up for a while. After Lehman Brothers failed in 2008, and in March 2020, when the pandemic closed economies, every market fell at once. A five-year measure keeps such a month in the average for five years. When March 2020 dropped out in 2025 the average fell back sharply, but it stayed about twice as high as in the 1980s. I looked at the crash months themselves in [what diversification did in a crash](/articles/diversification-in-a-crash). Here the question is about the ordinary months.

## Spreading Still Lowered Risk, but by Less

Volatility is the usual size of a market's ups and downs over a year. The more closely markets move together, the less a mix of them takes off that volatility, and that is what happened as the correlation rose:

{% capture code_benefit %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics

markets = [
    "Australia", "Austria", "Canada", "Finland", "France", "Germany", "Ireland",
    "Italy", "Japan", "Netherlands", "Sweden", "Switzerland", "United Kingdom", "United States",
]

economics = Economics(start_date="1969-01-01", end_date="2025-12-31")

prices = economics.get_share_prices(period="monthly")[markets].astype(float)
prices.index = prices.index.astype(str)
returns = prices.pct_change(fill_method=None).loc["1970-01":"2025-12"]

decades = [("1970", "1979"), ("1980", "1989"), ("1990", "1999"), ("2000", "2009"), ("2010", "2019"), ("2016", "2025")]
rows = {}
for start, end in decades:
    block = returns.loc[start:end]
    # equal amounts in every market, rebalanced every month
    mix = block.mean(axis=1)
    single = block.std().mean() * np.sqrt(12)
    spread = mix.std() * np.sqrt(12)
    rows[f"{start} to {end}"] = {"Average single market": single, "Mix of fourteen": spread, "Taken off": 1 - spread / single}
benefit = pd.DataFrame(rows).T
```
{% endcapture %}
{% include ft-chart.html id="gsc-benefit" src="/assets/data/article-charts.json" label="Share of the volatility of the average market taken off by an equal mix of fourteen developed stock markets, and the volatility of both, per decade from 1970 to 2025" code=code_benefit mcp="Using the OECD monthly share price indices from 1970 to 2025 for Australia, Austria, Canada, Finland, France, Germany, Ireland, Italy, Japan, the Netherlands, Sweden, Switzerland, the United Kingdom and the United States, what was the annualised volatility of the monthly returns of each market and of an equally weighted mix of all fourteen in the 1970s and in the 2010s?" %}

**In the 1970s and 1980s a mix of all fourteen markets swung about 40% less than the average market, and after 2000 only about 13% less.** Spreading lowered risk in every decade, as the textbook says it should, just by less. That was not because single markets swung much more. After 2000 the mix came to swing almost as much as they did.

For an investor in one of these countries that smaller gain still counts. In [what keeping your shares at home cost](/articles/home-bias-equity-returns) I found that putting 30% abroad made the swings smaller for investors in each of fifteen countries. A risk model that assumes the benefit of the 1970s, however, counts on more than the data has shown since 2000.

## Never This Close in 150 Years

The rise in these fifty years of monthly data could be one upswing of a kind that has happened before. William Goetzmann, Lingfeng Li and Geert Rouwenhorst traced correlations back 150 years and found them highest when economies and financial markets were open to each other, and low in the two decades after the Second World War.[^glr] The yearly returns of sixteen countries since 1870 let me check that:

{% capture code_long %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly returns after inflation on shares of sixteen countries (CC BY-NC-SA 4.0, non-commercial use)
equity = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
equity.index = equity.index.astype(str)


def average_correlation(block):
    matrix = block.corr(min_periods=15).to_numpy()
    return np.nanmean(matrix[np.triu_indices(matrix.shape[0], 1)])


# the average correlation over the 20 years to each year
twenty = pd.Series({str(year): average_correlation(equity.loc[str(year - 19) : str(year)]) for year in range(1889, 2021)})

# and per era
eras = {
    f"{start} to {end}": average_correlation(equity.loc[start:end])
    for start, end in [("1870", "1913"), ("1914", "1945"), ("1946", "1972"), ("1973", "1989"), ("1990", "2020")]
}
```
{% endcapture %}
{% include ft-chart.html id="gsc-long" src="/assets/data/article-charts.json" label="Average correlation of the yearly returns after inflation of sixteen stock markets over the 20 years to each year, 1889 to 2020" code=code_long mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what were the yearly real equity returns of all sixteen countries from 1870 to 2020, and what was the average correlation between the countries from 1870 to 1913, 1946 to 1972 and 1990 to 2020?" %}

**For more than a century the average correlation stayed at about 0.4 or lower, and by 2020 it was about 0.8.** It was lowest in the 1950s, when exchange controls kept money at home, which fits the account of Goetzmann and his co-authors. The level reached after the 1990s has no match in the earlier history.

## Crashes Raise the Number, but Calm Months Rose Too

A rise in correlation can be misleading. Kristin Forbes and Roberto Rigobon showed in 2002 that correlations come out higher in wild periods just because the swings are larger, even when the link between markets hasn't changed.[^forbes] Of the crashes I leave out, the years from 2000 hold two and the 1970s and 1980s only one, in October 1987. So I compared the two periods again, with the crash months left out and in the calmest months only:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics

markets = [
    "Australia", "Austria", "Canada", "Finland", "France", "Germany", "Ireland",
    "Italy", "Japan", "Netherlands", "Sweden", "Switzerland", "United Kingdom", "United States",
]
euro = ["Austria", "Finland", "France", "Germany", "Ireland", "Italy", "Netherlands"]
outside_euro = [market for market in markets if market not in euro]

economics = Economics(start_date="1969-01-01", end_date="2025-12-31")

prices = economics.get_share_prices(period="monthly")[markets].astype(float)
prices.index = prices.index.astype(str)
returns = prices.pct_change(fill_method=None).loc["1970-01":"2025-12"]

# each currency per US dollar, for returns in dollars of the markets outside the euro
exchange_rates = economics.get_exchange_rates(period="monthly").astype(float)
exchange_rates.index = exchange_rates.index.astype(str)
exchange_rates["United States"] = 1.0


def average_correlation(block, group_a=None, group_b=None):
    matrix = block.corr()
    group_a = group_a or list(block.columns)
    if group_b is None:
        values = [matrix.loc[a, b] for i, a in enumerate(group_a) for b in group_a[i + 1 :]]
    else:
        values = [matrix.loc[a, b] for a in group_a for b in group_b]
    return np.mean(values)


crash_months = ["1987-10", "1987-11"] + [str(m) for m in pd.period_range("2008-09", "2009-03", freq="M")] + ["2020-02", "2020-03", "2020-04"]
size = returns.abs().mean(axis=1)
in_dollars = (1 + prices[outside_euro].pct_change(fill_method=None)) * exchange_rates[outside_euro].shift(1) / exchange_rates[outside_euro] - 1
december = prices.loc[[f"{year}-12" for year in range(1969, 2026)]]
yearly = december.pct_change(fill_method=None).dropna()

checks = {}
for start, end in [("1970", "1989"), ("2000", "2025")]:
    block = returns.loc[start:end]
    calm = block[size.loc[start:end] < size.loc[start:end].median()]
    checks[f"{start} to {end}"] = {
        "All months": average_correlation(block),
        "Without the crash months": average_correlation(block.drop([m for m in crash_months if m in block.index])),
        "Calmest half of months": average_correlation(calm),
        "In dollars, seven markets": average_correlation(in_dollars.loc[start:end]),
        "Yearly returns": average_correlation(yearly.loc[f"{start}-12":f"{end}-12"]),
        "Pairs outside the euro": average_correlation(block, outside_euro),
        "Pairs inside the euro": average_correlation(block, euro),
    }
checks = pd.DataFrame(checks)
```
{% endcapture %}
{% include ft-chart.html id="gsc-checks" src="/assets/data/article-charts.json" label="Average correlation of developed stock markets from 1970 to 1989 and from 2000 to 2025, by measure" code=code_checks mcp="Using the OECD monthly share price indices for Australia, Canada, Japan, Sweden, Switzerland, the United Kingdom and the United States and the OECD exchange rates of their currencies per US dollar, what was the average correlation of their monthly returns in US dollars from 1970 to 1989 and from 2000 to 2025?" %}

**Even in the calmest half of the months the correlation more than tripled, so the rise came from ordinary months as well as from crashes.** With the crash months left out it still more than doubled.

The rise also holds for yearly returns, and for returns in dollars, which is what you get if you don't hedge the currency (protect against exchange rate moves). The euro explains only part of it, because markets outside the euro moved almost as closely together as the euro members did.

A correlation is about how markets move from month to month, and says little about where they end up after twenty years. Japan's market stayed below its level at the end of 1989, the top of its bubble economy, until 2025, while the US index rose about tenfold. From month to month the two still moved closely together. Countries can return very different amounts over the long run, and that is where much of the benefit of a spread over countries sits.

## What This Means for an International Allocation

Spreading over countries still did what Markowitz and Solnik said it would. In every decade from 1970 to 2025 a mix of fourteen developed markets swung less than the average market on its own. It took off much less after 2000, though, about 13% of the swings against about 40% in the 1970s and 1980s, because the markets moved more closely together, in calm months as well as in crashes.

For a risk model this comes down to the sample. Correlations from the 1970s and 1980s, or long averages that include them, overstate what a spread over developed markets does to month-to-month risk. If markets drift apart again, it should show first in the calm months and in pairs outside the euro, where no shared currency holds them together.

The test covers developed markets only. Goetzmann, Li and Rouwenhorst found that in recent decades the benefit came more from adding new markets than from low correlations between the old ones. The long-run differences in what countries return are untouched by this test. Those are reasons for going abroad that a high correlation doesn't take away.

[^markowitz]: [Harry Markowitz, Portfolio Selection, Journal of Finance (1952)](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x){:target="_blank"}
[^solnik]: [Bruno Solnik, Why Not Diversify Internationally Rather Than Domestically?, Financial Analysts Journal (1974)](https://doi.org/10.2469/faj.v30.n4.48){:target="_blank"}
[^glr]: [William Goetzmann, Lingfeng Li and K. Geert Rouwenhorst, Long-Term Global Market Correlations, NBER Working Paper 8612 (2001), published in the Journal of Business (2005)](https://www.nber.org/papers/w8612){:target="_blank"}
[^forbes]: [Kristin Forbes and Roberto Rigobon, No Contagion, Only Interdependence: Measuring Stock Market Comovements, Journal of Finance (2002)](https://doi.org/10.1111/0022-1082.00494){:target="_blank"}

### Data and method

**Source:** the OECD's monthly share price indices of fourteen developed countries from December 1969 to December 2025: Australia, Austria, Canada, Finland, France, Germany, Ireland, Italy, Japan, the Netherlands, Sweden, Switzerland, the United Kingdom and the United States, the countries with an unbroken index over the whole period. The OECD's monthly exchange rates (each currency per US dollar) for the seven of them outside the euro. The yearly returns after inflation on shares of sixteen countries from the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), 1870 to 2020, the last year it covers.

**How the series is built:** each OECD index is a broad index of a country's shares in its own currency, the average of the daily values in each month, without dividends. Averaging smooths the returns and softens the gap between time zones, which raises correlations a little in both periods alike. The Macrohistory returns include dividends and are after each country's own inflation; some countries start after 1870 and miss years of war or market closures.

**What I did to it:** monthly returns from January 1970, 672 per market. Correlations are plain correlations of returns, averaged over all pairs of markets (91 for fourteen markets). The rolling line uses the 60 months to each month, the long line the 20 years to each year with at least 15 years for a pair. The mix holds equal amounts in all fourteen markets, rebalanced every month, and volatility is the standard deviation of monthly returns times the square root of 12. Crash months are October and November 1987, September 2008 to March 2009 and February to April 2020. The calmest half are the months in which the fourteen markets moved least on average, chosen within each period. Returns in dollars use the change in the exchange rate from one month to the next. Yearly returns run from December to December. The euro group holds the seven euro members among the fourteen, also before 1999.

**Limits:** fourteen developed markets, chosen because their data reaches back to 1970, so emerging markets are left out. Price indices leave out dividends, which matters little for correlations. A correlation doesn't separate the causes of the rise, such as trade, open capital markets, the euro or larger multinational companies. Five-year and twenty-year windows overlap, so neighbouring points are not independent.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the OECD and Macrohistory data directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** William Goetzmann, Lingfeng Li and K. Geert Rouwenhorst, [Long-Term Global Market Correlations](https://www.nber.org/papers/w8612){:target="_blank"} (NBER, 2001; Journal of Business, 2005), on 150 years of correlations and where the benefit of diversification comes from. Kristin Forbes and Roberto Rigobon, [No Contagion, Only Interdependence](https://doi.org/10.1111/0022-1082.00494){:target="_blank"} (Journal of Finance, 2002), on correlations in volatile periods. Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan Taylor, [The Rate of Return on Everything, 1870-2015](https://doi.org/10.1093/qje/qjz012){:target="_blank"} (Quarterly Journal of Economics, 2019), on the data behind the long line.

{% include ft-charts-script.html %}
