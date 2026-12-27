---
title: "The 1980s Farm Crisis: Debt and High Rates Broke US Farms"
seo_title: "The 1980s Farm Crisis: Interest Rates, Land and Farm Banks"
date: 2035-09-11 15:00:00 +0200
last_modified_at: 2035-09-11
permalink: /articles/farm-crisis-1980s
excerpt: "American farmers borrowed against rising land in the 1970s. When interest rates went to 19% and crop prices fell by about half after inflation, Iowa farmland lost 62% of its value from 1982 to 1987 and 62 farm banks failed in 1985 alone."
description: "The 1980s US farm crisis explained: how cheap credit, record interest rates, a strong dollar and falling crop prices broke farms, farmland values and farm banks."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the 1970s American farmland looked like the safest investment there was, and farmers borrowed to buy more of it. A decade later the same debt was pushing families off their farms and taking the banks of small Midwestern towns down with them."
cover:
  image: /assets/images/articles/farm-crisis-1980s/cover.jpg
  alt: "A field of young corn plants at sunset, with the grain elevators of a small Iowa town on the horizon."
  credit: "Grain elevators of Somers, Iowa, May 2014, photo by Lacey Niceswanger, CC BY-SA 3.0 (Wikimedia Commons, resized)"
  link: "https://commons.wikimedia.org/wiki/File:Grain_elevators_of_Somers,_Iowa_rise_from_a_field_at_sunset.jpg"
  position: "50% 30%"
  creator: "Lacey Niceswanger"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

An Iowa farmer who went bankrupt in the early 1980s told a reporter what his lender had said when he signed for a loan with a floating rate: there was nothing to worry about, because rates had moved only a fraction of a point since 1970. "My rate went from 7 percent to 18.5 percent."[^fdic] Many farmers in the Midwest went through the same thing in those years. Land that had been bought at record prices in the late 1970s sold at auction for far less a few years later, and in 1985 more than half of the banks that failed in the United States were small farm banks.

How did American agriculture end up in its worst crisis since the 1930s? Farmers had borrowed heavily against their land in the 1970s, when money was cheap and land rose in price every year. In the 1980s interest rates went to records while crop prices and land values fell, all in the same few years. Because land is the collateral for most of what farmers borrow, a fall in its price reaches the banks quickly. I follow the crisis with the World Bank's monthly crop prices from 1970, the policy rate of the Federal Reserve, US inflation and the real exchange rate of the dollar, and set it next to the rate rises of 2022.

## Land Kept Rising After Crop Prices Had Peaked

The boom started with crops. In the early 1970s poor harvests elsewhere, rising incomes abroad and [the Soviet Union's huge grain purchases of 1972](/articles/soviet-grain-deal-1972) sent American export sales soaring, while a weaker dollar made American crops cheaper for buyers abroad. Farm exports rose from about a tenth of what American farms produced in 1970 to more than a fifth in 1979.[^fdic] Farm incomes over the decade were about twice those of the 1960s, and farmers put the money into what they knew best, more land and larger machines to farm it with.

Land prices then kept going long after the crops had stopped paying for them. Prices of maize, wheat and soybeans after inflation peaked in 1973 and 1974 and were far lower by the end of the decade:

{% capture code_crops %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Maize", "Wheat US HRW", "Soybeans"], deflate_with="United States")
prices.index = prices.index.astype(str)

# yearly averages of the monthly prices, in US dollars per tonne of December 2025
yearly = prices.groupby(prices.index.str[:4]).mean()
crisis = yearly.loc["1970":"1990"]
long_run = yearly.loc["1970":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="fmc-crops" src="/assets/data/article-charts.json" label="Prices of maize, wheat and soybeans after inflation, yearly averages in dollars of December 2025, 1970 to 1990 and 1970 to 2025" code=code_crops mcp="Using the World Bank commodity prices deflated with US consumer prices to US dollars of December 2025, what were the yearly average prices of maize, US HRW wheat and soybeans from 1970 to 2025, and how much did each fall from 1981 to 1987?" %}

**After inflation, a tonne of maize cost about 40% less in 1979 than in 1974, while farmland kept rising in price for three more years.**

What kept land rising was inflation and credit. With prices rising fast for most of the decade, land looked like an asset that would always keep its value, and banks and the government's own farm lenders were happy to lend against it. In the middle of the 1970s interest rates were below inflation, so a farmer who borrowed to buy land was in effect paid to hold it. In Iowa the value of an acre rose more than fivefold from 1970 to its peak in 1982. Across the country, what the maize or soybeans on an acre earned in a year, set against the acre's price, fell to about a third of its level of 1973.[^fdic] As late as 1980 the Secretary of Agriculture, Bob Bergland, declared that "the era of chronic overproduction" was over.

## Volcker's Rates Turned the Debt Against Farmers

In October 1979 the Federal Reserve under Paul Volcker set out to squeeze inflation out of the economy with whatever interest rate it took. [The Volcker shock](/articles/volcker-shock-1979) is mostly remembered for what it did to inflation. For farmers it meant that the rate rose much faster than prices and then stayed above them for years:

{% capture code_rates %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")

daily = economics.get_central_bank_policy_rate(countries=["United States"], period="daily")
daily.index = daily.index.astype(str)
inflation = economics.get_inflation_rate(countries=["United States"], period="monthly")
inflation.index = inflation.index.astype(str)

# the monthly average of the daily federal funds rate next to 12-month inflation
rate = daily.groupby(daily.index.str[:7]).mean()
rates = pd.concat([rate["United States"].rename("Policy rate"), inflation["United States"].rename("Inflation")], axis=1)
rates = rates.loc["1970-01":"1990-12"]
```
{% endcapture %}
{% include ft-chart.html id="fmc-rates" src="/assets/data/article-charts.json" label="Policy rate of the Federal Reserve and US inflation, monthly, January 1970 to December 1990" code=code_rates mcp="What was the BIS central bank policy rate of the United States from January 1970 to December 1990, as the average of the daily rate over each month, next to the monthly US inflation rate, and in which month was the average policy rate highest?" %}

**In June and July 1981 the policy rate averaged 19%, against inflation of about 10%.**

Farm loans cost more still. Many carried a floating rate, and the loans that paid for each season's seed and fertiliser were renewed every year, so the higher rates reached farmers within months, on debt they had taken on at 7%. Land that earned so little from its harvests could not carry that for long. High rates also lowered what the land itself was worth, because a buyer now compared what its harvests earned with what a safe bond paid.[^fdic] From 1982 to 1984 the policy rate was about 6 points above inflation in the average year, where in the middle of the 1970s it had been below it.

## A Strong Dollar Took Away the Buyers

The same high rates drew money from abroad into dollars and pushed the dollar up. For farms that sold about a fifth of what they grew abroad, that was the second blow:

{% capture code_dollar %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")

dollar = economics.get_real_effective_exchange_rate(countries=["United States"])
dollar.index = dollar.index.astype(str)
dollar = dollar.loc["1970":"1990"]
```
{% endcapture %}
{% include ft-chart.html id="fmc-dollar" src="/assets/data/article-charts.json" label="Real effective exchange rate of the US dollar, yearly index, 1970 to 1990" code=code_dollar mcp="What was the real effective exchange rate of the United States in each year from 1970 to 1990, and how much did it rise from 1980 to 1985?" %}

**Against the currencies of its trading partners and after inflation, the dollar rose by about two fifths from 1980 to 1985.**

American wheat became that much dearer in yen, marks and francs, and farmers in other countries grew more to sell in its place. Many developing countries that had bought American grain in the 1970s were caught in the debt crisis of 1982 and cut their imports. Farm exports peaked at about $44 billion in 1981 and fell to $26 billion in 1986.[^fdic] Economists at the time disagreed on how much of that fall came from the dollar and how much from the recession abroad, and the chart can't settle it.

Politics played a part as well. After the Soviet invasion of Afghanistan, President Carter announced on 4 January 1980 that 17 million tons of grain the Soviet Union had ordered would not be delivered.[^carter] Exports still rose in 1980 and 1981, so the embargo did little to the totals, although it showed buyers that the United States could stop selling grain for political reasons. The dollar peaked early in 1985 and was already falling when [the Plaza Accord of September 1985](/articles/plaza-accord-1985) pushed it further down.

## Crop Prices Halved, and Land Followed

With high rates at home and fewer buyers abroad, the grain piled up in store and prices fell. The one pause came in 1983, when grain and cotton farmers took more than a third of their land out of production in return for grain from the government's surplus stocks, and bad weather in parts of Iowa hurt the harvest.[^fdic] After inflation, maize cost less than half as much in 1987 as in 1981. Land, which had kept rising while crops fell in the late 1970s, now followed them down. Across the United States the average acre of farmland lost about a third of its value from 1982 to 1987, and in Iowa almost two thirds.[^fdic] Those figures are in dollars of the day, so after inflation the fall was larger still.

For a farmer the fall in land prices did more harm than the fall in crop prices, because the land was the collateral. A loan that was a safe share of the land's value in 1980 could be more than the land would fetch by 1985, and then the farmer could neither borrow for the next season nor sell the land to pay off the bank. Farmers fighting to keep their land stopped buying new machines, which is why [Deere, the tractor maker, lost money in 1986](/articles/deere-farm-cycle). In 1985 Willie Nelson, Neil Young and John Mellencamp organised the first Farm Aid concert, to draw attention to the families that were losing their farms.[^farmaid]

Crop prices after inflation never went back to the levels of the 1970s. In 2025 a tonne of maize cost about $205 on average, slightly less than in 1987, its lowest year of the 1980s. American farms grow far more per acre than they did then, so that price no longer means ruin. It does show how unusual the prices of the early 1970s were, and those were the prices on which farmers had based what they paid for land.

## The Banks Behind the Farms Failed Next

Farm banks had built up capital in the boom years, and for a while they could carry the bad loans. Between the Great Depression and the early 1980s few of them failed. From 1984 to 1987 more than 200 did, over a third of all bank failures in those years. In 1985 alone 62 farm banks failed, more than half of the national total, and most of them in six farm states of the Midwest and the Plains.[^fdic] They were small banks in small towns, so the deposit insurance fund lost relatively little, but each failure took away the main lender of a farming community.

The largest single lender to farmers was the Farm Credit System, a network of lenders owned by their farmer borrowers, which the government had set up between 1917 and 1933. Its land banks held a large part of all farm mortgages, so the fall in land prices hit it hardest. In 1985 it asked Congress for help. It lost $2.7 billion that year and $1.9 billion in 1986, at the time the largest losses of any American financial institution, and the Agricultural Credit Act of 1987 gave it up to $4 billion of federal assistance.[^fca] Next to that, the [savings and loan crisis](/articles/savings-and-loan-crisis) was hitting the lenders behind American housing in the same years.

## Then and Now: In 2022 Rates Rose Fast and Land Held

The closest repeat came after 2021. The Federal Reserve raised its rate from close to zero in March 2022 to more than 5% in little more than a year, the fastest rise since the early 1980s. Crop prices after inflation fell from a peak in the spring of 2022, when Russia's invasion of Ukraine had cut grain exports from the Black Sea:

{% capture code_recent %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Maize", "Wheat US HRW", "Soybeans"], deflate_with="United States")
prices.index = prices.index.astype(str)

daily = economics.get_central_bank_policy_rate(countries=["United States"], period="daily")
daily.index = daily.index.astype(str)
inflation = economics.get_inflation_rate(countries=["United States"], period="monthly")
inflation.index = inflation.index.astype(str)

# crop prices in dollars per tonne of December 2025, and the monthly average of the daily policy rate
prices = prices.loc["2019-01":"2025-12"]
rate = daily.groupby(daily.index.str[:7]).mean()
rates = pd.concat([rate["United States"].rename("Policy rate"), inflation["United States"].rename("Inflation")], axis=1)
rates = rates.loc["2019-01":"2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="fmc-recent" src="/assets/data/article-charts.json" label="Prices of maize, wheat and soybeans after inflation and the policy rate of the Federal Reserve with US inflation, monthly, January 2019 to December 2025" code=code_recent mcp="Using the World Bank commodity prices deflated with US consumer prices to US dollars of December 2025, what were the monthly prices of maize, US HRW wheat and soybeans from January 2019 to December 2025, and what were the BIS central bank policy rate of the United States, as the average of the daily rate over each month, and the monthly US inflation rate over the same months?" %}

**From its peak in April 2022 to December 2025 the price of maize after inflation fell by almost half.**

That is about as steep as the fall from 1981 to 1987, yet this time the land held. Iowa farmland, which had reached a record in 2023, lost about 3% of its value in 2024, against almost two thirds in the 1980s, and in 2025 it rose again, to about $11,500 an acre.[^isu] The data can't show why the land held, but two differences stand out to me. In the 1980s the policy rate stayed well above inflation for about five years, while in this episode it was above 5% for less than a year and a half before the Federal Reserve began to cut it in September 2024. And the land boom of the 1970s had been driven by inflation and borrowing, which left farmers with debt at floating rates when the rates rose. In December 2025 the policy rate averaged 3.7% and inflation was 2.7%.

For a professional, the series to watch for a repeat are the ones that broke the farms in the 1980s: farm debt against the value of farmland, the share of that debt at floating rates, and the gap between the interest rate and what land earns from its harvests. Crop prices and rates rise and fall in every decade. In the 1980s they turned into a crisis because farmers had spent the decade before borrowing against land at prices the harvests could not pay for.

[^fdic]: [FDIC, History of the Eighties: Lessons for the Future, Chapter 8, "Banking and the Agricultural Problems of the 1980s", 1997](https://www.fdic.gov/resources/publications/history-eighties/volume-1/history-80s-volume-1-part2-08.pdf){:target="_blank"}
[^carter]: [Jimmy Carter, Address to the Nation on the Soviet Invasion of Afghanistan, 4 January 1980 (The American Presidency Project)](https://www.presidency.ucsb.edu/documents/address-the-nation-the-soviet-invasion-afghanistan){:target="_blank"}
[^farmaid]: [Farm Aid, About us](https://www.farmaid.org/about-us/){:target="_blank"}
[^fca]: [Farm Credit Administration, History of FCA and the Farm Credit System](https://www.fca.gov/about/history-of-fca){:target="_blank"}
[^isu]: [Iowa State University, "Iowa Farmland Values Fall, Breaking Five Year Trend", 17 December 2024](https://www.card.iastate.edu/news/2024/iowa-farmland-values-fall-breaking-five-year-trend){:target="_blank"}, and [ISU Land Value Survey 2025](https://farmland.card.iastate.edu/isu-land-value-survey-2025){:target="_blank"}

### Data and method

**Source:** the World Bank's monthly Commodity Price Data (the Pink Sheet) for maize, hard red winter wheat and soybeans from 1970 to 2025, the US consumer price index of the Bureau of Labor Statistics for inflation and for the prices after inflation, the daily policy rate of the United States from the Bank for International Settlements, and the yearly real effective exchange rate of the dollar from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025). Farmland values, farm exports and bank failures of the 1980s are from the FDIC's history of the decade; the Iowa land values of 2023 to 2025 are from Iowa State University's yearly land value survey.

**How the series is built:** the crop prices are export prices in US dollars per tonne at US Gulf ports, for yellow maize, hard red winter wheat and US soybeans. The policy rate is the federal funds rate, the rate banks charge each other overnight. Inflation is the change in consumer prices over the previous 12 months. The real effective exchange rate weighs the dollar against the currencies of US trading partners and corrects for the difference in inflation.

**What I did to it:** I deflated the crop prices with US consumer prices to dollars of December 2025 and averaged them per year for the long chart; the 2025 average leaves out October, for which the consumer price index has no value. I averaged the daily policy rate over the days of each month. The falls in the text are measured between yearly averages (1974 to 1979 and 1981 to 1987) and, for 2022, from the monthly peak of April 2022 to December 2025. The gap between the policy rate and inflation is the average of the monthly gaps in each year.

**Limits:** export prices are not the prices farmers received, which are lower by the cost of transport and handling. The data has no farm debt, farmland values or farm incomes, so those come from the FDIC and Iowa State University, and the farmland values of the 1980s are in dollars of the day. The charts show the timing of rates, the dollar and prices, not how much of the crisis each one caused.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the World Bank's commodity prices, the BIS policy rates and the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** the FDIC's "[Banking and the Agricultural Problems of the 1980s](https://www.fdic.gov/resources/publications/history-eighties/volume-1/history-80s-volume-1-part2-08.pdf){:target="_blank"}" (History of the Eighties, 1997), the full chapter behind most of the figures here, with the bank failures by state and year. Federal Reserve History, "[Volcker's Announcement of Anti-Inflation Measures](https://www.federalreservehistory.org/essays/anti-inflation-measures){:target="_blank"}", on the policy change of October 1979. Iowa State University's [Land Value Survey](https://farmland.card.iastate.edu/overview){:target="_blank"}, which has measured Iowa farmland values every year since 1941.

{% include ft-charts-script.html %}
