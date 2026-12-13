---
title: "Why Did Gold Peak in 1980? A 19-Fold Rise, Then an 83% Fall"
seo_title: "Why Did Gold Peak in 1980? The Rise and the 20-Year Fall"
date: 2027-02-16 15:00:00 +0100
last_modified_at: 2027-02-16
permalink: /articles/gold-peak-1980
excerpt: "Gold averaged $675 an ounce in January 1980, 19 times the $35 of January 1970. In real terms it then lost 83% by April 2001, and the peak of 2011 stayed 10% below it."
description: "Why did gold peak in 1980? The price rose 19-fold in ten years to $675 while cash paid less than inflation, then lost 83% in real terms by April 2001."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For most of the 1970s a dollar in the bank lost value and gold did not. When the Federal Reserve pushed interest rates far above inflation, the reason to hold gold went away for twenty years."
key_points:
  - "The monthly average gold price rose from $35 an ounce in January 1970 to $675 in January 1980, 19 times as much, and nearly tripled in the last twelve of those months."
  - "From January 1974 to October 1980 the federal funds rate was below inflation in 54 of 82 months; from November 1980 to December 1985 it averaged 5.7 percentage points above it."
  - "The rise was followed by a long fall: in dollars of December 2015 gold went from $2,052 in January 1980 to $348 in April 2001, a loss of 83%."
cover:
  image: /assets/images/articles/gold-peak-1980/cover.jpg
  alt: "A black-and-white photo of a vault with gold bars stacked against the walls from the floor to above head height, around 1935."
  credit: "Photograph of a vault with gold bars, around 1935, U.S. National Archives and Records Administration, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Photograph_of_a_vault_with_gold_bars_-_NARA_-_296609.jpg"
  position: "50% 50%"
  creator: "U.S. National Archives and Records Administration"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In January 1980 an ounce of gold cost $675 on average, 19 times the $35 it cost in January 1970. By July 1999 it cost $256.

Why did gold peak in 1980? For most of the 1970s short-term interest rates in the United States were below inflation, so cash lost value and gold, which pays no interest, cost nothing to hold. From late 1980 the Federal Reserve kept its rate far above inflation, and gold lost 83% of its real value in the two decades that followed. The price of gold therefore says as much about what cash earns after inflation as about inflation itself. I follow the rise and the fall from 1968 to 2015, and the price in real terms up to December 2025, with the World Bank's monthly commodity prices, the US consumer prices and the policy rates of the Bank for International Settlements.

## Gold Rose 19-Fold in Ten Years

Until 1971 the dollar was tied to gold at $35 an ounce, the price at which foreign central banks could exchange their dollars at the US Treasury. On 15 August 1971 President Nixon [closed that gold window](https://www.federalreservehistory.org/essays/gold-convertibility-ends){:target="_blank"}, and from then on the market set the price. The monthly average price in US dollars per troy ounce, on a logarithmic scale:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

gold = economics.get_commodity_prices(commodity="Gold")
gold.index = gold.index.astype(str)
gold = gold.loc["1968-01":"1980-12"]

# how many times the price rose in ten years and in the last twelve months
ten_years = gold.loc["1980-01"] / gold.loc["1970-01"]
last_year = gold.loc["1980-01"] / gold.loc["1979-01"]

# the setback of the mid-1970s
setback = gold.loc["1976-08"] / gold.loc["1974-12"] - 1
```
{% endcapture %}
{% include ft-chart.html id="g80-price" src="/assets/data/article-charts.json" label="Gold price, 1968 to 1980" code=code_price mcp="What was the monthly average gold price in the World Bank commodity price data from January 1968 to December 1980, and how many times did it rise between January 1970 and January 1980 and between January 1979 and January 1980?" %}

The rise came in two waves. The first took the price from $43 in August 1971 to $184 in December 1974. Then it fell 40%, to $110 in August 1976, and it was not back at that level until March 1978.

**Between January 1970 and January 1980 the monthly average price went from $35 to $675 an ounce, 19 times as much.** The highest daily price lies above that average: on 21 January 1980 the London afternoon fixing [was $850](https://www.csmonitor.com/1980/0122/012214.html){:target="_blank"}, 24 times the old official price.

Consumer prices in the United States about doubled in those ten years, so inflation explains only a small part of a 19-fold rise. In dollars of December 2015 gold went from $219 to $2,052, which is more than nine times as much. The rest has to do with what cash paid in those years.

## Cash Paid Less Than Inflation for Most of the Decade

Gold pays no interest. What it costs to hold is the interest given up on cash, and in real terms that is the short-term interest rate minus inflation. The federal funds rate and US inflation over 12 months, with the difference between them in the second tab:

{% capture code_rates %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

inflation = economics.get_inflation_rate(countries="United States", period="monthly")["United States"]
inflation.index = inflation.index.astype(str)

# the average of the daily federal funds rate in each month
policy = economics.get_central_bank_policy_rate(period="daily")["United States"].dropna()
policy = policy.groupby(policy.index.astype(str).str[:7]).mean()

rates = pd.DataFrame({"Federal funds rate": policy, "Inflation": inflation}).loc["1970-01":"1985-12"]
rates["Real rate"] = rates["Federal funds rate"] - rates["Inflation"]

# before and after the turn of late 1980
before = rates.loc["1974-01":"1980-10", "Real rate"]
after = rates.loc["1980-11":"1985-12", "Real rate"]
months_below_zero = (before < 0).sum(), len(before)
averages = before.mean(), after.mean()
```
{% endcapture %}
{% include ft-chart.html id="g80-rates" src="/assets/data/article-charts.json" label="Federal funds rate, inflation and the real rate in the United States, 1970 to 1985" code=code_rates mcp="Using the BIS central bank policy rates and United States consumer price inflation over 12 months, what was the monthly average federal funds rate minus inflation from January 1970 to December 1985, in how many months between January 1974 and October 1980 was it negative, and what did it average from November 1980 to December 1985?" %}

The two waves in the gold price match the two stretches in which that real rate was negative. In February 1975 the federal funds rate was 5.0 percentage points below inflation, and gold had reached $184 two months before. In January 1980, with gold at its peak, the rate was 13.8% and inflation 13.9%.

**From January 1974 to October 1980 the federal funds rate was below inflation in 54 of 82 months, and from November 1980 to December 1985 it averaged 5.7 percentage points above it.** The turn followed the change of course that the Fed's chairman, Paul Volcker, [announced on 6 October 1979](https://www.federalreservehistory.org/essays/anti-inflation-measures){:target="_blank"}. It took a year to show in the real rate, because inflation kept rising until it peaked at 14.8% in March 1980.

In June 1981 the federal funds rate averaged 19.0% with inflation at 9.6%, a real rate of 9.5 percentage points. In the five years to December 1985 it was never less than 3.2 points. An investor who held gold in those years gave up more income, after inflation, than at any time in the decade before. That the real rate drove the gold price down is my reading and that of the literature on gold. These series show that the two turned together and can't prove the cause.

## The Price Nearly Tripled in the Last Twelve Months

Negative real rates explain why gold rose through the decade. They do not explain January 1980, because the real rate was about zero through all of 1979 while the price went from $227 to $455. Gold and silver, both with January 1979 at 100:

{% capture code_spike %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

metals = economics.get_commodity_prices(commodity=["Gold", "Silver"], rounding=2)
metals.index = metals.index.astype(str)

# both prices with January 1979 at 100
spike = metals.loc["1979-01":"1980-12"]
spike = spike / spike.loc["1979-01"] * 100

# the months in which gold averaged more than $600 before 2006
gold = metals["Gold"]
months_above_600 = gold[gold > 600].loc[:"2005-12"].index.tolist()
```
{% endcapture %}
{% include ft-chart.html id="g80-spike" src="/assets/data/article-charts.json" label="Gold and silver prices with January 1979 at 100, 1979 to 1980" code=code_spike mcp="In the World Bank commodity price data, what were the monthly average gold and silver prices from January 1979 to December 1980, and how many times did each rise between January 1979 and January 1980?" %}

**Gold averaged $227 in January 1979 and $675 in January 1980, close to three times as much in twelve months.** The last two months did most of it: the price was $392 in November 1979, so it rose 72% between then and January. At the end of December 1979 the Soviet Union [sent its army into Afghanistan](https://history.state.gov/milestones/1977-1980/soviet-invasion-afghanistan){:target="_blank"}, and that came on top of the revolution in Iran and an oil price that had tripled in the year before.

Silver rose even faster. It went from $6.20 an ounce in January 1979 to $38.90 in January 1980, more than six times as much, and was $12.70 in May 1980. The Hunt family had built a very large silver position in those months, which a [staff report of the Securities and Exchange Commission](https://www.sechistorical.org/collection/papers/1980/1982_1001_SECSilverCrisis_01.pdf){:target="_blank"} later described.

Gold fell less far. It was $554 in March 1980 and back at $674 in September, and the eight months in which it averaged more than $600 were all in 1980. It didn't average that much again until 2006.

## In Real Terms Gold Lost 83% by April 2001

The fall took much longer than the last part of the rise. To follow a price over decades it has to be restated in the dollars of one fixed month, here December 2015, with US consumer prices. The drawdown, how far a price is below its earlier peak, then measures the loss to someone who bought at the top. The price in dollars of the day and of December 2015, with the drawdown of both in the second tab and the price up to December 2025, in dollars of that month, in the third:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

nominal = economics.get_commodity_prices(commodity="Gold")["Gold"]

# in dollars of December 2015, the last month of the period
real = economics.get_commodity_prices(commodity="Gold", deflate_with="United States", rounding=2)["Gold"]

prices = pd.DataFrame({"In dollars of December 2015": real, "In dollars of the day": nominal})
prices = prices.loc["1970-01":"2015-12"]

# how far each month is below the highest price up to that month
below_peak = prices / prices.cummax() - 1

# the largest drawdown of both series, with its peak, trough and recovery dates
econometrics = Econometrics(data=prices)

drawdowns = econometrics.get_level_significance()
drawdowns = drawdowns[["Largest Drawdown", "Drawdown Peak Date", "Drawdown Trough Date", "Recovery Date"]]

# the third tab: the same prices to the end of 2025, in dollars of December 2025
economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

long_nominal = economics.get_commodity_prices(commodity="Gold")["Gold"]
long_real = economics.get_commodity_prices(commodity="Gold", deflate_with="United States", rounding=2)["Gold"]

long_prices = pd.DataFrame({"In dollars of December 2025": long_real, "In dollars of the day": long_nominal})
long_prices = long_prices.loc["1970-01":"2025-12"]

# the first month above January 1980 in real terms, and the gain up to December 2025, in total and per year
real_2025 = long_prices["In dollars of December 2025"]
first_month_above = real_2025[real_2025 > real_2025.loc["1980-01"]].index[0]
gain = real_2025.loc["2025-12"] / real_2025.loc["1980-01"] - 1
gain_per_year = (1 + gain) ** (12 / 551) - 1
```
{% endcapture %}
{% include ft-chart.html id="g80-real" src="/assets/data/article-charts.json" label="Gold price in dollars of the day and in dollars of December 2015, 1970 to 2015, its distance below the earlier peak, and the price to 2025 in dollars of December 2025" code=code_real mcp="Using the World Bank commodity price data from January 1970 to December 2025, what was the monthly gold price deflated with United States consumer prices, in dollars of December 2025, what was its largest drawdown after January 1980 and in which month, when did it first pass its January 1980 level, and how far above that level was it in December 2025?" %}

In dollars of the day the low came in July 1999, at $256, which is 62% below the $675 of January 1980. The price was back at $675 in May 2006, more than 26 years after the peak.

**In dollars of December 2015 gold went from $2,052 in January 1980 to $348 in April 2001, a loss of 83%.**

In April 2001 the price in dollars of the day was $260, down 61%. The difference is inflation, as consumer prices had risen 127% over those 21 years. An ounce bought at the peak was worth $260 in dollars that each bought less than half of what they did in 1980.

This is hard to square with the idea of gold as protection against inflation. Over the 1970s it did far more than keep up with prices, and over the twenty years after 1980 it lost value while prices more than doubled. An investor who bought in January 1980 had not been made whole in real terms by December 2015.

That took until February 2025, 45 years after the peak, when the monthly average was above that of January 1980 after inflation for the first time. In December 2025 gold averaged $4,309 an ounce, which is 53% more than in January 1980 in real terms. Spread over almost 46 years that is a gain of 0.9% a year, before the costs of storing it.

## Then and Now: The 2011 Peak Stayed 10% Below 1980

Gold had a second run of this kind. In September 2011 it averaged $1,772 an ounce, more than six times the price of ten years earlier. The real price around both peaks, with the peak month at 100:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

real = economics.get_commodity_prices(commodity="Gold", deflate_with="United States", rounding=2)["Gold"]
real.index = real.index.astype(str)


def path(peak, before=120, after=51):
    position = list(real.index).index(peak)
    window = real.iloc[position - before : position + after + 1]
    return pd.Series((window / real.loc[peak] * 100).values, index=range(-before, after + 1))


# the real price from ten years before each peak to 51 months after it, with the peak month at 100
paths = pd.DataFrame({"Around January 1980": path("1980-01"), "Around September 2011": path("2011-09")})

# the peak of 2011 against that of 1980, in dollars of December 2015
gap = real.loc["2011-09"] / real.loc["1980-01"] - 1
```
{% endcapture %}
{% include ft-chart.html id="g80-then-now" src="/assets/data/article-charts.json" label="Real gold price around the peaks of January 1980 and September 2011, peak month at 100" code=code_then_now mcp="Using the World Bank commodity price data with an end date of 31 December 2015 and the gold price deflated with United States consumer prices, how did the real gold price of September 2011 compare with that of January 1980, and how far had the real price fallen 51 months after each of those two months?" %}

**In dollars of December 2015 the September 2011 price was $1,847, which is 10% below the $2,052 of January 1980.** Up to December 2015 only three months were higher in real terms, and all three were in 1980.

The federal funds rate was close to zero in 2011 and inflation averaged 3.2%, so cash paid less than inflation, as in much of the 1970s, this time by about 3 percentage points.

The fall that followed was smaller. By December 2015, 51 months after the peak, gold was $1,076 and had lost 42% in real terms. The same number of months after January 1980 the loss was 57%.

The 2011 run-up had also been the slower of the two: the real price rose 4.9 times in the ten years before September 2011, against 9.4 times before January 1980, and there was no final leg like the 72% of the two months to January 1980. Gold was not the only commodity that fell in those years, as [the oil price crash of 2014](/articles/oil-price-crash-2014) shows.

The real rate turned in a different way as well. After 2011 the Federal Reserve did not raise its rate until December 2015. Inflation fell instead, to 0.1% on average in 2015, and that brought the real rate back to zero without any action from the Fed. So for gold I would watch the policy rate minus inflation, and follow the price in real terms. Next to that, I would look at how fast the last part of a rise goes, because a price that triples in a year, as it did in 1979, has little to do with what cash earns.

### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), gold from 1968 to 2025 and silver from 1979 to 1980; and from the Bank for International Settlements the US consumer prices ([Consumer prices](https://data.bis.org/topics/CPI){:target="_blank"}, the CPI-U of the Bureau of Labor Statistics), 1970 to 2025, and the daily central bank policy rates, 1970 to 2015.

**How the series is built:** the gold price is the monthly average of the London afternoon fixing in US dollars per troy ounce, which the source rounds to whole dollars, and silver to ten cents. Inflation is the change in US consumer prices on the same month a year earlier. The policy rate is the federal funds rate as the BIS records it.

**What I did to it:** I restated the gold price in dollars of December 2015 with the US consumer price index, and in dollars of December 2025 for the series that runs to that month. I averaged the daily federal funds rate per month and subtracted the 12-month inflation rate from it for the real rate. The drawdown is each month's price divided by the highest price up to that month, minus one. For the two peaks, each line is the real price divided by the real price of the peak month.

**Limits:** US consumer prices were not published for October 2025, so the real price has no value for that month. Monthly averages hide the daily extremes, so the $675 of January 1980 sits well below the $850 fixing of 21 January. The real rate subtracts the inflation of the past 12 months and not the inflation investors expected, which can't be observed in these series. The data shows that gold and the real rate turned together. That one caused the other, and the part played by Afghanistan, Iran and the silver market in the last months, comes from the sources named in the text.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all three datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Barsky and Lawrence Summers, "[Gibson's Paradox and the Gold Standard](https://econpapers.repec.org/RePEc:ucp:jpolec:v:96:y:1988:i:3:p:528-50){:target="_blank"}" (Journal of Political Economy, 1988), which ties the real price of gold to the real interest rate. Claude Erb and Campbell Harvey, "[The Golden Dilemma](https://econpapers.repec.org/RePEc:nbr:nberwo:18706){:target="_blank"}" (NBER Working Paper 18706, 2013), on how well gold has hedged inflation over different horizons. Robert Barro and Sanjay Misra, "[Gold Returns](https://econpapers.repec.org/RePEc:nbr:nberwo:18759){:target="_blank"}" (NBER Working Paper 18759, 2013), with the real return on gold in the United States from 1836 to 2011.

{% include ft-charts-script.html %}
