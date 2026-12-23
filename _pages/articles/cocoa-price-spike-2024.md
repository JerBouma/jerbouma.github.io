---
title: "Cocoa Price Spike 2024: Four Times the Price in Two Years"
date: 2033-08-02 15:00:00 +0200
last_modified_at: 2031-05-06
permalink: /articles/cocoa-price-spike-2024
excerpt: "One wet season in West Africa was enough to send cocoa to a record and leave the chocolate makers with the bill a year later. Then the price started to come down again."
description: "The cocoa price spike of 2024 in data: from $2.51 a kilogram in December 2022 to a record $10.75 in January 2025, what it cost chocolate makers and how it compares with 1977."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Most of the world's cocoa grows on small farms in a handful of countries in West Africa. In 2023 the weather there turned against the crop, and the price of chocolate's main ingredient went somewhere it had never been."
cover:
  image: /assets/images/articles/cocoa-price-spike-2024/cover.jpg
  alt: "A black and white photograph from 1909 of cocoa beans spread out to dry on mats and raised wooden tables in front of sheds with tin roofs on a plantation in Côte d'Ivoire."
  credit: "Cocoa beans drying on a plantation in Côte d'Ivoire, 1909, Bibliothèque nationale de France, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:S%C3%A9chage_naturel_des_f%C3%A8ves_de_cacao_dans_une_plantation_de_cacaoyers_en_C%C3%B4te_d%27Ivoire_-_btv1b101027277.jpg"
  position: "50% 60%"
  creator: "Bibliothèque nationale de France"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

For years cocoa was one of the quieter things to follow on a commodity screen. A kilogram of beans cost somewhere between two and three dollars, and the chocolate makers that buy most of the world's crop planned their prices and promotions around that. The largest supplier by far is Côte d'Ivoire, where the government sells the harvest in advance and tells farmers at the start of each season what they will be paid. This is the story of what one poor harvest there did to the price of a crop that grows in so few places, and of who ended up paying for it.

## One Wet Season in West Africa

The trouble started with the weather. Heavy rains linked to El Niño, the warming of the Pacific that upsets weather far beyond it, fell on the cocoa regions of Côte d'Ivoire, and the World Bank's commodity economists put the shortfall in the harvest down to them.[^rains] Disease spread in the wet orchards as well, and by the spring of 2024 the Ivorian authorities had sold far less of the main crop in advance than in a usual year.[^ivory] Over 2023 the price crept up, and early in 2024 it passed the record set in the summer of 1977, the peak of the last great cocoa boom, after which it climbed far faster. The monthly average price of cocoa since 2020:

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

**In little more than two years cocoa became about four times as expensive.**

The world harvest of the season from October 2023 to September 2024 was about 13% smaller than the one before. The factories that grind beans into cocoa butter and powder did not cut back as fast, because the chocolate in the shops had been planned and sold long before. So the world used more cocoa than it grew, and the difference came out of the warehouses. By the end of the season the stocks, measured against the beans ground in a year, were the thinnest the International Cocoa Organization had seen in 45 years.[^icco-aug] With so little left to draw on, the price had to rise until somebody used less, and people who make chocolate do not use less quickly. The climb came in two waves: one in the spring of 2024 that more than doubled the price in a few months, and a second one in the autumn that ran to the high of January 2025.

## A Rise That Belonged to Cocoa Alone

After a rise this large, the question is whether it was really about cocoa, or about something wider, such as a weak dollar or money flowing into farm commodities in general. Coffee and sugar are the natural comparison: tropical crops, traded on the same exchanges and bought by the same food companies. All three, each against its own average of 2022:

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

**Coffee and sugar, bought by the same food companies, did not follow.**

Sugar ended up cheaper than it had been before cocoa began to rise. Coffee did climb to a record of its own, with problems in its growing regions. But it rose above its level of 2022 more than a year after cocoa had, and by much less. That points back to how cocoa is grown. A young cocoa tree needs several years before it carries a full crop, so a high price cannot bring new beans within a season the way it can for wheat or maize.

Next to that, the farmers in the largest producing country did not see the world price. In April 2024, with the price in London and New York already near four times its old level, the government of Côte d'Ivoire raised the farm gate price, what farmers are paid for their beans, by half for the smaller mid-season crop, to a level its minister called the highest in the history of the sector.[^ivory] A farmer paid half more has far less reason to plant new trees or spend on fertiliser than one paid four times as much. That is my reading of why the market price had to do all the work, although the data here only shows prices and says nothing about what farmers planted.

## The Bill Reached the Chocolate Makers a Year Late

Chocolate makers buy their beans months ahead and protect themselves against price swings with futures contracts, agreements to buy or sell later at a price fixed now, so a jump in the bean price shows up in their accounts late. The measure to watch is the gross margin: what is left of each dollar of sales after paying for the ingredients and making the product. It shows how much of a higher cost a company passed on to its customers. Three companies with different places in the chain:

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

**Of each dollar of sales, Hershey kept about 45 cents after its production costs in 2023 and about 34 cents in 2025.**

In 2024, the year of the spike, the margins of Hershey and Mondelez went up, which surprised me at first. The beans in that year's chocolate had been bought at the old prices, and the futures the companies held gained in value as the market rose. The cost arrived in 2025, when the price of cocoa was already falling. Hershey named higher commodity costs first among the reasons for its weaker year, next to tariffs and lower volumes.[^hershey]

Barry Callebaut, the Swiss company that grinds beans and sells chocolate to food makers, shows another way to sit in the chain. It sells at prices that follow the cost of cocoa, so its revenue rose by about three quarters in two years while its gross profit hardly changed. Its margin fell as well, without the company earning less on what it sold, because the same profit was divided by a much larger revenue. So a falling margin meant a squeeze at Hershey, while at Barry Callebaut it mostly reflected higher cocoa costs passed on in its prices. The margin alone does not tell the two apart.

## Then and Now: The Boom of 1977 Ended in Decades of Cheap Cocoa

The record of January 2025 does not allow for inflation, and a dollar of 1977 bought far more than a dollar of 2025. The two highs, corrected for US consumer prices and counted in months from their highest month:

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

**Corrected for inflation, the high of 2025 was less than half that of 1977.**

Both rises looked alike on the way up. On the way down this one went faster. After 1977 the price fell, bounced back for a while and took almost three years to lose half its real value. This time the next season brought relief within months: the harvest recovered, buyers used less, and the International Cocoa Organization counted a small surplus for the season that ended in September 2025.[^icco-nov] In December 2025 cocoa averaged $5.78 a kilogram, almost half below its high and still a little more than twice what it had cost three years earlier.

What happened after 1977 is worth keeping in mind. The high prices of the 1970s brought new planting, and for more than two decades the real price fell with few breaks, until by 2000 it was a small fraction of its old level. Producers had agreed on an international cocoa agreement with a buffer stock that was meant to hold the price up, and its money ran out once the price fell and it had to buy up the surplus,[^winton] much like the stock [that failed in tin in 1985](/articles/tin-crisis-1985). At these prices I would expect cocoa to be planted in more places again, as it was then.

For anyone who follows a crop like this, a few series carry most of the story. The stocks against a year's grinding show how short the market is, although the figure for a season comes late: the 45-year low was published in August 2024, after the price had more than doubled. The gap between the farm gate price and the world price decides how fast growers respond, and the margins of the buyers show the cost, a year late. The comparison with 1977 assumes that new supply arrives as it did then. If the trees planted at these prices fail to bear, it will not hold.

[^rains]: [World Bank Data Blog, "Beverage prices surge amid supply shortfalls", 11 March 2024](https://blogs.worldbank.org/en/opendata/beverage-prices-surge-amid-supply-shortfalls){:target="_blank"}
[^ivory]: [allAfrica, the farm gate price of Côte d'Ivoire for the mid-season crop, 2 April 2024 (in French)](https://fr.allafrica.com/stories/202404020510.html){:target="_blank"}
[^icco-aug]: [International Cocoa Organization, August 2024 Quarterly Bulletin of Cocoa Statistics](https://www.icco.org/august-2024-quarterly-bulletin-of-cocoa-statistics/){:target="_blank"}
[^icco-nov]: [International Cocoa Organization, November 2025 Quarterly Bulletin of Cocoa Statistics](https://www.icco.org/november-2025-quarterly-bulletin-of-cocoa-statistics/){:target="_blank"}
[^hershey]: [Hershey, fourth quarter and full year 2025 results](https://hershey.gcs-web.com/news-releases/news-release-details/hershey-reports-fourth-quarter-and-full-year-2025-financial/){:target="_blank"}
[^winton]: [Winton, "Cocoa's Bittersweet Bounty: 200 Years in Charts", 11 July 2017](https://winton.com/longer-view/cocoas-bittersweet-bounty){:target="_blank"}

### Data and method

**Source:** monthly prices of cocoa, arabica coffee and sugar are from the World Bank's [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), January 1960 to December 2025. Production, grindings, stocks and the surplus or deficit per season are from the Quarterly Bulletin of Cocoa Statistics of the International Cocoa Organization, issues of August 2024, May 2025 and November 2025. The company figures are from the annual accounts of Hershey, Mondelez and Barry Callebaut for the fiscal years 2015 to 2025, read through FinancialModelingPrep. The farm gate prices of Côte d'Ivoire are from the announcement of 2 April 2024.

**How the series is built:** the Pink Sheet gives the average price of each month in US dollars per kilogram. For cocoa that is the daily price of the International Cocoa Organization, an average of the nearest futures contracts in London and New York. A cocoa season runs from October to September. The fiscal years of Hershey and Mondelez end in December and that of Barry Callebaut on 31 August.

**What I did to it:** the real prices are the monthly prices corrected with US consumer prices, in dollars of December 2025. For the comparison with coffee and sugar I set each price to 100 at its own average of 2022. For the two highs I counted the months from July 1977 and January 2025 and set those months to 100. Gross margin is gross profit divided by revenue as reported. The fall in production of about 13% compares the 4.365 million tonnes of 2023/24 from the November 2025 bulletin with the 5.016 million tonnes of 2022/23 from the May 2025 bulletin.

**Limits:** monthly averages hide the highs of single trading days, which were above the monthly figures. No US consumer price index was published for October 2025, so the real price of that month uses the middle of the index of September and November. The season figures are estimates that the organization revises with every bulletin. The gross margins of Hershey and Mondelez include gains and losses on commodity derivatives, sugar, tariffs and volume next to cocoa, so the fall of 11.2 points is not all cocoa. That the fixed farm gate price slowed the response of supply is my reading, and so is the comparison with the decades after 1977.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Pink Sheet and the company accounts directly ([Economics docs](/projects/financetoolkit/docs/economics), [gross margin](/projects/financetoolkit/docs/ratios/gross-margin)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** International Cocoa Organization, "[November 2025 Quarterly Bulletin of Cocoa Statistics](https://www.icco.org/november-2025-quarterly-bulletin-of-cocoa-statistics/){:target="_blank"}" (28 November 2025), for the balance of the 2023/24 and 2024/25 seasons. John Baffes and Kaltrina Temaj, "[Beverage prices surge amid supply shortfalls](https://blogs.worldbank.org/en/opendata/beverage-prices-surge-amid-supply-shortfalls){:target="_blank"}" (World Bank Data Blog, 11 March 2024), written while the price was rising. Winton, "[Cocoa's Bittersweet Bounty: 200 Years in Charts](https://winton.com/longer-view/cocoas-bittersweet-bounty){:target="_blank"}" (11 July 2017), for the price of cocoa before and after 1977.

{% include ft-charts-script.html %}
