---
title: "Russia's 2014 Rouble Crisis: A 17% Rate Overnight"
seo_title: "Russian Ruble Crisis 2014: Oil, Sanctions and a 17% Rate"
date: 2027-12-14 15:00:00 +0100
last_modified_at: 2026-12-10
permalink: /articles/russian-ruble-crisis-2014
excerpt: "On 16 December 2014 the Bank of Russia raised its key rate to 17% from 10.5%, and the dollar still went from 60 to 73 roubles that day. In less than a year a rouble had lost 55.0% of its dollar value."
description: "The Russian ruble crisis of 2014 explained: oil fell 57%, sanctions closed foreign lending, the key rate went to 17% and the rouble lost 55% against the dollar."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Oil was falling, sanctions kept Russian companies from refinancing their dollar debt, and the central bank had stopped defending the exchange rate five weeks before."
key_points:
  - "A dollar cost 32.87 roubles on 31 December 2013 and 73.00 on 16 December 2014, so a rouble lost 55.0% of its dollar value, of which 17.6% on the last day."
  - "Brent was 57.0% cheaper in dollars in January 2015 than in June 2014, but only 19.2% cheaper in roubles, because the rouble fell along with it."
  - "The key rate stayed at 17% for 48 days and only returned to 10.5% on 14 June 2016, after inflation had reached 16.9% in March 2015 and output per person had fallen 2.2%."
cover:
  image: /assets/images/articles/russian-ruble-crisis-2014/cover.jpg
  alt: "Three glass office towers, one of them twisted around its own axis, seen from below against a grey sky."
  credit: "Towers of the Moscow International Business Center, photo by Krassotkin, 22 March 2016, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Wikitrip_to_Moscow_International_Business_Center_2016-03-22_031.JPG"
  position: "50% 40%"
  creator: "Krassotkin"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 16 December 2014 the key rate of the Bank of Russia went to 17% from 10.5%, a decision the bank had announced overnight. That same day a dollar went from 60.17 to 73.00 roubles. At the end of 2013 it had cost 32.87, which means a rouble had lost 55.0% of its dollar value in less than a year.

Why did a rate of 17% not stop the fall on the day itself? The rouble was following the oil price, which had fallen 44% between June and December, and Russian banks and companies had to repay dollar debt that sanctions kept them from borrowing again. An interest rate changes neither of those. It did help in the days after, together with dollar loans from the central bank, and four trading days later a dollar cost 54.78 roubles. An oil exporter with a floating currency adjusts through its exchange rate, and its central bank has to decide how much inflation and recession it accepts on the way. I follow the episode from 2014 to 2018 with the daily exchange rates and policy rates of the Bank for International Settlements, the World Bank's commodity prices and reserve figures, the OECD's consumer and share prices and the yearly series of the Global Macro Database.

## A Rouble Lost 55% of Its Dollar Value in Under a Year

The first half of 2014 gave little warning. Roubles per dollar in 2014 and 2015, and the weeks around 16 December in the second tab:

{% capture code_rouble %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2022-12-31")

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
around_december = rouble.loc["2014-11-03":"2015-01-30"]
```
{% endcapture %}
{% include ft-chart.html id="rbl-rouble" src="/assets/data/article-charts.json" label="Russian roubles per US dollar in 2014 and 2015, and from November 2014 to January 2015" code=code_rouble mcp="What was the daily exchange rate of the Russian rouble against the US dollar in the BIS data from 2 January 2014 to 31 December 2015, and how much of its dollar value did a rouble lose between 31 December 2013 and 16 December 2014?" %}

On 30 June 2014 a dollar cost 33.96 roubles, 3.3% more than at the end of 2013. After that the price went one way. It was 43.00 on 31 October, 49.14 on 28 November and 60.17 on Monday 15 December.

The next day the dollar rose 21.3% against the rouble. Between January 2008 and the end of 2013 the largest rise on a single day had been 3.7%, in January 2009.

**A rouble bought 3.04 US cents on 31 December 2013 and 1.37 cents on 16 December 2014, 55.0% less.** The peak itself lasted a day, and a dollar cost 54.78 roubles on 22 December.

It did not stay there. The rate was back at 70.70 on 30 January 2015, the rouble's best day of 2015 was 18 May at 49.17, and the year ended at 74.10. The 33 roubles of early 2014 did not come back in any year up to 2022.

## In Roubles a Barrel of Oil Lost a Fifth, in Dollars 57%

The fall of the rouble makes more sense next to the oil price. The price of a barrel of Brent in dollars and in roubles, both against June 2014:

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

Brent averaged $111.90 a barrel in June 2014, $62.30 in December and $48.10 in January 2015. I describe the causes in the article on [how US shale and OPEC's decision not to cut halved the oil price](/articles/oil-price-crash-2014).

**In January 2015 a barrel was 57.0% cheaper in dollars than in June 2014 and 19.2% cheaper in roubles.** It cost 3,849 roubles in June and 3,108 in January, against an average of 3,470 roubles over 2012 and 2013. The government taxes oil that is sold in dollars and pays its wages and pensions in roubles. With a rouble that falls with the oil price, the budget loses a fifth of its oil income per barrel where it would otherwise lose more than half.

The cost lands on everyone who buys imported goods with roubles. The fall of the currency moves the loss from the state and the oil companies to households and importers, where it arrives as higher prices.

Oil does not explain the timing within December. Christian Dreger and his co-authors [relate](https://ideas.repec.org/a/eee/jcecon/v44y2016i2p295-308.html){:target="_blank"} "the bulk of the depreciation" to the fall in oil prices and find that sanctions mainly added to the volatility. The chart here shows that the two moved together and no more than that.

## Reserves Fell by $123 Billion in 2014

The second cause was debt. On 16 July 2014 the US Treasury [barred](https://home.treasury.gov/news/press-releases/jl2572){:target="_blank"} Americans from providing new debt of longer than 90 days to Gazprombank, VEB, Rosneft and Novatek. The International Monetary Fund's [report on Russia of August 2015](https://www.imf.org/external/pubs/ft/scr/2015/cr15211.pdf){:target="_blank"} describes the American and European rules as they stood a year later, with no new debt of more than 30 days for the large state-owned banks and energy companies. The same report puts Russia's foreign debt at about $730 billion at the end of 2013. What fell due after that had to be repaid in dollars and could not be borrowed again. Russia's reserves in dollars, and in months of imports in the second tab:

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

**Reserves were $509.7 billion at the end of 2013 and $386.2 billion at the end of 2014, $123 billion or 24.2% less.**

The IMF puts the net outflow of private capital in 2014 at $154 billion, about 8% of GDP. By the end of March 2015 the foreign debt had come down to $560 billion.

Until November the Bank of Russia sold foreign currency whenever the rouble reached the edge of a band around a basket of dollars and euros. On 10 November 2014 it [announced](https://www.cbr.ru/eng/press/pr/?file=10112014_122958eng_dkp2014-11-10T12_26_04.htm){:target="_blank"} that it had "abolished the exchange rate policy mechanism", meaning the band and the regular sales, and kept the option to step in when financial stability was at risk. From then on the price of the dollar was set by whoever needed dollars that day.

The decision is why the reserves survived. At the end of 2014 they covered 8.5 months of imports, against 10.3 months a year before. The price was paid in the exchange rate. A company with a dollar loan to repay in December and no lender abroad had to buy its dollars on a market the central bank had just left.

## The Key Rate Went From 5.5% to 17% in Ten Months

What the central bank had left to work with was its interest rate. The key rate from 2014 to 2017, and next to inflation in the second tab:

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

The rate stood at 5.5% when 2014 began. It went to 7% on 3 March, and in steps to 9.5% on 5 November and 10.5% on Friday 12 December. Four days later it was 17%.

On the day itself the 17% did little for the rouble. The IMF notes that the increase of 650 basis points came with "a temporary drying up of liquidity in the interbank market", and that this eased once the other measures were announced. The Bank of Russia lent banks dollars for longer periods and against more kinds of collateral. The government told five large state-owned exporters to bring their foreign assets back to the level of 1 October, and it set aside about 2% of GDP for the capital of banks. My reading is that the dollar loans and the exporters' sales did more for the exchange rate than the interest rate did, but the daily series can't separate them.

**The rate stayed at 17% for 48 days, and it took until 14 June 2016, 546 days after the increase, to get back to 10.5%.** The first cut, to 15%, came on 2 February 2015, and by 3 August the rate was 11%.

The second tab shows what the bank accepted in the meantime. Consumer prices were 9.1% higher than a year before in November 2014 and 16.9% higher in March 2015. From February to December 2015 the key rate was below inflation, by as much as 4.8 percentage points in August. The IMF's staff saw the price rises as mostly the one-off effect of the cheaper rouble and of Russia's own ban on food imports, and supported the cuts. Inflation was 5.4% in December 2016 and 2.5% a year later.

## Output per Person Fell 2.2% and Shares Lost 40% in Dollars

Next to the inflation there was a recession, and it was a small one for a currency that had lost half its value. The change in output per person, share prices in two currencies and the current account:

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

**Real GDP per person fell 2.2% in 2015 and another 0.1% in 2016.** Growth had already slowed to 0.4% in 2014, and in 2018 output per person was 2.0% above its level of 2014.

Share prices show the same split as the oil price. In roubles the index stood at 98.7 in December 2014 with June at 100, so a Russian investor had lost almost nothing. In dollars it stood at 59.5, a loss of 40.5%, and at 51.2 at its lowest in January 2016. Russian companies with dollar income and rouble costs were worth about as many roubles as before, and far fewer dollars.

The cheaper rouble also did the adjusting abroad. Imports became expensive and fell, and the surplus on the current account went from 1.5% of GDP in 2013 to 5.0% in 2015. Government debt was 15.1% of GDP at the end of 2014, and the IMF's summary of the banks is that "a banking crisis was avoided". After the oil price fall of 1998 Russia had defended its exchange rate and defaulted. In 2014 the exchange rate took the loss.

## Then and Now: In 2022 the Rate Went to 20% and the Rouble Came Back

Eight years later the Bank of Russia did the same thing again, and it worked much faster. Roubles per dollar in 2022, with the key rate in the second tab:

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

A dollar cost 80.11 roubles on 23 February 2022, the day before the invasion of Ukraine, and 120.38 on 11 March, so a rouble lost 33.4% of its dollar value in two and a half weeks. On 28 February the Bank of Russia [raised](https://www.cbr.ru/eng/press/pr/?file=28022022_094500Key_eng.htm){:target="_blank"} the key rate to 20% from 9.5%, to bring deposit rates "to levels needed to compensate for the increased depreciation and inflation risks".

**On 8 April 2022 a dollar was cheaper than on the day before the invasion, and on 14 June the key rate was back at 9.5%, 106 days after the increase against 546 days in 2014.** On 30 June a dollar cost 51.16 roubles, and on 30 December 71.98.

The interest rate was the smaller part of this. The Bank of Finland's institute for emerging economies [describes](https://www.bofit.fi/en/monitoring/weekly/2022/vw202209_1/){:target="_blank"} the decree of the same days that made exporters sell 80% of their foreign currency earnings and limited what could be moved abroad. In 2014 there had been no such limits. Oil helped as well. Brent averaged $115.60 in March 2022 and $120.10 in June, where it had been falling throughout the second half of 2014.

That makes the two exchange rates hard to compare. The rate of 2014 was a price at which money could leave, and it showed what the fall in oil and the closed credit lines had cost. The rate of 2022 was set on a market that few could use. My reading is that the strong rouble of June 2022 mostly shows how few dollars were needed for imports and for moving money abroad, which the exchange rate alone can't confirm.

For an oil exporter with a floating currency I would therefore watch three things. The first is the oil price in local currency, which shows how much of the loss the exchange rate is taking over from the budget. Next to that comes the foreign debt of banks and companies that falls due within a year, set against the reserves. The last is the policy rate minus inflation, which shows whether the central bank is defending the currency or letting the price rises pass. A debt ratio of 15% of GDP told very little about December 2014, because the debt that mattered was owed by companies.


### Data and method

**Source:** the daily US dollar exchange rates and central bank policy rates of the Bank for International Settlements, 2008 to 2022; the World Bank's monthly commodity prices (the Pink Sheet), 2012 to 2022, and its figures for total reserves including gold and reserves in months of imports, 2008 to 2018; the OECD's monthly consumer price index and share price index for Russia, 2013 to 2017; and real GDP per person, the current account and government debt from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 2009 to 2018.

**How the series is built:** the exchange rate is the number of roubles a dollar buys on each day. The policy rate is the key rate of the Bank of Russia, the rate of its one-week auctions. Brent is a monthly average of spot prices in dollars of the time. Reserves and debt are levels at the end of the year. The share price index is a monthly average in roubles without dividends.

**What I did to it:** I turned the exchange rate into the dollar value of a rouble to measure what it lost. For the oil price in roubles I multiplied the monthly Brent price by the monthly average of the daily exchange rate, and for share prices in dollars I divided the index by that same average, both rebased to June 2014. Inflation is the consumer price index against the same month a year before. I converted reserves from millions of dollars to dollars and took the yearly change of real GDP per person.

**Limits:** the exchange rate is one figure per day, so it doesn't show how far the rouble went during the day on 15 and 16 December 2014. The reserves are yearly, which hides in which months they were spent, and their dollar value also moves with the price of gold and the euro. The foreign debt, the capital outflow and the details of the sanctions and the policy response come from the documents named in the text and not from the series. From 28 February 2022 the rouble traded under capital controls.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** International Monetary Fund, "[Russian Federation: 2015 Article IV Consultation](https://www.imf.org/external/pubs/ft/scr/2015/cr15211.pdf){:target="_blank"}" (Country Report No. 15/211, August 2015), with the sanctions, the capital outflow and the policy response in two boxes. Christian Dreger, Konstantin Kholodilin, Dirk Ulbricht and Jarko Fidrmuc, "[Between the hammer and the anvil: The impact of economic sanctions and oil prices on Russia's ruble](https://ideas.repec.org/a/eee/jcecon/v44y2016i2p295-308.html){:target="_blank"}" (Journal of Comparative Economics, 2016), which separates the effect of oil from that of sanctions with daily data. Bank of Russia, "[On parameters of Bank of Russia exchange rate policy](https://www.cbr.ru/eng/press/pr/?file=10112014_122958eng_dkp2014-11-10T12_26_04.htm){:target="_blank"}" (press release, 10 November 2014), the text that ended the exchange rate band.

{% include ft-charts-script.html %}
