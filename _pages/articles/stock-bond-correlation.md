---
title: "Stock-Bond Correlation History: When Bonds Hedge Shares"
seo_title: "Stock-Bond Correlation History From 1871 to 2025"
date: 2029-01-23 15:00:00 +0100
last_modified_at: 2027-07-15
permalink: /articles/stock-bond-correlation
excerpt: "From 2000 to 2021 US government bonds tended to rise when shares fell. From the mid-1960s to 1999, and again since 2022, they mostly fell with them. Low inflation explains part of that, but before 1914 it was not enough."
description: "Stock-bond correlation history: US shares and government bonds mostly moved together, with 2000 to 2021 the main exception, and since 2022 they do so again. What inflation and real yields explain of it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A whole generation of investors learned that government bonds go up when shares go down. Their predecessors had learned the opposite, and both had decades of data to prove it."
key_points:
  - "From 2000 to 2021 a ten-year US government bond gained in most of the worst months for shares. From the mid-1960s to 1999, and again since 2022, it mostly lost money in such months."
  - "When inflation was below 2%, US shares and bonds tended to move in opposite directions, and when it was between 4% and 6% they moved together. Inflation explains only part of the switch."
  - "Bonds made a portfolio of shares calmer in every period. The gain in bad months came and went, and before 1914 even low inflation did not bring it."
cover:
  image: /assets/images/articles/stock-bond-correlation/cover.jpg
  alt: "Watercolour of boys playing on a plank laid over a rock on a beach, two at each end and one standing in the middle to keep the balance, with sailing boats and a bait shed behind them."
  credit: "The See-Saw, Winslow Homer, about 1873, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Winslow_Homer_-_The_See-Saw_(1873).jpg"
  position: "50% 60%"
  creator: "Winslow Homer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the worst fifth of months for US shares between 2000 and 2021, ten-year government bonds gained 1.4% on average. From the mid-1960s to 1999, and again since 2022, they lost money in such months.

Why did bonds protect shares in some decades and not in others? Inflation is part of the answer. When prices had risen by less than 2% over the past year, shares and bonds tended to move in opposite directions, and when they had risen by more than about 3% they moved together. But low inflation did not turn bonds into a hedge, something that gains when shares fall, before 1914, when most large economies were on the gold standard.

Adding bonds made a portfolio of shares calmer in all of these periods, because bonds move far less than shares do. My question is whether bonds also gained when shares fell, which is what a balanced portfolio and the risk models behind it count on. I use Robert Shiller's US data from 1871 to 2025, OECD data for eleven markets from 1971 and the yearly returns of 16 markets from 1871 to 2020.

## Shares and Bonds Moved Together Far More Often Than Apart

Whether bonds rise when shares fall is measured by the correlation of their returns. A correlation of 1 means the two move in step, 0 means they move independently, and a negative number means that one tends to rise when the other falls.

In theory the correlation can be positive or negative. A share and a bond are both worth what their future payments are worth today, and that value falls when the interest rate rises, so a higher rate should hurt both. Robert Shiller and Andrea Beltratti found in [Stock Prices and Bond Yields](https://ideas.repec.org/a/eee/moneco/v30y1992i1p25-46.html){:target="_blank"} (1992), on yearly data from 1871 to 1989, that share prices fell even more than their model said they should when long-term rates went up. News about economic growth works the other way, because good news helps the profits of companies and hurts a bond, whose interest payments, the coupons, are fixed. Which of the two is stronger decides the sign, and it changed more than once:

{% capture code_history %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)

# monthly returns of US shares, and of a ten-year bond bought at par and rolled every month
prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
shares = (shiller["Real Total Return Price"] * prices).pct_change()
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

returns = pd.DataFrame({"shares": shares, "bonds": bonds, "inflation": prices.pct_change(12)}).loc["1871-02":]
monthly = returns.loc["1953-02":]
periods = {
    "1953 to 1965": ("1953-02", "1965-12"),
    "1966 to 1999": ("1966-01", "1999-12"),
    "2000 to 2021": ("2000-01", "2021-12"),
    "2022 to 2025": ("2022-01", "2025-12"),
}

# correlation over the past five years, and per period
rolling = monthly["shares"].rolling(60).corr(monthly["bonds"]).dropna()
per_period = {name: monthly.loc[start:end, "shares"].corr(monthly.loc[start:end, "bonds"]) for name, (start, end) in periods.items()}
whole_period = monthly["shares"].corr(monthly["bonds"])

# the last period in two halves
halves = {name: monthly.loc[start:end, "shares"].corr(monthly.loc[start:end, "bonds"]) for name, (start, end) in {"2022 and 2023": ("2022-01", "2023-12"), "2024 and 2025": ("2024-01", "2025-12")}.items()}

# calendar-year returns, over the past 20 years
wealth = (1 + returns[["shares", "bonds"]]).cumprod()
by_year = wealth[wealth.index.str.endswith("-12")].pct_change().dropna()
by_year.index = by_year.index.str[:4]
rolling_years = by_year["shares"].rolling(20).corr(by_year["bonds"]).dropna()

# how often the sign of five years was also the sign of the next five
later = rolling.shift(-60).dropna()
same_sign = ((rolling[later.index] > 0) == (later > 0)).mean()

# volatility of a 60/40 portfolio with the volatilities of 2000 to 2021 and another correlation
calm = monthly.loc["2000-01":"2021-12"].std() * 12**0.5
mix = {
    name: (0.36 * calm["shares"] ** 2 + 0.16 * calm["bonds"] ** 2 + 0.48 * value * calm["shares"] * calm["bonds"]) ** 0.5
    for name, value in per_period.items()
}
```
{% endcapture %}
{% include ft-chart.html id="sbc-history" src="/assets/data/article-charts.json" label="Correlation between the returns of US shares and ten-year government bonds, over five years of monthly returns and 20 years of yearly returns, to December 2025" code=code_history mcp="Using Robert Shiller's US stock market data, what was the correlation between the monthly change in the real total return price and the monthly change in the long interest rate from 1966 to 1999 and from 2000 to 2021?" %}

**Shares and bonds moved together from the mid-1960s to 1999, moved apart from 2000 to 2021, and have moved together again since 2022.** Their correlation went from about 0.3 to about -0.3 and back. The mid-1960s were when inflation in the United States started to rise, 2000 was the end of the dot-com boom, and 2022 the year in which the Federal Reserve raised rates faster than it had in decades. Measured over all years at once, the correlation is close to zero, a figure that describes none of these periods.

In 2024 and 2025 alone the correlation was slightly below zero again. Two years are too short to call that another change, because a figure this close to zero could simply be chance.

The yearly returns go back to 1872, and for most of that record shares and bonds had a weak tendency to move together. The negative correlation that many risk models were built on in the 2010s was one of the exceptions. Measured on five years of monthly returns, it was at its most negative in early 2015.

## The Bond Rose in Bad Months From 2000 to 2021 and Fell Since

A correlation covers all months, and a hedge has to work in the bad ones. So I took the fifth of months with the lowest return on shares in each period, and the bond did very different things in them:

{% capture code_falls %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)

# monthly returns of US shares, and of a ten-year bond bought at par and rolled every month
prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
shares = (shiller["Real Total Return Price"] * prices).pct_change()
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

returns = pd.DataFrame({"shares": shares, "bonds": bonds, "inflation": prices.pct_change(12)}).loc["1871-02":]
monthly = returns.loc["1953-02":]
periods = {
    "1953 to 1965": ("1953-02", "1965-12"),
    "1966 to 1999": ("1966-01", "1999-12"),
    "2000 to 2021": ("2000-01", "2021-12"),
    "2022 to 2025": ("2022-01", "2025-12"),
}

# the fifth of months with the lowest return on shares, per period
results = {}
for name, (start, end) in periods.items():
    period = monthly.loc[start:end]
    worst = period[period["shares"] <= period["shares"].quantile(0.2)]
    results[name] = {
        "Shares, worst fifth": worst["shares"].mean(),
        "Bond, worst fifth": worst["bonds"].mean(),
        "Bond, all months": period["bonds"].mean(),
        "Months with a gain": (worst["bonds"] > 0).mean(),
    }

results = pd.DataFrame(results).T
```
{% endcapture %}
{% include ft-chart.html id="sbc-falls" src="/assets/data/article-charts.json" label="Average return of a ten-year US government bond in the worst fifth of months for shares, in four periods from 1953 to 2025" code=code_falls mcp="Using Robert Shiller's US stock market data, what were the real total return price, the long interest rate and the consumer price index in September, October and November 2008, and in August and September 2022?" %}

**From 2000 to 2021 the bond gained 1.4% on average in the worst months for shares, and it rose in more than eight of every ten of them.** That is more than three times what it earned in an ordinary month, so it worked like an insurance policy that also paid its owner in quiet months.

From the mid-1960s to 1999 the bond lost a little in the worst months, but far less than shares did, so it was a poor hedge, although holding it still spread the risk. Since 2022 it has lost money in seven of the ten worst months for shares.

## Inflation Separated the Decades

The years in which the hedge failed seem to be the years of high inflation. For [the years in which a 60/40 portfolio lost on both legs](/articles/sixty-forty-portfolio), when shares and bonds both fell, that was mostly true. To test the idea I put every month in a group by the inflation of the 12 months before it:

{% capture code_inflation %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)

# monthly returns of US shares, and of a ten-year bond bought at par and rolled every month
prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
shares = (shiller["Real Total Return Price"] * prices).pct_change()
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

returns = pd.DataFrame({"shares": shares, "bonds": bonds, "inflation": prices.pct_change(12)}).loc["1871-02":]
monthly = returns.loc["1953-02":]
periods = {
    "1953 to 1965": ("1953-02", "1965-12"),
    "1966 to 1999": ("1966-01", "1999-12"),
    "2000 to 2021": ("2000-01", "2021-12"),
    "2022 to 2025": ("2022-01", "2025-12"),
}

# every month in a group by the inflation of the past 12 months
edges = [-1, 0.02, 0.03, 0.04, 0.06, 1]
labels = ["Below 2%", "2% to 3%", "3% to 4%", "4% to 6%", "Above 6%"]
groups = pd.cut(monthly["inflation"], edges, right=False, labels=labels)
by_inflation = pd.Series({name: group["shares"].corr(group["bonds"]) for name, group in monthly.groupby(groups, observed=True)})

# fourteen periods of five years
five_years = {}
for start in range(1956, 2026, 5):
    period = monthly.loc[f"{start}-01":f"{start + 4}-12"]
    five_years[f"{start} to {start + 4}"] = {"inflation": period["inflation"].mean(), "correlation": period["shares"].corr(period["bonds"])}
five_years = pd.DataFrame(five_years).T
explained = five_years["inflation"].corr(five_years["correlation"]) ** 2

# the same share explained when the periods of five years start in another year
other_starts = {}
for first in range(1954, 1959):
    spans = [monthly.loc[f"{start}-01":f"{start + 4}-12"] for start in range(first, 2022, 5)]
    points = pd.DataFrame([{"inflation": span["inflation"].mean(), "correlation": span["shares"].corr(span["bonds"])} for span in spans])
    other_starts[first] = points["inflation"].corr(points["correlation"]) ** 2

# the check within each period: months below and above 3%
within = {}
for name, (start, end) in periods.items():
    period = monthly.loc[start:end]
    low, high = period[period["inflation"] < 0.03], period[period["inflation"] >= 0.03]
    within[name] = {"below 3%": low["shares"].corr(low["bonds"]), "above 3%": high["shares"].corr(high["bonds"])}
within = pd.DataFrame(within).T

# level against volatility of inflation, over the past five years
rolling = monthly["shares"].rolling(60).corr(monthly["bonds"])
level = rolling.corr(monthly["inflation"].rolling(60).mean()) ** 2
volatility = rolling.corr(monthly["inflation"].rolling(60).std()) ** 2
```
{% endcapture %}
{% include ft-chart.html id="sbc-inflation" src="/assets/data/article-charts.json" label="Correlation between the monthly returns of US shares and bonds by rate of inflation, 1953 to 2025" code=code_inflation mcp="Using Robert Shiller's US stock market data, what was the average 12-month change in the consumer price index from 1976 to 1980, from 2011 to 2015 and from 2021 to 2025?" %}

**With inflation below 2% shares and bonds moved in opposite directions, and with inflation between 4% and 6% they moved together.** The switch came at about 2% to 3%, and inflation above 6% did not make them move together more closely. Inflation is only part of the story, though, because across periods of five years it explains about a third of the differences in correlation.

Six economists at AQR offer a fuller explanation in [A Changing Stock-Bond Correlation](https://www.aqr.com/insights/research/journal-article/a-changing-stock-bond-correlation){:target="_blank"} (2023). Shares and bonds react in opposite directions to news about growth and in the same direction to news about inflation. So in their model what matters is which kind of news is larger, more than the level of inflation itself.

John Campbell, Carolin Pflueger and Luis Viceira add in [Macroeconomic Drivers of Bond and Equity Risks](https://doi.org/10.1086/707766){:target="_blank"} (2020) that what high inflation signals changed around 2001. Before that, higher inflation came with a weak economy, which is bad for shares and bonds. After it, higher inflation came with a strong economy, which is bad for bonds only.

## In 2022 the Real Yield Took Over

That story can be checked from 2003 on, because inflation-linked Treasury bonds split the ten-year yield into two parts. The real yield is what a bond pays after inflation, and the rest is expected inflation, the rate of inflation that the bond market counts on. Shares followed a different part before and after 2022:

{% capture code_parts %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["2002-12":"2025-12"]
shiller.index = shiller.index.astype(str)
shares = (shiller["Real Total Return Price"] * shiller["Consumer Price Index"]).pct_change().rename("shares")

# the ten-year yield in two parts, as monthly averages
treasury = Economics(start_date="2002-12-01", end_date="2025-12-31")
real_yield = treasury.get_real_yield_curve(countries="United States")[("United States", "10Y")]
expected = treasury.get_breakeven_inflation_expectations(countries="United States")[("United States", "10Y")]
parts = pd.DataFrame({"Real yield": real_yield, "Expected inflation": expected}).astype(float).dropna()
parts["Nominal yield"] = parts.sum(axis=1)
parts = parts.groupby(parts.index.astype(str).str[:7]).mean()

# correlation over the past 36 months
changes = parts.diff().join(shares).dropna()
rolling = pd.DataFrame({name: changes[name].rolling(36).corr(changes["shares"]) for name in ("Expected inflation", "Real yield")}).dropna()

# the same correlation before and from September 2008
split = pd.DataFrame({"to August 2008": changes.loc[:"2008-08"].corr()["shares"], "to 2021": changes.loc["2008-09":"2021-12"].corr()["shares"]})

# change in basis points for every 1% on shares; the two parts add up to the nominal yield
sensitivity = pd.DataFrame({
    name: changes.loc[start:end, list(parts)].apply(lambda part: part.cov(changes.loc[start:end, "shares"])) / changes.loc[start:end, "shares"].var() * 100
    for name, (start, end) in {"2003 to 2021": ("2003-02", "2021-12"), "2022 to 2025": ("2022-01", "2025-12")}.items()
})
```
{% endcapture %}
{% include ft-chart.html id="sbc-parts" src="/assets/data/article-charts.json" label="Correlation of US shares with changes in the real yield and in expected inflation over the past 36 months, 2006 to 2025" code=code_parts mcp="What were the ten-year real yield and the ten-year breakeven inflation of the United States at the end of December 2021 and at the end of December 2025?" %}

**Until 2021 shares moved with expected inflation, and from 2022 they moved against the real yield.** Before 2022 a good month for shares was usually one in which the market expected more inflation, which pushed yields up and bond prices down. So bonds lost on good news for shares and gained on bad news, which is what made them a hedge. That link only became strong after Lehman Brothers failed in September 2008.

In 2022 the bond market did not expect the high inflation to last, so the rise in yields came from the real yield. A higher real yield makes every future payment worth less, so shares and bonds fell together. The real yield did most of its rising before the end of 2023, and the link has become weaker since.

My reading is that a hedge fails when a change in interest rates is itself the news, and works when rates are only reacting to other news. The figures show which part of the yield moved and leave the cause open.

## Low Inflation Was Not Enough Before 1914

One country is a small sample, so I did the same for eleven markets with monthly data from 1971 and for 16 markets with yearly returns back to 1871:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
countries = [
    "Australia", "Canada", "France", "Germany", "Ireland", "Netherlands",
    "New Zealand", "South Africa", "Switzerland", "United Kingdom", "United States",
]
share_prices = economics.get_share_prices(countries=countries, period="monthly").astype(float)
long_rates = economics.get_long_term_interest_rate(countries=countries, period="monthly").astype(float)
share_prices.index, long_rates.index = share_prices.index.astype(str), long_rates.index.astype(str)

# a ten-year bond bought at par and rolled every month
before = long_rates.shift(1)
discount = (1 + long_rates / 12) ** -119
bonds = (before / long_rates) * (1 - discount) + discount + before / 12 - 1
shares = share_prices.pct_change()

spans = {"1971 to 1999": ("1971-02", "1999-12"), "2000 to 2021": ("2000-01", "2021-12"), "2022 to 2025": ("2022-01", "2025-12")}
markets = pd.DataFrame({name: {c: shares.loc[a:z, c].corr(bonds.loc[a:z, c]) for c in countries} for name, (a, z) in spans.items()})

# yearly returns in 16 countries since 1871, used under the database's non-commercial licence
history = Economics(start_date="1870-01-01", end_date="2020-12-31")
equity = history.get_long_run_asset_returns(asset_class="equity", real=False, accept_licence=True).astype(float)
equity_real = history.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
government = history.get_long_run_asset_returns(asset_class="bonds", real=False, accept_licence=True).astype(float)
inflation = (1 + equity) / (1 + equity_real) - 1

eras = {}
for start, end in [(1871, 1913), (1914, 1945), (1946, 1965), (1966, 1999), (2000, 2020)]:
    each = {}
    for country in equity:
        pair = pd.DataFrame({"shares": equity[country], "bonds": government[country], "inflation": inflation[country]})
        pair = pair.loc[str(start):str(end)].dropna()
        pair = pair[pair["inflation"].abs() < 0.5]
        if len(pair) >= 10:
            each[country] = pair["shares"].corr(pair["bonds"])
    eras[f"{start} to {end}"] = pd.Series(each).mean()
```
{% endcapture %}
{% include ft-chart.html id="sbc-markets" src="/assets/data/article-charts.json" label="Correlation between shares and government bonds in eleven markets since 1971 and on average in 16 markets since 1871" code=code_markets mcp="What were the monthly OECD share prices and long-term interest rates of the United Kingdom, Germany and South Africa from December 2021 to December 2025?" %}

**In nine of the eleven markets bonds moved against shares from 2000 to 2021, and in all eleven they moved with shares before and after.** South Africa is the useful exception. Its prices rose faster than in any of the other markets from 2000 to 2021, and its shares and bonds kept moving together. In Switzerland they moved together again from 2022 even though inflation there stayed low.

The long history spoils the simple rule. From 1871 to 1913, under the gold standard, inflation was lower than in any later period, and still shares and bonds moved together about as much as from 1966 to 1999. Only the years from 2000 to 2020 had a negative average. If low inflation were enough, bonds would have hedged shares before 1914.

## Inflation Hardly Sorted the Months Before 2022

The first trap is in my own chart. Months with low inflation come mostly from the 1950s, the early 1960s and the years after 2000, so the inflation groups also compare one era with another. Within the long periods most of the difference disappears. From 1966 to 1999 shares and bonds moved together whether inflation was high or low, and from 2000 to 2021 they moved apart in both cases. The 1990s had low inflation for years before the sign changed.

The years since 2022 do fit the rule, but almost all of their months with low inflation came after the middle of 2024, so that is one episode and no proof.

The second trap is how often you measure. With daily closes, shares and bonds hardly moved together from 2022 to 2025, and with month-end closes they moved together strongly. A risk model that runs on daily returns therefore saw much less of the change than the owner of the portfolio did.

The third trap is the size of the sample. Four years of monthly returns are enough to say that shares and bonds moved together from 2022 to 2025, and too few to say how closely. The dates that separate the periods are also my own choice, made with the chart in front of me, and that makes the periods look cleaner than they were for someone who lived through them.

## What This Means for a Bond Allocation

Take a portfolio of 60% shares and 40% bonds, with both moving as much as they did from 2000 to 2021. With the correlation of 1966 to 1999 instead of that of 2000 to 2021, and nothing else changed, the portfolio's risk, measured as how much its value swings, would have been about a fifth higher. A stress test of a balanced portfolio should include that, because a model that estimates the correlation on five or ten years of data only picks up the change after the losses.

The recent past is a reasonable guide most of the time. In four out of five months since 1958, the sign over the past five years was also the sign over the next five. The misses came in the years before the sign changed, in the early 1960s, around 2000 and at the end of the 2010s, which is when a warning would have been worth something. Holding bonds is easier to defend if the case doesn't depend on a negative correlation. Bonds lowered the risk of a portfolio from 1966 to 1999 too, only by less, and their coupons made up for a large part of that.

I would watch two things. One is inflation, with 2% to 3% as the range in which the sign has changed in the United States. The other is how shares respond to the real yield, because the change of 2022 came from there. In 2024 and 2025 inflation was inside that range and shares hardly moved with the real yield. Together they fit the weak correlation of those two years, but neither tells you when it will change next. A long period of low inflation in which shares and bonds still move together, as they did before 1914, would show that the years from 2000 to 2021 were an exception.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025. The US Treasury's nominal and real par yield curves, daily, 2003 to 2025. OECD share prices and long-term interest rates, monthly, for eleven markets, to December 2025. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly returns on equity and government bonds for 16 countries, 1871 to 2020, where the database ends, used under its non-commercial licence (CC BY-NC-SA 4.0). The check on daily and month-end closes uses the S&P 500 and the ten-year Treasury yield via FinancialModelingPrep.

**How the series is built:** Shiller's index is the S&P 500 from 1957, with the S&P 90 and the index of the Cowles Commission before it, and dividends reinvested. His prices and yields, like those of the OECD, are monthly averages. The long interest rate is the ten-year US government bond yield, a monthly series from 1953 and a yearly one before.

**What I did to it:** the bond return is that of a ten-year bond bought at par at the yield of the month and sold a month later at the new yield. All correlations are plain correlations of returns before inflation. Inflation is the change in consumer prices over 12 months. Expected inflation is the nominal yield minus the real yield. For the daily check I used the change in the yield with its sign reversed instead of a bond return. For the 16 markets I calculated one correlation per country and period, left out the 21 years in which prices changed by more than 50%, and took the average.

**Limits:** averages of a month smooth the returns. OECD share prices leave out dividends, which matters little for a correlation. Expected inflation from the bond market includes a premium for inflation risk and for liquidity. No costs or taxes.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Alfie Brixton, Jordan Brooks, Pete Hecht, Antti Ilmanen, Thomas Maloney and Nicholas McQuinn, [A Changing Stock-Bond Correlation: Drivers and Implications](https://www.aqr.com/insights/research/journal-article/a-changing-stock-bond-correlation){:target="_blank"} (Journal of Portfolio Management, 2023). John Campbell, Carolin Pflueger and Luis Viceira, [Macroeconomic Drivers of Bond and Equity Risks](https://doi.org/10.1086/707766){:target="_blank"} (Journal of Political Economy, 2020). Ewan Rankin and Muhummed Shah Idil, [A Century of Stock-Bond Correlations](https://www.rba.gov.au/publications/bulletin/2014/sep/8.html){:target="_blank"} (Reserve Bank of Australia Bulletin, 2014), which measures shares against bond yields, so its signs are the other way around.

{% include ft-charts-script.html %}
