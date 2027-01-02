---
title: "Pakistan's 2023 Crisis: How Close It Came to Default"
seo_title: "Pakistan's 2023 Economic Crisis: Rupee, Reserves and Inflation"
date: 2039-06-14 15:00:00 +0200
last_modified_at: 2039-06-14
permalink: /articles/pakistan-crisis-2023
excerpt: "In February 2023 Pakistan's central bank had less than $3 billion left. Before the crisis was over, prices had risen 38% in a year, a record, and the rupee had lost 43% of its value against the dollar."
description: "Pakistan's 2023 economic crisis in data: reserves below $3 billion, a rupee that lost 43% of its value, record inflation of 38% and the IMF loan of July 2023."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A country of 240 million people came within weeks of running out of dollars. How it got there, how close it came and what it cost the people who lived through it."
cover:
  image: /assets/images/articles/pakistan-crisis-2023/cover.jpg
  alt: "A false-colour satellite image of southern Pakistan in late August 2022, with the flooded Indus valley in dark blue spreading over a wide area of green fields between brown desert and mountains."
  credit: "Deadly flooding in Pakistan, MODIS satellite image of 27 August 2022, MODIS Land Rapid Response Team, NASA GSFC, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Deadly_Flooding_in_Pakistan_(MODIS_2022-08-30).jpg"
  position: "50% 40%"
  creator: "MODIS Land Rapid Response Team, NASA GSFC"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In January 2023 thousands of shipping containers stood at the port of Karachi, full of food, medicine and raw materials that nobody could collect. Banks had stopped opening letters of credit, the guarantees an importer needs to pay a foreign supplier, because there were hardly any dollars left to pay with.[^port] A few weeks later, in the first week of February, the State Bank of Pakistan held $2.9 billion of foreign currency, enough for only a few weeks of imports.[^sbp]

How did a country of 240 million people get that close to running out of money to pay for what it buys abroad? Pakistan had spent its reserves on a large import bill, on defending its currency and on paying its debts, and in 2022 huge floods came on top of it. It pulled back only after it let the rupee fall, which pushed inflation to a record. I follow the episode with Pakistan's reserves from 2012 to 2025, the daily price of a dollar in rupees and monthly inflation from 2019 to 2025, and compare it with Bangladesh, which ran into the same shortage of dollars a little later.

## Reserves Ran Out Before the Rupee Was Let Go

Pakistan came out of the pandemic with a spending boom. Imports of oil, gas, food and machinery rose quickly in 2021, and after Russia invaded Ukraine in February 2022 the price of the fuel Pakistan imports jumped. Days later the government of Imran Khan cut fuel prices at the pump and froze them, which meant the state paid the difference. Khan lost a vote of no confidence in April 2022. The new government raised fuel prices by about a fifth at the end of May to get its IMF loan going again.[^fuel]

Then, in the summer of 2022, the monsoon flooded large parts of the country, most of all in Sindh, the province in the cover image. The floods killed more than 1,700 people and did damage and losses of about $30 billion.[^floods] The harvest of rice and cotton was lost in large parts of the country, which meant more food to import and less cotton to export. All that time the central bank was paying out dollars:

{% capture code_reserves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2012-01-01", end_date="2025-12-31")

# total reserves including gold at the end of each year, from millions to billions of dollars
reserves = economics.get_foreign_exchange_reserves(countries="Pakistan") / 1_000

# the same reserves in months of imports
months_of_imports = economics.get_reserves_import_cover(countries="Pakistan")
```
{% endcapture %}
{% include ft-chart.html id="pk23-reserves" src="/assets/data/article-charts.json" label="Foreign exchange reserves of Pakistan at the end of each year in billions of US dollars and in months of imports, 2012 to 2025" code=code_reserves mcp="What were the total reserves including gold of Pakistan at the end of each year from 2012 to 2025 according to the World Bank, in US dollars and in months of imports?" %}

**In 2022 Pakistan's reserves fell by more than half, to about six weeks of imports.**

Reserves in months of imports are the usual way to measure a country's buffer: how long it could keep paying for what it buys abroad if no new dollars came in. Three months is the rule of thumb that the IMF and most central banks use. Pakistan ended 2022 at less than half of that, lower than in any year since 2012, and the total still included the central bank's gold, which can't easily be spent on a shipment of wheat. What was left in dollars kept falling into the new year.

## The Rupee Lost a Seventh of Its Value in Three Days

Part of the reason the reserves ran down was that the government tried to keep the rupee from falling. Ishaq Dar, who became finance minister again in September 2022, said the rupee was worth more than the market thought. The official rate stayed around 220 to 230 rupees per dollar for months, while on the street dollars cost far more, if they could be found at all. People who sent money home from the Gulf or from Britain moved it through informal channels instead of the banks, which meant even fewer dollars reached the central bank.

The IMF made a market rate a condition for paying out the rest of its loan. On 25 January 2023 the exchange companies dropped the cap they had kept on the rate, and the next day the rupee had its largest fall in a single day in more than two decades:[^rupee]

{% capture code_rupee %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["USDPKR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="FinancialModelingPrep")

# the price of one US dollar in Pakistani rupees at the close of each day
dollar = toolkit.get_historical_data()["Close"].squeeze()
```
{% endcapture %}
{% include ft-chart.html id="pk23-rupee" src="/assets/data/article-charts.json" label="Price of one US dollar in Pakistani rupees, daily close, January 2021 to December 2023 and January 2021 to December 2025" code=code_rupee mcp="What was the daily closing price of USDPKR, the US dollar in Pakistani rupees, from January 2021 to December 2025, and what was it on 25 and 30 January 2023?" %}

**From the end of 2021 to September 2023 the rupee lost 43% of its value against the dollar.**

Letting the rupee go did not end the crisis at once. The IMF wanted a budget it could believe in as well, and the talks ran until the last days of the old programme, which ended in June 2023. On 12 July 2023 the IMF approved a new nine-month loan of about $3 billion and paid out $1.2 billion straight away.[^imf] The rupee still had one more fall to go. It reached its weakest point in early September 2023, when the government and the army began a crackdown on the black market in dollars, which brought much of that trade back to the banks.

In the six weeks after that it won back about a tenth of its value, and then it hardly moved. Through 2024 and 2025 a dollar cost between about 276 and 285 rupees, and on 31 December 2025 it cost 279.85. A rupee was worth about 37% less in dollars than at the end of 2021, a little less than it had lost at its worst point.

## Prices Rose by Almost Two Fifths in a Year

Pakistan imports most of its oil and gas and much of its cooking oil, and a cheaper rupee makes all of it dearer. Inflation, the change in consumer prices on the same month a year earlier, had already jumped in June 2022 after the fuel price rises. After the cap was lifted it climbed to a record:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

# the change in consumer prices on the same month a year earlier
inflation = economics.get_inflation_rate(countries="Pakistan", period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="pk23-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Pakistan, monthly, 2021 to 2023 and 2019 to 2025" code=code_inflation mcp="What was the monthly inflation rate of Pakistan, the change in consumer prices on a year earlier, from January 2019 to December 2025?" %}

**In May 2023 prices in Pakistan were 38% higher than a year before, the highest rate on record.**

The statistics office called it a record for the second month in a row.[^cpi] For a family whose pay didn't keep up, that meant buying less flour and cooking oil and paying far more for electricity and petrol. Next to that, the central bank raised its policy rate to 22% in June 2023 and kept it there for a year.

Then inflation fell almost as fast as it had risen. In April 2025 it was 0.3%, partly because prices were compared with the very high level of a year earlier, and in December 2025 it was 5.6%. The reserves came back too: $26.5 billion at the end of 2025, almost four months of imports, although part of that rise is the higher price of the gold they include. Whether the IMF loan, the stable rupee or the high interest rate did the most to bring prices down, the data can't separate.

## Then and Now: Bangladesh Let Its Taka Go Slowly

Bangladesh ran into the same shortage of dollars. It also paid more for fuel and food after the invasion of Ukraine, its reserves fell fast, and in January 2023 it agreed an IMF loan of $4.7 billion. It took the other road with its currency, though. Where Pakistan held the rupee and then let it fall in a few days, Bangladesh Bank let the taka fall in steps, with the rate held for months in between: it moved to a crawling peg in May 2024, a rate that is allowed to move a little at a time, and only in May 2025 allowed the market a larger role.[^bd] Its prices took a different path:

{% capture code_then %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

# the change in consumer prices on the same month a year earlier
inflation = economics.get_inflation_rate(countries=["Pakistan", "Bangladesh"], period="monthly")

# total reserves including gold in months of imports
months_of_imports = economics.get_reserves_import_cover(countries=["Pakistan", "Bangladesh"])
```
{% endcapture %}
{% include ft-chart.html id="pk23-then" src="/assets/data/article-charts.json" label="Consumer price inflation in Pakistan and Bangladesh, monthly, 2021 to 2025, and their reserves in months of imports, 2015 to 2025" code=code_then mcp="What was the monthly inflation rate of Pakistan and Bangladesh from January 2021 to December 2025, and what were their total reserves including gold in months of imports at the end of each year from 2015 to 2025?" %}

**From 2021 to 2025 Bangladesh's inflation never went above 12%, but from August 2022 it stayed at 8% or more for more than three years.**

Pakistan's prices rose far faster and then came down far faster, and from the summer of 2024 its inflation was below Bangladesh's. Meanwhile Bangladesh's reserves fell for three years in a row, from more than six months of imports at the end of 2021 to about three at the end of 2024. In August 2024 student protests forced Sheikh Hasina from office, and the interim government that followed kept the slow course until the IMF pressed for more. In December 2025 inflation was 8.5% in Bangladesh and 5.6% in Pakistan. That the slow adjustment kept prices high for longer is my reading; the data shows the timing, not the cause.

For a country that imports its fuel and borrows in dollars, the numbers to watch are its reserves in months of imports, the gap between the official exchange rate and the street rate, and the date on which its IMF programme ends. In 2022 all three pointed the wrong way for Pakistan at the same time. The rupee was held for months while the reserves paid for it, so when it was finally let go there were hardly any dollars left to soften the fall.

[^port]: [AFP via Geo News, "Pakistan's economy grinding to a halt as dollars dry up" (15 January 2023)](https://www.geo.tv/latest/465148-pakistans-economy-grinding-to-a-halt-as-dollars-dry-up){:target="_blank"}
[^sbp]: [Reuters via Kitco, "Pakistan reserves decrease $170 mln to $2,916.7 mln week ending Feb 3" (9 February 2023)](https://www.kitco.com/news/off-the-wire/2023-02-09/table-pakistan-reserves-decrease-170-mln-29167-mln-week-ending-feb-3){:target="_blank"}
[^fuel]: [Dawn, "Govt raises prices of petroleum products by Rs30 per litre" (26 May 2022)](https://www.dawn.com/news/1691605){:target="_blank"}
[^floods]: [World Bank, "Pakistan: Flood Damages and Economic Losses Over USD 30 billion and Reconstruction Needs Over USD 16 billion", press release on the Post-Disaster Needs Assessment (28 October 2022)](https://www.worldbank.org/en/news/press-release/2022/10/28/pakistan-flood-damages-and-economic-losses-over-usd-30-billion-and-reconstruction-needs-over-usd-16-billion-new-assessme){:target="_blank"}
[^rupee]: [Reuters via Investing.com, "Pakistani rupee plummets as markets adjust to removal of unofficial controls" (26 January 2023)](https://www.investing.com/news/economy/pakistani-rupee-records-sharp-drop-in-early-trading-vs-dollar-trade-data-2988379){:target="_blank"}
[^imf]: [International Monetary Fund, "IMF Executive Board Approves US$3 billion Stand-By Arrangement for Pakistan", press release 23/261 (12 July 2023)](https://www.imf.org/en/news/articles/2023/07/12/pr23261-pakistan-imf-exec-board-approves-us3bil-sba){:target="_blank"}
[^cpi]: [Dawn, "Annual inflation in May reaches record level of 37.97pc" (1 June 2023)](https://www.dawn.com/news/1757288){:target="_blank"}
[^bd]: [The Daily Star, "BB eases currency controls in IMF reform push" (14 May 2025)](https://www.thedailystar.net/business/news/bb-eases-currency-controls-imf-reform-push-3894811){:target="_blank"}


### Data and method

**Source:** the daily closing price of a US dollar in Pakistani rupees (USDPKR) comes from FinancialModelingPrep, January 2021 to December 2025. Reserves are the World Bank's total reserves including gold, in US dollars (FI.RES.TOTL.CD) and in months of imports (FI.RES.TOTL.MO), at the end of each year from 2012 to 2025 for Pakistan and from 2015 to 2025 for Bangladesh. Monthly inflation is the change in consumer prices on the same month a year earlier, as published by the statistics offices of Pakistan and Bangladesh and collected by the International Monetary Fund, 2019 to 2025.

**How the series is built:** the exchange rate is a market close and can differ a little from the State Bank of Pakistan's own reference rate on busy days. The World Bank's reserves are those of the central bank, including gold, and are larger than the weekly figure the State Bank publishes for its liquid foreign currency reserves, which leaves the gold out.

**What I did to it:** reserves are divided by 1,000 to show billions. The fall of the rupee is measured as the loss in the value of one rupee in dollars, from the last close of 2021 to the highest price of a dollar, on 6 September 2023. Nothing is rebased or adjusted for inflation.

**Limits:** yearly reserves hide the swings within a year, such as the low of early February 2023. The rupee on the street traded well above the official rate in late 2022, and that gap is not in the data. The events, the terms of the IMF loans and the exchange rate rules of Bangladesh come from the sources in the notes. Bangladesh's exchange rate is left out of the comparison because the market closes for the taka hardly change in early 2022, which looks like a rate that was not updated. What brought inflation down in Pakistan, and why it stayed higher in Bangladesh, is my reading; the data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the exchange rate from FinancialModelingPrep and the reserves and inflation from the World Bank and the IMF ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** International Monetary Fund, "[Pakistan: Request for a Stand-by Arrangement](https://www.imf.org/en/publications/cr/issues/2023/07/17/pakistan-request-for-a-stand-by-arrangement-press-release-staff-report-staff-statement-and-536494){:target="_blank"}" (Country Report 23/260, July 2023), on the policy slips before the loan and why the IMF asked for a market exchange rate. Government of Pakistan, Asian Development Bank, European Union, UNDP and World Bank, "[Pakistan Floods 2022: Post-Disaster Needs Assessment, Supplemental Report](https://documents1.worldbank.org/curated/en/099910001032330716/pdf/P17999109c267907f0aaa70f55da13e2371.pdf){:target="_blank"}" (December 2022), on the damage by sector and province.

{% include ft-charts-script.html %}
