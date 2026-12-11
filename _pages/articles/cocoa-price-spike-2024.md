---
title: "Cocoa Price Spike 2024: Four Times the Price in Two Years"
date: 2031-05-06 15:00:00 +0200
last_modified_at: 2031-05-06
permalink: /articles/cocoa-price-spike-2024
excerpt: "Cocoa averaged $2.51 a kilogram in December 2022 and $10.75 in January 2025, 4.3 times as much in 25 months, after the harvest of 2023/24 came in 13% smaller. By December 2025 the price was 46.2% below that high."
description: "The cocoa price spike of 2024 in data: from $2.51 a kilogram in December 2022 to a record $10.75 in January 2025, what it cost chocolate makers and how it compares with 1977."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A handful of countries in West Africa grow most of the world's cocoa. One poor season there was enough to break a price record that had stood for 46 years, and the chocolate makers got the bill a year later."
key_points:
  - "Cocoa averaged $2.51 a kilogram in December 2022 and a record $10.75 in January 2025, 4.3 times as much in 25 months, after world production fell about 13% in the 2023/24 season."
  - "Hershey's gross margin went from 44.8% in 2023 to 33.6% in 2025, a fall of 11.2 percentage points, with most of the cost arriving a year after the price."
  - "By December 2025 cocoa averaged $5.78, 46.2% below the high, and corrected for consumer prices the high itself was less than half that of July 1977."
cover:
  image: /assets/images/articles/cocoa-price-spike-2024/cover.jpg
  alt: "A black and white photograph from 1909 of cocoa beans spread out to dry on mats and raised wooden tables in front of sheds with tin roofs on a plantation in Côte d'Ivoire."
  credit: "Cocoa beans drying on a plantation in Côte d'Ivoire, 1909, Bibliothèque nationale de France, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:S%C3%A9chage_naturel_des_f%C3%A8ves_de_cacao_dans_une_plantation_de_cacaoyers_en_C%C3%B4te_d%27Ivoire_-_btv1b101027277.jpg"
  position: "50% 60%"
  creator: "Bibliothèque nationale de France"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Cocoa averaged $10.75 a kilogram in January 2025. In December 2022 it had averaged $2.51, and over the six years from 2017 to 2022 the monthly average had never left the range of $1.92 to $2.72.

How does a food that is grown every year become 4.3 times as expensive in 25 months? The cocoa price spike of 2024 followed one poor season in West Africa. World production fell about 13% in the 2023/24 season while chocolate factories kept grinding almost as many beans as before, and the stocks that filled the gap fell to their lowest level against demand in 45 years. It matters beyond chocolate because it shows what a small shortfall does to the price of a crop that grows in few places, takes years to plant and has buyers who cannot switch to something else. I use the monthly prices of the World Bank's Pink Sheet from January 1960 to December 2025, the season figures of the International Cocoa Organization and the annual accounts of three chocolate makers for 2015 to 2025.

## Cocoa Went From $2.51 to $10.75 a Kilogram in 25 Months

The rise started slowly. Over 2023 the monthly average went from $2.62 to $4.21, and in January 2024 it passed $4.36, the record of July 1977 that no month had beaten in 46 years. Then it took three months to more than double:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# the average price of each month in US dollars per kilogram
cocoa = economics.get_commodity_prices(commodity=["Cocoa"])
data = cocoa.loc["2020-01":"2025-12"]

# the same prices in dollars of December 2025
real_cocoa = economics.get_commodity_prices(commodity=["Cocoa"], deflate_with="United States")
# no US consumer price index for October 2025: the middle of September and November
deflator = (cocoa["Cocoa"] / real_cocoa["Cocoa"]).interpolate()
real_cocoa["Cocoa"] = cocoa["Cocoa"] / deflator
real_data = real_cocoa.loc["1960-01":"2025-12"]

rise = cocoa.loc["2025-01", "Cocoa"] / cocoa.loc["2022-12", "Cocoa"]
january_to_april_2024 = cocoa.loc["2024-04", "Cocoa"] / cocoa.loc["2024-01", "Cocoa"] - 1
fall_to_december_2025 = cocoa.loc["2025-12", "Cocoa"] / cocoa.loc["2025-01", "Cocoa"] - 1
record_before_2023 = cocoa.loc[:"2022-12", "Cocoa"].agg(["idxmax", "max"])
```
{% endcapture %}
{% include ft-chart.html id="coc-price" src="/assets/data/article-charts.json" label="Average cocoa price of each month in US dollars per kilogram, January 2020 to December 2025, and in dollars of December 2025 from January 1960 to December 2025" code=code_price mcp="What was the monthly cocoa price in US dollars per kilogram from January 2020 to December 2025 according to the World Bank Pink Sheet, and what was it from January 1960 to December 2025 in real terms, deflated with United States consumer prices?" %}

**Cocoa averaged $2.51 a kilogram in December 2022 and $10.75 in January 2025, 4.3 times as much in 25 months.** The rise came in two waves. April 2024 averaged $9.74, which is 121.4% above January of that year, and May was 22.6% lower again. The second wave ran from October 2024 to the high of January 2025.

The cause was the crop. The International Cocoa Organization [counts](https://www.icco.org/november-2025-quarterly-bulletin-of-cocoa-statistics/){:target="_blank"} 4.365 million tonnes of production in the season that ran from October 2023 to September 2024, against a little over 5 million tonnes the season before. Factories ground 4.810 million tonnes into cocoa butter, powder and liquor, so the world used 489,000 tonnes more than it grew. The World Bank's commodity economists [put](https://blogs.worldbank.org/en/opendata/beverage-prices-surge-amid-supply-shortfalls){:target="_blank"} the shortfall down to Côte d'Ivoire, the largest supplier, where heavy rains linked to El Niño cut the harvest.

A deficit of 489,000 tonnes is about 10% of a year's grindings, and it came out of the warehouses. Stocks at the end of the season stood at 26.5% of annual grindings, down from about 35% a year earlier. When the ratio was still forecast at 27.9%, the organization [called it](https://www.icco.org/august-2024-quarterly-bulletin-of-cocoa-statistics/){:target="_blank"} a 45-year low. The price had to rise until somebody used less cocoa, and makers of chocolate do not use less quickly.

## Sugar Stood Still While Cocoa Quadrupled

A price that rises this much raises the question whether it was cocoa or something wider, such as a weak dollar or money flowing into all farm commodities. Coffee and sugar are the comparison: tropical crops, traded on the same exchanges and bought by the same food companies. All three with their own average of 2022 at 100:

{% capture code_softs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

crops = ["Cocoa", "Coffee Arabica", "Sugar world"]
prices = economics.get_commodity_prices(commodity=crops)

# each price against its own average of 2022
index = prices / prices.loc["2022-01":"2022-12"].mean() * 100
data = index.loc["2020-01":"2025-12"]

january_2025 = index.loc["2025-01"]
december_2025 = index.loc["2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="coc-softs" src="/assets/data/article-charts.json" label="Monthly prices of cocoa, arabica coffee and sugar in US dollars, January 2020 to December 2025, with the average of 2022 at 100" code=code_softs mcp="What were the monthly prices of cocoa, arabica coffee and world sugar from January 2020 to December 2025 according to the World Bank Pink Sheet, indexed to 100 at their average of 2022?" %}

**In January 2025 cocoa stood at 449.2 with 2022 at 100, arabica coffee at 138.7 and sugar at 98.2.** Sugar was cheaper than before the rise began. Coffee did climb to a record of its own in February 2025, at 160.7, but it started more than a year after cocoa and for reasons in its own growing regions. In April 2024, when cocoa first passed 400, coffee stood at 93.6.

So the rise belongs to cocoa alone, and that points back to how it is grown. A cocoa tree needs several years before it carries a full crop, so a high price cannot bring new supply within a season the way it does for wheat or maize. Next to that, the farmers in the largest producing country did not receive the world price. Côte d'Ivoire sells most of its crop forward and fixes the price at the farm gate per season. That price was 1,000 CFA francs a kilogram for the main crop of 2023/24, and on 2 April 2024 the government [raised it](https://fr.allafrica.com/stories/202404020510.html){:target="_blank"} to 1,500 francs for the smaller crop of April to September. The price in dollars in New York and London had nearly quadrupled by that month.

That is my reading of why the price had to do all the work. A farmer who is paid half more has less reason to plant or to spend on fertiliser than one who is paid four times as much, and the data here shows the prices and not the planting.

## Hershey's Gross Margin Fell 11 Points, a Year After the Price

Chocolate makers buy their cocoa months ahead and hedge it with futures, so a rise in the bean price reaches their accounts late. The measure to watch is the gross margin: revenue minus the cost of the goods sold, as a share of revenue. It shows how much of a higher input cost a company passed on to its customers. Three companies with different positions in the chain:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["HSY", "MDLZ", "BARN.SW"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2015-01-01",
    end_date="2025-12-31",
)

# gross profit as a share of revenue per fiscal year
gross_margin = toolkit.ratios.get_gross_margin()

income = toolkit.get_income_statement()
barry_callebaut = income.loc["BARN.SW"].loc[["Revenue", "Gross Profit"]]
hershey = income.loc["HSY"].loc[["Revenue", "Cost of Goods Sold"]]

change_2023_to_2025 = (gross_margin["2025"] - gross_margin["2023"]) * 100
hershey_growth = hershey["2025"] / hershey["2023"] - 1
```
{% endcapture %}
{% include ft-chart.html id="coc-margins" src="/assets/data/article-charts.json" label="Gross margin of Hershey, Mondelez and Barry Callebaut per fiscal year, 2015 to 2025, and the revenue and gross profit of Barry Callebaut in Swiss francs" code=code_margins mcp="What were the gross margins of Hershey (HSY), Mondelez (MDLZ) and Barry Callebaut (BARN.SW) per fiscal year from 2015 to 2025, and what were the revenue and gross profit of Barry Callebaut over the same years?" %}

**Hershey's gross margin was 44.8% in 2023 and 33.6% in 2025, a fall of 11.2 percentage points.** Between 2015 and 2023 it had never been below 42.6%. The two sides of the margin show where it went: revenue rose 4.7% over the two years and the cost of goods sold 26.0%. Mondelez, which also sells biscuits and gum, went from 38.2% to 28.4%. Hershey itself [named](https://hershey.gcs-web.com/news-releases/news-release-details/hershey-reports-fourth-quarter-and-full-year-2025-financial/){:target="_blank"} higher commodity costs first among the reasons, next to tariffs and lower volume, and its net income of 2025 was 60.2% below that of 2024.

The timing is the surprise in the chart. In 2024, the year of the spike, both margins went up. The beans in that year's chocolate had been bought earlier, and the futures the companies held gained in value as the price rose. The cost arrived in 2025, when the monthly price was already falling.

Barry Callebaut shows the other way a company can sit in the chain. It grinds beans and sells chocolate to food makers at prices that follow the cost of cocoa. Its revenue went from 8.5 billion Swiss francs in the fiscal year to August 2023 to 14.8 billion two years later, a rise of 74.6%, while its gross profit rose 5.2% to 1.42 billion. The margin fell from 15.9% to 9.6% without the company earning less on what it sold, because the same profit was divided by a much larger revenue. A falling margin means a squeezed company at Hershey and a higher pass-through price at Barry Callebaut, and the chart alone does not tell the two apart.

## Then and Now: The 1977 High Was Twice as High in Real Terms

The record of January 2025 is a record in dollars of the day. The earlier high of July 1977 was $4.36 a kilogram, and a dollar of 1977 bought far more than a dollar of 2025. Both rises corrected for US consumer prices, counted in months from their highest month:

{% capture code_1977 %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# monthly cocoa price in dollars of December 2025
cocoa = economics.get_commodity_prices(commodity=["Cocoa"])["Cocoa"]
real = economics.get_commodity_prices(commodity=["Cocoa"], deflate_with="United States")["Cocoa"]

# no US consumer price index for October 2025: the middle of September and November
real = cocoa / (cocoa / real).interpolate()
real.index = real.index.astype(str)


def around(series: pd.Series, month: str) -> pd.Series:
    """The series from 24 months before a month to 60 months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position - 24 : position + 61]
    window = (window / series.loc[month] * 100).reset_index(drop=True)
    return window.reindex(range(85)).set_axis(range(-24, 61))


data = pd.DataFrame({"1977": around(real, "1977-07"), "2025": around(real, "2025-01")})

january_2025_against_july_1977 = real.loc["2025-01"] / real.loc["1977-07"]
per_year = real.groupby(real.index.str[:4]).mean()
fall_1977_to_2000 = per_year.loc["2000"] / per_year.loc["1977"] - 1
```
{% endcapture %}
{% include ft-chart.html id="coc-1977" src="/assets/data/article-charts.json" label="Real cocoa price by months from July 1977 and from January 2025, with that month at 100, to December 2025, and the average real price of each year from 1960 to 2025 in dollars of December 2025" code=code_1977 mcp="What was the monthly cocoa price from January 1960 to December 2025 according to the World Bank Pink Sheet in real terms, deflated with United States consumer prices, and how did it move from 24 months before to 60 months after its highs of July 1977 and January 2025?" %}

**In dollars of December 2025 cocoa averaged $10.97 in January 2025 and $23.16 in July 1977, so the later high reached 47.3% of the earlier one.** It was the highest real price since April 1980 and no more than that. The two rises look alike on the way up: two years before the high, cocoa stood at 32.3 in the first case and 25.9 in the second, with the high at 100.

The way down differs. Eleven months after July 1977 the real price stood at 64.2, and it went back above 80 in the autumn of 1978 before it fell for good. It took until May 1980, 34 months, to lose half. Eleven months after January 2025, in December 2025, cocoa stood at 52.7 and averaged $5.78 a kilogram, 46.2% below its high. The season that ended in September 2025 explains the speed. Production recovered 7.6%, grindings fell 4.3% as buyers used less, and the International Cocoa Organization counted a surplus of 49,000 tonnes.

What followed 1977 is the part a professional should keep in mind. The high price of the 1970s brought new supply, and the real price fell with few breaks for more than two decades: the average of 2000 was 91.6% below that of 1977. An international agreement with a buffer stock was meant to hold the price up and [ran out of funds](https://winton.com/longer-view/cocoas-bittersweet-bounty){:target="_blank"} once the price fell, much like the stock [that failed in tin in 1985](/articles/tin-crisis-1985). At $5.78 in December 2025 cocoa cost 2.3 times what it did in December 2022, and I would expect a price like that to bring planting in more places, as it did then.

For anyone who follows a crop like this, three series carry most of the story. The first is the ratio of stocks to grindings, which fell from about 35% to 26.5% in one season and announced the shortage before the price doubled. The second is the price paid at the farm gate against the world price, because that gap decides how fast growers respond. The third is the gross margin of the buyers, read a year late. The finding would change if the trees planted at these prices fail to bear, since the comparison with 1977 rests on new supply arriving as it did then.


### Data and method

**Source:** monthly prices of cocoa, arabica coffee and sugar are from the World Bank's [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), January 1960 to December 2025. Production, grindings, stocks and the surplus or deficit per season are from the Quarterly Bulletin of Cocoa Statistics of the International Cocoa Organization, issues of August 2024, May 2025 and November 2025. The company figures are from the annual accounts of Hershey, Mondelez and Barry Callebaut for the fiscal years 2015 to 2025, read through FinancialModelingPrep. The farm gate prices of Côte d'Ivoire are from the announcement of 2 April 2024.

**How the series is built:** the Pink Sheet gives the average price of each month in US dollars per kilogram. For cocoa that is the daily price of the International Cocoa Organization, an average of the nearest futures contracts in London and New York. A cocoa season runs from October to September. The fiscal years of Hershey and Mondelez end in December and that of Barry Callebaut on 31 August.

**What I did to it:** the real prices are the monthly prices corrected with US consumer prices, in dollars of December 2025. For the comparison with coffee and sugar I set each price to 100 at its own average of 2022. For the two highs I counted the months from July 1977 and January 2025 and set those months to 100. Gross margin is gross profit divided by revenue as reported. The fall in production of about 13% compares the 4.365 million tonnes of 2023/24 from the November 2025 bulletin with the 5.016 million tonnes of 2022/23 from the May 2025 bulletin.

**Limits:** monthly averages hide the highs of single trading days, which were above the monthly figures. No US consumer price index was published for October 2025, so the real price of that month uses the middle of the index of September and November. The season figures are estimates that the organization revises with every bulletin. The gross margins of Hershey and Mondelez include gains and losses on commodity derivatives, sugar, tariffs and volume next to cocoa, so the fall of 11.2 points is not all cocoa. That the fixed farm gate price slowed the response of supply is my reading, and so is the comparison with the decades after 1977.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Pink Sheet and the company accounts directly ([Economics docs](/projects/financetoolkit/docs/economics), [gross margin](/projects/financetoolkit/docs/ratios/gross-margin)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** International Cocoa Organization, "[November 2025 Quarterly Bulletin of Cocoa Statistics](https://www.icco.org/november-2025-quarterly-bulletin-of-cocoa-statistics/){:target="_blank"}" (28 November 2025), for the balance of the 2023/24 and 2024/25 seasons. John Baffes and Kaltrina Temaj, "[Beverage prices surge amid supply shortfalls](https://blogs.worldbank.org/en/opendata/beverage-prices-surge-amid-supply-shortfalls){:target="_blank"}" (World Bank Data Blog, 11 March 2024), written while the price was rising. Winton, "[Cocoa's Bittersweet Bounty: 200 Years in Charts](https://winton.com/longer-view/cocoas-bittersweet-bounty){:target="_blank"}" (11 July 2017), for the price of cocoa before and after 1977.

{% include ft-charts-script.html %}
