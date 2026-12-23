---
title: "Russia's 1998 Default: How the Rouble Lost 70%"
seo_title: "Russia 1998 Financial Crisis: Default and a 70% Rouble Fall"
date: 2029-05-01 15:00:00 +0200
last_modified_at: 2028-04-11
permalink: /articles/russia-1998-default
excerpt: "In the summer of 1998 Russia stopped paying on its rouble debt and gave up its exchange rate. By the end of the year a rouble was worth less than a third of what it had been."
description: "Russia's 1998 financial crisis explained: oil fell 49%, the government defaulted on 17 August 1998, the rouble lost 69.5% and debt rose to 135% of GDP."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1997 investors poured money into the bills of Russia's government. By the summer of 1998 they all wanted it back at once."
cover:
  image: /assets/images/articles/russia-1998-default/cover.jpg
  alt: "White sculptures of two reclining figures holding a sheaf of wheat and a horn of plenty, on both sides of a head above an arched doorway in a yellow facade."
  credit: "Facade of the head office of the Bank of Russia at Neglinnaya Street 12 in Moscow, photo by A.Savin, Free Art License (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Moscow_CBRF_building_03-2016_img2.jpg"
  position: "50% 70%"
  creator: "A.Savin"
  license: "https://artlibre.org/licence/lal/en/"
---

Six years after the Soviet Union broke up, Russia was about to have its first year of economic growth since the switch to a market economy. Inflation had come down, Russian shares and government bills drew investors from home and abroad, and by the summer of 1997 the central bank held more foreign currency than ever before.

Underneath, the state was short of money. Large companies paid their taxes and energy bills late, in goods or not at all. The government covered the gap by selling treasury bills, known by their Russian initials as GKOs. These ran for only a few months, so new ones had to be sold again and again.[^kpu] In the summer of 1998 the government stopped paying on these bills and the rouble collapsed. How does a government end up defaulting on debt in its own currency, which it could in principle simply print? I follow the episode with the exchange rates and policy rates of the Bank for International Settlements, the World Bank's commodity prices and reserve figures, the OECD's share prices and the yearly series of the Global Macro Database.

## Trouble Came From Asia and the Oil Market

The first tremor came in October 1997 from the other side of the world. The Asian currency crisis, which had started in Thailand that summer, left Korean and Brazilian investors short of cash at home, so they began to sell their Russian bills. In the same weeks a team from the International Monetary Fund (IMF) left Moscow without approving Russia's progress on its loan programme, because the government collected too little tax. To calm the market, the Bank of Russia promised that from January 1998 the rouble would stay within 15% of 6.2 per dollar.[^kpu] Then the price of Russia's biggest export, oil, began to slide:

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

**Oil lost about half its price between early 1997 and the summer of 1998.**

Fuels made up almost half of Russia's main exports, and oil and metals brought in most of the dollars it earned.[^chiodo] Nickel and natural gas, two of its other large exports, fell as well. A country in that position can let its currency fall, so that every dollar of oil brings in more roubles, or it can hold the rate and pay the difference out of its reserves. Russia had just promised to hold the rate.

## Moscow Raised the Price of a Rouble

In January investors began to complain that reform had stalled, and in March President Boris Yeltsin dismissed his prime minister, Viktor Chernomyrdin. Parliament only accepted his successor, Sergei Kiriyenko, at the third vote a month later. In May the crisis in Indonesia turned political, and for the third time in seven months investors headed for the exit. Each time, the Bank of Russia, the central bank, raised its interest rate, so that holding roubles would pay:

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

**In May the bank raised its rate to 150% to hold the rouble, and by August Russian shares had lost three quarters of their value since October 1997.**

The government's own borrowing cost rose too. It had to sell new bills every week to repay the old ones, and the interest it had to offer on them climbed higher than it could afford. It tried to swap the bills for dollar bonds that ran for years, and in July the IMF, the World Bank and Japan put together an emergency package. The IMF's part was about $11 billion, but its first payment was cut because parliament stalled on the tax measures that were a condition of the loan.[^imf] In the weeks that followed investors kept taking their money out, and the central bank spent its reserves defending the band, the range within which it had promised to keep the rouble. My reading is that the help was small next to the bills coming due, although the data I use can't show that.

## In August the Band Broke

On Monday 17 August 1998 the government and the Bank of Russia gave up. Trading in the rouble bills and bonds that fell due before the end of 1999 stopped, and they were to be swapped for new ones. The band was widened, and Russian banks and companies got 90 days in which they did not have to repay their loans from abroad. Within a week Kiriyenko was dismissed, and early in September the central bank stopped defending the rouble altogether.[^kpu] The rouble, held in its band all year, gave way within weeks:

{% capture code_rouble %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1992-01-01", end_date="2025-12-31")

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

# the rate on the last trading day of each month, up to December 2025
to_2025 = rouble.loc["1995-01-03":"2025-12-31"]
month_end = to_2025.groupby(to_2025.index.str[:7]).last()
```
{% endcapture %}
{% include ft-chart.html id="ru-rouble" src="/assets/data/article-charts.json" label="Russian roubles per US dollar in 1998, from 1995 to 1999 and from 1995 to 2025" code=code_rouble mcp="What was the daily exchange rate of the Russian rouble against the US dollar in the BIS data from 3 January 1995 to 31 December 2025, how much of its dollar value did a rouble lose between 14 August 1998 and 31 December 1998, and how many roubles did a dollar cost on 31 December 2025?" %}

**By the end of 1998 a rouble bought less than a third of the dollars it had bought in the summer.**

Anyone who earned roubles and owed dollars now owed far more. Many of the large Moscow banks were in that position, since they held government bills and owed dollars to foreign banks, and within weeks the central bank tried to take two of them under its own management.

The rouble never went back. It fell again when oil collapsed in 2014, and again after Russia invaded Ukraine in 2022. On 31 December 2025 a dollar cost about 78 roubles, against about 6 in the summer of 1998.

## The Fall of the Rouble Swelled the Debt

The default itself was on debt in roubles, nearly a third of it held by foreigners. Russia also owed dollars, to foreign governments, the IMF and the buyers of its new dollar bonds. Against the size of the economy, the government's debt jumped within a single year:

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

**Government debt went from about half of GDP to well above the whole of it in one year.**

New loans that year explain only a small part of it. Every dollar the government owed abroad now counted for three times as many roubles, while the economy measured in roubles grew only a little. The data doesn't split the debt by currency, so I can't measure how much of the jump came from the exchange rate, but the size of the jump fits.

Russia could have printed the roubles to pay its bills, but it had stopped financing itself that way in 1995 to bring inflation down,[^kpu] and my reading is that printing in 1998 would have broken the band just as surely. Before the devaluation a debt of about half of GDP had looked moderate. The weak points were how soon the rouble debt fell due, and how much the dollar debt would grow in roubles once the exchange rate gave way. [Mexico had been through the same sequence in 1994](/articles/tequila-crisis-1994), with short-term government paper, a fixed rate and reserves that ran out first.

## Russian Factories Filled the Gap

Shops raised their prices within weeks of the rouble's fall, but in 1999 the economy turned:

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

**Inflation reached 85% in 1999, and by 2000 output per person was already higher than before the crisis.**

The cheap rouble made goods from abroad too expensive for most Russians, and Russian producers took their place. Next to that, oil turned: by the end of 1999 a barrel of Brent cost more than twice as much as a year before. Russia began to earn far more abroad than it spent. Within two years its debt, measured against the size of the economy, was back to about where it had been before the crisis. Holders of the frozen bills did not share in that recovery. The foreign ones are estimated to have received about 5 cents on the dollar in the end.[^kpu]

## Then and Now: In 2014 Oil Fell Further and Russia Did Not Default

Sixteen years later the oil price fell even further than in 1998, and the rouble was [not the only oil exporter's currency to fall](/articles/oil-price-crash-2014). This time the Bank of Russia gave way much sooner. It let the band for the rouble shift as it sold dollars, and in November 2014 it dropped the band and let the rouble float.[^cbr] Oil, the rouble, reserves and debt around those years:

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

**Going into 2014, the year oil fell, Russia had reserves for about ten months of imports, five times the cover it had in 1997.**

Its debt was small as well, about an eighth of GDP. The Bank of Russia raised its rate sharply in December 2014, the rouble lost more than half of its dollar value, and the government kept paying. The Global Macro Database marks one year as a sovereign debt crisis for Russia, and it is 1998.

In 1998 a falling oil price met a fixed exchange rate, reserves of two months of imports and debt that had to be sold again every few months. In 2014 oil fell too, but Russia had none of the other three. For a commodity exporter I would therefore watch the reserves in months of imports, the share of government debt that falls due within a year, and how much of it is owed in foreign currency.

[^kpu]: [Homi Kharas, Brian Pinto and Sergei Ulatov, An Analysis of Russia's 1998 Meltdown (Brookings Papers on Economic Activity, 2001)](https://www.brookings.edu/articles/an-analysis-of-russias-1998-meltdown-fundamentals-and-market-signals/){:target="_blank"}
[^chiodo]: [Abbigail Chiodo and Michael Owyang, A Case Study of a Currency Crisis: The Russian Default of 1998 (Federal Reserve Bank of St. Louis Review, 2002)](https://ideas.repec.org/a/fip/fedlrv/y2002inovp7-18nv.84no.6.html){:target="_blank"}
[^imf]: [International Monetary Fund, press release 98/31 of 20 July 1998](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr9831){:target="_blank"}
[^cbr]: [Bank of Russia, history of its monetary and exchange rate policy](https://www.cbr.ru/eng/dkp/about_inflation/history/){:target="_blank"}

### Data and method

**Source:** the daily US dollar exchange rates of the Bank for International Settlements, 1995 to 2025, and its central bank policy rates, 1997 to 2016; the World Bank's monthly commodity prices (the Pink Sheet), 1996 to 2016, and its figures for total reserves including gold and reserves in months of imports, 1993 to 2016; the OECD's monthly share price index for Russia, September 1997 to December 1999; and government debt, GDP, inflation, real GDP per person, the current account and the crisis years from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1992 to 2016.

**How the series is built:** the exchange rate is the number of roubles a dollar buys on each trading day, with the years before the redenomination of 1 January 1998 expressed in new roubles. The policy rate is the refinancing rate of the Bank of Russia. Brent is a monthly average of spot prices in dollars of the time. Debt and reserves are levels at the end of the year, and inflation is the change in the yearly average of consumer prices.

**What I did to it:** I turned the exchange rate into the dollar value of a rouble to measure what it lost, rebased commodity prices to January 1997 and share prices to October 1997, converted reserves from millions of dollars to dollars, and took the yearly change of real GDP per person. For 2014 to 2016 I averaged the daily exchange rate per month to set it next to the monthly oil price, with June 2014 at 100.

**Limits:** in the first weeks of September 1998 very few dollars changed hands, so the daily rates of those weeks say little. Inflation as a yearly average puts most of the price rises of late 1998 in the figure for 1999. Measured from December to December, the Bank of Russia reports 84.4% for 1998. The debt series is not split by currency or maturity, so the treasury bill figures and yields come from Kharas, Pinto and Ulatov (2001). The share price index only starts in September 1997.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Homi Kharas, Brian Pinto and Sergei Ulatov, "[An Analysis of Russia's 1998 Meltdown: Fundamentals and Market Signals](https://www.brookings.edu/articles/an-analysis-of-russias-1998-meltdown-fundamentals-and-market-signals/){:target="_blank"}" (Brookings Papers on Economic Activity, 2001), on the debt arithmetic and what bond prices signalled. Abbigail Chiodo and Michael Owyang, "[A Case Study of a Currency Crisis: The Russian Default of 1998](https://ideas.repec.org/a/fip/fedlrv/y2002inovp7-18nv.84no.6.html){:target="_blank"}" (Federal Reserve Bank of St. Louis Review, 2002), which sets the episode against the standard models of currency crises. International Monetary Fund, "[World Economic Outlook and International Capital Markets: Interim Assessment](https://www.imf.org/external/pubs/ft/weo/weo1298/index.htm){:target="_blank"}" (December 1998), on how the default spread to other markets.

{% include ft-charts-script.html %}
