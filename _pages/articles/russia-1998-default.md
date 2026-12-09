---
title: "Russia's 1998 Default: How the Rouble Lost 70%"
seo_title: "Russia 1998 Financial Crisis: Default and a 70% Rouble Fall"
date: 2027-08-17 15:00:00 +0200
last_modified_at: 2027-08-15
permalink: /articles/russia-1998-default
excerpt: "On 17 August 1998 Russia stopped paying on its rouble treasury bills and gave up its exchange rate. By the end of the year a rouble had lost 69.5% of its dollar value and government debt had gone from 52% to 135% of GDP."
description: "Russia's 1998 financial crisis explained: oil fell 49%, the government defaulted on 17 August 1998, the rouble lost 69.5% and debt rose to 135% of GDP."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A government that borrowed for a few months at a time, in a country that lived on oil and gas, ran out of lenders in the summer of 1998."
key_points:
  - "A dollar cost 6.29 roubles on 14 August 1998 and 20.65 on 31 December, so a rouble lost 69.5% of its dollar value in four and a half months."
  - "Brent fell 49.4% between January 1997 and August 1998, to $11.90 a barrel, and a refinancing rate of 150% in May 1998 did not keep lenders in the treasury bill market."
  - "Inflation reached 85.4% in 1999, but real GDP per person was 11.7% above its 1997 level in 2000, after Brent had recovered to $25.60 in December 1999."
cover:
  image: /assets/images/articles/russia-1998-default/cover.jpg
  alt: "White sculptures of two reclining figures holding a sheaf of wheat and a horn of plenty, on both sides of a head above an arched doorway in a yellow facade."
  credit: "Facade of the head office of the Bank of Russia at Neglinnaya Street 12 in Moscow, photo by A.Savin, Free Art License (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Moscow_CBRF_building_03-2016_img2.jpg"
  position: "50% 70%"
  creator: "A.Savin"
  license: "https://artlibre.org/licence/lal/en/"
---

On Monday 17 August 1998 the Russian government and the Bank of Russia announced that the rouble treasury bills falling due before the end of 1999 would not be paid as promised, and that the rouble could fall to 9.50 per dollar. A dollar had cost 6.29 roubles the Friday before. On 31 December 1998 it cost 20.65, which means a rouble had lost 69.5% of its dollar value in four and a half months.

How does a government end up defaulting on debt in its own currency? Russia sold oil, gas and metals, and it financed its deficit with treasury bills of a few months that had to be sold again and again. When the price of Brent fell 49% in 19 months, export income and tax revenue fell with it, lenders asked ever higher yields, and the central bank spent its reserves on a fixed exchange rate until neither could be kept. The same combination of a commodity exporter, a fixed rate and short-term debt has come back in other countries since. I follow the episode from 1995 to 2003 with the daily exchange rates and policy rates of the Bank for International Settlements, the World Bank's commodity prices and reserve figures, the OECD's share prices and the yearly series of the Global Macro Database.

## The Rouble Lost 69.5% of Its Value in Four and a Half Months

From 1 January 1998 the rouble had a target of 6.2 per dollar, with a band of 15% on both sides that was meant to hold for three years. Roubles per dollar in 1998, and from 1995 to 1999 in the second tab:

{% capture code_rouble %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1992-01-01", end_date="2016-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
rouble = rates["Russia"].dropna()

# what a rouble lost of its value in dollars
value_lost = 1 - rouble.loc["1998-08-14"] / rouble.loc["1998-12-31"]

# the change on the previous trading day
change = rouble.pct_change()
first_day = change.loc["1998-08-17"]
largest_before = change.loc["1998-01-06":"1998-08-14"].abs().max()
until_august = rouble.loc["1998-08-14"] / rouble.loc["1997-12-31"] - 1

in_1998 = rouble.loc["1998-01-05":"1998-12-31"]
since_1995 = rouble.loc["1995-01-03":"1999-12-30"]
```
{% endcapture %}
{% include ft-chart.html id="ru-rouble" src="/assets/data/article-charts.json" label="Russian roubles per US dollar in 1998, and from 1995 to 1999" code=code_rouble mcp="What was the daily exchange rate of the Russian rouble against the US dollar in the BIS data from 5 January 1998 to 31 December 1998, and how much of its dollar value did a rouble lose between 14 August 1998 and 31 December 1998?" %}

Until the middle of August the band did what it was meant to do. A dollar went from 5.96 roubles at the end of 1997 to 6.29 on 14 August, 5.5% more, and the rate never moved by more than 0.3% in a day.

The statement of 17 August widened the band to between 6.0 and 9.5 roubles, and the rate went to 6.43 that day and 7.86 on 25 August. On 1 September the Bank of Russia stopped supporting the rate and, in the words of its [annual report](https://www.cbr.ru/Collection/Collection/File/8332/ar_1998_e.pdf){:target="_blank"}, "switched to a floating exchange rate regime". A week later, on 8 September, a dollar cost 20.83 roubles.

**A rouble that bought 15.9 US cents on 14 August 1998 bought 4.8 cents on 31 December, 69.5% less.** For anyone who owed dollars and earned roubles, that is the same as the debt becoming 3.3 times as large.

## Brent Had Fallen 49% in 19 Months

The trouble started outside Russia. The price of a barrel of Brent from 1996 to 1999, and in the second tab the three things Russia sold most of, each against its level of January 1997:

{% capture code_oil %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1992-01-01", end_date="2016-12-31")

commodities = economics.get_commodity_prices()
commodities.index = commodities.index.astype(str)

brent = commodities["Crude oil Brent"].loc["1996-01":"1999-12"]
brent_fall = brent.loc["1998-08"] / brent.loc["1997-01"] - 1

# oil, gas and nickel with January 1997 at 100
exports = commodities[["Crude oil Brent", "Natural gas Europe", "Nickel"]].loc["1997-01":"1999-12"]
exports = exports / exports.loc["1997-01"] * 100
```
{% endcapture %}
{% include ft-chart.html id="ru-oil" src="/assets/data/article-charts.json" label="Brent crude oil price from 1996 to 1999, and Brent, European natural gas and nickel from 1997 to 1999" code=code_oil mcp="What was the monthly average price of Brent crude oil in the World Bank commodity data from January 1996 to December 1999, and how did Brent, European natural gas and nickel move from January 1997 to December 1999 when January 1997 is set to 100?" %}

**Brent averaged $23.50 a barrel in January 1997 and $11.90 in August 1998, 49.4% less.** Nickel was 42.3% cheaper over the same months and European natural gas 18.0%. Abbigail Chiodo and Michael Owyang of the Federal Reserve Bank of St. Louis [write](https://ideas.repec.org/a/fip/fedlrv/y2002inovp7-18nv.84no.6.html){:target="_blank"} that fuels were more than 45% of Russia's main export commodities in 1997, and that oil and non-ferrous metals brought in up to two-thirds of its hard-currency earnings.

A country in that position has two ways to adjust. It can let its currency fall, so that every dollar of oil brings in more roubles, or it can keep the rate and pay the difference from its reserves. Russia had promised the second, and it had little to pay with. At the end of 1997 its reserves were $17.6 billion, enough for two months of imports.

## A Refinancing Rate of 150% Did Not Hold the Band

A central bank that wants to keep a fixed rate without spending reserves has to make it attractive to hold the currency. The refinancing rate of the Bank of Russia, and in the second tab what happened to share prices in the meantime:

{% capture code_defence %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1992-01-01", end_date="2016-12-31")

# the rate at which the Bank of Russia lent to banks, on each day
policy_rate = economics.get_central_bank_policy_rate(period="daily")["Russia"].dropna()
policy_rate.index = policy_rate.index.astype(str)
policy_rate = policy_rate.loc["1997-10-01":"1998-12-31"]

# the days on which the rate changed
steps = policy_rate[policy_rate.diff() != 0]

# monthly share prices with October 1997 at 100
shares = economics.get_share_prices(countries="Russia")["Russia"].dropna()
shares.index = shares.index.astype(str)
shares = shares.loc["1997-09":"1999-12"]
shares = shares / shares.loc["1997-10"] * 100

share_fall = shares.loc["1998-08"] / shares.loc["1997-10"] - 1
```
{% endcapture %}
{% include ft-chart.html id="ru-defence" src="/assets/data/article-charts.json" label="Refinancing rate of the Bank of Russia from October 1997 to December 1998, and Russian share prices from September 1997 to December 1999" code=code_defence mcp="What was the central bank policy rate of Russia on each day from 1 October 1997 to 31 December 1998 according to the BIS, and how did the monthly OECD share price index of Russia move from September 1997 to December 1999 when October 1997 is set to 100?" %}

The rate stood at 21% in October 1997. On 11 November 1997, in the weeks after the Asian currency crises, it went to 28%, and on 2 February 1998 to 42%.

In May the bank went much further. It raised the rate to 50% on 19 May and to 150% on 27 May, and brought it back to 60% nine days later.

**A rate of 150% bought a few weeks, and share prices in August 1998 stood 75.7% below their level of October 1997.** The government's own borrowing costs show why the rate could not stay there. Homi Kharas, Brian Pinto and Sergei Ulatov [record](https://www.brookings.edu/articles/an-analysis-of-russias-1998-meltdown-fundamentals-and-market-signals/){:target="_blank"} a yield on one-year treasury bills of 39.3% on 15 May 1998 and of 144.9% on 14 August. A government that has to sell new bills every week can't pay that for long, and everyone who held the bills knew it.

Help from abroad did not change the outcome. On 20 July 1998 the International Monetary Fund [approved](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr9831){:target="_blank"} about $11.2 billion of extra credit, of which about $4.8 billion was available at once. Four weeks later the band was gone. My reading is that the money was small next to the bills that came due every month, but the series here can't show that.

## Debt Went From 52% to 135% of GDP in a Year

The default itself covered rouble debt. The treasury bills and bonds, known by their Russian initials as GKOs and OFZs, that fell due up to 31 December 1999 were to be exchanged for new paper, and trading in them stopped. Kharas, Pinto and Ulatov put their face value at some $44 billion at the exchange rate of just before, with 30% held by foreigners. Russian companies and banks also got 90 days in which they did not have to repay the principal of loans from abroad. Government debt against the size of the economy, and the reserves in the second tab:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1992-01-01", end_date="2016-12-31")

debt_to_gdp = economics.get_government_debt_to_gdp_ratio(countries="Russia")["Russia"]
debt_to_gdp.index = debt_to_gdp.index.astype(str)
debt_to_gdp = debt_to_gdp.loc["1995":"2003"]

# the two halves of the ratio, in millions of roubles
debt = economics.get_government_debt(countries="Russia")["Russia"]
gdp = economics.get_gross_domestic_product(countries="Russia")["Russia"]
debt.index = debt.index.astype(str)
gdp.index = gdp.index.astype(str)
debt_times = debt.loc["1998"] / debt.loc["1997"]
gdp_change = gdp.loc["1998"] / gdp.loc["1997"] - 1

# total reserves including gold, from millions of dollars to dollars
reserves = economics.get_foreign_exchange_reserves(countries="Russia")["Russia"] * 1_000_000
reserves.index = reserves.index.astype(str)
reserves = reserves.loc["1993":"2001"]

# reserves in months of imports
import_cover = economics.get_reserves_import_cover(countries="Russia")["Russia"]
import_cover.index = import_cover.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="ru-debt" src="/assets/data/article-charts.json" label="Government debt of Russia as a percentage of GDP from 1995 to 2003, and its foreign exchange reserves from 1993 to 2001" code=code_debt mcp="What was the government debt of Russia as a share of GDP at the end of each year from 1995 to 2003 in the Global Macro Database, and what were its total foreign exchange reserves including gold at the end of each year from 1993 to 2001 according to the World Bank?" %}

**Government debt was 51.5% of GDP at the end of 1997 and 135.2% at the end of 1998.** The ratio has two halves, and nearly all of the jump sits in one of them. Debt in roubles became 2.9 times as large in a year, while GDP in roubles grew 12.3%.

The government did not borrow that much in 1998. A dollar cost 3.3 times as many roubles in December as in August, and what Russia owed in dollars, to foreign governments, the IMF and the buyers of its eurobonds, counted for that many more roubles. The series doesn't split the debt by currency, so I can't measure this part, but the size fits. Before the devaluation a debt of about half of GDP looked moderate. The weak points were how soon the rouble part fell due and how much the dollar part would grow once the rate gave way.

The reserves tell how little room was left. They fell from $17.6 billion at the end of 1997 to $12.0 billion a year later, which paid for 1.6 months of imports. [Mexico had been through the same sequence in 1994](/articles/tequila-crisis-1994), with short-term government paper, a fixed rate and reserves that ran out first.

## Inflation Reached 85% and Output Was Back Within Two Years

The costs arrived quickly and so did the recovery. Inflation, the change in output per person and the current account from 1995 to 2003:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1992-01-01", end_date="2016-12-31")

inflation = economics.get_inflation_rate(countries="Russia", period="yearly")["Russia"]
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1995":"2003"]

# GDP per person at constant prices, and its change on the year before
output = economics.get_real_gross_domestic_product_per_capita(countries="Russia")["Russia"]
output.index = output.index.astype(str)
growth = output.pct_change().loc["1995":"2003"]
against_1997 = output.loc["2000"] / output.loc["1997"] - 1

current_account = economics.get_current_account_balance_to_gdp_ratio(countries="Russia")["Russia"]
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["1995":"2003"]
```
{% endcapture %}
{% include ft-chart.html id="ru-after" src="/assets/data/article-charts.json" label="Consumer price inflation, change in real GDP per person and current account balance of Russia from 1995 to 2003" code=code_after mcp="What were the yearly consumer price inflation rate, the real GDP per capita and the current account balance as a share of GDP of Russia in each year from 1995 to 2003 in the Global Macro Database?" %}

Inflation had come down to 15.0% in 1997. It was 27.7% in 1998 and 85.4% in 1999, because imports became three times as expensive in roubles within weeks. Real GDP per person fell 5.0% in 1998.

**In 1999 output per person grew 6.3% and in 2000 another 10.5%, which put it 11.7% above the level of 1997.** Two things worked in Russia's favour. The cheap rouble made imports unaffordable and local producers took their place, and the current account, which had been in balance in 1998, showed a surplus of 11.7% of GDP in 1999.

Next to that, the oil price turned. Brent stood at $25.60 in December 1999, more than twice the $9.80 of a year before.

The debt ratio fell almost as quickly as it had risen, to 55.9% of GDP in 2000 and 28.3% in 2003. Holders of the frozen bills did not share in that. According to Kharas, Pinto and Ulatov the foreign holders eventually received about 5 cents on the dollar.

## Then and Now: In 2014 Oil Fell 72% and Russia Did Not Default

Sixteen years later the oil price fell further than in 1998, and the outcome was different. Brent and the value of the rouble from 2014 to 2016, with Russia's reserves and debt over the longer run in the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1992-01-01", end_date="2016-12-31")

commodities = economics.get_commodity_prices()
commodities.index = commodities.index.astype(str)
brent = commodities["Crude oil Brent"]

# the monthly average of the daily rate, turned into dollars per rouble
rates = economics.get_exchange_rates(period="daily")
rouble = rates["Russia"].dropna()
rouble.index = pd.to_datetime(rouble.index.astype(str))
rouble = rouble.resample("ME").mean()
rouble.index = rouble.index.strftime("%Y-%m")

# both with June 2014 at 100
pair = pd.DataFrame({"Brent": brent, "Rouble": 1 / rouble}).loc["2014-01":"2016-12"]
pair = pair / pair.loc["2014-06"] * 100

# reserves in months of imports, and debt as a share of GDP
import_cover = economics.get_reserves_import_cover(countries="Russia")["Russia"]
import_cover.index = import_cover.index.astype(str)
import_cover = import_cover.loc["1994":"2016"]

debt_to_gdp = economics.get_government_debt_to_gdp_ratio(countries="Russia")["Russia"]
debt_to_gdp.index = debt_to_gdp.index.astype(str)

# the years the database marks as a sovereign debt crisis
crisis = economics.get_sovereign_debt_crisis(countries="Russia")["Russia"]
crisis_years = [str(year) for year, flag in crisis.items() if flag == 1]
```
{% endcapture %}
{% include ft-chart.html id="ru-then-now" src="/assets/data/article-charts.json" label="Brent and the dollar value of the rouble from 2014 to 2016, Russia's reserves in months of imports from 1994 to 2016 and its government debt from 1992 to 2016" code=code_then_now mcp="How did the monthly average Brent crude oil price of the World Bank and the monthly average BIS exchange rate of the Russian rouble against the US dollar move from January 2014 to December 2016, how many months of imports did the reserves of Russia cover at the end of each year from 1994 to 2016, and what was its government debt as a share of GDP in each year from 1992 to 2016?" %}

Brent averaged $111.90 in June 2014 and $30.80 in January 2016, 72.5% less, against 49.4% in the run-up to August 1998.

The rouble lost 55.5% of its dollar value over those months, which I describe in the article on [how the oil price fall of 2014 hit the currencies of oil exporters](/articles/oil-price-crash-2014), and the Bank of Russia raised its rate to 17% on 16 December 2014. The Global Macro Database marks one year as a sovereign debt crisis for Russia, and it is 1998.

**At the end of 2013 Russia's reserves covered 10.3 months of imports and its government debt was about 12% of GDP, against 2.0 months and 51.5% at the end of 1997.**

In 2014 the rouble was allowed to fall from the start, so the reserves were not spent on a fixed rate. They were $377 billion at the end of 2016, 26.0% less than three years before, and covered 13.2 months of imports by then, because imports had fallen too. Debt ended 2016 at 14.9% of GDP.

In 1998 the falling oil price met a fixed exchange rate, reserves of two months of imports and a debt that had to be sold again every few months. In 2014 none of those three were there. For a commodity exporter I would therefore watch reserves in months of imports, the share of government debt that falls due within a year, and how much of the debt is owed in foreign currency. The debt ratio itself says less than these, because a devaluation can take it from moderate to very high within months.


### Data and method

**Source:** the daily US dollar exchange rates and central bank policy rates of the Bank for International Settlements, 1995 to 2016; the World Bank's monthly commodity prices (the Pink Sheet), 1996 to 2016, and its figures for total reserves including gold and reserves in months of imports, 1993 to 2016; the OECD's monthly share price index for Russia, September 1997 to December 1999; and government debt, GDP, inflation, real GDP per person, the current account and the crisis years from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1992 to 2016.

**How the series is built:** the exchange rate is the number of roubles a dollar buys on each trading day, with the years before the redenomination of 1 January 1998 expressed in new roubles. The policy rate is the refinancing rate of the Bank of Russia. Brent is a monthly average of spot prices in dollars of the time. Debt and reserves are levels at the end of the year, and inflation is the change in the yearly average of consumer prices.

**What I did to it:** I turned the exchange rate into the dollar value of a rouble to measure what it lost, rebased commodity prices to January 1997 and share prices to October 1997, converted reserves from millions of dollars to dollars, and took the yearly change of real GDP per person. For 2014 to 2016 I averaged the daily exchange rate per month to set it next to the monthly oil price, with June 2014 at 100.

**Limits:** in the first weeks of September 1998 very few dollars changed hands, so the daily rates of those weeks say little. Inflation as a yearly average puts most of the price rises of late 1998 in the figure for 1999. Measured from December to December, the Bank of Russia reports 84.4% for 1998. The debt series is not split by currency or maturity, so the treasury bill figures and yields come from the papers named in the text. The share price index only starts in September 1997.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Homi Kharas, Brian Pinto and Sergei Ulatov, "[An Analysis of Russia's 1998 Meltdown: Fundamentals and Market Signals](https://www.brookings.edu/articles/an-analysis-of-russias-1998-meltdown-fundamentals-and-market-signals/){:target="_blank"}" (Brookings Papers on Economic Activity, 2001), on the debt arithmetic and what bond prices signalled. Abbigail Chiodo and Michael Owyang, "[A Case Study of a Currency Crisis: The Russian Default of 1998](https://ideas.repec.org/a/fip/fedlrv/y2002inovp7-18nv.84no.6.html){:target="_blank"}" (Federal Reserve Bank of St. Louis Review, 2002), which sets the episode against the standard models of currency crises. International Monetary Fund, "[World Economic Outlook and International Capital Markets: Interim Assessment](https://www.imf.org/external/pubs/ft/weo/weo1298/index.htm){:target="_blank"}" (December 1998), on how the default spread to other markets.

{% include ft-charts-script.html %}
