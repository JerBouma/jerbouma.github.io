---
title: "Sri Lanka's 2022 Default: How It Ran Out of Dollars"
seo_title: "Sri Lanka Economic Crisis 2022: Why the Country Defaulted"
date: 2036-01-01 15:00:00 +0100
last_modified_at: 2036-01-01
permalink: /articles/sri-lanka-default-2022
excerpt: "Tax cuts, the pandemic and a ban on chemical fertiliser left Sri Lanka without dollars, and in April 2022 it stopped paying its foreign debt. Prices rose by about 70% in a year, but within fifteen months inflation was back below 5%."
description: "Sri Lanka's economic crisis of 2022: how tax cuts, lost tourism and a fertiliser ban drained its reserves, why the rupee fell and how inflation came down so fast."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the spring of 2022 Sri Lankans queued for days for petrol and cooking gas, with power cuts of half a day. The country had run out of the dollars it needed to buy them, and its government stopped paying its foreign creditors for the first time."
cover:
  image: /assets/images/articles/sri-lanka-default-2022/cover.jpg
  alt: "A long row of blue gas cylinders lines the pavement of a street in Colombo, each one keeping a place in the queue, with people waiting behind them in the heat."
  credit: "People wait to refill cooking gas cylinders in Dehiwala, Colombo, 23 May 2022, photo by AntanO, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Sri_Lankan_economic_crisis_2022.jpg"
  position: "50% 50%"
  creator: "AntanO"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On 12 April 2022 Sri Lanka's Ministry of Finance announced that it would stop paying most of its foreign debt, about $50 billion owed to bondholders, banks and other governments. The ministry called it a last resort. A few weeks later the finance minister told parliament that the country had less than $50 million left in foreign currency it could actually use.[^suspend] Outside parliament, people had been queueing for petrol, diesel and cooking gas for weeks, and the power went off for up to thirteen hours a day because there was no fuel for the power stations.

How does a country of 22 million people that had always paid its debts run out of dollars? Sri Lanka spent more abroad than it earned for years and filled the gap with borrowing. When tax cuts and the pandemic shut it out of the bond market, it paid its debts from its reserves until there was almost nothing left. The rupee then lost almost half of its value in two months, and prices rose by about 70% in a year. I follow the crisis in the World Bank's reserves, the daily exchange rate and monthly consumer prices from the Bank for International Settlements and the yearly output series of the Global Macro Database, from 2015 to 2025, and set it next to Ghana, which stopped paying its foreign debt eight months later.

## Tax Cuts and the Pandemic Drained the Reserves

Gotabaya Rajapaksa won the presidential election of November 2019 on a promise of lower taxes. Within weeks his government cut value added tax from 15% to 8% and dropped several other taxes, and the rating agencies warned that the state would collect far less.[^taxcuts] Then came the pandemic. Tourism, one of Sri Lanka's largest earners of dollars, stopped almost completely in 2020, and in 2021 the money sent home by Sri Lankans working abroad fell as well. In 2020 the rating agencies cut Sri Lanka's rating, and it could no longer borrow by selling bonds abroad.

The government still had bonds and loans to repay, and it paid them from what the central bank held. To save dollars it banned many imports, and in April 2021 it banned chemical fertiliser and told farmers to grow organically. The rice harvest that followed was far smaller, the tea crop suffered too, and the ban was lifted again in November.[^fertiliser] Each of these steps saved some dollars for a while and cost more later. By the end of 2021 the reserves were less than half of what they had been two years earlier:

{% capture code_reserves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2024-12-31")

reserves = economics.get_foreign_exchange_reserves(countries=["Sri Lanka"])
import_cover = economics.get_reserves_import_cover(countries=["Sri Lanka"])
```
{% endcapture %}
{% include ft-chart.html id="sld-reserves" src="/assets/data/article-charts.json" label="Total foreign reserves of Sri Lanka in billions of US dollars and in months of imports, yearly from 2015 to 2024" code=code_reserves mcp="What were the total foreign exchange reserves of Sri Lanka in each year from 2015 to 2024, in US dollars and in months of imports, and in which year were they lowest?" %}

**From the end of 2019 to the end of 2022 Sri Lanka's reserves fell from about $7.6 billion to $1.9 billion, enough to pay for about a month of imports.**

Even that last figure flatters the position. Most of what was left was gold and a currency swap with China's central bank that could not be used to pay debts in dollars. A country that imports its fuel, its medicine and much of its food needs dollars for all of them, so when the reserves ran out the shortages followed at once. Ships with fuel waited off Colombo until the government found the dollars to pay for their cargo.

## The Rupee Was Let Go and Lost Almost Half Its Value

For most of 2021 the central bank held the rupee at about 200 to the dollar, while in the street a dollar cost far more. On 7 March 2022 it gave up. It said it would let the market set the rate, and that it expected a dollar to cost no more than 230 rupees.[^float] Within two months a dollar cost about 360:

{% capture code_rupee %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2021-01-01", end_date="2025-12-31")

rupee = economics.get_exchange_rates(countries=["Sri Lanka"], period="daily")
```
{% endcapture %}
{% include ft-chart.html id="sld-rupee" src="/assets/data/article-charts.json" label="Sri Lankan rupees per US dollar, daily from 2021 to 2025" code=code_rupee mcp="How many Sri Lankan rupees did one US dollar cost on each trading day from January 2021 to December 2025, and what were the rates before and after 7 March 2022?" %}

**In the two months after it was let go, the rupee lost about 45% of its value against the dollar.**

The fall made everything that came from abroad far more expensive, and a month later the government stopped paying its foreign debt. A few days before that, the central bank had raised its interest rates by seven percentage points in one step, the largest increase it had ever made, to stop the rupee and prices from rising further. The protests that had started over the power cuts turned against the Rajapaksa family, which held the presidency and the post of prime minister and had run the finance ministry. In July protesters took over the president's house in Colombo, and Gotabaya Rajapaksa fled the country and resigned.

The rupee stopped falling in May 2022 and stayed at about 360 until early 2023. When the IMF loan came it recovered part of the way. At the end of December 2025 a dollar cost about 309 rupees, so the rupee was still worth about a third less than before the crisis.

## Prices Rose by About 70% in a Year

The fertiliser ban had already pushed food prices up in late 2021, and the fall of the rupee did the rest. Inflation is the change in consumer prices against the same month a year earlier. It went from about 6% in mid-2021 to more than 70% in the autumn of 2022:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries=["Sri Lanka"], period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="sld-inflation" src="/assets/data/article-charts.json" label="Inflation in Sri Lanka, change in consumer prices against a year earlier, monthly from 2019 to 2025" code=code_inflation mcp="What was the monthly inflation rate of Sri Lanka, against the same month a year earlier, from January 2019 to December 2025, and in which month was it highest?" %}

**In September 2022 prices in Sri Lanka were about 70% higher than a year before.**

For a family that spent most of its income on food and fuel, wages bought far less within months, and many people skipped meals. Inflation then came down almost as fast as it had gone up. The new government of Ranil Wickremesinghe raised income tax and value added tax again, cut fuel and electricity subsidies, and the central bank kept its rates high. Once the rupee stopped falling, the price rises of 2022 dropped out of the comparison with a year earlier, and by July 2023 inflation was below 5%. In December 2025 it was 2.1%.

## The Economy Shrank by a Tenth and Grew Back

The shortages cut output as well. Factories stopped for lack of fuel and imported parts, and people stopped buying what they could do without. In March 2023, after China and India had promised to restructure their loans, the IMF approved a loan of about $3 billion over four years:[^imf]

{% capture code_gdp %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(inflation_adjusted=True, countries=["Sri Lanka"])
gdp.index = gdp.index.astype(str)

# real GDP with 2021, the last year before the default, at 100
output = gdp / gdp.loc["2021"] * 100
```
{% endcapture %}
{% include ft-chart.html id="sld-gdp" src="/assets/data/article-charts.json" label="Real GDP of Sri Lanka, yearly from 2015 to 2025, 2021 = 100" code=code_gdp mcp="What was the inflation-adjusted gross domestic product of Sri Lanka in each year from 2015 to 2025, with 2021 set to 100, and in which year was it lowest?" %}

**By 2023 Sri Lanka's real output was about 9% below its level of 2021, and in 2025 it was back where it had been.**

The recovery started in 2024, the year in which the deal with the bondholders was settled. In December 2024 almost all of them swapped their old bonds for new ones worth less and paying later, which ended the default on the bonds. Getting back to the level of 2021 still meant four years of lost growth. Output in 2025 was about the same as in 2018, and a population that had grown since then shared it.

## Then and Now: Ghana Took Far Longer to Bring Prices Down

Ghana ran into the same wall a few months later. It had borrowed heavily in dollars, and the pandemic and the rise in world interest rates of 2022 closed the bond market to it, while the cedi fell sharply against the dollar. On 19 December 2022 the government suspended payments on most of its foreign debt, and in May 2023 the IMF approved a loan of about $3 billion, the same size as Sri Lanka's.[^ghana] Counted from the month each government stopped paying:

{% capture code_ghana %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2021-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries=["Sri Lanka", "Ghana"], period="monthly")
gdp = economics.get_gross_domestic_product(inflation_adjusted=True, countries=["Sri Lanka", "Ghana"])
inflation.index = inflation.index.astype(str)
gdp.index = gdp.index.astype(str)

# months from the payment stop: Sri Lanka from April 2022, Ghana from December 2022
prices = pd.DataFrame(
    {"Sri Lanka": inflation.loc["2022-04":"2024-04", "Sri Lanka"].values, "Ghana": inflation.loc["2022-12":"2024-12", "Ghana"].values},
    index=range(25),
)

# real GDP from the year before the payment stop, year 0 = 100
sri_lanka = gdp.loc["2021":"2024", "Sri Lanka"] / gdp.loc["2021", "Sri Lanka"] * 100
ghana = gdp.loc["2022":"2025", "Ghana"] / gdp.loc["2022", "Ghana"] * 100
output = pd.DataFrame({"Sri Lanka": sri_lanka.values, "Ghana": ghana.values}, index=range(4))
```
{% endcapture %}
{% include ft-chart.html id="sld-ghana" src="/assets/data/article-charts.json" label="Inflation in Sri Lanka from April 2022 and Ghana from December 2022 by months from the payment stop, and their real GDP by years" code=code_ghana mcp="What was the monthly inflation rate, against a year earlier, of Sri Lanka from April 2022 to April 2024 and of Ghana from December 2022 to December 2024, and what was the inflation-adjusted GDP of Sri Lanka from 2021 to 2024 and of Ghana from 2022 to 2025, with the first year set to 100?" %}

**Fifteen months after it stopped paying, Sri Lanka's inflation was below 5%, while Ghana's was still above 20% two years after its own payment stop.**

Ghana's prices did come down in the end, to about 5% in December 2025, three years after the default. Its output tells a different story, as it never shrank and grew by about a sixth over those three years. Sri Lanka's economy fell further, but its prices settled far sooner. The data shows the difference in timing, but it can't say why. My reading is that Sri Lanka's central bank raised rates further and stopped lending to the government sooner, and that the tax rises came in the first year of the programme, which made the rupee stable again.

For a professional, the signs in Sri Lanka were visible two years before the default. Reserves that pay for fewer than three months of imports are a warning in any country that imports its fuel, and more so when a tax cut makes the deficit larger while the bond market is closed. Next to that, a large gap between the official exchange rate and the one in the street shows that the central bank is running out of time. The figures I would watch are the reserves in months of imports, that gap, and how much of the foreign debt falls due in the next year.

[^suspend]: [NPR, "Sri Lanka is suspending payments on its foreign debt as its economic crisis worsens", 12 April 2022](https://www.npr.org/2022/04/12/1092267082/sri-lanka-is-suspending-payments-on-its-foreign-debt-as-its-economic-crisis-wors){:target="_blank"}, and [Newsfirst, "Foreign reserves below USD 50 Mn; Finance Minister tells Parliament", 4 May 2022](https://newsfirst.lk/2022/05/04/we-have-bitten-off-more-than-what-we-can-chew-foreign-reserves-below-usd-50-mn-finance-minister-tells-parliament){:target="_blank"}
[^taxcuts]: [Associated Press, "Sri Lanka's new government announces tax cuts", 28 November 2019](https://www.washingtontimes.com/news/2019/nov/28/sri-lankas-new-government-announces-tax-cuts/){:target="_blank"}
[^fertiliser]: [Al Jazeera, "Sri Lanka reverses organic farming drive as tea suffers", 20 October 2021](https://www.aljazeera.com/news/2021/10/20/sri-lanka-organic-farming-tea-export-suffers){:target="_blank"}
[^float]: [Central Bank of Sri Lanka, "Policy Package to Support Greater Macroeconomic Stability: Allowing Flexibility in the Exchange Rate", 7 March 2022](https://www.cbsl.gov.lk/en/node/12054){:target="_blank"}
[^imf]: [IMF, "IMF Executive Board Approves US$3 Billion Under the New Extended Fund Facility (EFF) Arrangement for Sri Lanka", press release 23/79, 20 March 2023](https://www.imf.org/en/news/articles/2023/03/20/pr2379-imf-executive-board-approves-under-the-new-eff-arrangement-for-sri-lanka){:target="_blank"}
[^ghana]: [Al Jazeera, "Ghana suspends payment of most external debts", 20 December 2022](https://www.aljazeera.com/news/2022/12/20/ghana-suspends-payment-of-most-external-debts){:target="_blank"}

### Data and method

**Source:** the World Bank's World Development Indicators for Sri Lanka's total reserves and reserves in months of imports, 2015 to 2024; the Bank for International Settlements for the daily rupee per US dollar, 2021 to 2025, and the monthly consumer prices of Sri Lanka and Ghana, 2019 to 2025; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for real GDP of both countries, 2015 to 2025. The events come from the sources listed above and from the central bank's statement of 8 April 2022 on its rate rise.

**How the series is built:** reserves are the central bank's foreign currency, gold, special drawing rights and IMF position at the end of each year, in US dollars. The exchange rate is the market rate on each trading day. Inflation is the change in consumer prices against the same month a year earlier. Real GDP is total output at constant prices, not output per person.

**What I did to it:** I set real GDP to 100 in 2021, the last year before the default. For the comparison with Ghana I counted months from the month each government stopped paying, April 2022 for Sri Lanka and December 2022 for Ghana, and kept 24 months of each, and years of output from the year before. I left out of the longer inflation tab the twelve months from September 2024 to August 2025, in which the BIS series falls far below the rates Sri Lanka published.

**Limits:** total reserves overstate what the central bank could use in 2022, because they include gold and the swap with China. The reserves end in 2024. The Global Macro Database's crisis list has no Sri Lankan default before 2022, which agrees with the sources, but it doesn't reach 2022 itself, so I don't use it here. Ghana and Sri Lanka differ in far more than how they ran their programmes, and two countries can't show which policy made the difference.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** IMF, [Sri Lanka: Request for an Extended Arrangement under the Extended Fund Facility](https://www.imf.org/en/publications/cr/issues/2023/03/20/sri-lanka-request-for-an-extended-arrangement-under-the-extended-fund-facility-press-531191){:target="_blank"} (Country Report 23/116, 2023), on how the crisis built up and what the programme asked for. Karsten Müller, Chenzi Xu, Mohamed Lehbib and Ziliang Chen, "[The Global Macro Database: A New International Macroeconomic Dataset](https://doi.org/10.3386/w33714){:target="_blank"}" (NBER Working Paper 33714, 2025), on how the yearly series used here are put together.

{% include ft-charts-script.html %}
