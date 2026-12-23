---
title: "Russia's 2014 Rouble Crisis: A 17% Rate Overnight"
seo_title: "Russian Ruble Crisis 2014: Oil, Sanctions and a 17% Rate"
date: 2030-04-23 15:00:00 +0200
last_modified_at: 2028-12-05
permalink: /articles/russian-ruble-crisis-2014
excerpt: "In 2014 falling oil and Western sanctions halved the rouble, and the central bank chose to let it fall and keep its reserves."
description: "The Russian ruble crisis of 2014 explained: oil fell 57%, sanctions closed foreign lending, the key rate went to 17% and the rouble lost 55% against the dollar."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 2014 Russia annexed Crimea, the West answered with sanctions and the price of oil began to slide. By December the rouble could not hold."
cover:
  image: /assets/images/articles/russian-ruble-crisis-2014/cover.jpg
  alt: "Three glass office towers, one of them twisted around its own axis, seen from below against a grey sky."
  credit: "Towers of the Moscow International Business Center, photo by Krassotkin, 22 March 2016, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Wikitrip_to_Moscow_International_Business_Center_2016-03-22_031.JPG"
  position: "50% 40%"
  creator: "Krassotkin"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

Russia began 2014 as the host of the Winter Olympics in Sochi. Oil sold for more than $100 a barrel, and the central bank was preparing to let the rouble move more freely against other currencies. Within weeks of the Games Russia had annexed Crimea, and as the fighting in eastern Ukraine went on, the United States and Europe answered with sanctions. In the second half of the year the oil price started to fall as well.

In the middle of December the Bank of Russia raised its interest rate to 17% overnight, a step that would normally stop a currency's fall in its tracks. Yet that same day the rouble had its worst day in years. Why did the rate rise not work at first, and who paid for the fall in the end?

## The Rouble Slid All Autumn and Broke in December

The first half of the year gave little warning. From the summer the rouble slid a little further every month, until it gave way in December. How many roubles a dollar bought, day by day:

{% capture code_rouble %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2025-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
rouble = rates["Russia"].dropna()

# what a rouble lost of its value in dollars
value_lost = 1 - rouble.loc["2013-12-31"] / rouble.loc["2014-12-16"]
lost_in_a_day = 1 - rouble.loc["2014-12-15"] / rouble.loc["2014-12-16"]

# the change on the previous trading day
change = rouble.pct_change()
on_16_december = change.loc["2014-12-16"]
largest_before_2014 = change.loc[:"2013-12-31"].max()

both_years = rouble.loc["2014-01-02":"2015-12-31"]
to_2025 = rouble.loc["2014-01-02":"2025-12-31"]
end_of_2025 = rouble.loc["2025-12-31"]
around_december = rouble.loc["2014-11-03":"2015-01-30"]
```
{% endcapture %}
{% include ft-chart.html id="rbl-rouble" src="/assets/data/article-charts.json" label="Russian roubles per US dollar in 2014 and 2015, from 2014 to 2025, and from November 2014 to January 2015" code=code_rouble mcp="What was the daily exchange rate of the Russian rouble against the US dollar in the BIS data from 2 January 2014 to 31 December 2015, how much of its dollar value did a rouble lose between 31 December 2013 and 16 December 2014, and what was the rate on 31 December 2025?" %}

**In less than a year a rouble lost more than half of its value in dollars.**

For Russians it meant that anything priced abroad, from a holiday to a foreign car, cost far more roubles than a year before. In the middle of December so many savers took their deposits out that the banks ran short of cash, a short-lived run that the International Monetary Fund describes in its report on the year.[^imf]

The roubles of early 2014 never came back. Even at its strongest in the following years a dollar cost about 50 roubles, and in December 2025 it cost about 78, more than twice the 33 of the end of 2013.

## Oil Took the Rouble Down With It

To see why the rouble slid, it helps to put it next to the oil price, which fell from the summer onwards for reasons I describe in the article on [how US shale and OPEC's decision not to cut halved the oil price](/articles/oil-price-crash-2014). The price of a barrel of Brent in dollars and in roubles, both against June 2014:

{% capture code_oil %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2022-12-31")

commodities = economics.get_commodity_prices()
commodities.index = commodities.index.astype(str)
brent = commodities["Crude oil Brent"]

# the monthly average of the daily exchange rate
rates = economics.get_exchange_rates(period="daily")
rouble = rates["Russia"].dropna()
rouble.index = pd.to_datetime(rouble.index.astype(str))
rouble = rouble.resample("ME").mean()
rouble.index = rouble.index.strftime("%Y-%m")

# a barrel in dollars and in roubles
barrel = pd.DataFrame({"In dollars": brent, "In roubles": brent * rouble}).loc["2012-01":"2016-12"]
average_2012_2013 = barrel["In roubles"].loc["2012-01":"2013-12"].mean()

# both with June 2014 at 100
indexed = barrel.loc["2014-01":"2016-12"] / barrel.loc["2014-06"] * 100
```
{% endcapture %}
{% include ft-chart.html id="rbl-oil" src="/assets/data/article-charts.json" label="Price of a barrel of Brent in US dollars and in roubles from 2014 to 2016, and in roubles per barrel from 2012 to 2016" code=code_oil mcp="What was the monthly average price of Brent crude oil in the World Bank commodity data from January 2014 to December 2016, and what was that price in roubles when it is multiplied by the monthly average BIS exchange rate of the Russian rouble against the US dollar, with June 2014 set to 100?" %}

**Between June 2014 and January 2015 a barrel lost only about a fifth of its value in roubles, and more than half in dollars.**

For an oil exporter that gap is what a floating currency is for. The Russian state taxes oil that is sold for dollars and pays its wages and pensions in roubles, so a cheaper rouble kept the budget much closer to whole than the dollar price suggests. Someone still had to carry the loss. It landed on everyone who bought imported goods with roubles, and it arrived as higher prices in the shops.

How much of the fall oil explains is less clear than the chart makes it look. Christian Dreger and his co-authors link "the bulk of the depreciation", the fall of the rouble, to the oil price and find that sanctions mainly made the rouble more volatile.[^dreger] The chart shows only that the two moved together, and oil doesn't explain why the collapse came in the middle of December.

## Sanctions Shut the Door to Foreign Lenders

The other half of the story is debt. Russian banks and companies owed foreign lenders about $730 billion at the end of 2013.[^imf] In July 2014, in response to what it called Russia's attempts to destabilise eastern Ukraine, the US Treasury barred Americans from lending for more than 90 days to Gazprombank, VEB, Rosneft and Novatek.[^treasury] Europe followed, and within a year no large state-owned Russian bank or energy company could borrow in the West for longer than a month. Loans that reached their end date now had to be repaid in dollars instead of being replaced by new ones, and a large part fell due in December. What the central bank had in reserve to meet that demand for dollars:

{% capture code_reserves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2022-12-31")

# total reserves including gold, from millions of dollars to dollars
reserves = economics.get_foreign_exchange_reserves(countries="Russia")["Russia"] * 1_000_000
reserves.index = reserves.index.astype(str)
reserves = reserves.loc["2008":"2018"]

change_2014 = reserves.loc["2014"] - reserves.loc["2013"]
change_2014_percent = reserves.loc["2014"] / reserves.loc["2013"] - 1

# reserves in months of imports
import_cover = economics.get_reserves_import_cover(countries="Russia")["Russia"]
import_cover.index = import_cover.index.astype(str)
import_cover = import_cover.loc["2008":"2018"]
```
{% endcapture %}
{% include ft-chart.html id="rbl-reserves" src="/assets/data/article-charts.json" label="Foreign exchange reserves of Russia in US dollars and in months of imports from 2008 to 2018" code=code_reserves mcp="What were the total foreign exchange reserves of Russia including gold at the end of each year from 2008 to 2018 according to the World Bank, and how many months of imports did they cover?" %}

**In November the central bank stopped spending its reserves on the rouble and let the market set the price.**

Until then the Bank of Russia had kept the rouble within a band, a set range against a basket (a fixed mix) of dollars and euros, and sold foreign currency whenever it touched the edge. Money was leaving the country faster than at any time since the end of the 1990s, and over the year the reserves fell by about a quarter. On 10 November the bank announced that it had "abolished the exchange rate policy mechanism".[^band] From then on the price of a dollar was set by whoever needed dollars that day.

That decision protected what was left of the reserves, and the exchange rate paid the price. Every company with a dollar loan to repay in December now had to buy its dollars in a market the central bank had just stepped out of, with no lender abroad willing to renew the loan.

## A Rate Rise in the Middle of the Night

What the central bank still had was its interest rate, which it had raised in small steps through the year before that night in December. How the bank moved its rate, and how prices followed:

{% capture code_rate %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2022-12-31")

# the key rate of the Bank of Russia on each day
key_rate = economics.get_central_bank_policy_rate(period="daily")["Russia"].dropna()
key_rate.index = key_rate.index.astype(str)

# the days on which the rate changed
steps = key_rate[key_rate.diff() != 0].loc["2014-01-01":"2017-12-29"]

# consumer prices against the same month a year before
prices = economics.get_consumer_price_index(countries="Russia")["Russia"].dropna()
prices.index = prices.index.astype(str)
inflation = prices.pct_change(12)

# the key rate at the end of each month, next to inflation
month_end = key_rate.copy()
month_end.index = pd.to_datetime(month_end.index)
month_end = month_end.resample("ME").last()
month_end.index = month_end.index.strftime("%Y-%m")

together = pd.DataFrame({"Key rate": month_end, "Inflation": inflation}).loc["2014-01":"2017-12"]
real_rate = together["Key rate"] - together["Inflation"]

key_rate = key_rate.loc["2014-01-01":"2017-12-29"]
```
{% endcapture %}
{% include ft-chart.html id="rbl-rate" src="/assets/data/article-charts.json" label="Key rate of the Bank of Russia from 2014 to 2017, and the key rate next to consumer price inflation" code=code_rate mcp="What was the central bank policy rate of Russia on each day from 1 January 2014 to 29 December 2017 according to the BIS, and how did the OECD consumer price index of Russia change on the same month a year before from January 2014 to December 2017?" %}

**The rate rise alone did not stop the fall.**

A higher rate makes it more attractive to hold roubles, but it does nothing about a falling oil price or a dollar loan that can't be replaced by a new one. The IMF notes that the jump came with "a temporary drying up of liquidity in the interbank market", meaning that banks briefly had trouble borrowing from each other. This eased once the other measures were announced.[^imf] The central bank lent banks dollars for longer periods and accepted more kinds of assets as security. The government told five large state-owned exporters to bring their foreign assets back to the level of early October, which meant selling dollars. It also set money aside to strengthen the capital of the banks. Within a week a dollar was cheaper than it had been before the worst day. My reading is that the dollar loans and the exporters' sales did more for the exchange rate than the interest rate did, but the daily series can't separate them.

Then the bank accepted what central banks usually fight, a jump in inflation. Prices rose quickly through the winter, pushed up by the cheaper rouble and by Russia's own ban on food imports from the countries that had imposed sanctions, which it had introduced that August. By the spring of 2015 consumer prices were about a sixth higher than a year before, and the bank was already cutting its rate. The IMF's staff saw the jump in prices as a one-off effect and supported the cuts. It took a year and a half before the rate was back where it had been before the night of the increase, and by the end of 2017 inflation was lower than it had been before the crisis.

## A Mild Recession for a Currency That Halved

Next to the inflation came a recession. The change in output per person, share prices in two currencies and the current account:

{% capture code_after %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2022-12-31")

# GDP per person at constant prices, and its change on the year before
output = economics.get_real_gross_domestic_product_per_capita(countries="Russia")["Russia"]
output.index = output.index.astype(str)
growth = output.pct_change().loc["2010":"2018"]
against_2014 = output.loc["2018"] / output.loc["2014"] - 1

# monthly share prices in roubles, and divided by the monthly average exchange rate
shares = economics.get_share_prices(countries="Russia")["Russia"].dropna()
shares.index = shares.index.astype(str)

rates = economics.get_exchange_rates(period="daily")
rouble = rates["Russia"].dropna()
rouble.index = pd.to_datetime(rouble.index.astype(str))
rouble = rouble.resample("ME").mean()
rouble.index = rouble.index.strftime("%Y-%m")

# both with June 2014 at 100
share_prices = pd.DataFrame({"In roubles": shares, "In dollars": shares / rouble}).loc["2014-01":"2016-12"]
share_prices = share_prices / share_prices.loc["2014-06"] * 100

current_account = economics.get_current_account_balance_to_gdp_ratio(countries="Russia")["Russia"]
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["2010":"2018"]

# government debt as a share of GDP
debt_to_gdp = economics.get_government_debt_to_gdp_ratio(countries="Russia")["Russia"]
debt_to_gdp.index = debt_to_gdp.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="rbl-after" src="/assets/data/article-charts.json" label="Change in real GDP per person of Russia from 2010 to 2018, Russian share prices in roubles and in dollars from 2014 to 2016 and the current account balance from 2010 to 2018" code=code_after mcp="What was the real GDP per capita of Russia in each year from 2010 to 2018 and its current account balance as a share of GDP in the Global Macro Database, and how did the monthly OECD share price index of Russia move from January 2014 to December 2016 when June 2014 is set to 100?" %}

**Output per person fell about 2% in 2015, and by 2018 it was back above its level of 2014.**

Share prices show the same split as the oil price. Between June and the end of 2014 a Russian investor counting in roubles had lost almost nothing, while in dollars the same shares lost about two fifths of their value. Companies with dollar income and rouble costs were worth as many roubles as before and far fewer dollars. Abroad the cheaper rouble did the adjusting, as imports became expensive and fell and the surplus on the current account (what the country earns abroad minus what it spends there) grew.

The banks came through as well, and the IMF's verdict was that "a banking crisis was avoided".[^imf] That is a different ending from [1998, when Russia defended its exchange rate and ended up defaulting on its debt](/articles/russia-1998-default). In 2014 the exchange rate took the loss instead.

## Then and Now: In 2022 Capital Controls Brought the Rouble Back

Eight years later, after Russia invaded Ukraine in February 2022, the Bank of Russia faced a falling rouble again and reached for the same tool. What a dollar cost that year, and where the bank set its rate:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2022-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
rouble = rates["Russia"].dropna().loc["2022-01-03":"2022-12-30"]

# what a rouble lost of its value in dollars up to the peak
value_lost = 1 - rouble.loc["2022-02-23"] / rouble.max()

# the first day after the peak with a dollar cheaper than on 23 February
after_peak = rouble.loc[rouble.idxmax():]
back = after_peak[after_peak < rouble.loc["2022-02-23"]].index[0]

key_rate = economics.get_central_bank_policy_rate(period="daily")["Russia"].dropna()
key_rate.index = key_rate.index.astype(str)
key_rate = key_rate.loc["2022-01-03":"2022-12-30"]
steps = key_rate[key_rate.diff() != 0]
```
{% endcapture %}
{% include ft-chart.html id="rbl-then-now" src="/assets/data/article-charts.json" label="Russian roubles per US dollar and the key rate of the Bank of Russia in 2022" code=code_then_now mcp="What was the daily exchange rate of the Russian rouble against the US dollar in the BIS data from 3 January 2022 to 30 December 2022, and what was the central bank policy rate of Russia on each of those days?" %}

**This time the rouble was back at its pre-war level by early April.**

The central bank raised its rate to 20%. The aim was to bring deposit rates "to levels needed to compensate for the increased depreciation and inflation risks".[^cbr2022] The interest rate was the smaller part of the recovery. In the same days a decree made exporters sell 80% of their foreign currency earnings and limited what could be moved abroad, as the Bank of Finland's institute for emerging economies describes.[^bofit] In 2014 there had been no such limits. Oil helped too, since it was rising in the spring of 2022 where it had been falling all through the second half of 2014.

That makes the two exchange rates hard to compare. The exchange rate of 2014 was a price at which money could leave the country, and it showed what the fall in oil and the closed credit lines had cost. The exchange rate of 2022 was set by the few who were still allowed to trade, and my reading is that the strong rouble of that summer mostly shows how few dollars were needed for imports and for moving money abroad, although the exchange rate alone can't confirm that.

For an oil exporter with a floating currency I would therefore watch the oil price in its own currency, which shows how much of the loss the exchange rate is taking over from the budget. Next to that I would set the foreign debt of banks and companies that falls due within a year against the reserves, and look at the policy rate minus inflation, which shows whether the central bank is defending the currency or letting the price rises pass. Russia's government had debts of only about 15% of GDP at the end of 2014, which told very little about that December, because the debt that mattered was owed by companies.


[^imf]: [International Monetary Fund, Russian Federation: 2015 Article IV Consultation, August 2015](https://www.imf.org/external/pubs/ft/scr/2015/cr15211.pdf){:target="_blank"}
[^dreger]: [Dreger, Kholodilin, Ulbricht and Fidrmuc, Between the hammer and the anvil, Journal of Comparative Economics, 2016](https://ideas.repec.org/a/eee/jcecon/v44y2016i2p295-308.html){:target="_blank"}
[^treasury]: [US Treasury, sanctions on Russian financial and energy companies, 16 July 2014](https://home.treasury.gov/news/press-releases/jl2572){:target="_blank"}
[^band]: [Bank of Russia, on parameters of its exchange rate policy, 10 November 2014](https://www.cbr.ru/eng/press/pr/?file=10112014_122958eng_dkp2014-11-10T12_26_04.htm){:target="_blank"}
[^cbr2022]: [Bank of Russia, key rate decision of 28 February 2022](https://www.cbr.ru/eng/press/pr/?file=28022022_094500Key_eng.htm){:target="_blank"}
[^bofit]: [Bank of Finland Institute for Emerging Economies, weekly review, March 2022](https://www.bofit.fi/en/monitoring/weekly/2022/vw202209_1/){:target="_blank"}

### Data and method

**Source:** the daily US dollar exchange rates and central bank policy rates of the Bank for International Settlements, 2008 to 2022, and the rouble up to 31 December 2025 for the second tab of the first chart; the World Bank's monthly commodity prices (the Pink Sheet), 2012 to 2022, and its figures for total reserves including gold and reserves in months of imports, 2008 to 2018; the OECD's monthly consumer price index and share price index for Russia, 2013 to 2017; and real GDP per person, the current account and government debt from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 2009 to 2018.

**How the series is built:** the exchange rate is the number of roubles a dollar buys on each day. The policy rate is the key rate of the Bank of Russia, the rate of its one-week auctions. Brent is a monthly average of spot prices in dollars of the time. Reserves and debt are levels at the end of the year. The share price index is a monthly average in roubles without dividends.

**What I did to it:** I turned the exchange rate into the dollar value of a rouble to measure what it lost. For the oil price in roubles I multiplied the monthly Brent price by the monthly average of the daily exchange rate, and for share prices in dollars I divided the index by that same average, both rebased to June 2014. Inflation is the consumer price index against the same month a year before. I converted reserves from millions of dollars to dollars and took the yearly change of real GDP per person.

**Limits:** the exchange rate is one figure per day, so it doesn't show how far the rouble went during the day on 15 and 16 December 2014. The reserves are yearly, which hides in which months they were spent, and their dollar value also moves with the price of gold and the euro. The foreign debt, the capital outflow and the details of the sanctions and the policy response come from the documents named in the text and not from the series. From 28 February 2022 the rouble traded under capital controls.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** International Monetary Fund, "[Russian Federation: 2015 Article IV Consultation](https://www.imf.org/external/pubs/ft/scr/2015/cr15211.pdf){:target="_blank"}" (Country Report No. 15/211, August 2015), with the sanctions, the capital outflow and the policy response in two boxes. Christian Dreger, Konstantin Kholodilin, Dirk Ulbricht and Jarko Fidrmuc, "[Between the hammer and the anvil: The impact of economic sanctions and oil prices on Russia's ruble](https://ideas.repec.org/a/eee/jcecon/v44y2016i2p295-308.html){:target="_blank"}" (Journal of Comparative Economics, 2016), which separates the effect of oil from that of sanctions with daily data. Bank of Russia, "[On parameters of Bank of Russia exchange rate policy](https://www.cbr.ru/eng/press/pr/?file=10112014_122958eng_dkp2014-11-10T12_26_04.htm){:target="_blank"}" (press release, 10 November 2014), the text that ended the exchange rate band.

{% include ft-charts-script.html %}
