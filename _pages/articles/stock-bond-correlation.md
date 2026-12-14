---
title: "Stock-Bond Correlation History: When Bonds Hedge Shares"
seo_title: "Stock-Bond Correlation History From 1871 to 2025"
date: 2027-07-15 15:00:00 +0200
last_modified_at: 2027-07-15
permalink: /articles/stock-bond-correlation
excerpt: "The correlation between US shares and government bonds was 0.28 from 1966 to 1999, -0.32 from 2000 to 2021 and 0.36 from 2022 to 2025. Bonds were a hedge when inflation was low, but before 1914 low inflation was not enough."
description: "Stock-bond correlation history: 0.28 from 1966 to 1999, -0.32 from 2000 to 2021 and 0.36 from 2022 to 2025. What inflation and real yields explain of it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A whole generation of investors learned that government bonds go up when shares go down. Their predecessors had learned the opposite, and both had decades of data to prove it."
key_points:
  - "The correlation between the monthly returns of US shares and ten-year government bonds was 0.28 from 1966 to 1999, -0.32 from 2000 to 2021 and 0.36 from 2022 to 2025. In 2024 and 2025 alone it was -0.18, which could simply be chance."
  - "In months with inflation below 2% over the past year the correlation was -0.32, and in months with inflation between 4% and 6% it was 0.31."
  - "Low inflation is no guarantee: from 1871 to 1913 the median inflation rate across 16 markets was 0.3% a year and their average correlation was 0.30, against -0.29 from 2000 to 2020."
cover:
  image: /assets/images/articles/stock-bond-correlation/cover.jpg
  alt: "Watercolour of boys playing on a plank laid over a rock on a beach, two at each end and one standing in the middle to keep the balance, with sailing boats and a bait shed behind them."
  credit: "The See-Saw, Winslow Homer, about 1873, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Winslow_Homer_-_The_See-Saw_(1873).jpg"
  position: "50% 60%"
  creator: "Winslow Homer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the worst fifth of months for US shares between 2000 and 2021, ten-year government bonds gained 1.4% on average. Between 1966 and 1999 they lost 0.2% in such months, and between 2022 and 2025 they lost 1.5%.

Why did bonds hedge shares in some decades and not in others? Inflation is part of the answer. When prices had risen by less than 2% over the past year, the correlation between the two was -0.32, and when they had risen by 4% to 6% it was 0.31. But low inflation did not turn bonds into a hedge before 1914. The size of a bond allocation, and the risk that a model gives to a balanced portfolio, depend on this one number and its sign.

Adding bonds made a portfolio of shares calmer in all of these periods, because bonds move far less than shares do. My question is whether they also gained when shares fell. I use Robert Shiller's US data from 1871 to 2025, OECD data for eleven markets from 1971 and the yearly returns of 16 markets from 1871 to 2020.

## The Sign Changed Three Times in 73 Years

On paper the sign can go either way. The price of a share and the price of a bond are both future payments discounted at an interest rate, so a higher rate should hurt both. Robert Shiller and Andrea Beltratti tested that in [Stock Prices and Bond Yields](https://ideas.repec.org/a/eee/moneco/v30y1992i1p25-46.html){:target="_blank"} (1992) on yearly data from 1871 to 1989, and found that share prices fell even more than the model said they should when long-term rates went up. News about growth works the other way. It is good for the profits of companies and bad for a bond with fixed coupons. Which of the two is stronger decides the sign, measured here over five years of monthly returns and, in the second tab, over 20 years of yearly returns:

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

**The correlation was -0.18 from 1953 to 1965, 0.28 from 1966 to 1999, -0.32 from 2000 to 2021 and 0.36 from 2022 to 2025.** Over all 73 years together it is 0.06, a number that describes none of the four periods. Measured over five years, the correlation was above zero in every month from July 1965 to February 2001. After that it was below zero until November 2023, apart from three months in 2007.

The last period has two halves. In 2022 and 2023 the correlation was 0.56, and in 2024 and 2025 it was -0.18. Two years are too short to call that a fourth change, because a figure this close to zero could simply be chance. The five-year figure still includes 2022 and stood at 0.34 in December 2025.

The yearly returns go back further. From 1872 to 1952 their correlation was 0.10, and over 20 years it was positive every time. So for most of the record shares and bonds had a weak tendency to move together. The negative correlation that many risk models were calibrated on in the 2010s was at its lowest in the five years to March 2015, at -0.68. Before 2000 the monthly figure had never been below -0.38, in July 1959.

## Bonds Gained 1.4% in the Worst Months From 2000 to 2021

A correlation is about all months, and a hedge has to work in the bad ones. So I took the fifth of months with the lowest return on shares in each period. The average return of the bond in those months, next to its return in all months:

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

**From 2000 to 2021 the bond gained 1.4% on average in the worst months for shares, and it had a gain in 83% of them.** Shares lost 4.9% on average in those months, so a dollar in bonds made up for a bit more than a quarter of the loss on a dollar in shares. The bond returned 0.4% in an ordinary month. It paid more than three times that when it was needed, which is an insurance policy that also pays its owner in quiet months.

From 1966 to 1999 the bond lost 0.2% in the worst months, against a gain of 0.6% in all months. That is a poor hedge but a decent diversifier, because shares lost 3.9% in the same months. A positive correlation of 0.28 means that bonds added little protection, while they still made the portfolio a lot calmer than shares alone. The period from 2022 to 2025 was different, with a bond that lost money in seven of the ten worst months for shares. Two of the three gains came in March and April 2025, when shares lost more than 5% in each month.

## Inflation Separated the Decades

The bad years for the hedge and the years of high inflation look like the same years, and in [the years in which a 60/40 portfolio lost on both legs](/articles/sixty-forty-portfolio) they mostly were. To test it for the correlation I put every month in a group by the inflation of the 12 months before it. The second tab has the average inflation and the correlation of fourteen periods of five years:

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

**With inflation below 2% the correlation was -0.32, and with inflation between 4% and 6% it was 0.31.** Between 2% and 3% it was close to zero, so that is about where the sign changes. Above 6% the correlation was not higher than in the group before it. Across the fourteen periods, average inflation explains about a third of the differences in correlation, so there is a lot that it leaves open.

Six economists at AQR looked for a better explanation in [A Changing Stock-Bond Correlation](https://www.aqr.com/insights/research/journal-article/a-changing-stock-bond-correlation){:target="_blank"} (2023). Shares and bonds react in opposite directions to news about growth and in the same direction to news about inflation, so in their model the level of inflation is not what matters. It is the volatility of growth against that of inflation, and the correlation between the two. They explain about 70% of the long-term variation with it. A rough version of my own did worse: over rolling periods of five years the level of inflation explains 34% of the correlation and the volatility of inflation 7%. I only measured inflation itself though, and their model also has growth in it.

The economy can also change in what inflation stands for. John Campbell, Carolin Pflueger and Luis Viceira estimate in [Macroeconomic Drivers of Bond and Equity Risks](https://doi.org/10.1086/707766){:target="_blank"} (2020) that the correlation between inflation and the output gap went from negative to positive in 2001. Before that year higher inflation came with a weak economy, which is bad for shares and bonds. After it, higher inflation came with a strong one, which is bad for bonds only.

## In 2022 the Real Yield Took Over

That story can be checked from 2003 on, because inflation-linked Treasury bonds split the ten-year yield into a real yield and the inflation that the market expects. The correlation of shares with the changes in each part, over the past 36 months:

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

**From 2003 to 2021 shares moved with expected inflation, with a correlation of 0.51, and hardly at all with the real yield, at -0.05.** From 2022 to 2025 the correlation with expected inflation fell to 0.29 and the one with the real yield went to -0.52.

The link with expected inflation is younger than the hedge itself. Until August 2008 it was slightly negative, at -0.20, and the bonds got what help they gave from the real yield, at 0.24. It only became the main force in the months after Lehman Brothers failed in September 2008.

The two parts add up to the nominal yield, so they can be counted. In the first period a month in which shares gained 1% came with a rise of 2.0 basis points in expected inflation and a fall of 0.3 basis points in the real yield. Bonds lost on good news for shares, and gained on bad news. From 2022 the same 1% came with a rise of 0.8 basis points in expected inflation and a fall of a bit more than 3 basis points in the real yield. What moved both markets was the rate at which everything is discounted, which rose by 2.9 percentage points in those four years, while expected inflation ended them slightly lower.

High inflation was the reason for the rate increases, but the bond market did not expect it to last. The loss on bonds in 2022 came from the real yield, and shares had the same problem. The real yield did almost all of its rising before the end of 2023, and the link became weaker after that. Over 36 months the correlation with the real yield was lowest in June 2024, at -0.70, and by December 2025 it was -0.26.

My reading is that a hedge fails when interest rates are the news, and works when interest rates respond to other news. The figures show which part of the yield moved and leave the cause open.

## Low Inflation Was Not Enough Before 1914

One country with three changes of sign is a small sample. The same calculation for eleven markets with monthly data from 1971, and in the second tab the average of 16 markets with yearly returns from 1871:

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

**In all eleven markets the correlation was positive from 1971 to 1999, and in nine of them it was negative from 2000 to 2021.** The median went from 0.27 to -0.20, and then to 0.35 from 2022 to 2025, when all eleven were positive again. South Africa is the useful exception. Its prices rose by 5.5% a year from 2000 to 2021, the most of these markets, and its correlation stayed positive at 0.19. In Switzerland the correlation went up to 0.21 from 2022 to 2025 with inflation of 1.3%, so stable prices at home did not keep the hedge intact there.

The long history spoils the simple rule. From 1871 to 1913 the median inflation rate of the 16 markets was 0.3% a year, lower than in any later period, and the average correlation was 0.30. It was about the same from 1966 to 1999, when the median inflation rate was 4.8%. The negative average of -0.29 from 2000 to 2020 is the only one of the five. If low inflation were enough, bonds would have hedged shares under the gold standard.

## Inflation Hardly Sorted the Months Before 2022

The first trap is in my own chart. Months with low inflation come mostly from the 1950s, the early 1960s and the years after 2000, so the groups also compare one era with another. Within the two longest periods, most of the difference disappears. From 1966 to 1999 the correlation was 0.23 in months with inflation below 3% and 0.30 in months above it. From 2000 to 2021 it was -0.36 and -0.22. The 1990s had low inflation for years before the sign changed, so a fall in inflation did not bring the hedge back straight away.

The years since 2022 do fit the rule. The correlation was 0.60 in the months with inflation above 3% and -0.39 in those below it. But there are only 17 months below 3%, all but one of them from June 2024 on, so this is one episode and no proof.

The second trap is the frequency. With daily closes of the S&P 500 and the ten-year yield, the correlation from 2022 to 2025 was 0.05. With month-end closes it was 0.60. For the two longer periods before it, daily and monthly figures differ by 0.02. A risk model that runs on daily returns therefore saw much less of the change than the owner of the portfolio did.

The third is the size of the sample. Four years of monthly returns are enough to say that the correlation from 2022 to 2025 was above zero, and too few to say by how much. The break dates are also mine, chosen with the chart in front of me, and that makes the periods look cleaner than they were for someone who lived through them.

## What This Means for a Bond Allocation

The volatility of a 60/40 portfolio with the shares and bonds of 2000 to 2021 was 7.4% a year. With the correlation of 1966 to 1999 and nothing else changed it would have been 8.8%, about a fifth more risk with the same holdings. A stress test of a balanced portfolio should include that, because a model that estimates the correlation on five or ten years of data will only pick it up after the losses.

The recent past is a reasonable guide most of the time. The sign of the correlation over five years was also the sign over the next five in 80% of months since 1958. The misses are in the years before the sign changed, in the early 1960s, around 2000 and at the end of the 2010s, which is when a warning would have been worth something. A bond allocation is easier to defend if it doesn't need the negative sign: bonds lowered the risk of a portfolio from 1966 to 1999 too, only less, and they paid for a large part of it in coupons.

I would watch two things. One is inflation, with 2% to 3% as the range in which the sign has changed in the United States. The other is how shares respond to the real yield, because the change of 2022 came from there. In 2024 and 2025 inflation averaged 2.8%, inside that range, and shares hardly moved with the real yield. Both fit the lower correlation of those two years, but neither predicts the next change. A long period of low inflation in which shares and bonds still move together, as they did before 1914, would show that the years from 2000 to 2021 were the exception.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025. The US Treasury's nominal and real par yield curves, daily, 2003 to 2025. OECD share prices and long-term interest rates, monthly, for eleven markets, to December 2025. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly returns on equity and government bonds for 16 countries, 1871 to 2020, where the database ends, used under its non-commercial licence (CC BY-NC-SA 4.0). The check on daily and month-end closes uses the S&P 500 and the ten-year Treasury yield via FinancialModelingPrep.

**How the series is built:** Shiller's index is the S&P 500 from 1957, with the S&P 90 and the index of the Cowles Commission before it, and dividends reinvested. His prices and yields, like those of the OECD, are monthly averages. The long interest rate is the ten-year US government bond yield, a monthly series from 1953 and a yearly one before.

**What I did to it:** the bond return is that of a ten-year bond bought at par at the yield of the month and sold a month later at the new yield. All correlations are plain correlations of returns before inflation. Inflation is the change in consumer prices over 12 months. Expected inflation is the nominal yield minus the real yield. For the daily check I used the change in the yield with its sign reversed instead of a bond return. For the 16 markets I calculated one correlation per country and period, left out the 21 years in which prices changed by more than 50%, and took the average.

**Limits:** averages of a month smooth the returns. OECD share prices leave out dividends, which matters little for a correlation. Expected inflation from the bond market includes a premium for inflation risk and for liquidity. No costs or taxes.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Alfie Brixton, Jordan Brooks, Pete Hecht, Antti Ilmanen, Thomas Maloney and Nicholas McQuinn, [A Changing Stock-Bond Correlation: Drivers and Implications](https://www.aqr.com/insights/research/journal-article/a-changing-stock-bond-correlation){:target="_blank"} (Journal of Portfolio Management, 2023). John Campbell, Carolin Pflueger and Luis Viceira, [Macroeconomic Drivers of Bond and Equity Risks](https://doi.org/10.1086/707766){:target="_blank"} (Journal of Political Economy, 2020). Ewan Rankin and Muhummed Shah Idil, [A Century of Stock-Bond Correlations](https://www.rba.gov.au/publications/bulletin/2014/sep/8.html){:target="_blank"} (Reserve Bank of Australia Bulletin, 2014), which measures shares against bond yields, so its signs are the other way around.

{% include ft-charts-script.html %}
