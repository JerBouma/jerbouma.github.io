---
title: "The Rule of 72 Tested on 155 Years of Stock Returns"
seo_title: "Rule of 72 and Compounding: How Fast Stocks Doubled Since 1871"
date: 2028-09-07 15:00:00 +0200
last_modified_at: 2028-09-07
permalink: /articles/rule-of-72-compounding
excerpt: "US shares doubled 15 times after inflation between 1871 and 2025, on average every 10.2 years, just what the rule of 72 gives. A single doubling took anywhere from under a year to 24 years, and the slow ones started when shares were expensive."
description: "The rule of 72 tested on US stock returns from 1871 to 2025 and 16 countries: shares doubled every 10 years after inflation on average, single waits ran from 1 to 24 years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Divide 72 by the interest rate and you have the years it takes money to double. The shortcut is five centuries old, and I checked how well it describes what shares actually did."
key_points:
  - "US shares returned 7.1% a year after inflation from 1871 to 2025. The rule of 72 gives a doubling every 10.2 years at that rate, and shares doubled 15 times, on average every 10.2 years."
  - "From a given month the wait was far less predictable: half of the start months doubled within about 8 years, a quarter needed more than 14, and the slowest took 24. Starts at high valuations waited longest."
  - "The rule only works with the right rate. The average year, costs, leaving out dividends or another country's history all made a doubling take longer than a US projection suggests."
cover:
  image: /assets/images/articles/rule-of-72-compounding/cover.jpg
  alt: "A nautilus shell cut in half against a black background, its chambers growing in a spiral from a small centre to a wide mother-of-pearl opening."
  credit: "A Nautilus macromphalus shell inside, Sérgio Valle Duarte, CC BY 3.0 (Wikimedia Commons, black background extended)"
  link: "https://commons.wikimedia.org/wiki/File:A_Nautilus_macromphalus_shell_inside.jpg"
  position: "50% 50%"
  creator: "Sérgio Valle Duarte"
  license: "https://creativecommons.org/licenses/by/3.0/"
---

In 1494 a Franciscan friar, Luca Pacioli, printed a rule in his book of arithmetic in Venice: to know in how many years money doubles at a given interest rate, divide 72 by the rate. At 6% a year that gives 12 years, and the exact answer is 11.9.

Did money in shares really double at the pace the rule gives? Over the long run it did, almost to the month. US shares returned 7.1% a year after inflation between 1871 and 2025, at which the rule says a doubling every 10.2 years, and they doubled 15 times, on average every 10.2 years. The wait for one single doubling, though, ran from under a year to 24 years, which matters for anyone who uses the rule for a pension or savings projection. The test covers what compounding did in practice, not the arithmetic itself, which is sound. I use Robert Shiller's monthly US stock market data from 1871 to 2025 and the Jordà-Schularick-Taylor Macrohistory Database for 16 countries, which runs to 2020.

## Fifteen Doublings in 155 Years, One Every Ten

Pacioli gave the rule in his Summa de arithmetica without any explanation.[^pacioli] In Giovanni Vacca's translation: "you hold the rule 72 in mind, which always you will divide by the interest".[^vacca] The reason was worked out much later. Money doubles when the interest rate, compounded over the years, adds up to the natural logarithm of 2, which is 0.69. So 69 would be the exact number for interest added continuously, and 72 is a little higher to make up for interest that is added once a year. It is also easy to divide by 2, 3, 4, 6, 8, 9 and 12, which is probably why it stuck. At 7.1% the rule gives 10.2 years and the exact answer is 10.1.

The rate that matters for shares is the return after inflation with dividends put back in, because that is what turns into buying power. With that rate, US shares kept close to the pace of the rule over the whole history:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# one dollar of January 1871 in shares, dividends reinvested, after consumer prices
shares = shiller["Real Total Return Price"] / shiller["Real Total Return Price"].iloc[0]
years = (len(shares) - 1) / 12
rate = shares.iloc[-1] ** (1 / years) - 1

# the rule of 72 against the exact doubling time, and a steady path at the same rate
rule_of_72 = 72 / (100 * rate)
exact = np.log(2) / np.log(1 + rate)
steady = pd.Series((1 + rate) ** (np.arange(len(shares)) / 12), index=shares.index)

# the month in which shares first reached 2, 4, 8, ... times their value of January 1871
doublings = [shares.index[np.argmax(shares.to_numpy() >= 2**k)] for k in range(1, int(np.log2(shares.iloc[-1])) + 1)]
dates = [int(month[:4]) + (int(month[5:]) - 1) / 12 for month in ["1871-01"] + doublings]
years_between_doublings = np.diff(dates)
average_years_between = years_between_doublings.mean()
```
{% endcapture %}
{% include ft-chart.html id="r72-growth" src="/assets/data/article-charts.json" label="Value of one dollar of January 1871 in US shares after inflation, with dividends reinvested, against a steady 7.1% a year, to December 2025" code=code_growth mcp="Using Robert Shiller's US stock market data, what was the real total return price of the S&P Composite index in January 1871 and in December 2025, what return per year does that give, and how many times did it double?" %}

**Over 155 years US shares doubled 15 times after inflation, on average every 10.2 years, which is just what the rule gives.** A dollar of 1871 became a little over 2 to the power 15, the buying power of about $40,000.

The doublings didn't come at an even pace. Two took less than three years: one in the boom of the late 1920s and one in the late 1990s. Four took between 17 and 21 years, the longest from 1965 to 1987, through the inflation of the 1970s. Over the whole history the fast and the slow ones evened out to the rule.

## A Single Doubling Took Anywhere From One Year to 24

An investor doesn't start in January 1871, and the doublings above are counted from that one month. So I measured the wait from every month between 1871 and 2000, the last start with 25 years of data after it, until the money was worth twice as much after inflation:

{% capture code_wait %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)
shares = shiller["Real Total Return Price"]


def years_to_double(series):
    values, waits = series.to_numpy(), {}
    for i, month in enumerate(series.index):
        hit = np.nonzero(values[i + 1 :] >= 2 * values[i])[0]
        waits[month] = (hit[0] + 1) / 12 if len(hit) else np.nan
    return pd.Series(waits)


# the wait from every start month with at least 25 years of data after it
wait = years_to_double(shares).loc[:"2000-12"]
middle_half = wait.quantile([0.25, 0.5, 0.75])
slowest, fastest = (wait.idxmax(), wait.max()), (wait.idxmin(), wait.min())
share_within_ten_years = (wait <= 10).mean()

# the median wait per fifth of start months, sorted on Shiller's CAPE in the start month
cape = shiller["CAPE"].loc[wait.index]
known = cape.notna()
fifths = pd.qcut(cape[known], 5, labels=["Cheapest fifth", "Second", "Middle", "Fourth", "Most expensive fifth"])
median_wait_by_valuation = wait[known].groupby(fifths).median()
```
{% endcapture %}
{% include ft-chart.html id="r72-wait" src="/assets/data/article-charts.json" label="Years for US shares to double after inflation from each start month between 1871 and 2000, and the median wait by valuation at the start" code=code_wait mcp="Using Robert Shiller's US stock market data, what were the real total return price and the CAPE of the S&P Composite index in September 1929, December 1999 and July 1932, and in which later month was the real total return price first twice as high for each of them?" %}

**Half of the start months doubled within about 8 years, but a quarter needed more than 14, and the slowest wait was 24 years.** The average wait was 10 years, as the rule says. The middle is lower because shares often doubled quickly in a recovery, while a few very long waits pulled the average up.

The long waits began at the top of a market: just before the 1929 crash, in the early 1960s, before a decade and a half of inflation and weak returns, and at the end of 1999, the peak of the dot-com boom. The fastest began in the summer of 1932, at the bottom of the Great Depression, when shares doubled within a year. Valuation at the start told a lot about the wait. In the most expensive fifth of start months, measured by Shiller's cyclically adjusted price-to-earnings ratio, the typical wait was about 19 years, and in the cheapest fifth about four and a half.

## Without Dividends a Doubling Took Far Longer

The rule needs the right rate, and many charts of the stock market show the price alone, and after inflation the price of US shares grew 2.7% a year, at which the rule gives 27 years for a doubling. Next to the return with dividends the difference was large:

{% capture code_dividends %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# one dollar of January 1871 with dividends reinvested and on price alone, both after consumer prices
with_dividends = shiller["Real Total Return Price"] / shiller["Real Total Return Price"].iloc[0]
price_only = shiller["Real Price"] / shiller["Real Price"].iloc[0]
years = (len(shiller) - 1) / 12
rates = {"With dividends": with_dividends.iloc[-1] ** (1 / years) - 1, "Price only": price_only.iloc[-1] ** (1 / years) - 1}
rule_of_72 = {name: 72 / (100 * rate) for name, rate in rates.items()}


def years_to_double(series):
    values, waits = series.to_numpy(), {}
    for i, month in enumerate(series.index):
        hit = np.nonzero(values[i + 1 :] >= 2 * values[i])[0]
        waits[month] = (hit[0] + 1) / 12 if len(hit) else np.nan
    return pd.Series(waits)


# the wait from every start month up to 1960, so that each has 65 years of data after it
waits = pd.DataFrame({
    "With dividends": years_to_double(with_dividends).loc[:"1960-12"],
    "Price only": years_to_double(price_only).loc[:"1960-12"],
})
median_waits = waits.median()
```
{% endcapture %}
{% include ft-chart.html id="r72-dividends" src="/assets/data/article-charts.json" label="Value of one dollar of January 1871 in US shares after inflation with and without dividends, and the years to double from each start month to 1960" code=code_dividends mcp="Using Robert Shiller's US stock market data, what were the real price and the real total return price of the S&P Composite index in January 1871 and in December 2025, and what return per year does each give?" %}

**Without dividends the typical wait for a doubling was about 21 years, against 8 with them.** On price alone, money put in just before the 1929 crash needed 66 years to buy twice as much. Over the whole history the price doubled fewer than six times after inflation, against 15 times with dividends.

So most of the compounding in US shares came from dividends that were put back in. A projection that starts from the growth of an index level, which is what most price charts and many index quotes show, leaves out the larger part of it.

## Prices Doubled Every 19 Years After 1940

The rule works just as well the other way around: at a given rate of inflation it says how long it takes for a dollar to buy half as much. For the first 70 years of the data that wasn't a question. Prices rose in the First World War, fell back in the 1920s and 1930s, and were not much higher in 1940 than in 1871. From then on they rose almost every year:

{% capture code_prices %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)
prices = shiller["Consumer Price Index"]


def years_to_double(series):
    values, waits = series.to_numpy(), {}
    for i, month in enumerate(series.index):
        hit = np.nonzero(values[i + 1 :] >= 2 * values[i])[0]
        waits[month] = (hit[0] + 1) / 12 if len(hit) else np.nan
    return pd.Series(waits)


def per_year(series, start, end):
    span = (int(end[:4]) - int(start[:4])) + (int(end[5:]) - int(start[5:])) / 12
    return (series[end] / series[start]) ** (1 / span) - 1


# years until consumer prices were twice as high, from every start month to 2000
wait = years_to_double(prices).loc[:"2000-12"]

# inflation per year in four periods, and the doubling time the rule of 72 gives for each
periods = {"1871 to 1940": ("1871-01", "1940-12"), "1940 to 2025": ("1940-12", "2025-12"), "1973 to 1982": ("1972-12", "1982-12"), "1983 to 2025": ("1982-12", "2025-12")}
inflation = pd.DataFrame({name: {"Inflation": per_year(prices, *months), "Rule of 72": 72 / (100 * per_year(prices, *months))} for name, months in periods.items()}).T

# the doublings of shares before and after inflation
nominal_shares = shiller["Real Total Return Price"] * prices / prices.iloc[-1]
doublings = {"After inflation": np.log2(shiller["Real Total Return Price"].iloc[-1] / shiller["Real Total Return Price"].iloc[0]), "Before inflation": np.log2(nominal_shares.iloc[-1] / nominal_shares.iloc[0])}
```
{% endcapture %}
{% include ft-chart.html id="r72-prices" src="/assets/data/article-charts.json" label="Years for US consumer prices to double from each start month between 1871 and 2000, and the consumer price index from 1871 to 2025" code=code_prices mcp="Using Robert Shiller's US stock market data, what was the consumer price index in January 1871, December 1940, December 1972, December 1982 and December 2025, and what inflation per year does that give between each of these months?" %}

**From 1940 to 2025 US consumer prices rose 3.8% a year, so they doubled about every 19 years.** In the 1970s, when two oil shocks and loose monetary policy pushed inflation into double digits, prices that a household paid at the start of 1973 had doubled before the end of 1980. After 1982, when the Federal Reserve had brought inflation down, the pace slowed to about 25 years per doubling.

That is the difference between a return before and after inflation. Before inflation US shares doubled 20 times since 1871, and about five of those doublings only kept up with prices. A projection in nominal terms can be fine, as long as it is clear that each of its doublings buys less.

## The Wrong Rate Makes the Rule Too Hopeful

The rule is only as good as the rate that goes into it, and three easy choices make that rate too high.

The first is the average year. US shares returned 8.6% after inflation in the average calendar year, and at that rate the rule gives a doubling every 8.3 years, two years sooner than shares actually managed. A year of minus 50% followed by one of plus 50% averages zero but leaves you with 25% less, which is why the [average year overstates growth](/articles/volatility-drag-leveraged-etf) whenever returns swing. Only the compounded rate belongs in the rule.

The second is costs. A cost of 1% a year, taken off every month, made each doubling take almost 12 years instead of 10, and after 155 years left about a fifth of the money. At 2% a doubling took about 14 years.

The third is the country. The US history is the one most projections are built on, and it was one of the best. Across 16 countries since 1870, the same test gave quite different answers:

{% capture code_checks %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

# sixteen countries: yearly returns on shares after inflation, 1870 to 2020
history = Economics(start_date="1870-01-01", end_date="2020-12-31")
equity = history.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)

countries = {}
for country in equity.columns:
    returns = equity[country].dropna()
    rate = (1 + returns).prod() ** (1 / len(returns)) - 1
    countries[country] = {"Years of data": len(returns), "Return per year": rate, "Years per doubling": np.log(2) / np.log(1 + rate)}
countries = pd.DataFrame(countries).T.sort_values("Years per doubling")

# US shares from 1871 to 2025 with a yearly cost taken off in twelve monthly parts
economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float)
shares = shiller["Real Total Return Price"] / shiller["Real Total Return Price"].iloc[0]
years = (len(shares) - 1) / 12

costs = {}
for cost in [0.0, 0.005, 0.01, 0.02]:
    wealth = (shares / shares.shift(1)).fillna(1).mul(1 - cost / 12).cumprod()
    rate = wealth.iloc[-1] ** (1 / years) - 1
    costs[f"{cost:.1%} a year"] = {"Return per year": rate, "Years per doubling": np.log(2) / np.log(1 + rate), "Value of one dollar": wealth.iloc[-1]}
costs = pd.DataFrame(costs).T

# the average calendar year against the compounded return
december = shares[shares.index.astype(str).str[5:] == "12"]
calendar_years = december.pct_change().dropna()
average_year, compounded = calendar_years.mean(), (1 + calendar_years).prod() ** (1 / len(calendar_years)) - 1
```
{% endcapture %}
{% include ft-chart.html id="r72-checks" src="/assets/data/article-charts.json" label="Years for shares to double after inflation in 16 countries from 1870 to 2020, and for US shares after costs from 1871 to 2025" code=code_checks mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what were the yearly real equity returns of all sixteen countries from 1870 to 2020, and what compounded return per year does that give for each country?" %}

**In the typical country shares needed about 15 years to double after inflation, against about 10 in the United States.** Only Australia was faster. In Italy a doubling took almost 30 years, and in France and Portugal, where wars, inflation and nationalisations hit shareholders hard, more than 60. The Macrohistory Database also leaves out some of the worst years, such as the German hyperinflation of 1922 and 1923, so the slower countries look a little better than they were.

## What This Means for a Long-Term Projection

Pacioli's arithmetic holds up. With the right rate, the rule of 72 described the long-run growth of US shares almost exactly: 15 doublings in 155 years, one about every ten. The right rate is the compounded one, after inflation, with dividends put back in and after costs. Getting any of those wrong moved the answer by about two years or more per doubling, far more than the gap between 72 and the exact formula.

For a single investment the rule gives the average wait, not the likely one. From the same history, half of the start months doubled within 8 years and a quarter needed more than 14. In a projection I would show that range next to the average, and I would look at the valuation at the start, because the starts in the most expensive fifth of months waited about four times as long as the cheapest ones.

The history is also one country's, and a fortunate one. The typical market among 16 needed about half as long again for each doubling, so a projection outside the United States, or one that allows for the US doing less well, should not borrow the US rate. None of this says shares failed to grow: in every one of the 16 countries they ended the period worth more after inflation than they started.

[^pacioli]: [Luca Pacioli, Summa de arithmetica, geometria, proportioni et proportionalita, Venice (1494), folio 181, number 44, scan of the Smithsonian Libraries copy](https://archive.org/details/summadearithmeti00paci){:target="_blank"}
[^vacca]: [Giovanni Vacca, A Napierian logarithm before Napier, in Napier Tercentenary Memorial Volume, Royal Society of Edinburgh (1915), with the translation of Pacioli's rule](https://mathshistory.st-andrews.ac.uk/Extras/Pacioli_logarithm/){:target="_blank"}

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the real total return price, the real price, the consumer price index and the cyclically adjusted price-to-earnings ratio (CAPE) of the S&P Composite index. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly total returns on equity after inflation for 16 countries, 1870 to 2020, the last year it covers, used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and the Cowles Commission index of New York shares before that. Prices are monthly averages of daily closes, and the real total return price reinvests one twelfth of the yearly dividend each month. The consumer price index is the Bureau of Labor Statistics index from 1913 and Warren and Pearson's price index before that. The Macrohistory returns include dividends and are after each country's own inflation.

**What I did to it:** the return per year is the compounded growth from January 1871 to December 2025. A doubling of the whole history is the first month in which the value of a dollar of January 1871 reached 2, 4, 8 and so on. The wait from a start month runs to the first later month at twice its value; only start months to December 2000 are counted (to December 1960 for the comparison with the price alone), so that slow doublings near the end of the data aren't left out. Valuation fifths sort the start months from 1881 on the CAPE of that month. The average year runs from December to December. Costs are taken off in twelve equal monthly parts. For the 16 countries I compounded every year with a return, between 121 and 150 years per country, and converted the rate to years with the exact formula.

**Limits:** start months overlap, so the waits from neighbouring months are not independent and the 155 years hold only about 15 separate doublings. Monthly averages make falls a little smaller than daily closes would. Nobody could buy this index for most of the period, and no taxes are taken off. The Macrohistory Database leaves out years in which a market was closed or a series is missing.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Shiller's data and the Macrohistory Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Giovanni Vacca, [A Napierian logarithm before Napier](https://mathshistory.st-andrews.ac.uk/Extras/Pacioli_logarithm/){:target="_blank"} (1915), on Pacioli's rule and why 72 works. Elroy Dimson, Paul Marsh and Mike Staunton, [Triumph of the Optimists: 101 Years of Global Investment Returns](https://press.princeton.edu/books/hardcover/9780691091945/triumph-of-the-optimists){:target="_blank"} (Princeton University Press, 2002), on how far the US record stands out among countries. Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan Taylor, [The Rate of Return on Everything, 1870-2015](https://doi.org/10.1093/qje/qjz012){:target="_blank"} (Quarterly Journal of Economics, 2019), on the data behind the 16 countries.

{% include ft-charts-script.html %}
