---
title: "The 1979 Oil Crisis: Why the Oil Price Tripled"
seo_title: "1979 Oil Crisis Explained: Why the Oil Price Tripled"
date: 2027-02-02 15:00:00 +0100
last_modified_at: 2027-02-02
permalink: /articles/oil-crisis-1979
excerpt: "In the autumn of 1978 Iranian oil workers went on strike and the Shah fell. The panic about oil that followed reached petrol stations in California, the Federal Reserve and, in the end, Saudi Arabia."
description: "The 1979 oil crisis explained: crude oil tripled from $12.90 to $40.80 a barrel after Iran's revolution, and in real terms that peak stood until May 2008."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A revolution in Tehran made the whole world nervous about oil. Drivers, central bankers and the exporters themselves all had to live with what came next."
cover:
  image: /assets/images/articles/oil-crisis-1979/cover.jpg
  alt: "A black-and-white photo of rows of cars queuing from every side for the pumps of a petrol station in Maryland in June 1979."
  credit: "Line at a gas station in Maryland, 15 June 1979, Warren K. Leffler, U.S. News & World Report collection, Library of Congress, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Line_at_a_gas_station,_June_15,_1979.jpg"
  position: "50% 50%"
  creator: "Warren K. Leffler"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the autumn of 1978 the workers in Iran's oil fields went on strike. The government quickly gave them better pay, and then they [asked for a different political system](https://www.globalsecurity.org/military/world/iran/history-pahlavi-9.htm){:target="_blank"}. Demonstrations against the Shah, the country's monarch, had been growing all year. By the end of December Iran exported no oil at all, and even at home fuel was running short. In the middle of January the Shah boarded a plane for what he called a short holiday and never returned. Two weeks later Ayatollah Khomeini, the religious leader of the revolution, flew into Tehran, where millions of people were waiting for him.

Iran was one of the large oil producers, but it was far from the only one. Why did a revolution in one country lead to queues at American petrol stations, to record interest rates, and in the end to trouble for the oil exporters themselves?

## Buyers Feared the Next Shortage

It was only five years since the embargo of 1973 and 1974, when Arab producers stopped shipping oil to the United States and the price [quadrupled almost overnight](https://www.presidency.ucsb.edu/documents/energy-address-the-nation){:target="_blank"}. After that it had hardly moved for years. The average price of the main crude oils, in both episodes:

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

**In just over a year a barrel went from about $13 to more than $40, while the revolution had taken only [about 7% of the world's oil](https://www.federalreservehistory.org/essays/oil-shock-of-1978-79){:target="_blank"} off the market.**

The missing barrels can't explain that on their own. The world economy was doing well and used a lot of oil, and according to the Federal Reserve's own history of the episode, buyers were afraid that more supply would be lost. So they bought oil to store it, and by doing that they pushed up the price they were worried about. Some members of OPEC, the group of oil exporting countries, [made use of the panic](https://www.csmonitor.com/1986/0220/opec2.html){:target="_blank"} and asked for more.

The fear was not unfounded either. In September 1980 Iraq invaded Iran, and two large exporters were at war with each other. The price had started to slip that summer and went up once more.

## Americans Lined Up for Petrol

For most people the crisis was something that happened at the pump. In May 1979 nine counties in California [started to ration petrol](https://www.federalreservehistory.org/essays/oil-shock-of-1978-79){:target="_blank"}, and cars stood in line outside the filling stations. President Jimmy Carter [asked drivers there](https://www.presidency.ucsb.edu/documents/gasoline-shortages-california-statement-the-president){:target="_blank"} to stop trying to keep their tanks full at all times, because that only made the shortage worse. It was the same thing the oil buyers were doing, on the scale of a family car. In Levittown, Pennsylvania, residents [rioted and set cars on fire](https://www.smithsonianmag.com/smart-news/1970s-gas-shortages-changed-america-180977726/){:target="_blank"} while chanting "More gas!"

Washington had made things harder for itself. The government still controlled the price of American oil, and Carter [told the country](https://www.presidency.ucsb.edu/documents/energy-address-the-nation){:target="_blank"} that this held back production at home and encouraged waste. The controls would be lifted step by step from June, he said, and prices would go up as a result.

How expensive was oil really? Prices in general rose quickly in the 1970s, so a dollar of 1979 bought far more than a dollar of thirty years later. The price in dollars of the day, and in dollars with the same buying power throughout:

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

**After inflation, oil did not get that expensive again until the spring of 2008, almost three decades later.**

Even then it lasted only a few months, and the price fell again as the financial crisis spread. In December 2025 a barrel cost about $61. That sounds like a lot more than before the strikes in Iran, but with inflation taken out it was slightly less.

## Japan Had Learned From the First Time

Of the rich countries Japan had been [hurt the most](https://www.mof.go.jp/english/pri/publication/policy_1972-1990/Introduction.pdf){:target="_blank"} by the first oil crisis, according to its own Ministry of Finance. This time it came through with the least damage. Inflation in four large economies, through both oil shocks:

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

**Japanese inflation had gone above 20% after the first shock, and after the second it stayed below 8%.**

The ministry gives two reasons in its history of the period. The central bank raised its interest rate early, which it had learned from the first crisis. Next to that, companies invested in ways to use less energy, and workers held back their wage demands so that wages and prices would not chase each other upwards.

The United States and the United Kingdom went into 1979 with prices already rising much faster than in Japan or Germany, and the expensive oil came on top of that. I think this head start explains a good part of the difference, although the chart only shows that it was there.

## Volcker Let Interest Rates Go

In the United States the job of stopping inflation fell to Paul Volcker, whom Carter had made chairman of the Federal Reserve, the central bank, in the summer of 1979. On a Saturday evening in October he [called reporters in](https://www.federalreservehistory.org/essays/anti-inflation-measures){:target="_blank"} for a rare press conference. The Fed would limit the amount of money in the banking system, he said, and let the interest rate move more freely. The rates that central banks set or steered in the four countries and, in the second tab, unemployment:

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

**By the summer of 1981 banks in the United States paid about 19% to borrow from each other overnight.**

In 1979 such a loan had in effect been free, since prices rose about as fast as the interest on it. Now borrowing hurt. Farmers protested at the Fed's headquarters, and car dealers sent it coffins with the keys of the cars they could not sell. People who had saved for years to buy a house [wrote to Volcker](https://www.federalreservehistory.org/essays/anti-inflation-measures){:target="_blank"} that they could no longer afford one.

Inflation did come down, at a high price. Almost one in ten American workers was without a job in 1982, and in the United Kingdom unemployment more than doubled in five years. The Fed's history [blames the recession](https://www.federalreservehistory.org/essays/oil-shock-of-1978-79){:target="_blank"} on the high interest rates and the oil price together, and I can't separate the two with these figures either.

## The High Price Turned Against Saudi Arabia

Expensive oil moves money from the countries that buy it to the ones that sell it. This is visible in the current account, which is roughly what a country earns abroad minus what it spends there. For Japan and Germany and, in the second tab, for Saudi Arabia, the biggest producer in OPEC:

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

**Saudi Arabia had a surplus of a quarter of its economy in 1980, and four years later a deficit of about 15%.**

The Saudis had [seen it coming](https://www.csmonitor.com/1986/0220/opec2.html){:target="_blank"}. In 1979 they were already worried that such a high price would teach the world to save energy and send companies looking for oil elsewhere. Both happened. The world used [less oil in the early 1980s](https://www.brookings.edu/wp-content/uploads/1986/06/1986b_bpea_gately_adelman_griffin.pdf){:target="_blank"}, and more and more of it came from Mexico and the North Sea.

To keep the price up, someone had to pump less, and that was mostly Saudi Arabia. Other exporters enjoyed the high price while the kingdom sold fewer and fewer barrels and lived off its savings. In 1985 King Fahd and his family had had enough. Saudi Arabia [opened the taps](https://www.csmonitor.com/1986/0220/opec2.html){:target="_blank"} to win back its customers, and by July 1986 oil was cheaper than before the revolution in Iran. Japan and Germany, which had gone into deficit when the price went up, had large surpluses again. The kingdom faced a similar choice decades later, which I described in [the 2014 oil price crash](/articles/oil-price-crash-2014).

## Then and Now: In 1990 Others Filled the Gap

In August 1990 Iraq invaded another neighbour, Kuwait, and the United Nations put an embargo on the oil of both countries. It looked like 1979 again. The price around that invasion and, in the second tab, next to the path it took after the strikes in Iran:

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

**The price doubled in three months, and four months after that it was almost back where it had started.**

This time the lost oil was replaced, and buyers could see it happen. Saudi Arabia [brought back wells and installations](https://www.ogj.com/home/article/17238693/saudi-aramco-details-1990-surge-in-oil-production){:target="_blank"} that it had taken out of use. The International Energy Agency, which the importing countries had founded after the embargo of the 1970s, prepared to [release emergency stocks together](https://www.iea.org/about/history){:target="_blank"} for the first time. When the war to free Kuwait began in January 1991 and the first reports were good, the price [dropped by about a third in a day](https://www.ogj.com/general-interest/companies/article/17238743/oil-prices-log-record-plunge-despite-war-start){:target="_blank"}.

My reading is that this is the main difference between the two episodes, although a price can't tell you why people bought. When an oil exporter drops out, I would therefore look first at who has oil to spare and whether buyers trust that it will come. The number of barrels lost says far less.


### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), 1960 to 2025; the monthly US consumer price index of the Bureau of Labor Statistics via the Bank for International Settlements (BIS), 1960 to 2025; yearly inflation and current accounts from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1970 to 1986; the daily central bank policy rates of the BIS, 1977 to 1984; and the OECD's yearly unemployment rates, 1977 to 1984.

**How the series is built:** the oil price is the World Bank's average of Brent, Dubai and West Texas Intermediate crude, a monthly average in US dollars per barrel. Until 1978 it follows the prices the producers posted, and from 1979 the spot market. Inflation is the change in the yearly average of consumer prices. The policy rates are the ones the BIS records for each central bank, for the United States the federal funds rate.

**What I did to it:** I restated the oil price in dollars of December 2008 with the US consumer price index, averaged the daily policy rates per month and per year, and subtracted yearly inflation from the yearly US rate for the real rate. For the comparison of 1978 and 1990, each line is the monthly price divided by the price of the month before the shock.

**Limits:** the posted prices of the years before 1979 changed a few times a year, and spot prices ran above the official prices of the OPEC members in 1979 and 1980, so the rise in this series is larger than the rise in what most oil was sold for under contract. Monthly averages hide the daily extremes. The data shows the timing and the size of the moves. The part played by hoarding, by monetary policy and by Saudi output comes from the sources named in the text and not from the series themselves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James D. Hamilton, "[Historical Oil Shocks](https://www.nber.org/papers/w16790){:target="_blank"}" (NBER Working Paper 16790, 2011), which sets the Iranian revolution next to the other supply disruptions since 1859. Christiane Baumeister and Lutz Kilian, "[Forty Years of Oil Price Fluctuations: Why the Price of Oil May Still Surprise Us](https://www.aeaweb.org/articles?id=10.1257/jep.30.1.139){:target="_blank"}" (Journal of Economic Perspectives, 2016), on the causes of each large move between 1973 and 2014. Lutz Kilian, "[Not All Oil Price Shocks Are Alike: Disentangling Demand and Supply Shocks in the Crude Oil Market](https://econpapers.repec.org/RePEc:aea:aecrev:v:99:y:2009:i:3:p:1053-69){:target="_blank"}" (American Economic Review, 2009), the source of the precautionary demand estimates.

{% include ft-charts-script.html %}
