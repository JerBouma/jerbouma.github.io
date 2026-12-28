---
title: "Turkey's 2001 Crisis: How a Quarrel Broke the Lira"
seo_title: "Turkey's 2001 Economic Crisis: What Happened to the Lira"
date: 2036-04-22 15:00:00 +0200
last_modified_at: 2036-04-22
permalink: /articles/turkey-crisis-2001
excerpt: "In February 2001 a row between Turkey's president and prime minister set off a run on the banks, and within days the lira was floated. By the autumn it had lost more than half its value, but the clean-up that followed brought inflation below 10% by 2004."
description: "Turkey's 2001 economic crisis: why the crawling peg of 1999 failed, how a banking crisis and a political row broke the lira, and how Kemal Derviş stabilised it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Turkey had tied its currency to a fixed path to end decades of high inflation, with the IMF's support. Fourteen months later the plan was gone, and the country had to start again with its banks in ruins."
cover:
  image: /assets/images/articles/turkey-crisis-2001/cover.jpg
  alt: "Black and white photo of the Central Bank of the Republic of Turkey on Atatürk Boulevard in Ankara in the 1940s: a five-storey stone building with tall windows, young trees and a few people on the pavement in front, under a cloudy sky."
  credit: "Atatürk Boulevard, the Central Bank of the Republic of Turkey, 1940s, Turkey in Photographs, DGPI Archive, no known copyright restrictions (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Atat%C3%BCrk_Boulevard,_the_Central_Bank_of_the_Republic_of_Turkey,_1940s_(16664874708).jpg"
  position: "50% 45%"
  creator: "Turkey in Photographs, DGPI Archive"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Monday 19 February 2001 Turkey's National Security Council met in Ankara. During the meeting President Ahmet Necdet Sezer accused Prime Minister Bülent Ecevit of being soft on corruption and pushed a copy of the constitution across the table at him. Ecevit walked out and told reporters: "This is a serious crisis." As banks scrambled for money, overnight interest rates shot past 7,000%, and on Thursday 22 February the government gave up and let the lira float.[^time]

How could one quarrel break a currency plan that the IMF had backed for more than a year? The quarrel only set off a run that the banks had made possible: they had borrowed overnight to buy government bonds, and that left the central bank with no room to defend the lira. By the autumn the lira had lost more than half its value, and the economy shrank by more than 5% in 2001. The clean-up that followed did work for a long time, and it brought inflation below 10% by 2004. I follow the crisis in the daily exchange rates and consumer prices of the Bank for International Settlements, the Istanbul share index and the yearly series of the Global Macro Database, from 1995 to 2025, and set it next to the lira's fall of 2018.

## The Lira Got Dearer Under the Peg

Turkish prices had risen by more than 30% in almost every year since 1980. Governments ran large deficits and paid high interest to borrow, and the banks were happy to lend to them. In December 1999 the government of Ecevit signed a three-year programme with the IMF, backed by a loan of about $4 billion. At its centre was a preannounced path for the lira: the central bank said in advance how far the lira would fall each month, so that people would expect less inflation and interest rates could come down.[^imf99] From July 2001 the lira was to move more freely within a widening band.

The plan only worked if prices slowed down as fast as the lira's path. They did not, so the lira kept getting more expensive in real terms, as it had done since the middle of the 1990s. A real exchange rate measures that: it compares the lira with the currencies of Turkey's trading partners after correcting for the difference in inflation. Imports became cheap, and the current account, the balance of what a country earns and spends abroad, swung into deficit:

{% capture code_peg %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2004-12-31")

real_rate = economics.get_real_effective_exchange_rate(countries=["Turkey"])
current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["Turkey"])
```
{% endcapture %}
{% include ft-chart.html id="tlc-peg" src="/assets/data/article-charts.json" label="Turkey's real effective exchange rate and current account balance as a share of GDP, 1995 to 2004" code=code_peg mcp="Using the Global Macro Database, what were the real effective exchange rate of Turkey and its current account balance as a share of GDP in each year from 1995 to 2004?" %}

**In 2000 the lira became about a tenth dearer in real terms, and the current account deficit grew to more than 3% of GDP.**

Mexico had run into the same trap before [the Tequila crisis of 1994](/articles/tequila-crisis-1994). A deficit of that size has to be paid for with money from abroad. As long as foreign lenders kept coming, the peg held, which made it only as safe as the willingness of foreign lenders, and of Turkey's own banks, to keep lending.

## The Banks Were Borrowing Overnight

Turkish banks had found an easy way to make money. They bought government bonds that paid high interest and paid for them with money borrowed for a single night. When interest rates fell in 2000, as the programme meant them to, that trade earned a lot. It also meant that the banks needed new funding every morning. In late November 2000 a mid-sized bank, Demirbank, could no longer meet its overnight obligations. It sold its bonds, other banks stopped lending to each other, and the Savings Deposit Insurance Fund took the bank over.[^leonard] The IMF answered in December with a further $7.5 billion, and the government guaranteed all bank deposits.[^imf00] The stock market had seen it coming:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["XU100.IS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2001-12-31")

closes = toolkit.get_historical_data()["Close"]
```
{% endcapture %}
{% include ft-chart.html id="tlc-shares" src="/assets/data/article-charts.json" label="Istanbul Stock Exchange National 100 Index, daily closes in lira, 2000 and 2001" code=code_shares mcp="What was the daily close of the Istanbul Stock Exchange National 100 index (XU100.IS) from January 2000 to December 2001, on which day was it highest and lowest, and what were its largest one-day falls?" %}

**From its high in January 2000 to early December, the Istanbul index lost almost two thirds of its value.**

The loan bought time, and in January 2001 shares and the lira were calm again. But the banks had not changed how they were funded, and the state banks had large overnight debts of their own. When Sezer and Ecevit fell out in February, the market read it as a sign that the government could not hold together to finish the programme. On 21 February the index fell by almost a fifth in a single day.

## The Lira Lost More Than Half Its Value

To defend the peg the central bank had to sell dollars and let interest rates go as high as the market pushed them. With overnight rates at several thousand per cent, the banks that lived on overnight money would have failed one after the other. On 22 February the government chose the banks over the currency and let the lira go:

{% capture code_lira %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2025-12-31")

lira = economics.get_exchange_rates(countries=["Turkey"], period="daily")
```
{% endcapture %}
{% include ft-chart.html id="tlc-lira" src="/assets/data/article-charts.json" label="Turkish lira per US dollar, in new lira, daily from 1999 to 2003 and monthly averages from 1999 to 2025" code=code_lira mcp="How many Turkish lira did one US dollar cost on each trading day from January 1999 to December 2003, on which day of 2001 was the lira weakest, and what was the average rate in December 2025?" %}

**By October 2001 a dollar cost almost two and a half times as many lira as on the eve of the float.**

On the eve of the float a dollar cost about 680,000 lira. The chart is in the new lira that Turkey introduced in January 2005, which dropped six zeros, so that rate shows as 0.68. For a company with dollar debts the fall meant that its debt more than doubled in lira. Prices of imported goods went up within weeks.

In the spring of 2002 the lira had won back part of its loss, but it weakened again that summer, and in March 2003, when the war in Iraq began, it was weaker than at any point in 2001. It never returned to its rate before the float. In December 2025 a dollar cost about 42.7 new lira on average, more than 60 times the rate on the eve of the float.

## Derviş Cleaned Up the Banks

In March 2001 Ecevit brought in Kemal Derviş, a Turkish economist from the World Bank, as minister for the economy, with broad powers over banking and market rules.[^dervis] His programme went after the banks. The state banks stopped funding themselves overnight and were given new capital. Next to that, failed private banks were closed or sold, and a new law in the spring of 2001 gave the central bank the independence to aim at stable prices. The IMF raised its support to about $19 billion.[^imf01] The cost of the clean-up landed on the state, and the economy went through a deep recession first:

{% capture code_gdp %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2010-12-31")

growth = economics.get_gross_domestic_product(inflation_adjusted=True, countries=["Turkey"], growth=True)
debt = economics.get_government_debt_to_gdp_ratio(countries=["Turkey"])
```
{% endcapture %}
{% include ft-chart.html id="tlc-gdp" src="/assets/data/article-charts.json" label="Real GDP growth of Turkey, 1990 to 2010, and government debt as a share of GDP, 1995 to 2010" code=code_gdp mcp="Using the Global Macro Database, what was the real GDP growth of Turkey in each year from 1990 to 2010, and what was its government debt as a share of GDP in each year from 1995 to 2010?" %}

**Turkey's economy shrank by more than 5% in 2001, and government debt rose from about half of GDP to three quarters in a single year.**

Part of the rise was the losses of the banks, which the state took over, and part came from the weaker lira and the smaller economy. Paying it down meant years of tight budgets, and the coalition did not survive them: in the election of November 2002 voters threw out every party of Ecevit's government. The new government kept the programme. From 2002 to 2007 the economy grew by about 7% a year on average, and by 2007 the debt was lower than before the crisis.

## Inflation Came Down Slowly

The lira's fall pushed prices up again before they came down. Inflation, the rise in consumer prices over a year, had fallen to about a third just before the float. Within a year it was above 70%, and it took until 2004 to bring it below 10%, for the first time since at least 1980. The central bank cut its rate as inflation fell:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries=["Turkey"], period="monthly")
policy_rate = economics.get_central_bank_policy_rate(countries=["Turkey"])
yearly_inflation = economics.get_inflation_rate(countries=["Turkey"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="tlc-inflation" src="/assets/data/article-charts.json" label="Inflation and the central bank policy rate in Turkey, monthly from 1999 to 2025, and yearly inflation from 1980 to 2025" code=code_inflation mcp="What was the inflation rate of Turkey, as the change in consumer prices on a year earlier, in each month from January 1999 to December 2025, what was its central bank policy rate over the same months, and what was yearly inflation from 1980 to 2025?" %}

**Inflation fell from more than 70% at the start of 2002 to below 10% in 2004.**

Once the banks no longer depended on the government's debt, the central bank could raise and cut its rate with only prices in mind, and from 2004 to 2017 yearly inflation stayed below 12%. From 2018 it rose again, and in 2021 the central bank cut rates while prices were rising fast, a story told in [the Great Inflation](/articles/great-inflation-1970s). In December 2025 inflation was about 31% and the policy rate 38%.

## Then and Now: The Lira Fell Again in 2018 Without a Banking Crisis

In August 2018 Turkey and the United States fell out over the detention of an American pastor, Andrew Brunson. On 10 August President Donald Trump doubled the tariffs on Turkish steel and aluminium and wrote that the lira was sliding "rapidly downward against our very strong Dollar".[^tariffs] The lira fell by about a fifth in two days. This time there was no peg to break, since the lira had floated since 2001. On 13 September the central bank raised its policy rate from 17.75% to 24%, and the lira steadied.[^tcmb] Counted from the December before each crisis, the two went like this:

{% capture code_2018 %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2020-12-31")

lira = economics.get_exchange_rates(countries=["Turkey"], period="daily")
growth = economics.get_gross_domestic_product(inflation_adjusted=True, countries=["Turkey"], growth=True)
# 1 in a year of banking crisis, 0 otherwise
crisis = economics.get_banking_crisis(countries=["Turkey"])
lira.index = lira.index.to_timestamp()
growth.index = growth.index.astype(str)

# the price of a dollar by months from the December before, month 0 = 100
monthly = lira["Turkey"].resample("ME").mean()
first = monthly.loc["2000-12":"2002-12"]
second = monthly.loc["2017-12":"2019-12"]
dollar = pd.DataFrame(
    {"2001": (first / first.iloc[0] * 100).values, "2018": (second / second.iloc[0] * 100).values},
    index=range(25),
)

# real GDP growth in the year before, the crisis year and the two years after
output = pd.DataFrame(
    {"2001": growth.loc["2000":"2003", "Turkey"].values, "2018": growth.loc["2017":"2020", "Turkey"].values},
    index=["Year before", "Crisis year", "Year after", "Two years after"],
)
```
{% endcapture %}
{% include ft-chart.html id="tlc-2018" src="/assets/data/article-charts.json" label="Price of a US dollar in lira by months from December 2000 and December 2017, month 0 = 100, and real GDP growth around the crises of 2001 and 2018" code=code_2018 mcp="What was the monthly average number of Turkish lira per US dollar from December 2000 to December 2002 and from December 2017 to December 2019, with the first month set to 100, what was the real GDP growth of Turkey in each year from 2000 to 2003 and from 2017 to 2020, and in which of those years did Turkey have a banking crisis?" %}

**In 2018 the lira fell less far than in 2001, and the economy kept growing that year.**

In 2001 the currency, the government's debt and the banks fell together, because each depended on the others. The Global Macro Database counts 2001 as a year of banking crisis in Turkey, and 2018 not. My reading is that the banks made the difference: the damage stayed mostly with the companies that had borrowed in dollars, and growth slowed to about 1% in 2019. The figures I would watch for the next one are the gap between inflation in Turkey and in its trading partners, the current account, and how much of the banks' and companies' debt is short and in dollars.

[^time]: [Maryann Bird, "A Clash, Then A Crash", TIME, 6 March 2001](https://time.com/archive/6670224/a-clash-then-a-crash/){:target="_blank"}
[^imf99]: [IMF, "IMF Approves US$4 Billion Stand-By Credit for Turkey", Press Release 99/66, 22 December 1999](https://www.imf.org/external/np/sec/pr/1999/pr9966.htm){:target="_blank"}
[^leonard]: [Natalie Leonard, "Turkey Saving Deposit Insurance Fund Bank Recapitalization (2000–2001)", Journal of Financial Crises 3(3), 2021](https://elischolar.library.yale.edu/journal-of-financial-crises/vol3/iss3/31/){:target="_blank"}
[^imf00]: [IMF, "IMF Approves Third and Fourth Turkey Reviews and US$7.5 Billion Supplemental Reserve Facility Credit", Press Release 00/80, 21 December 2000](https://www.imf.org/external/np/sec/pr/2000/pr0080.htm){:target="_blank"}
[^dervis]: [RFE/RL, "Turkey: Outgoing Dervis Expected To Join The Political Fray", August 2002](https://www.rferl.org/a/1100507.html){:target="_blank"}
[^imf01]: [IMF, "IMF Approves Augmentation of Turkey's Stand-By Credit to US$19 Billion", Press Release 01/23, 15 May 2001](https://www.imf.org/external/np/sec/pr/2001/pr0123.htm){:target="_blank"}
[^tariffs]: [RFE/RL, "Trump Doubles Tariffs On Turkish Steel, Aluminum In Pastor Row", 10 August 2018](https://www.rferl.org/a/trump-sets-doubling-of-tariffs-on-turkish-steel-aluminum-in-row-over-pastor/29426518.html){:target="_blank"}
[^tcmb]: [Central Bank of the Republic of Turkey, "Press Release on Interest Rates (2018-38)", 13 September 2018](https://www.tcmb.gov.tr/wps/wcm/connect/EN/TCMB+EN/Main+Menu/Announcements/Press+Releases/2018/ANO2018-38){:target="_blank"}

### Data and method

**Source:** the Bank for International Settlements for the daily lira per US dollar, 1999 to 2025, the monthly consumer prices of Turkey, 1999 to 2025, and the central bank policy rate, 2002 to 2025; daily closes of the Istanbul Stock Exchange National 100 Index via FinancialModelingPrep, 2000 and 2001; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the real effective exchange rate, the current account, government debt, yearly inflation, real GDP and its banking crisis indicator, 1980 to 2025. The events come from the sources listed above.

**How the series is built:** the exchange rate is the market rate on each trading day, in the new lira of 2005, so every rate before 2005 is divided by a million. Inflation is the change in consumer prices against the same month a year earlier, or the average rise over a calendar year in the yearly tab. The BIS policy rate for Turkey starts in February 2002, so the overnight rates of February 2001 are not in the data. The share index is in lira without dividends. Real GDP growth is the yearly change in output at constant prices.

**What I did to it:** I took monthly averages of the daily exchange rates for the longer lira tab and put it on a log scale, because the lira lost more than 99% of its value against the dollar over the period. For the comparison with 2018 I counted months from the December before each crisis, December 2000 and December 2017, set the monthly average price of a dollar in that month to 100 and followed it for 24 months.

**Limits:** the banking crisis indicator only says whether a year counts as a banking crisis, not how deep it was. Yearly figures hide how fast the 2001 recession came and went, and the real exchange rate depends on which trading partners and prices it uses. Two crises are too few to say which policy made the difference in 2018, and the world economy was very different in the two years.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Fatih Özatay and Güven Sak, "[Banking Sector Fragility and Turkey's 2000-01 Financial Crisis](https://ideas.repec.org/p/tcb/wpaper/0308.html){:target="_blank"}" (Central Bank of the Republic of Turkey Working Paper 0308, 2003), on how the banks made the peg fragile. The Yale Program on Financial Stability's [collection on the Turkey crisis of 2000 and 2001](https://elischolar.library.yale.edu/ypfs-turkey-crisis){:target="_blank"}, with the official documents of the time.

{% include ft-charts-script.html %}
