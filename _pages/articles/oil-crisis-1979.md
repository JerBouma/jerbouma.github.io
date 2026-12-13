---
title: "The 1979 Oil Crisis: Why the Oil Price Tripled"
seo_title: "1979 Oil Crisis Explained: Why the Oil Price Tripled"
date: 2027-02-02 15:00:00 +0100
last_modified_at: 2027-02-02
permalink: /articles/oil-crisis-1979
excerpt: "Crude oil went from $12.90 a barrel in October 1978 to $40.80 in November 1979, although Iran's revolution took about 7% of world production off the market at its worst. In real terms that peak stood until May 2008."
description: "The 1979 oil crisis explained: crude oil tripled from $12.90 to $40.80 a barrel after Iran's revolution, and in real terms that peak stood until May 2008."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Iran's revolution took a small share of the world's oil off the market and the price tripled anyway. Inflation, a federal funds rate of 19% and a glut followed within seven years."
key_points:
  - "The average crude oil price rose from $12.90 a barrel in October 1978 to $40.80 in November 1979, more than three times as much, while Iran's revolution took about 7% of world production off the market at its worst."
  - "In dollars of December 2008 the price of November 1979 was $113.01, a level it did not pass again until May 2008."
  - "It ended in a glut: the price was $9.60 in July 1986, and Saudi Arabia's current account went from a surplus of 25.2% of GDP in 1980 to a deficit of 15.4% in 1984."
cover:
  image: /assets/images/articles/oil-crisis-1979/cover.jpg
  alt: "A black-and-white photo of rows of cars queuing from every side for the pumps of a petrol station in Maryland in June 1979."
  credit: "Line at a gas station in Maryland, 15 June 1979, Warren K. Leffler, U.S. News & World Report collection, Library of Congress, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Line_at_a_gas_station,_June_15,_1979.jpg"
  position: "50% 50%"
  creator: "Warren K. Leffler"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In October 1978 a barrel of crude oil cost $12.90 on average. Thirteen months later, in November 1979, it cost $40.80, more than three times as much.

Why did the oil price triple when so little oil was lost? At its worst, in January 1979, the revolution in Iran took about 7% of world production off the market. Buyers who expected more to follow filled their storage, and that extra demand did more to the price than the missing barrels. It shows that a commodity price can move as much on what buyers expect to lose as on what is lost. I follow the shock and what came after it from 1970 to 1986, with the World Bank's monthly commodity prices, the consumer prices and current accounts of the Global Macro Database, the policy rates of the Bank for International Settlements and the OECD's unemployment rates.

## The Oil Price Tripled in Thirteen Months

Strikes in Iran's oil fields began in the autumn of 1978, and on 16 January 1979 the Shah left the country. By that month Iranian output had [fallen by 4.8 million barrels a day](https://www.federalreservehistory.org/essays/oil-shock-of-1978-79){:target="_blank"}, about 7% of world production. The World Bank's average price of the main crude oils, in US dollars per barrel:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2008-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")
oil.index = oil.index.astype(str)
oil = oil.loc["1970-01":"1986-12"]

# how many times the price rose in each shock
second_shock = oil.loc["1979-11"] / oil.loc["1978-10"]
first_shock = oil.loc["1974-01"] / oil.loc["1973-09"]
```
{% endcapture %}
{% include ft-chart.html id="o79-price" src="/assets/data/article-charts.json" label="Crude oil price, 1970 to 1986" code=code_price mcp="What was the monthly average crude oil price in the World Bank commodity price data from 1970 to 1986, and how many times did it rise between October 1978 and November 1979 and between September 1973 and January 1974?" %}

For almost five years the price had hardly moved: from January 1974 to October 1978 it stayed between $10.00 and $13.00. Then it rose in steps, to $22.40 in April 1979 and $33.50 in May, and it peaked in November.

**Between October 1978 and November 1979 the price went from $12.90 to $40.80 a barrel, more than three times as much.**

The first oil shock had been steeper, from $2.70 in September 1973 to $13.00 in January 1974, but it started from a very low price. In dollars the second shock added $27.90 to a barrel, close to three times the $10.30 of the first.

A loss of 7% of world production, for some months, is hard to square with a price that triples. The Federal Reserve's own history of the episode points to hoarding: buyers expected further disruptions and built up stocks, and Lutz Kilian's estimates put much of the rise down to that precautionary demand. They were right to expect more. On 22 September 1980 Iraq invaded Iran, and the price, which had slipped to $32.80 that month, was back at $40.30 in November 1980.

## In Real Terms the 1979 Peak Stood for 28 Years

The dollar price says little about what oil cost, because the dollar itself lost value quickly in the 1970s. The real price corrects for that: each month's price is restated in the dollars of one fixed month with US consumer prices. Between 1974 and 1978 the yearly average price rose 18% in dollars of the day and fell 11% in real terms, so inflation had taken back part of what the producers won in the first shock. The price in dollars of the day and in dollars of December 2008:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

nominal = economics.get_commodity_prices(commodity="Crude oil average")["Crude oil average"]
nominal.index = nominal.index.astype(str)

# in dollars of December 2025, the last month of the period
real = economics.get_commodity_prices(commodity="Crude oil average", deflate_with="United States", rounding=6)
real = real["Crude oil average"]
real.index = real.index.astype(str)

# restated in dollars of December 2008
real = real / real.loc["2008-12"] * nominal.loc["2008-12"]

# the first tab: to the end of 2008
nominal_to_2008 = nominal.loc[:"2008-12"]
real_to_2008 = real.loc[:"2008-12"]

# the months in which the real price was above that of November 1979, and where it stood at the end of 2025
months_above = real[real > real.loc["1979-11"]].index
end_of_2025 = nominal.loc["2025-12"], real.loc["2025-12"]

# the change in the yearly average between 1974 and 1978, in dollars of the day and in real terms
nominal_by_year = nominal.groupby(nominal.index.str[:4]).mean()
real_by_year = real.groupby(real.index.str[:4]).mean()
nominal_change = nominal_by_year.loc["1978"] / nominal_by_year.loc["1974"] - 1
real_change = real_by_year.loc["1978"] / real_by_year.loc["1974"] - 1
```
{% endcapture %}
{% include ft-chart.html id="o79-real" src="/assets/data/article-charts.json" label="Crude oil price in dollars of the day and in dollars of December 2008, 1960 to 2008 and 1960 to 2025" code=code_real mcp="Using the World Bank commodity price data from January 1960 to December 2025, what was the monthly average crude oil price deflated with United States consumer prices and restated in dollars of December 2008, when a barrel cost $41.30, in November 1979 and in December 2025, and in which months was it above its level of November 1979?" %}

**In dollars of December 2008 the price of November 1979 was $113.01, and the real price did not pass that level again until May 2008, more than 28 years later.** The peak of the first shock, in January 1974, was $58.65 in the same dollars. In real terms the second shock therefore took oil to almost twice the height of the first.

In dollars of the day the record fell earlier. That price was above $40.80 again in August 2004, almost four years before the real one caught up. Anyone who compares oil prices across decades without deflating them will date the end of the 1979 record too early and will underrate how expensive oil was at that time.

The real price was above its level of November 1979 for three months, from May to July 2008, and in no other month up to the end of 2025. In December 2025 a barrel cost $60.90, which is $39.51 in dollars of December 2008. That is slightly less than the $40.42 of October 1978, before the second shock began.

## Japan and Germany Kept Inflation in Single Digits

The second shock was larger than the first in dollars per barrel, but it did not bring more inflation everywhere. Consumer price inflation in the United Kingdom, the United States, Japan and Germany, with both oil shocks in view:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2008-12-31")

inflation = economics.get_inflation_rate(
    countries=["United Kingdom", "United States", "Japan", "Germany"], period="yearly"
)
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1970":"1986"]
```
{% endcapture %}
{% include ft-chart.html id="o79-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in the United Kingdom, the United States, Japan and Germany, 1970 to 1986" code=code_inflation mcp="What was the yearly consumer price inflation rate of the United Kingdom, the United States, Japan and Germany from 1970 to 1986, and in which year did each peak after the oil shocks of 1973 and 1979?" %}

Japan is the clearest case. Its inflation reached 23.2% in 1974, after the first shock, and 7.8% in 1980, after the second. Germany peaked at 7.0% the first time and at 6.3% in 1981.

**In 1980 inflation was 13.5% in the United States and 18.0% in the United Kingdom, against 7.8% in Japan and 5.4% in Germany.** The United States was the only one of the four where the second peak was higher than the first, which had been 11.0% in 1974.

Much of the difference was there before the oil price moved. In 1978 inflation was already 7.6% in the United States and 8.3% in the United Kingdom, against 4.2% in Japan and 2.7% in Germany, and the oil price came on top of that. Why Japan and Germany started so much lower is usually put down to tighter money and more moderate wage deals after 1974. That is the common reading, and this chart can't confirm it.

## The Federal Funds Rate Averaged 19.1% in July 1981

The central banks answered with higher rates, and the Federal Reserve went furthest. On 6 October 1979 its chairman, Paul Volcker, [announced](https://www.federalreservehistory.org/essays/anti-inflation-measures){:target="_blank"} that the Fed would steer the volume of bank reserves and let the federal funds rate go wherever that took it. The policy rates of the four central banks and, in the second tab, unemployment:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2008-12-31")

countries = ["United States", "United Kingdom", "Germany", "Japan"]

# the average of the daily policy rates in each month
policy = economics.get_central_bank_policy_rate(period="daily")[countries]
policy = policy.groupby(policy.index.astype(str).str[:7]).mean()
policy = policy.loc["1977-01":"1984-12"]

unemployment = economics.get_unemployment_rate(countries=countries, period="yearly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1977":"1984"]

# the US policy rate minus inflation, by year
inflation = economics.get_inflation_rate(countries="United States", period="yearly")
inflation.index = inflation.index.astype(str)
policy_by_year = policy["United States"].groupby(policy.index.str[:4]).mean()
real_rate = policy_by_year - inflation.loc["1977":"1984", "United States"]
```
{% endcapture %}
{% include ft-chart.html id="o79-rates" src="/assets/data/article-charts.json" label="Central bank policy rates and unemployment in the United States, the United Kingdom, Germany and Japan, 1977 to 1984" code=code_rates mcp="Using the BIS central bank policy rates, what was the monthly average policy rate of the United States, the United Kingdom, Germany and Japan from 1977 to 1984, when did each peak, and what was the yearly unemployment rate of the four countries over the same years?" %}

The federal funds rate averaged 9.0% in October 1978 and 13.7% in October 1979. Its highest monthly average was 19.1%, in July 1981.

Japan and Germany raised their rates too, to 9.0% and 9.5% in 1980, and both were cutting again by the autumn of that year, when the US rate had its peak yet to come.

For a borrower the rate after inflation is what counts. In 1979 the federal funds rate and US inflation both averaged 11.2%, so short-term money cost nothing in real terms. In 1981 the rate averaged 16.4% with inflation at 10.4%, a real rate of 6 percentage points.

**Unemployment in the United States rose to 9.7% in 1982 from 5.9% in 1979, and in the United Kingdom to 11.8% in 1984 from 5.4%.**

In Japan unemployment stayed between 2.0% and 2.7%. US inflation was down to 3.2% in 1983. How much of the lost work was due to the oil price and how much to the interest rates that followed it, I can't tell from these series. Japan and Germany, which entered 1979 with low inflation, did raise their policy rates by less than the other two.

## The Bill Went to the Importers and Then Came Back

An oil price that triples moves income from the countries that buy oil to the ones that sell it. The current account, a country's balance of trade plus its net income from abroad, shows the transfer. For Japan and Germany as a percentage of GDP, with Saudi Arabia in the second tab:

{% capture code_accounts %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2008-12-31")

account = economics.get_current_account_balance_to_gdp_ratio(countries=["Japan", "Germany", "Saudi Arabia"])
account.index = account.index.astype(str)
account = account.loc["1977":"1986"]

# the price at the end of the glut, in dollars of the day and of December 2008
oil = economics.get_commodity_prices(commodity="Crude oil average")
real = economics.get_commodity_prices(commodity="Crude oil average", deflate_with="United States", rounding=2)
oil.index, real.index = oil.index.astype(str), real.index.astype(str)
low_1986 = oil.loc["1986-07"], real.loc["1986-07"], real.loc["1978-10"]
```
{% endcapture %}
{% include ft-chart.html id="o79-accounts" src="/assets/data/article-charts.json" label="Current account balance of Japan, Germany and Saudi Arabia as a percentage of GDP, 1977 to 1986" code=code_accounts mcp="What was the current account balance as a percentage of GDP of Japan, Germany and Saudi Arabia in each year from 1977 to 1986?" %}

Japan and Germany both had a surplus in 1978, of 1.6% and 1.4% of GDP. Two years later both had a deficit: 0.9% of GDP for Japan and 1.9% for Germany, and the money went to the exporters.

**Saudi Arabia's current account surplus reached 25.2% of GDP in 1980, and by 1984 it had turned into a deficit of 15.4%.** A price that high worked on both sides of the market. Importers learned to use less oil, and producers outside OPEC pumped more of it. Saudi Arabia held back its own output to defend the price and earned less on fewer barrels, until it stopped doing so. I described that turn, and the long slump that a later glut caused, in [the 2014 oil price crash](/articles/oil-price-crash-2014).

The price slid from $39.80 in January 1981 to $28.60 in November 1985 and then fell to $9.60 in July 1986.

In dollars of December 2008 that was $18.43, less than half of the $40.42 of October 1978. By 1986 Japan and Germany each had a surplus of 4.2% of GDP.

## Then and Now: In 1990 the Price Doubled and Was Back in Seven Months

On 2 August 1990 Iraq invaded Kuwait, and the oil of both countries left the market. The price from 1989 to 1992 and, in the second tab, set against the path after October 1978, with the month before each shock at 100:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2008-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")["Crude oil average"]
oil.index = oil.index.astype(str)
gulf_war = oil.loc["1989-01":"1992-12"]


def path(start, months=36):
    after = oil.loc[start:].iloc[: months + 1]
    return pd.Series((after / after.iloc[0] * 100).values)


# the price in the 36 months after the month before each shock, with that month at 100
paths = pd.DataFrame({"From October 1978": path("1978-10"), "From July 1990": path("1990-07")})
```
{% endcapture %}
{% include ft-chart.html id="o79-then-now" src="/assets/data/article-charts.json" label="Crude oil price from 1989 to 1992, and its path after October 1978 and July 1990" code=code_then_now mcp="Using the monthly average crude oil price in the World Bank commodity price data, how did the price move from July 1990 to February 1991, and how does its path in the 36 months after July 1990 compare with the 36 months after October 1978 when both starting months are set to 100?" %}

The price doubled in three months, from $17.20 in July 1990 to $34.50 in October. In February 1991 it was $18.10.

**Seven months after July 1990 the price was 5% above where it started, while seven months after October 1978 it was at 260% of its starting level and had further to go.** In 1990 other producers, Saudi Arabia first among them, raised their output to replace the lost oil, and in January 1991 the members of the International Energy Agency [released emergency stocks together for the first time](https://www.iea.org/about/history){:target="_blank"}. Buyers therefore had less reason to hoard. That is my reading, because the price itself only shows the outcome.

The two episodes show that the size of a supply loss is a poor guide to what happens to the price, which also depends on whether someone can replace the oil and whether buyers believe it. For a shock of this kind I would watch four of the series used here: the oil price in real terms instead of in dollars of the day, the inflation a country has before the shock arrives, the policy rate minus inflation, and the current accounts of the importers, which show who pays for it.


### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), 1960 to 2025; the monthly US consumer price index of the Bureau of Labor Statistics via the Bank for International Settlements (BIS), 1960 to 2025; yearly inflation and current accounts from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1970 to 1986; the daily central bank policy rates of the BIS, 1977 to 1984; and the OECD's yearly unemployment rates, 1977 to 1984.

**How the series is built:** the oil price is the World Bank's average of Brent, Dubai and West Texas Intermediate crude, a monthly average in US dollars per barrel. Until 1978 it follows the prices the producers posted, and from 1979 the spot market. Inflation is the change in the yearly average of consumer prices. The policy rates are the ones the BIS records for each central bank, for the United States the federal funds rate.

**What I did to it:** I restated the oil price in dollars of December 2008 with the US consumer price index, averaged the daily policy rates per month and per year, and subtracted yearly inflation from the yearly US rate for the real rate. For the comparison of 1978 and 1990, each line is the monthly price divided by the price of the month before the shock.

**Limits:** the posted prices of the years before 1979 changed a few times a year, and spot prices ran above the official prices of the OPEC members in 1979 and 1980, so the rise in this series is larger than the rise in what most oil was sold for under contract. Monthly averages hide the daily extremes. The data shows the timing and the size of the moves. The part played by hoarding, by monetary policy and by Saudi output comes from the sources named in the text and not from the series themselves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James D. Hamilton, "[Historical Oil Shocks](https://www.nber.org/papers/w16790){:target="_blank"}" (NBER Working Paper 16790, 2011), which sets the Iranian revolution next to the other supply disruptions since 1859. Christiane Baumeister and Lutz Kilian, "[Forty Years of Oil Price Fluctuations: Why the Price of Oil May Still Surprise Us](https://www.aeaweb.org/articles?id=10.1257/jep.30.1.139){:target="_blank"}" (Journal of Economic Perspectives, 2016), on the causes of each large move between 1973 and 2014. Lutz Kilian, "[Not All Oil Price Shocks Are Alike: Disentangling Demand and Supply Shocks in the Crude Oil Market](https://econpapers.repec.org/RePEc:aea:aecrev:v:99:y:2009:i:3:p:1053-69){:target="_blank"}" (American Economic Review, 2009), the source of the precautionary demand estimates.

{% include ft-charts-script.html %}
