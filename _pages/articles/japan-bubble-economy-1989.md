---
title: "Japan's Bubble of 1989: 34 Years to Regain the Nikkei Peak"
date: 2030-06-04 15:00:00 +0200
last_modified_at: 2029-01-02
permalink: /articles/japan-bubble-economy-1989
excerpt: "Japanese shares closed 1989 at a record they did not beat again for 34 years, and house prices fell for almost two decades after it."
description: "Japan's bubble of 1989 explained in data: the Nikkei 225 tripled in four years, lost 81.9% and took 34 years to regain its peak, while house prices fell 46.5% in 18 years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the late 1980s Japanese companies seemed to win everywhere, and in Tokyo the prices of shares and land rose as if that would go on. The way back from what followed took a generation."
cover:
  image: /assets/images/articles/japan-bubble-economy-1989/cover.jpg
  alt: "Aerial photograph looking straight down on a densely built part of Tokyo in October 1989, with thousands of small roofs between a few wide streets and the trees of a large park in the lower left corner."
  credit: "Aerial photograph of Shinjuku, Tokyo, 20 October 1989, Geospatial Information Authority of Japan, CC BY 4.0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:GSI_CKT893-C5-26_19891020.jpg"
  position: "50% 50%"
  creator: "Geospatial Information Authority of Japan"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

In the autumn of 1985 the five largest economies met at the Plaza Hotel in New York and agreed to bring the dollar down. The yen rose so fast after it that Japan's exporters, the companies the country's growth had been built on, went into a slump. To help them, the Bank of Japan made money cheap. Banks lent it to companies and households, who put it into shares and land, often using land as the security for the loan.

On Friday 29 December 1989, the last trading day of the year, the Nikkei 225, an index of 225 large companies listed in Tokyo, closed at a record. How long would it take to get back there, and why? The answer has as much to do with debt, land and the prices in the shops as with shares. I follow the episode with the daily closes of the Nikkei 225 and the OECD's house price index for Japan. Next to that, I look at the central bank's interest rate, at borrowing and at consumer prices.

## Cheap Money After the Plaza Accord

The Bank of Japan cut its official discount rate, the rate at which it lent to banks, several times in 1986 and early 1987, to a low of 2.5%, and then left it there for more than two years. Shares took off:

{% capture code_rise %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1984-01-01", end_date="2024-12-31", benchmark_ticker=None)

nikkei = toolkit.get_historical_data()["Close"].dropna().astype(float)
nikkei.index = nikkei.index.astype(str)

rise = nikkei.loc["1985-01-04":"1989-12-29"]
times_plaza = nikkei.loc["1989-12-29"] / nikkei.loc["1985-09-20"]
year_ends = nikkei.groupby(nikkei.index.str[:4]).last()
per_year = year_ends.pct_change().loc["1985":"1989"]

economics = Economics(start_date="1955-01-01", end_date="2024-12-31")

# the official discount rate at the end of each month
policy = economics.get_central_bank_policy_rate(countries="Japan", period="daily")["Japan"]
policy.index = policy.index.astype(str)
discount_rate = policy.loc["1985-01-01":"1991-12-31"]
discount_rate = discount_rate.groupby(discount_rate.index.str[:7]).last()

# credit to households and companies as a share of GDP, against its trend
credit_gap = economics.get_credit_to_gdp_gap(countries="Japan")["Japan"]
credit_gap.index = credit_gap.index.astype(str)
credit_gap = credit_gap.loc["1980Q1":"1999Q4"]
```
{% endcapture %}
{% include ft-chart.html id="jpb-rise" src="/assets/data/article-charts.json" label="Daily close of the Nikkei 225 from January 1985 to December 1989, the official discount rate of the Bank of Japan from 1985 to 1991 and the credit-to-GDP gap of Japan from 1980 to 1999" code=code_rise mcp="What was the daily close of the Nikkei 225 (^N225) on 20 September 1985 and on 29 December 1989, and how many times its close of 20 September 1985 was the close of 29 December 1989?" %}

**In a little over four years the Nikkei 225 tripled.**

Credit grew with it. The credit-to-GDP gap measures how far the debt of households and companies, as a share of the economy, lies above its own long-term trend. Japan's gap rose so far that for almost five years it was above the level at which the Basel III rules, written after the crisis of 2008, ask banks to hold the largest extra capital buffer, more funding from shareholders that can absorb losses.[^bis]

Consumer prices gave no warning. Inflation stayed low through the boom, which is one reason the central bank saw little need to raise its rate. Economists of the Bank of Japan later estimated that the gains on shares and land from 1986 to 1989 came to about four and a half times what Japan's whole economy produced in a year.[^okina]

## The Brake Came Late and Hard

In May 1989 the Bank of Japan started to raise its rate, and it kept going after the stock market turned, until the summer of 1990. In the spring of 1990 the Ministry of Finance also told banks to keep their lending to property firms from growing faster than the rest of their lending.[^okina] For almost twenty years the index fell, recovered a little and fell again:

{% capture code_fall %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1984-01-01", end_date="2024-12-31", benchmark_ticker=None)

nikkei = toolkit.get_historical_data()["Close"].dropna().astype(float)
nikkei.index = nikkei.index.astype(str)

# the distance from the record close of 29 December 1989
record = nikkei.loc["1989-12-29"]
below_record = nikkei.loc["1989-12-29":"2024-12-30"] / record - 1
lowest = below_record.agg(["min", "idxmin"])
first_close_above = nikkei[(nikkei.index > "1989-12-29") & (nikkei > record)].index[0]

# the share of the days up to the new record with a close below half the old one
until_back = below_record.loc[:"2024-02-21"]
below_half = (until_back < -0.5).mean()

# the change per calendar year
year_ends = nikkei.groupby(nikkei.index.str[:4]).last()
per_year = year_ends.pct_change().loc["1985":"2024"]
down_years = (per_year.loc["1990":"2012"] < 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="jpb-fall" src="/assets/data/article-charts.json" label="Daily close of the Nikkei 225 against its record close of 29 December 1989, to 30 December 2024, and its change per calendar year from 1985 to 2024" code=code_fall mcp="What was the lowest daily close of the Nikkei 225 (^N225) between 29 December 1989 and 22 February 2024, on which date was it, and how far was it below the close of 29 December 1989?" %}

**At its low, in March 2009, the index was more than four fifths below its record.**

The fall came in steps. The first one, in 1990, at one point took off almost half. Between the steps there were years that looked like a recovery, such as 1999, when technology shares rose around the world, and 2005. Each time the index went on to a lower low, the last one in the global financial crisis of 2008 and 2009. For a shareholder it meant one rally after another that turned out to be a false start. How long a [fall from a record lasts says more about its risk than how much prices swing from day to day](/articles/risk-exposure-major-indices-finance-toolkit).

## Land Went On Falling

Land was the other half of the bubble. When a bank lent against a plot, the price of that plot decided how safe the loan was. House prices kept rising for about a year after shares turned, and then they started to go down:

{% capture code_land %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="2024-12-31")

# the house price index before and after consumer prices, 2015 = 100
house_prices = economics.get_house_prices(countries="Japan", quarterly=True)["Japan"]
real_house_prices = economics.get_house_prices(countries="Japan", quarterly=True, inflation_adjusted=True)["Japan"]
house_prices.index = house_prices.index.astype(str)
real_house_prices.index = real_house_prices.index.astype(str)

house_rise = house_prices.loc["1991Q1"] / house_prices.loc["1985Q3"] - 1
house_fall = house_prices.loc["2009Q2"] / house_prices.loc["1991Q1"] - 1
house_end_of_2024 = house_prices.loc["2024Q4"] / house_prices.loc["1991Q1"] - 1
real_house_end_of_2024 = real_house_prices.loc["2024Q4"] / real_house_prices.loc["1991Q1"] - 1

# the quarters with a lower index than the quarter before, between the peak and the low
falling = (house_prices.loc["1991Q1":"2009Q2"].diff().dropna() < 0).sum()

# house prices against disposable income per head, 2015 = 100
price_to_income = economics.get_house_prices(countries="Japan", quarterly=True, measure="price_to_income")["Japan"]
price_to_income.index = price_to_income.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="jpb-land" src="/assets/data/article-charts.json" label="House price index of Japan before and after consumer prices, and the ratio of house prices to disposable income per head, quarterly from 1970 to 2024" code=code_land mcp="According to the OECD, what was the nominal house price index of Japan in the third quarter of 1985, the first quarter of 1991, the second quarter of 2009 and the fourth quarter of 2024?" %}

**House prices fell in almost every quarter for 18 years and lost almost half their value.**

The national average hides how far prices went in the cities. The Bank of Japan's economists found that commercial land in the six largest cities had almost quadrupled before its peak in 1990, and that it had lost about four fifths of its value by 1999.

For the banks this was worse than the fall in shares. When a price goes down a little every quarter for so long, there is never a clear moment at which waiting for a recovery stops making sense. A bank could therefore keep a bad loan on its books for another year instead of writing it off. That is my reading of why Japan's banks took so long to clean up, and the price data can't prove it.

## Prices in the Shops Stood Still

After most bubbles debts become easier to carry over the years, because wages and prices keep rising while the amount owed stays the same. In Japan that did not happen:

{% capture code_inflation %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="2024-12-31")

# the change in the yearly average of consumer prices
inflation = economics.get_inflation_rate(countries="Japan", period="yearly")["Japan"]
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1980":"2024"]

average_bubble_years = inflation.loc["1986":"1989"].mean()
average_1995_2012 = inflation.loc["1995":"2012"].mean()
years_of_falling_prices = (inflation.loc["1995":"2012"] < 0).sum()

# the policy rate at the end of each month, with the months the source leaves out as gaps
policy = economics.get_central_bank_policy_rate(countries="Japan", period="daily")["Japan"]
policy.index = policy.index.astype(str)
policy = policy.loc["1985-01-01":"2024-12-31"]
policy_rate = policy.groupby(policy.index.str[:7]).last()
policy_rate = policy_rate.reindex(pd.period_range("1985-01", "2024-12", freq="M").astype(str))
highest_since_1995 = policy_rate.loc["1995-09":].max()
```
{% endcapture %}
{% include ft-chart.html id="jpb-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Japan per year from 1980 to 2024 and the policy rate of the Bank of Japan at the end of each month from 1985 to 2024" code=code_inflation mcp="What was the yearly consumer price inflation rate of Japan in each year from 1995 to 2012, and in how many of those years did consumer prices fall?" %}

**From the middle of the 1990s to 2012 consumer prices fell in more years than they rose.**

The central bank ran out of room early. It had cut its rate to 0.5% by 1995 and kept it at or below that level for almost three decades, and from 2016 it even charged banks for part of the money they kept with it.

With prices almost flat, a debt taken on in 1989 weighed nearly as much twenty years later as on the day it was signed, while the land or shares bought with it had lost about half their value or more. Companies and households answered by paying down what they owed rather than borrowing more, and by the end of the 1990s credit was about as far below its trend as it had been above it at the peak.

## Back at the Record in 2024

In 2022 prices in Japan started to rise again, as energy and import prices went up around the world and the yen fell. In March 2024 the Bank of Japan ended its negative rate.[^boj] Shares had already moved:

{% capture code_long %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^N225", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1984-01-01", end_date="2025-12-31", benchmark_ticker=None)

closes = toolkit.get_historical_data()["Close"].astype(float)
closes.index = closes.index.astype(str)
nikkei = closes["^N225"].dropna()
sp500 = closes["^GSPC"].dropna()

# the close at the end of each month, to 2024 and to 2025
monthly_2025 = nikkei.loc["1985-01-01":"2025-12-31"]
monthly_2025 = monthly_2025.groupby(monthly_2025.index.str[:7]).last()
monthly = monthly_2025.loc[:"2024-12"]
end_of_2025 = nikkei.loc[:"2025-12-31"].iloc[-1] / nikkei.loc["1989-12-29"] - 1

# both indices with 29 December 1989 at 100
both = pd.DataFrame({"Nikkei 225": nikkei, "S&P 500": sp500}).ffill().loc["1989-12-29":"2024-12-31"]
both = both / both.loc["1989-12-29"] * 100
on_the_new_record = both.loc["2024-02-22"]

# the level of consumer prices, from the yearly inflation rates, with 1989 at 1
economics = Economics(start_date="1955-01-01", end_date="2024-12-31")

inflation = economics.get_inflation_rate(countries="Japan", period="yearly")["Japan"]
inflation.index = inflation.index.astype(str)
consumer_prices = (1 + inflation.loc["1990":"2024"]).cumprod()

# the close at the end of each year, before and after consumer prices, 1989 = 100
year_ends = nikkei.groupby(nikkei.index.str[:4]).last()
nominal = year_ends.loc["1990":"2024"] / year_ends.loc["1989"] * 100
after_consumer_prices = nominal / consumer_prices
```
{% endcapture %}
{% include ft-chart.html id="jpb-long" src="/assets/data/article-charts.json" label="Close of the Nikkei 225 at the end of each month from 1985 to 2024, the Nikkei 225 next to the S&P 500 with 29 December 1989 at 100, the Nikkei 225 at the end of each year before and after consumer prices, and the close at the end of each month from 1985 to 2025" code=code_long mcp="On which date did the Nikkei 225 (^N225) first close above its close of 29 December 1989, what was the close of the S&P 500 (^GSPC) on 29 December 1989 and on that date, and what was the last close of the Nikkei 225 in 2025?" %}

**On 22 February 2024 the Nikkei 225 closed above its record of 1989 for the first time, 34 years after it was set.**

Over the same years the S&P 500, an index of large American companies, had risen to more than fourteen times its level of 1989. Two things change how those 34 years should be read. The Nikkei 225 is a price index, so an investor who reinvested the dividends was back at the starting value years earlier, and the data here doesn't show when. Consumer prices work in the opposite direction. They were about a quarter higher in 2024 than in 1989, so after inflation the index ended that year below its old record.

The rise went on in 2025. In December 2025 the Nikkei 225 ended the year at about 50,300, almost 30% above the record of 1989.

## Then and Now: Shanghai Fell Short of Its 2007 Record

A share market that needs decades to return to a record is rare, but Japan is not the only case. In 2006 and 2007 Chinese shares went through a boom of their own, and the SSE Composite, the main index of the Shanghai Stock Exchange, rose to six times its level in a little over two years before it peaked in October 2007. Both markets in the years after their record:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^N225", "000001.SS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1984-01-01", end_date="2024-12-31", benchmark_ticker=None)

closes = toolkit.get_historical_data()["Close"].astype(float)
closes.index = closes.index.astype(str)
nikkei = closes["^N225"].dropna()
shanghai = closes["000001.SS"].dropna()


def monthly_path(series, start, months=206):
    """The last close on or before the same day of each month after start, with start at 100."""
    dates = pd.to_datetime(series.index)
    path = [series.iloc[dates.searchsorted(pd.Timestamp(start) + pd.DateOffset(months=month), side="right") - 1] for month in range(months + 1)]
    return pd.Series(path) / series.loc[start] * 100


# the 206 months after each record
after = pd.DataFrame({
    "Nikkei 225 from December 1989": monthly_path(nikkei, "1989-12-29"),
    "SSE Composite from October 2007": monthly_path(shanghai, "2007-10-16"),
})

composite = shanghai.loc["2005-01-04":"2024-12-31"]
shanghai_record = shanghai.loc["2007-10-16"]
times_2005 = shanghai_record / shanghai.loc["2005-07-11"]
low_2008 = shanghai.loc["2008-11-04"] / shanghai_record - 1
high_2015 = shanghai.loc["2015-06-12"] / shanghai_record - 1
shanghai_end_of_2024 = shanghai.loc["2024-12-31"] / shanghai_record - 1

# for comparison: the Nasdaq Composite after its record of 10 March 2000
nasdaq_toolkit = Toolkit(["^IXIC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-01", end_date="2024-12-31", benchmark_ticker=None)

nasdaq = nasdaq_toolkit.get_historical_data()["Close"].dropna().astype(float)
nasdaq.index = nasdaq.index.astype(str)
nasdaq_record = nasdaq.loc["2000-03-10"]
nasdaq_low = nasdaq.loc["2000-03-10":"2010-12-31"].min() / nasdaq_record - 1
nasdaq_back = nasdaq[(nasdaq.index > "2000-03-10") & (nasdaq > nasdaq_record)].index[0]
```
{% endcapture %}
{% include ft-chart.html id="jpb-then-now" src="/assets/data/article-charts.json" label="The Nikkei 225 in the 206 months after 29 December 1989 next to the SSE Composite in the 206 months after 16 October 2007, and the daily close of the SSE Composite from 2005 to 2024" code=code_then_now mcp="What was the daily close of the SSE Composite (000001.SS) on 16 October 2007, 4 November 2008, 12 June 2015 and 31 December 2024, and how far was each of the last three below the close of 16 October 2007?" %}

**At the end of 2024, more than 17 years later, the Shanghai index was almost half below its record.**

It lost most of its value within a year, in the global financial crisis, and the boom of 2015 ended short of the old high. China's economy grew much faster after 2007 than Japan's did after 1989, and that was not enough to bring the index back. What the two records share is how they were reached: prices rose so fast that the profits of the following years could not support them. That last part is my reading, since neither chart shows profits.

For anyone who has to judge how long a loss can last, Japan points to three things to watch. The first is credit against its trend, which was far above the warning level for years before the peak. The second is the price of the collateral, because land went on falling long after shares had their first rallies. The third is inflation, which decides whether debts shrink by themselves. A fall without much credit or property behind it can be over sooner. The Nasdaq Composite lost more than three quarters of its value after the internet bubble of 2000 and was back at its record after 15 years.


[^bis]: [Mathias Drehmann and Kostas Tsatsaronis, The credit-to-GDP gap and countercyclical capital buffers, BIS Quarterly Review, March 2014](https://www.bis.org/publ/qtrpdf/r_qt1403g.htm){:target="_blank"}
[^okina]: [Kunio Okina, Masaaki Shirakawa and Shigenori Shiratsuka, The Asset Price Bubble and Monetary Policy, Bank of Japan, 2001](https://www.imes.boj.or.jp/research/papers/english/me19-s1-14.pdf){:target="_blank"}
[^boj]: [Bank of Japan, monetary policy decision of 19 March 2024](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2024/k240319a.pdf){:target="_blank"}

### Data and method

**Source:** the daily closes of the Nikkei 225 (Nikkei) and the S&P 500 (S&P Dow Jones Indices) from 1984 to 31 December 2024, and for the Nikkei 225 up to 30 December 2025 in the last tab of the long-run chart, and of the Nasdaq Composite (Nasdaq) from 1999 to 2015, via FinancialModelingPrep, and of the SSE Composite (Shanghai Stock Exchange) from 2005 to 31 December 2024, via Yahoo Finance. The OECD's [Analytical house price indicators](https://www.oecd.org/en/data/indicators/housing-prices.html){:target="_blank"} for Japan, quarterly from 1970 to the fourth quarter of 2024: the nominal and real house price index and the price-to-income ratio. The policy rate and the credit-to-GDP gap of Japan from the [Bank for International Settlements](https://data.bis.org/topics/CREDIT_GAPS){:target="_blank"}, and yearly consumer price inflation from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, 1980 to 2024.

**How the series is built:** the three share indices are price indices without dividends, each in its own currency, and on days when a market was closed the series carries the previous close forward. The house price index is a national average with 2015 at 100, and the real index is deflated with the consumer spending deflator of the national accounts. The credit-to-GDP gap is the debt of households and non-financial companies as a share of GDP minus its trend, which the BIS estimates from the quarters up to each point.

**What I did to it:** distances from the record are the daily close divided by the close of 29 December 1989. The rise is counted from Friday 20 September 1985, the last close before the Plaza Accord of Sunday 22 September. The level of consumer prices is the product of one plus the yearly inflation rates with 1989 at 1, and the index after consumer prices is the close at the end of each year divided by that level. In the last chart each index is set at 100 on its record close and then read once a month, at the last close on or before the same day of the month.

**Limits:** without dividends the Nikkei 225 overstates how long a shareholder had to wait. The house price index is an average for the whole country and, in the years of the bubble, mostly follows land. The figures on land in the six largest cities, the gains as a share of GDP and the Ministry of Finance's instruction come from the Bank of Japan paper in the sources and are not in the charts. The comparison with Shanghai covers two markets, and it says nothing about the dividends or the currency an investor would have had.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Kunio Okina, Masaaki Shirakawa and Shigenori Shiratsuka, "[The Asset Price Bubble and Monetary Policy: Japan's Experience in the Late 1980s and the Lessons](https://www.imes.boj.or.jp/research/papers/english/me19-s1-14.pdf){:target="_blank"}" (Bank of Japan, Monetary and Economic Studies, February 2001), on how the bubble grew and why the rate stayed low. Mathias Drehmann and Kostas Tsatsaronis, "[The credit-to-GDP gap and countercyclical capital buffers: questions and answers](https://www.bis.org/publ/qtrpdf/r_qt1403g.htm){:target="_blank"}" (BIS Quarterly Review, March 2014), on what the credit gap can and can't signal.

{% include ft-charts-script.html %}
