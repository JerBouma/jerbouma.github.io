---
title: "Japan's Bubble of 1989: 34 Years to Regain the Nikkei Peak"
date: 2027-12-28 15:00:00 +0100
last_modified_at: 2027-12-28
permalink: /articles/japan-bubble-economy-1989
excerpt: "The Nikkei 225 closed at 38,915.87 on 29 December 1989 and did not close higher until 22 February 2024, 34 years later. On the way it lost 81.9%, and house prices fell for 18 years."
description: "Japan's bubble of 1989 explained in data: the Nikkei 225 tripled in four years, lost 81.9% and took 34 years to regain its peak, while house prices fell 46.5% in 18 years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Japanese shares tripled in the four years to the end of 1989, and land followed. The fall that came after lasted longer than most careers, and consumer prices hardly moved while it did."
key_points:
  - "The Nikkei 225 closed at 38,915.87 on 29 December 1989, 3.07 times its level of September 1985. It first closed higher on 22 February 2024, more than 34 years later, and its low of 10 March 2009 was 81.9% below the record."
  - "House prices peaked in the first quarter of 1991 and fell 46.5% to the second quarter of 2009. At the end of 2024 they were 23.6% below the peak."
  - "Consumer prices rose only 24.1% between 1989 and 2024, so inflation did little to repair the loss: after consumer prices the Nikkei 225 ended 2024 17.4% below its level of 1989."
cover:
  image: /assets/images/articles/japan-bubble-economy-1989/cover.jpg
  alt: "Aerial photograph looking straight down on a densely built part of Tokyo in October 1989, with thousands of small roofs between a few wide streets and the trees of a large park in the lower left corner."
  credit: "Aerial photograph of Shinjuku, Tokyo, 20 October 1989, Geospatial Information Authority of Japan, CC BY 4.0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:GSI_CKT893-C5-26_19891020.jpg"
  position: "50% 50%"
  creator: "Geospatial Information Authority of Japan"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

On Friday 29 December 1989, the last trading day of the year, the Nikkei 225 closed at 38,915.87. That was 3.07 times its close of 20 September 1985, a little over four years earlier.

How long did it take Japanese shares to get back there? More than 34 years: the index first closed above that level on 22 February 2024, and on its way it lost 81.9%. House prices peaked a year after shares and fell for 18 years. A bubble that is financed with credit leaves debts behind that are repaid in full while the assets bought with them are worth less, and in Japan consumer prices stood almost still for two decades, so inflation did not shrink those debts either. I follow the episode with the daily closes of the Nikkei 225 from 1985 to 2024, the OECD's house price index for Japan, and the policy rate, the credit figures and the consumer prices of the same years.

## The Nikkei Tripled in Four Years

The rise started with an exchange rate. On 22 September 1985 the five largest economies agreed in the Plaza Hotel in New York to bring the dollar down, and the yen rose so fast that Japan's exporters went into a recession. The Bank of Japan answered by cutting its official discount rate five times between January 1986 and February 1987, to 2.5% from 5%, and then left it there for 27 months. The index, the discount rate and the growth of credit in those years:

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

**On 29 December 1989 the Nikkei 225 closed at 38,915.87, which was 3.07 times the 12,666.95 of the last close before the Plaza Accord.** It rose 43.9% in 1986, 39.9% in 1988 and 29.0% in 1989.

Credit grew with it. The credit-to-GDP gap measures how far the debt of households and companies, as a share of GDP, lies above its own long-term trend. In the third quarter of 1985 Japan's gap was 5.6 percentage points, and in the first quarter of 1990 it was 23.8. Under Basel III a gap of 2 points is where banks start to build an extra capital buffer and at 10 points the buffer is at its maximum, according to the [Bank for International Settlements](https://www.bis.org/publ/qtrpdf/r_qt1403g.htm){:target="_blank"}. Japan's gap was above 10 from the second quarter of 1987 to the end of 1991.

Consumer prices gave no warning. Inflation averaged 0.8% a year between 1986 and 1989, which is one reason the low rate could stay so long. Economists of the Bank of Japan later [counted the gains](https://www.imes.boj.or.jp/research/papers/english/me19-s1-14.pdf){:target="_blank"} on shares and land between 1986 and 1989 at 452% of one year's GDP.

## The Index Lost 81.9% in 19 Years

The Bank of Japan started raising the discount rate on 31 May 1989, and by 30 August 1990 it stood at 6%. In March 1990 the Ministry of Finance also told banks to keep their lending to property firms from growing faster than their total lending. The distance of the index from its record, day by day, with the change per calendar year in the second tab:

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

**The low came on 10 March 2009, at 7,054.98, which was 81.9% below the record of 1989.** A fall of 20% from a record is the usual threshold for a bear market, and how long such a [drawdown lasts says more than its volatility](/articles/risk-exposure-major-indices). This one came in steps: the index was 48.0% below the record on 1 October 1990, 63.2% on 18 August 1992 and 80.4% on 28 April 2003.

Between the steps there were rallies that looked like a recovery. The index rose 36.8% in 1999 and 40.2% in 2005, and each time it went on to a lower low. It ended 13 of the 23 years from 1990 to 2012 lower than it started them. Counted over all the days between the two records, it closed below half the level of 1989 on 64% of them, for the first time on 31 March 1992 and for the last time on 24 April 2020.

## Back at the Record After 34 Years

A new record came only in 2024. The index over the whole period, with the S&P 500 and the correction for consumer prices in the other tabs:

{% capture code_long %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^N225", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1984-01-01", end_date="2024-12-31", benchmark_ticker=None)

closes = toolkit.get_historical_data()["Close"].astype(float)
closes.index = closes.index.astype(str)
nikkei = closes["^N225"].dropna()
sp500 = closes["^GSPC"].dropna()

# the close at the end of each month
monthly = nikkei.loc["1985-01-01":"2024-12-31"]
monthly = monthly.groupby(monthly.index.str[:7]).last()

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
{% include ft-chart.html id="jpb-long" src="/assets/data/article-charts.json" label="Close of the Nikkei 225 at the end of each month from 1985 to 2024, the Nikkei 225 next to the S&P 500 with 29 December 1989 at 100, and the Nikkei 225 at the end of each year before and after consumer prices" code=code_long mcp="On which date did the Nikkei 225 (^N225) first close above its close of 29 December 1989, and what was the close of the S&P 500 (^GSPC) on 29 December 1989 and on that date?" %}

**On 22 February 2024 the Nikkei 225 closed at 39,098.68, which was 0.5% above the record of 29 December 1989, 34 years and 55 days earlier.** On that day the S&P 500 stood at 14.4 times its own close of 29 December 1989.

Two things change how those 34 years should be read. The Nikkei 225 is a price index, so an investor who reinvested the dividends was back at the starting value years earlier, and the charts don't show when. Consumer prices work the other way. They rose 24.1% between 1989 and 2024, and after that rise the index ended 2024 17.4% below its level of 1989, although its close of 39,894.54 was 2.5% above the old record. In most countries three decades of inflation would have carried the index back to its old level long before, and Japan had too little of it.

## House Prices Fell for 18 Years

Land was the other half of the bubble, and it was the collateral for much of the credit. The OECD's house price index for Japan, before and after consumer prices, with the ratio to incomes in the second tab:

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

**The index peaked in the first quarter of 1991, 49.4% above its level of the third quarter of 1985, and by the second quarter of 2009 it had fallen 46.5%.** It was lower than the quarter before in 70 of the 73 quarters in between. In the fourth quarter of 2024 it was 23.6% below the peak, and 30.7% below it after consumer prices.

The national average hides how far prices went in the cities. The Bank of Japan's economists put the price of commercial land in the six largest cities at almost four times its level of September 1985 when it peaked in September 1990, and at some 80% below that peak in 1999. For households the ratio to incomes says the same in a milder form: it fell 48.3% between the third quarter of 1990 and the end of 2009.

For banks this was worse than the fall in shares, because land was what they had lent against. A price that goes down a little every quarter for 18 years also never gives a clear moment at which waiting for a recovery has stopped making sense. That is my reading of why it took Japan's banks so long to write off their bad loans, and the price data can't prove it.

## Inflation Stayed Around Zero

After most bubbles the debts shrink over the years, because wages and prices keep rising while the debt stays the same. In Japan they did not. Inflation per year, with the policy rate in the second tab:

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

**Between 1995 and 2012 inflation averaged minus 0.1% a year, and consumer prices fell in 12 of those 18 years.** The highest rate between 1992 and 2021 was the 2.8% of 2014, a year in which the consumption tax went up.

The central bank ran out of room early. The policy rate went to 0.5% in September 1995 from the 6% of 1990, and in the 29 years to December 2024 it was never higher than that. From 2016 it was minus 0.1%, until the Bank of Japan [ended its negative rate](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2024/k240319a.pdf){:target="_blank"} on 19 March 2024, less than four weeks after the index was back at its record.

With prices flat, a debt taken on in 1989 weighed as much in 2009 as on the day it was signed, while the land or the shares behind it had lost half or more of their value. Firms and households answered by paying down debt. By the second quarter of 1999 the credit-to-GDP gap was 24.4 percentage points below its trend, about as far below it as it had been above it in 1990.

## Then and Now: Shanghai Was 45.0% Below Its Record After 17 Years

A share market that needs decades to return to a record is rare, and Japan is not the only case. The SSE Composite, the index of the Shanghai Stock Exchange, closed at 6,092.06 on 16 October 2007, six times its close of 11 July 2005. Both indices in the months after their record, with the Shanghai index itself in the second tab:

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

**On 31 December 2024 the SSE Composite closed at 3,351.76, which was 45.0% below its record of 16 October 2007, more than 17 years earlier.** It had lost 72.0% by 4 November 2008, and its rally of 2015 ended 15.2% short of the record. The Nikkei 225 was 54.8% below its own record at the same distance from it.

The two economies differ in almost everything else, and China's economy grew much faster after 2007 than Japan's did after 1989. A growing economy was not enough to bring the index back. What the two records share is how they were reached: the Shanghai index rose to six times its level in 27 months and the Tokyo index to three times its level in four years, which put both at prices that the profits of the following years did not support. That last part is my reading, since neither chart shows profits.

For anyone who has to judge how long a loss can last, Japan's experience points at three series. The first is the credit-to-GDP gap, which was above the Basel maximum for almost five years, from 1987 to the end of 1991. The second is the price of the collateral, because house prices went on falling for 18 years while shares had several rallies. The third is inflation, which decides whether the debts shrink by themselves. A fall without much credit or property behind it can be over sooner. The Nasdaq Composite lost 77.9% after its record of 10 March 2000 and closed above it again on 23 April 2015, after 15 years.


### Data and method

**Source:** the daily closes of the Nikkei 225 (Nikkei) and the S&P 500 (S&P Dow Jones Indices) from 1984 to 31 December 2024 and of the Nasdaq Composite (Nasdaq) from 1999 to 2015, via FinancialModelingPrep, and of the SSE Composite (Shanghai Stock Exchange) from 2005 to 31 December 2024, via Yahoo Finance. The OECD's [Analytical house price indicators](https://www.oecd.org/en/data/indicators/housing-prices.html){:target="_blank"} for Japan, quarterly from 1970 to the fourth quarter of 2024: the nominal and real house price index and the price-to-income ratio. The policy rate and the credit-to-GDP gap of Japan from the [Bank for International Settlements](https://data.bis.org/topics/CREDIT_GAPS){:target="_blank"}, and yearly consumer price inflation from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, 1980 to 2024.

**How the series is built:** the three share indices are price indices without dividends, each in its own currency, and on days when a market was closed the series carries the previous close forward. The house price index is a national average with 2015 at 100, and the real index is deflated with the consumer spending deflator of the national accounts. The credit-to-GDP gap is the debt of households and non-financial companies as a share of GDP minus its trend, which the BIS estimates from the quarters up to each point.

**What I did to it:** distances from the record are the daily close divided by the close of 29 December 1989. The rise is counted from Friday 20 September 1985, the last close before the Plaza Accord of Sunday 22 September. The level of consumer prices is the product of one plus the yearly inflation rates with 1989 at 1, and the index after consumer prices is the close at the end of each year divided by that level. In the last chart each index is set at 100 on its record close and then read once a month, at the last close on or before the same day of the month.

**Limits:** without dividends the Nikkei 225 overstates how long a shareholder had to wait. The house price index is an average for the whole country and, in the years of the bubble, mostly follows land. The figures on land in the six largest cities, the gains as a share of GDP and the Ministry of Finance's instruction come from the Bank of Japan paper linked in the text and are not in the charts. The comparison with Shanghai covers two markets, and it says nothing about the dividends or the currency an investor would have had.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Kunio Okina, Masaaki Shirakawa and Shigenori Shiratsuka, "[The Asset Price Bubble and Monetary Policy: Japan's Experience in the Late 1980s and the Lessons](https://www.imes.boj.or.jp/research/papers/english/me19-s1-14.pdf){:target="_blank"}" (Bank of Japan, Monetary and Economic Studies, February 2001), on how the bubble grew and why the rate stayed low. Mathias Drehmann and Kostas Tsatsaronis, "[The credit-to-GDP gap and countercyclical capital buffers: questions and answers](https://www.bis.org/publ/qtrpdf/r_qt1403g.htm){:target="_blank"}" (BIS Quarterly Review, March 2014), on what the credit gap can and can't signal.

{% include ft-charts-script.html %}
