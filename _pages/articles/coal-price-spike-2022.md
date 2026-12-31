---
title: "Coal's 2022 Price Spike: How a Fading Fuel Hit a Record"
seo_title: "Coal Price 2022: Why Coal Hit a Record Above $400 a Tonne"
date: 2037-06-16 15:00:00 +0200
last_modified_at: 2037-06-16
permalink: /articles/coal-price-spike-2022
excerpt: "Between September 2020 and September 2022 the price of Australian coal rose almost eightfold, to $431 a tonne, more than twice its 2008 high. China's power shortage started it, and Europe's gas crisis made coal the cheap fuel again."
description: "Coal's 2022 price spike in data: China's power cuts, Europe's gas crisis and the ban on Russian coal took Australian coal to $431 a tonne, and what happened after."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For ten years coal had been the fuel the world was meant to leave behind. Then a power shortage in China and a war in Europe made it the one fuel power stations could still afford."
cover:
  image: /assets/images/articles/coal-price-spike-2022/cover.jpg
  alt: "The coal yard of the Mehrum power station on the Mittelland Canal in Germany, with a large steel gantry over black heaps of coal and wind turbines behind it."
  credit: "Coal harbour of the Mehrum power station, Andreas Huber, CC BY-SA 4.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Kohlehl%C3%A4nde_des_Kraftwerks_Mehrum_.jpg"
  position: "50% 45%"
  creator: "Andreas Huber"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In the summer of 2022 the German government brought two old coal power stations back to the electricity market, Mehrum near Hanover and Heyden 4 in Westphalia, so that less gas would be burned before the winter.[^bmwk] Both had been set aside as a reserve, on their way to closing. Across the world, buyers were paying more for coal than ever. In September a tonne shipped from Newcastle in Australia cost $431 on average, eight times what it had cost two years earlier, in the middle of the pandemic.

How did a fuel that governments and banks had been turning away from end up at a record? A power shortage in China in 2021 started the rise. Then Russia's invasion of Ukraine in February 2022 made gas so expensive, and Russian coal so hard to buy, that coal became the cheap fuel again for power stations that could switch. The episode shows how much the price of one fuel depends on the price of the fuel next to it. I follow it in the World Bank's monthly prices of coal and gas from 1970 to 2025.

## Coal Looked Like a Fuel on Its Way Out

Coal had already had one boom. In the 2000s China built power stations and steel mills at a pace the world had never seen, and in the summer of 2008, just before the financial crisis, the price of coal reached a high that, in dollars of the day, held until 2021. It came back after the crisis, but then China's growth slowed, and in 2015 almost every country agreed in Paris to cut its emissions. The price slid for years:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")

# in dollars of December 2025, deflated with US consumer prices
real = economics.get_commodity_prices(commodity="Coal Australian", deflate_with="United States")
real.index = real.index.astype(str)

high_of_2008 = real.loc["2008-07", "Coal Australian"]
record_of_2022 = real.loc["2022-09", "Coal Australian"]
december_2025 = real.loc["2025-12", "Coal Australian"]
```
{% endcapture %}
{% include ft-chart.html id="cps-real" src="/assets/data/article-charts.json" label="Real price of Australian coal in US dollars per tonne, in dollars of December 2025, 1970 to 2020 and 1970 to 2025" code=code_real mcp="Using the World Bank commodity price data deflated with US consumer prices, what was the monthly real price of Australian coal from 1970 to 2025, and how did July 2008, August 2020, September 2022 and December 2025 compare?" %}

**Between early 2011 and early 2016 the price of coal fell by almost two thirds.**

After 2016, when China cut back its own mines, the price more than doubled again in real terms, and then the pandemic pushed it down once more. In August 2020 a tonne cost about $50 in dollars of the day, with factories closed and fewer ships at sea. Mining companies had little reason to open new pits for a fuel with that price and that future. So when demand came back, there were no spare mines to meet it.

## China Ran Short, Then the War Came

The first shortage came in China, which burns about half of the world's coal. In 2021 its factories were busy again with orders from abroad, and power demand rose faster than its mines could keep up. Supplies had been disrupted during the pandemic, tighter emissions rules held back output, and China had stopped buying Australian coal during a trade dispute with Canberra. Electricity prices in China are capped, so power stations that had to pay more for coal lost money on every unit they sold. In September 2021 many provinces rationed power, and factories and even homes went dark for hours.[^aljazeera] The world price rose with each step:

{% capture code_spike %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

coal = economics.get_commodity_prices(commodity="Coal Australian")
coal.index = coal.index.astype(str)
coal = coal.loc["2020-01":"2022-12"]

rise = coal.loc["2022-09", "Coal Australian"] / coal.loc["2020-09", "Coal Australian"]
```
{% endcapture %}
{% include ft-chart.html id="cps-spike" src="/assets/data/article-charts.json" label="Price of Australian coal in US dollars per tonne, monthly, January 2020 to December 2022" code=code_spike mcp="Using the World Bank commodity price data, what was the monthly price of Australian coal from January 2020 to December 2022, and how many times higher was September 2022 than September 2020?" %}

In October 2021 the authorities told the mines of Inner Mongolia and other coal regions to dig far more,[^caixin] and the world price fell by almost a third within a month. It rose again in the new year. On the first day of 2022 Indonesia, the world's largest coal exporter, banned coal exports for January to keep enough for its own power stations, with exceptions from the middle of the month.[^indonesia] Then Russian troops crossed into Ukraine. In March 2022 the price rose by more than two fifths.

**By September 2022 the price of coal was more than twice its 2008 high, and almost twice that high after inflation.**

## Gas Made Coal the Cheap Fuel

Most of the coal the war cut off was Russian coal bound for Europe. The larger effect came through gas. Russia cut its pipeline deliveries to Europe through 2022, and the price of gas in Europe rose to many times its normal level (the story of [Europe's 2022 gas price spike](/articles/europe-gas-prices-2022)). Coal had been cheaper than gas for the same heat for years, but in Europe the cost of carbon permits and the lower efficiency of coal plants had cancelled most of that advantage. In 2022 the gap grew too wide for that. Power stations that could burn either fuel moved to coal, and so did Asian buyers who would otherwise have bought shipped gas. Measured by the heat a fuel gives, the gap between the two grew far beyond anything of the years before:

{% capture code_gas %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Coal Australian", "Natural gas Europe"])
prices.index = prices.index.astype(str)
prices = prices.loc["2016-01":"2023-12"]

# a tonne of 6,000 kcal/kg coal holds about 23.8 million British thermal units
prices["Coal Australian"] = prices["Coal Australian"] / (6000 * 4.1868 / 1.055056 / 1000)
gas_to_coal = prices["Natural gas Europe"] / prices["Coal Australian"]
```
{% endcapture %}
{% include ft-chart.html id="cps-gas" src="/assets/data/article-charts.json" label="Prices of Australian coal and European gas in US dollars per million British thermal units, monthly, January 2016 to December 2023" code=code_gas mcp="Using the World Bank commodity price data, what were the monthly prices of Australian coal and European natural gas from January 2016 to December 2023, with coal converted to dollars per million British thermal units at 23.8 per tonne, and how many times the coal price was gas in August 2022?" %}

**In August 2022 gas in Europe cost about four times as much as coal for the same heat, against less than twice as much in the years before 2020.**

Europe had also cut itself off from its main supplier of coal. In April 2022 the European Union agreed to stop buying Russian coal, which had made up more than half of its hard coal imports, with the ban in force from August.[^ec][^eurostat] Its power stations had to find coal elsewhere, in competition with buyers in Asia. Over the whole year the world burned more coal than ever before, more than 8 billion tonnes.[^iea]

Gas doesn't explain all of it, though. It cost most compared with coal in December 2021, before the war began, and after August 2022 European gas fell by almost half in two months while coal stayed above $340 a tonne until the end of the year. My reading is that buyers who had lost Russian coal were still filling their stocks for the winter. The price data shows the timing, not the cause.

## Then and Now: When Gas Rose Again, Coal Fell

The price of coal came down as fast as it had gone up. China mined 4.76 billion tonnes in 2024, slightly more than the year before,[^nbs] and Europe's gas prices settled at a lower level once it had replaced Russian pipeline gas with shipped gas. In the second half of 2024 European gas became more expensive again, and at the end of the year the last Russian gas through Ukraine stopped. The rise was about the same size as the one of early 2021, before China's power cuts. This time coal went the other way:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Coal Australian", "Natural gas Europe"])
prices.index = prices.index.astype(str)

# each price against its own price in the first month = 100
early_2021 = prices.loc["2021-01":"2021-06"] / prices.loc["2021-01"] * 100
winter_2024 = prices.loc["2024-07":"2025-02"] / prices.loc["2024-07"] * 100
```
{% endcapture %}
{% include ft-chart.html id="cps-then-now" src="/assets/data/article-charts.json" label="Prices of Australian coal and European gas, first month = 100, January to June 2021 and July 2024 to February 2025" code=code_then_now mcp="Using the World Bank commodity price data, how did the monthly prices of Australian coal and European natural gas move from January to June 2021 and from July 2024 to February 2025, with the first month of each period set to 100?" %}

**Gas rose by about half both times, but coal rose by half in 2021 and fell by about a fifth in the winter of 2024-25.**

In 2021 coal was already short, so both fuels rose together. By 2024 China's mines were producing far more, and, as I read it, Europe had fewer coal plants left to switch to. Where does it stand? In December 2025 a tonne of Australian coal cost $108, a quarter of the record. After inflation that is about what it cost in the late 2010s, before the shortage began.

For anyone who follows energy markets, the lesson is to watch coal through the fuels around it: the price of gas per unit of heat compared with coal, China's monthly mine output and imports, and how much coal power stations hold in stock. With room in those, gas can rise without taking coal along, as in the winter of 2024-25. Without it, as in 2021 and 2022, the two rise together.

[^bmwk]: [Federal Ministry for Economic Affairs and Climate Action, "Cabinet boosts crisis-preparedness for the coming winter", 28 September 2022](https://www.bundeswirtschaftsministerium.de/Redaktion/EN/Pressemitteilungen/2022/09/20220928-cabinet-boosts-crisis-preparedness-for-the-coming-winter.html){:target="_blank"}
[^aljazeera]: [Al Jazeera, "'Unprecedented' power cuts in China hits homes, factories", 28 September 2021](https://www.aljazeera.com/news/2021/9/28/chinas-northeast-suffers-power-crunch){:target="_blank"}
[^caixin]: [Caixin Global, "Inner Mongolia Coal Mines Ordered to Boost Production by 55%", 8 October 2021](https://www.caixinglobal.com/2021-10-08/inner-mongolia-coal-mines-ordered-to-boost-production-by-55-101784148.html){:target="_blank"}
[^indonesia]: [International Energy Agency, "Re-opening of the Coal Export", policy database](https://www.iea.org/policies/18700-re-opening-of-the-coal-export){:target="_blank"}
[^ec]: [European Commission, "Ukraine: EU agrees fifth package of restrictive measures against Russia", 8 April 2022](https://enlargement.ec.europa.eu/news/ukraine-eu-agrees-fifth-package-restrictive-measures-against-russia-2022-04-08_en){:target="_blank"}
[^eurostat]: [Eurostat, "Coal production and consumption see rebound in 2021", 2 May 2022](https://ec.europa.eu/eurostat/web/products-eurostat-news/-/ddn-20220502-2){:target="_blank"}
[^iea]: [International Energy Agency, "Coal Market Update, July 2023: Demand"](https://www.iea.org/reports/coal-market-update-july-2023/demand){:target="_blank"}
[^nbs]: [National Bureau of Statistics of China, "Energy Production in December 2024", 18 January 2025](https://www.stats.gov.cn/english/PressRelease/202501/t20250124_1958444.html){:target="_blank"}

### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet) for Australian coal and European gas, 1970 to 2025, and the US consumer price index of the Bureau of Labor Statistics. The events come from the sources listed above.

**How the series is built:** Australian coal is the price of thermal coal (coal burned in power stations) shipped from Newcastle, in US dollars per tonne, as a monthly average. It is the main benchmark for buyers in Asia. Its grade changed twice, from 6,667 kilocalories per kilogram to 6,300 in 2002 and to 6,000 in 2015, and from February 2022 the World Bank uses the futures price instead of the spot price. European gas is the price at the Dutch TTF hub, in dollars per million British thermal units, a series that starts in April 2015.

**What I did to it:** the real price multiplies each month's price by the US consumer price index of December 2025 and divides it by the index of that month. October 2025 has no consumer price index and is left empty. To compare coal and gas by the heat they give, the coal price per tonne is divided by 23.8, the million British thermal units in a tonne of coal of 6,000 kilocalories per kilogram. For the Then and Now comparison each price is set to 100 in the first month of each period.

**Limits:** these are world benchmark prices. Power stations in Europe bought coal delivered to Rotterdam, Amsterdam and Antwerp and paid for carbon permits on top, and a gas plant turns more of its heat into electricity than a coal plant, so the gap in what each fuel cost per unit of power was smaller than the gap in heat. The data shows when prices moved, not how much each cause added, and the weight given to China, the war and the gas price in the text is a reading of the timing.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** the International Energy Agency, "[Coal 2022](https://www.iea.org/reports/coal-2022){:target="_blank"}" (December 2022), on demand, supply and prices in the year of the record. The Eurostat note "[Coal production and consumption see rebound in 2021](https://ec.europa.eu/eurostat/web/products-eurostat-news/-/ddn-20220502-2){:target="_blank"}" (May 2022), on how much of Europe's coal came from Russia before the ban.

{% include ft-charts-script.html %}
