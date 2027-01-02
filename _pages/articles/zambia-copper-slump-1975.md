---
title: "Zambia's 1975 Copper Slump: Almost Forty Years to Recover"
seo_title: "Zambia and the Copper Price Collapse of the 1970s"
date: 2037-01-27 15:00:00 +0100
last_modified_at: 2037-01-27
permalink: /articles/zambia-copper-slump-1975
excerpt: "Between April 1974 and the end of 1975 the real price of copper fell by two thirds. Zambia, which earned most of its exports from the metal, did not see its output per person back at the 1974 level until 2013."
description: "Zambia and the 1975 copper slump: the real copper price fell by two thirds in 20 months, exports fell by two fifths and output per person took until 2013 to recover."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Ten years after independence, Zambia had nationalised its copper mines and planned its future around them. Then the price of the one thing it sold to the world fell faster than anyone had expected."
cover:
  image: /assets/images/articles/zambia-copper-slump-1975/cover.jpg
  alt: "Black and white photo of Kenneth Kaunda in a safari suit talking to Jan Pronk, the young Dutch minister for development cooperation, under a large oil painting in a panelled room."
  credit: "President Kaunda of Zambia with minister Pronk, 14 June 1977, photo by Koen Suyk (Anefo), Nationaal Archief, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:President_Kaunda_van_Zambia_bij_minister_Pronk,_Bestanddeelnr_929-2289.jpg"
  position: "50% 25%"
  creator: "Koen Suyk (Anefo)"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the spring of 1974 a tonne of copper cost more than it ever had. For Zambia that was very good news. The country had become independent from Britain ten years earlier, and its president, Kenneth Kaunda, had taken a majority stake in the copper mines of the Copperbelt for the state from the start of 1970. Copper paid for the schools, the roads and the new state companies, and almost everything Zambia sold abroad came out of those mines. A year and a half later the price had fallen by two thirds.

What does it do to a country when the price of the one thing it sells collapses, and how long does it take to recover? For Zambia the answer was a generation. The mines kept working and output hardly fell at first, but the money they earned dried up, the government borrowed in the belief that the price would come back, and output per person slid for twenty years. It only got back to the level of 1974 in 2013. I follow the copper price month by month with the World Bank's commodity data, and Zambia's exports, output and debt by year with the Global Macro Database, from 1970 to 2025.

## One Metal Paid for Everything

Zambia was born rich in one thing. The Copperbelt along the border with Zaire held some of the largest copper deposits in the world, and at independence in 1964 the mines were owned by two foreign groups, Anglo American and Roan Selection Trust. In 1969 Kaunda announced that the state would take 51% of both, and from January 1970 the mines were run by companies that the government controlled. The plan was to use the copper money to build a country that would one day need it less.

For a few years that looked possible. The price was high in the late 1960s, dipped at the start of the 1970s and then rose again in the boom of 1973, when the rich countries were growing fast and wanted more copper than the mines could supply. The peak came in April 1974:

{% capture code_copper %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")

copper = economics.get_commodity_prices(commodity="Copper", deflate_with="United States")
```
{% endcapture %}
{% include ft-chart.html id="zcs-copper" src="/assets/data/article-charts.json" label="Real price of copper in US dollars per tonne, prices of December 2025, monthly, 1970 to 1985 and 1970 to 2025" code=code_copper mcp="What was the monthly price of copper from January 1970 to December 2025 according to the World Bank Pink Sheet, deflated with the US consumer price index to dollars of December 2025?" %}

**After inflation, copper fell to a third of its April 1974 price in only 20 months.**

The fall had several causes that came together. The [oil crisis of 1973](/articles/oil-crisis-1973) pushed the rich countries into the deep recession of 1974 and 1975, and the factories and building sites that use copper needed far less of it. Next to that, buyers who had stocked up in the boom now sold from their stocks. The copper exporters had a council of their own, with Chile, Peru and Zaire next to Zambia, but it had never managed to agree on how much each member would produce, and it could not hold the price up.[^mingst]

The price did not come back. Apart from a short spike in early 1980, copper stayed far below the peak of 1974 for the rest of the century. In December 2025 a tonne cost $11,785, the highest monthly price in dollars of the day up to then, but after inflation that was still about 40% below April 1974.

## The Money Dried Up Before the Mines Did

Zambia's mines kept producing, so in the national accounts output barely moved in the first years. A lower price shows up somewhere else, in what each tonne earns, and that was the money coming in from abroad:

{% capture code_exports %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="1985-12-31")

exports = economics.get_exports(countries=["Zambia"], usd=True) / 1000
exports_to_gdp = economics.get_exports_to_gdp_ratio(countries=["Zambia"])
```
{% endcapture %}
{% include ft-chart.html id="zcs-exports" src="/assets/data/article-charts.json" label="Exports of Zambia in billions of US dollars and as a share of GDP, yearly, 1970 to 1985" code=code_exports mcp="What were the yearly exports of Zambia in US dollars, and as a share of GDP, from 1970 to 1985, according to the Global Macro Database?" %}

**In 1975 Zambia's exports fell by about two fifths in a single year.**

Those dollars paid for everything Zambia could not make itself: fuel, which had just become four times as expensive, machinery, spare parts for the mines, and much of the food in the towns. With fewer dollars coming in, shortages followed, first of imported goods and then of the things made with them.

Getting the copper out also became harder and more expensive. Zambia has no coast, and its old route to the sea ran south through Rhodesia, the white minority regime that Zambia opposed. In January 1973 Rhodesia closed the border, and Zambia decided to keep its trade off that route.[^border] The other way out, the Benguela railway west through Angola to the Atlantic, was cut in 1975 by the Angolan civil war. That left the roads and the new Tanzania-Zambia railway to Dar es Salaam, which China built and which only came into full service in the middle of the decade.

## Borrowing to Wait for the Price

The government read the fall as a dip. Copper had fallen before and always come back, and the historian Miles Larmer describes how both Zambia and its lenders treated 1975 as a pause that would reverse.[^larmer] So instead of cutting spending to fit the lower income, the government kept the state companies and the subsidies on food going and borrowed to bridge the gap, among others with a stand-by loan from the International Monetary Fund in 1976:[^larmer]

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="1995-12-31")

debt_to_gdp = economics.get_government_debt_to_gdp_ratio(countries=["Zambia"])
```
{% endcapture %}
{% include ft-chart.html id="zcs-debt" src="/assets/data/article-charts.json" label="Government debt of Zambia as a share of GDP, yearly, 1970 to 1995" code=code_debt mcp="What was the government debt to GDP ratio of Zambia in each year from 1970 to 1995, according to the Global Macro Database?" %}

**Government debt went from about half of Zambia's GDP in 1974 to about as much as all of it by 1977.**

Part of that jump came from the other side of the ratio: with copper earning less, the economy measured in money shrank too. But the borrowing went on as the price stayed low, and by the mid-1980s the debt was well above a year and a half of GDP. That was the same time the [Latin American debt crisis](/articles/latin-american-debt-crisis-1982) made lenders far more careful with every poor borrower, and interest rates were much higher than when the first loans were taken.

The IMF lent again, each time against cuts in spending and a weaker kwacha. Food prices rose with every round, and in December 1986 the removal of maize subsidies led to riots on the Copperbelt. In 1987 Kaunda dropped the programme, and that September the IMF declared Zambia no longer eligible for its loans because it had fallen behind on its payments.[^imf1995]

## Twenty Years of Falling Incomes

All of this shows in one number: how much the country produced per person. Total output was about as large in 1980 as in 1974, but Zambia's population was growing by about 3% a year, so every year the same output had to be shared by more people:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries=["Zambia"])
per_person.index = per_person.index.astype(str)
per_person = per_person / per_person.loc["1974"] * 100
```
{% endcapture %}
{% include ft-chart.html id="zcs-income" src="/assets/data/article-charts.json" label="Real GDP per person in Zambia, 1974 = 100, yearly, 1964 to 2000 and 1964 to 2025" code=code_income mcp="What was the real GDP per capita of Zambia in each year from 1964 to 2025, according to the Global Macro Database, and in which year after 1974 did it first rise above its 1974 level?" %}

**By 1994 Zambia produced about 40% less per person than in 1974.**

The slide was slow, which made it hard to see from one year to the next, but it went on for two decades. The mines aged without the money to renew them, and copper still made up about 85% of Zambia's exports in 1988, even though it had become a much smaller part of the economy.[^larmer] Kaunda lost the election of 1991, the first one open to other parties since 1968, and the new government sold the mines to private owners again around 2000.

The turn came with the next copper boom. China's demand pulled the price up from 2003, the privatised mines invested again, and output per person started to climb. In 2013 it first rose above the level of 1974, almost forty years later, and in 2025 it was about 6% above it.

## Then and Now: The Copper Boom of 2011 Ended in a Default

The same pattern played out again after the [commodity boom of the 2000s](/articles/commodity-supercycle-2000s). Copper reached a new peak in February 2011, and this time it took almost five years to fall to less than half of it. Zambia, whose debt had been cut sharply by debt relief in the mid-2000s, borrowed heavily in those years, including dollar bonds sold to international investors:

{% capture code_then %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")

copper = economics.get_commodity_prices(commodity="Copper", deflate_with="United States")["Copper"]
copper.index = copper.index.astype(str)
debt = economics.get_government_debt_to_gdp_ratio(countries=["Zambia"])["Zambia"]
debt.index = debt.index.astype(str)

# the real copper price by months from each peak, peak = 100
prices = pd.DataFrame(
    {
        "From April 1974": (copper.loc["1974-04":].iloc[:61] / copper.loc["1974-04"] * 100).to_numpy(),
        "From February 2011": (copper.loc["2011-02":].iloc[:61] / copper.loc["2011-02"] * 100).to_numpy(),
    }
)

# government debt to GDP by years from each peak year
debt_from_peak = pd.DataFrame(
    {"1974 to 1986": debt.loc["1974":"1986"].to_numpy(), "2011 to 2023": debt.loc["2011":"2023"].to_numpy()}
)
```
{% endcapture %}
{% include ft-chart.html id="zcs-then" src="/assets/data/article-charts.json" label="Real copper price by months from the peaks of April 1974 and February 2011, and Zambia's government debt to GDP by years from the peak year" code=code_then mcp="How did the real copper price from the World Bank Pink Sheet, in dollars of December 2025, move in the 60 months after April 1974 and after February 2011, and what was the government debt to GDP ratio of Zambia in each year from 1974 to 1986 and from 2011 to 2023, according to the Global Macro Database?" %}

**From the copper peak of 2011, Zambia's government debt went from about a fifth of GDP to well above all of it in nine years.**

The slower fall gave Zambia more time, and it used the time much as it had in the 1970s: it kept borrowing in the hope that the price would recover. The kwacha lost a large part of its value in 2015, which made every dollar of debt heavier, and when the pandemic arrived in 2020 the money ran out. In November 2020 Zambia defaulted on its dollar bonds.[^imf2022] The chart only shows the timing. The default had more behind it than copper, but the path from the peak looks much the same.

For a professional who follows a country that lives off one commodity, the price after inflation says more than the price in dollars of the day, which can reach a record while the real price is far below an old peak. The share of exports that the commodity earns shows how exposed the country is, and government debt after a price peak shows whether it is adjusting or waiting.

[^mingst]: [Karen A. Mingst, Cooperation or Illusion: an Examination of the Intergovernmental Council of Copper Exporting Countries, International Organization 30(2), 1976, pp. 263-287](https://ideas.repec.org/a/cup/intorg/v30y1976i02p263-287_01.html){:target="_blank"}
[^border]: [UK House of Commons, Zambian border closure, Hansard, 29 January 1973](https://api.parliament.uk/historic-hansard/commons/1973/jan/29/zambian-border-closure){:target="_blank"}
[^larmer]: [Miles Larmer, Decline and Fall: Crisis and the Copperbelt, 1975-2000, in Living for the City (Cambridge University Press, 2021), chapter 8](https://www.cambridge.org/core/product/0737A2BF261E190B1C7A19A33AA4F1D9/core-reader){:target="_blank"}
[^imf1995]: [International Monetary Fund, Press Release 95/62, IMF Approves Loans for Zambia (1995)](https://www.imf.org/external/np/sec/pr/1995/pr9562.htm){:target="_blank"}
[^imf2022]: [International Monetary Fund, Zambia: Request for an Arrangement Under the Extended Credit Facility, Staff Report (September 2022)](https://www.imf.org/en/Publications/CR/Issues/2022/09/06/Zambia-Request-for-an-Arrangement-Under-the-Extended-Credit-Facility-Press-Release-Staff-523196){:target="_blank"}

### Data and method

**Source:** the monthly copper price comes from the World Bank's Commodity Price Data (the Pink Sheet), 1970 to 2025, deflated with the US consumer price index. Zambia's exports, real GDP per person and government debt come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1964 to 2025.

**How the series is built:** the copper price is the London Metal Exchange price in US dollars per tonne, as a monthly average. Exports are goods and services in US dollars of each year. Real GDP per person is output at constant prices divided by the population. Government debt is gross government debt as a share of nominal GDP, in the database's combined series.

**What I did to it:** I turned the copper price into dollars of December 2025 with the US consumer price index, divided exports by 1,000 to show billions of dollars and set real GDP per person to 100 in 1974. For the comparison of the two slumps I set each copper price to 100 at its peak, April 1974 and February 2011, and counted the debt ratio by years from 1974 and 2011.

**Limits:** constant-price GDP counts the copper Zambia dug, not what it earned for it, so it understates how much poorer the price fall made the country in the first years. Figures for the 1970s and 1980s rest on the statistics of the time and are less certain than recent ones. The nationalisation, the border closure, the IMF loans and the default come from the sources at the foot of the page and are not in the data, and the reading of why the government borrowed follows Larmer.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Miles Larmer, "[Decline and Fall: Crisis and the Copperbelt, 1975-2000](https://www.cambridge.org/core/product/0737A2BF261E190B1C7A19A33AA4F1D9/core-reader){:target="_blank"}" (in Living for the City, Cambridge University Press, 2021), on what the long decline of copper meant for the mining towns. Karen A. Mingst, "[Cooperation or Illusion](https://ideas.repec.org/a/cup/intorg/v30y1976i02p263-287_01.html){:target="_blank"}" (International Organization, 1976), on why the copper exporters could not act together the way OPEC did. The IMF staff report of September 2022 linked above, on how Zambia's debt built up after 2011 and what followed the default.

{% include ft-charts-script.html %}
