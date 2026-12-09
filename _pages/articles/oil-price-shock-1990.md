---
title: "The 1990 Oil Price Shock: Oil Doubled, Then Fell Back"
seo_title: "1990 Oil Price Shock: Iraq's Invasion of Kuwait Explained"
date: 2027-07-27 15:00:00 +0200
last_modified_at: 2027-07-25
permalink: /articles/oil-price-shock-1990
excerpt: "Crude oil went from $17.20 a barrel in July 1990 to $34.50 in October, after Iraq invaded Kuwait, and was back at $18.10 in February 1991. The S&P 500 lost 19.9% on the way up, and the US recession is dated from the month before the invasion."
description: "The 1990 oil price shock explained: crude oil doubled from $17.20 to $34.50 in three months after Iraq invaded Kuwait, the S&P 500 fell 19.9% and the US was in recession."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Iraq's invasion of Kuwait took almost 9% of the world's oil off the market. Seven months later the price was back where it began, and the US was in a recession that the jobs data had announced before the invasion."
key_points:
  - "The average crude oil price rose from $17.20 a barrel in July 1990 to $34.50 in October 1990, twice as much, and was $18.10 in February 1991."
  - "The S&P 500 closed 19.9% lower on 11 October 1990 than on 16 July 1990, and rose 3.7% on 17 January 1991, the first trading day of the war."
  - "The US recession ran from August 1990 to March 1991, but payrolls had peaked at 109.85 million in June 1990, two months before the invasion. GDP fell 1.4% over the two quarters that followed the shock."
cover:
  image: /assets/images/articles/oil-price-shock-1990/cover.jpg
  alt: "Burning oil wells in the desert outside Kuwait City in March 1991, with flames at the wellheads and black smoke that covers most of the sky."
  credit: "Oil well fires outside Kuwait City, 21 March 1991, Tech. Sgt. David McLeod, US Department of Defense, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Operation_Desert_Storm_22.jpg"
  position: "50% 60%"
  creator: "Tech. Sgt. David McLeod"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In July 1990 a barrel of crude oil cost $17.20 on average. In October 1990, two months after Iraq invaded Kuwait, it cost $34.50, twice as much.

What did the 1990 oil price shock do to markets and to the US economy? The price doubled in three months and was back at $18.10 in February 1991. On the way up the S&P 500 lost 19.9%, inflation rose to 6.3% and the United States went into a recession of eight months, although the jobs data had turned before the invasion. The episode shows what a supply shock does when someone can replace the lost oil. The damage comes from a few months of high prices and from what people expect to happen, and it fades once the oil is there. I follow it from 1989 to 1992 with the World Bank's monthly commodity prices, the daily closes of the S&P 500, the recession dates of the National Bureau of Economic Research, US jobs and consumer price data, and the interest rates of the Federal Reserve and the US Treasury.

## The Oil Price Doubled in Three Months

Iraq invaded Kuwait on 2 August 1990, and four days later the United Nations Security Council banned trade with both countries. According to James Hamilton's history of oil shocks, the two had [accounted for nearly 9% of world production](https://econweb.ucsd.edu/~jhamilto/oil_history.pdf){:target="_blank"}, which is more than the Iranian revolution took off the market in 1979. The World Bank's average price of the main crude oils, in US dollars per barrel, with the price in real terms in the second tab:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2003-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")
oil.index = oil.index.astype(str)

# in dollars of December 2003, the last month of the period
real = economics.get_commodity_prices(commodity="Crude oil average", deflate_with="United States", rounding=2)
real.index = real.index.astype(str)

# how many times the price rose, and the real peak against that of November 1979
rise = oil.loc["1990-10"] / oil.loc["1990-07"]
real_against_1979 = real.loc["1990-10"] / real.loc["1979-11"]

oil = oil.loc["1989-01":"1991-12"]
real = real.loc["1970-01":"1991-12"]
```
{% endcapture %}
{% include ft-chart.html id="o90-price" src="/assets/data/article-charts.json" label="Crude oil price from 1989 to 1991, and from 1970 to 1991 in real terms" code=code_price mcp="What was the monthly average crude oil price in the World Bank commodity price data from January 1989 to December 1991, how many times did it rise between July 1990 and October 1990, and what were the prices of November 1979 and October 1990 when deflated with United States consumer prices with an end date of 31 December 2003?" %}

Before the invasion the price had been quiet. From January 1989 to July 1990 the monthly average stayed between $15.30 and $20.40. It was $26.40 in August, $32.70 in September and $34.50 in October, the highest monthly average since January 1982.

**Between July and October 1990 the price went from $17.20 to $34.50 a barrel, and in February 1991 it was $18.10, 5% above where it started.** The monthly averages flatten the worst days. The [daily spot price of West Texas Intermediate](https://www.eia.gov/dnav/pet/hist/RWTCD.htm){:target="_blank"}, as the US Energy Information Administration records it, peaked at $41.07 on 11 October 1990.

Hamilton gives the reason it did not last. Saudi Arabia had kept a large amount of capacity idle through the 1980s, and it used that capacity to bring world production back to its level of before the conflict by November 1990. It is the opposite of what the country did in [the 2014 oil price crash](/articles/oil-price-crash-2014), when it declined to cut and the price halved. In real terms the shock was also smaller than those of the 1970s. In dollars of December 2003 the peak of October 1990 was $47.63, less than half of the $99.07 of November 1979 and below the $51.41 of January 1974.

## Shares Fell 19.9% and Stopped Just Short of a Bear Market

The stock market took the shock faster than the oil market delivered it. The S&P 500 from 1990 to 1991, and in the second tab how far each close stood below the highest close up to that day:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-03", end_date="2003-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
days = list(sp500.index)

# each close as a percentage below the highest close up to that day
below_high = (sp500 / sp500.cummax() - 1).loc["1990-01-02":"1991-12-31"]

fall = sp500.loc["1990-10-11"] / sp500.loc["1990-07-16"] - 1
fall_before_invasion = sp500.loc["1990-08-01"] / sp500.loc["1990-07-16"] - 1
trading_days_down = days.index("1990-10-11") - days.index("1990-07-16")
trading_days_back = days.index("1991-02-13") - days.index("1990-10-11")
first_day_of_war = sp500.loc["1991-01-17"] / sp500.loc["1991-01-16"] - 1

sp500 = sp500.loc["1990-01-02":"1991-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="o90-shares" src="/assets/data/article-charts.json" label="S&P 500 from 1990 to 1991, and its distance below its highest close" code=code_shares mcp="What were the daily closes of the S&P 500 (^GSPC) from 2 January 1990 to 31 December 1991, how far did the index fall between its close of 16 July 1990 and its close of 11 October 1990, and on which date did it first close above the level of 16 July 1990 again?" %}

The index closed at a record 368.95 on 16 July 1990. By 1 August, the day before the invasion, it had already slipped 3.6% to 355.52. On 11 October it closed at 295.46.

**From 16 July to 11 October 1990 the S&P 500 fell 19.9% in 62 trading days, a fraction short of the 20% that defines a bear market.** The low came on the day the daily oil price peaked. The next record close, 369.02, followed on 13 February 1991, 86 trading days after the low, so the whole round trip took about seven months, the same as for oil.

The single best day of those two years was 17 January 1991. The air strikes on Iraq had begun the evening before, after the New York close, and the index rose 3.7%. On the same day the Energy Information Administration's daily price of West Texas Intermediate went from $32.25 to $21.48. I read both moves as the end of months of uncertainty about how much oil a war would cost. That is my reading of the timing, because the prices don't say why they moved.

## Jobs Peaked in June, Before the Invasion

The oil shock is often named as the cause of the US recession of 1990 to 1991, and the dates only partly support that. The National Bureau of Economic Research, which dates US business cycles, puts the peak of the expansion in July 1990 and the trough in March 1991. The recession therefore runs from August 1990, the month of the invasion, to March 1991. Jobs, unemployment and GDP growth, with the recession months in a second colour:

{% capture code_economy %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2003-12-31")

# 1 in the months the NBER dates as a recession
recession = economics.get_recession_indicator()
recession.index = recession.index.astype(str).str[:7]
recession_months = recession.loc["1989-01":"1992-12"]

# nonfarm payrolls in millions
payrolls = economics.get_nonfarm_payrolls() / 1000
payrolls.index = payrolls.index.astype(str).str[:7]
payrolls = payrolls.loc["1989-01":"1992-12"]

unemployment = economics.get_unemployment_rate(countries="United States", period="monthly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1989-01":"1992-12"]

# real GDP growth on the previous quarter
growth = economics.get_gross_domestic_product_growth(countries="United States")
growth.index = growth.index.astype(str)
growth = growth.loc["1989Q1":"1992Q4"]

# the fall in GDP over the fourth quarter of 1990 and the first of 1991
fall = (1 + growth.loc["1990Q4"]) * (1 + growth.loc["1991Q1"]) - 1
```
{% endcapture %}
{% include ft-chart.html id="o90-economy" src="/assets/data/article-charts.json" label="US nonfarm payrolls, unemployment rate and GDP growth, 1989 to 1992" code=code_economy mcp="Which months between 1989 and 1992 does the NBER recession indicator mark as a US recession, what were US nonfarm payrolls and the US unemployment rate in each month from January 1989 to December 1992, and what was US real GDP growth on the previous quarter from the first quarter of 1989 to the fourth quarter of 1992?" %}

**Payrolls peaked at 109.85 million in June 1990, two months before the invasion, and unemployment rose to 5.5% in July from 5.2% in June.** GDP growth had slowed as well, to 0.4% in the second quarter and 0.1% in the third. The economy that the oil price hit was already close to standing still.

What the shock added shows in the two quarters after it. GDP fell 0.9% in the fourth quarter of 1990 and 0.5% in the first quarter of 1991, 1.4% together, and those are the only two quarters of contraction in these four years. How much of that fall belongs to oil I can't tell from these series. Hamilton counts it among the oil shocks that were followed by a recession, and he dates that recession, as the Bureau does, from July 1990.

Jobs recovered much later than output. Payrolls kept falling after the trough, to 108.25 million in May 1991, which is 1.6 million jobs below the peak, and in December 1992 they were still under the level of June 1990. Unemployment reached its high of 7.8% in June 1992, fifteen months after the recession had ended.

## Inflation Reached 6.3% and the Fed Did Not Raise Rates

A doubled oil price shows up in consumer prices within weeks, through petrol and heating oil. US consumer price inflation with and without food and energy, with energy alone in the second tab and interest rates in the third:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1960-01-01", end_date="2003-12-31")

# consumer prices against the same month a year earlier
all_items = economics.get_inflation_rate(countries="United States", period="monthly")
core = economics.get_inflation_rate(countries="United States", period="monthly", measure="core")
energy = economics.get_inflation_rate(countries="United States", period="monthly", measure="energy")
for frame in (all_items, core, energy):
    frame.index = frame.index.astype(str)
all_items, core, energy = (frame.loc["1989-01":"1991-12"] for frame in (all_items, core, energy))

# the federal funds target on each day
policy = economics.get_central_bank_policy_rate(period="daily")["United States"]
policy.index = policy.index.astype(str)
policy = policy.loc["1990-01-02":"1991-12-31"]

fixed_income = FixedIncome(start_date="1990-01-02", end_date="1991-12-31")

ten_year = fixed_income.get_treasury_rates()["10 Year"]
ten_year.index = ten_year.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="o90-inflation" src="/assets/data/article-charts.json" label="US consumer price inflation, energy inflation, the federal funds target and the 10-year Treasury yield, 1989 to 1991" code=code_inflation mcp="What was US consumer price inflation for all items, for core and for energy in each month from January 1989 to December 1991, and what were the daily US central bank policy rate and the 10-year US Treasury par yield from 2 January 1990 to 31 December 1991?" %}

**Inflation rose to 6.3% in October 1990 from 4.8% in July, and was 4.9% again in March 1991.** Almost all of that rise came from energy, whose prices went from 0.4% above a year earlier in July to 19.0% in November. Inflation without food and energy moved from 5.0% to 5.3% over the same three months. The headline rate gained 1.5 percentage points and the core rate 0.2.

The Federal Reserve was in an awkward place, with inflation going up and jobs going down at once. It had lowered its target for the federal funds rate to 8.00% from 8.25% on 13 July 1990, and it left the target there for the whole of the price rise. The next cut came on 29 October, and from there the rate went down in steps to 6.00% in March 1991 and 4.00% in December 1991. It treated the oil price as something that would pass, and the core rate bears that out.

Bond investors were less sure in the first weeks. The 10-year Treasury yield rose from 8.36% on 31 July 1990 to 9.05% on 24 August, 69 basis points in less than a month, while shares fell. Government bonds were no shelter in those weeks, because the shock that hurt shares also raised expected inflation. By the end of 1990 the yield was 8.08%, below where it stood before the invasion.

## Then and Now: In 2003 the Price Fell When the War Began

Twelve years later a second war with Iraq was months in the making, and the oil market had time to price it. The oil price of 2002 and 2003, and in the second tab the S&P 500 around the first air strikes of both wars:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1960-01-01", end_date="2003-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")["Crude oil average"]
oil.index = oil.index.astype(str)
oil = oil.loc["2002-01":"2003-12"]

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-03", end_date="2003-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
days = list(sp500.index)


def around(last_close_before, span=60):
    position = days.index(last_close_before)
    path = sp500.iloc[position - span : position + span + 1]
    return pd.Series((path / sp500.loc[last_close_before] * 100).to_numpy(), index=range(-span, span + 1))


# the index in the 60 trading days before and after the last close before each war, with that close at 100
paths = pd.DataFrame({"Around 16 January 1991": around("1991-01-16"), "Around 19 March 2003": around("2003-03-19")})
```
{% endcapture %}
{% include ft-chart.html id="o90-then-now" src="/assets/data/article-charts.json" label="Crude oil price from 2002 to 2003, and the S&P 500 around the start of the wars of 1991 and 2003" code=code_then_now mcp="What was the monthly average crude oil price in the World Bank commodity price data from January 2002 to December 2003, and how did the S&P 500 (^GSPC) move in the 60 trading days before and after its closes of 16 January 1991 and 19 March 2003 when each of those closes is set to 100?" %}

The price rose from $24.50 in November 2002 to $32.90 in February 2003, a third more, helped by a strike in Venezuela's oil industry that Hamilton puts at 2.1 million barrels a day. The first air strikes came on the evening of 19 March 2003.

**In April 2003 the price was $25.60, 22% below February, just as it had fallen 20% between January and February 1991.** Shares had turned even earlier. The S&P 500 made its low on 11 March 2003 and gained 9.2% in the six trading days up to the last close before the war. Sixty trading days after that close it stood 13.1% higher, against 20.3% over the same stretch in 1991. Hamilton calls the 2003 price rise modest and short-lived, and it is the one oil price episode on his list of twelve that was not followed by a US recession.

In both wars the top of the oil price came before or at the first shot, and the expensive months were the ones in which nobody knew how much oil would be lost. For a shock of this kind I would watch four of the series used here. The first is how much idle capacity other producers have, which is what kept the high prices of 1990 to a few months. The others are the oil price in real terms, the gap between headline and core inflation, and whether jobs were already falling before the shock arrived.


### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), 1960 to 2003; daily closes of the S&P 500 via FinancialModelingPrep, 1989 to 2003; the business cycle dates of the National Bureau of Economic Research; nonfarm payrolls and consumer prices of the US Bureau of Labor Statistics, 1989 to 1992; the OECD's unemployment rates and quarterly national accounts, 1989 to 1992; the policy rates of the Bank for International Settlements and the daily par yield curve of the US Treasury, 1990 to 1991. US consumer prices for the real oil price come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025).

**How the series is built:** the oil price is the World Bank's average of Brent, Dubai and West Texas Intermediate crude, a monthly average in US dollars per barrel. The S&P 500 is a price index without dividends. The recession months are the months after the Bureau's peak up to its trough. Inflation is the change in the consumer price index on the same month a year earlier, and GDP growth is the change on the previous quarter.

**What I did to it:** I restated the oil price in dollars of December 2003 with the US consumer price index, measured each close of the S&P 500 against the highest close up to that day, converted payrolls from thousands to millions, and compounded the two quarters of falling GDP. For the comparison of 1991 and 2003, each line is the index divided by its last close before the air strikes began.

**Limits:** monthly oil prices hide the daily extremes, which is why the two daily prices in the text come from the Energy Information Administration and not from the charts. The jobs and GDP figures are the revised ones, and people at the time saw earlier estimates. The data shows the timing and the size of the moves. The part played by Saudi output, by the uncertainty before the war and by the oil price in the recession comes from the sources named in the text and not from the series themselves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James D. Hamilton, "[Historical Oil Shocks](https://econweb.ucsd.edu/~jhamilto/oil_history.pdf){:target="_blank"}" (NBER Working Paper 16790, 2011), which sets both Gulf wars next to the other supply disruptions since 1859. Lutz Kilian, "[Not All Oil Price Shocks Are Alike: Disentangling Demand and Supply Shocks in the Crude Oil Market](https://econpapers.repec.org/RePEc:aea:aecrev:v:99:y:2009:i:3:p:1053-69){:target="_blank"}" (American Economic Review, 2009), on telling a loss of supply apart from demand for oil as a precaution. Olivier Blanchard, "[Consumption and the Recession of 1990-1991](https://econpapers.repec.org/RePEc:aea:aecrev:v:83:y:1993:i:2:p:270-74){:target="_blank"}" (American Economic Review, 1993), on household spending in that recession.

{% include ft-charts-script.html %}
