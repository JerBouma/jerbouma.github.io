---
title: "Ever Given: What Six Days in the Suez Canal Cost Trade"
seo_title: "Ever Given and the Suez Canal: The Economic Impact"
date: 2028-01-11 15:00:00 +0100
last_modified_at: 2027-06-22
permalink: /articles/ever-given-suez-canal-blockage
excerpt: "In March 2021 a container ship ran aground across the Suez Canal and stopped the short route between Asia and Europe for six days. The cargo arrived late, and the queue took less than two weeks to clear."
description: "The economic impact of the Ever Given: Suez Canal transits fell from 55 ships a day to 2 and 14.1 million tonnes of cargo waited. By 9 April 2021 it had all passed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the spring of 2021, with supply chains already stretched by the pandemic, one ship closed the Suez Canal for almost a week. The world watched the salvage, and the ship counts show what it did to trade."
cover:
  image: /assets/images/articles/ever-given-suez-canal-blockage/cover.jpg
  alt: "A photo from orbit of the container ship Ever Given lying diagonally across the Suez Canal, with farmland on one bank and desert on the other."
  credit: "The Ever Given in the Suez Canal seen from the International Space Station, 27 March 2021, NASA, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Ever_Given_in_Suez_Canal_viewed_from_ISS.jpg"
  position: "50% 50%"
  creator: "NASA"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In March 2021 the world was a year into the pandemic. People who could not travel or eat out spent their money on goods instead, and ships and ports had trouble keeping up. Many of those goods came from Asia to Europe through the Suez Canal in Egypt, a shortcut that container shipping has relied on more and more since the trade grew so quickly [after China joined the WTO in 2001](/articles/china-wto-accession). On a windy Tuesday morning that month, a single ship closed it. This is the story of what six days without the canal did to world trade, and of why a far longer disruption a few years later played out so differently.

## A Giant Ship Ran Aground in a Dust Storm

The Ever Given, a fully laden container ship 400 metres long, lost its steering in high winds and a dust storm and ran aground diagonally across the single-lane southern stretch of the canal.[^aground] It was leased by the Taiwanese line Evergreen and owned by the Japanese company Shoei Kisen, and tugboats and the Dutch salvage firm Smit were brought in to move it. The number of ships that passed the canal on each day of March and April 2021, with the main ship types in the second tab:

{% capture code_transits %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2024-12-31")

suez = economics.get_chokepoint_transits(chokepoints="Suez Canal")
suez.index = suez.index.astype(str)

# the ordinary day: the average of 1 January to 22 March 2021
normal = suez.loc["2021-01-01":"2021-03-22"].mean()

transits = suez.loc["2021-03-01":"2021-04-30", ["Total", "Container", "Tanker", "Dry Bulk"]]

# the five days the canal was fully closed, and the days of catching up
closed = transits.loc["2021-03-24":"2021-03-28", "Total"].sum()
catching_up = transits.loc["2021-03-30":"2021-04-11", "Total"].mean()
```
{% endcapture %}
{% include ft-chart.html id="eg-transits" src="/assets/data/article-charts.json" label="Ships through the Suez Canal per day, March and April 2021" code=code_transits mcp="Using the IMF PortWatch chokepoint transits, how many ships passed the Suez Canal on each day from 1 March to 30 April 2021, in total and for container ships, tankers and dry bulk carriers, and what was the daily average from 1 January to 22 March 2021?" %}

**Within two days the traffic through the canal had all but stopped.**

On an ordinary day of that winter about 55 ships went through the canal, and on the worst day only two did. Meanwhile a queue grew at both ends of the canal: tankers with oil and gas from the Middle East for Europe, bulk carriers, and container ships with the furniture, clothes and supermarket goods that China sends to Europe through the canal.[^freed] Every day the ship stayed put, the owners of those cargoes had to decide whether to keep waiting or to send their ship the long way around Africa.

## Tugs, Dredgers and a High Tide Set It Free

Unloading the ship's containers one by one would have taken far longer, so the salvage teams tried without it. Dredgers sucked sand and mud from under the bow, tugboats pushed and pulled for five days, and on Monday 29 March, helped by the peak of the high tide, they wrenched the ship free.[^freed] By then hundreds of ships were waiting, and dozens had already set off around the Cape of Good Hope, a detour of some two weeks. A count of ships treats a small vessel and a 400-metre container ship alike, so the better measure of what waited is the cargo, which PortWatch estimates for every ship from its capacity and how deep it lies in the water. The cargo per day, and in the other tabs how far the canal fell behind a normal stretch, in tonnes and in ships, after the Ever Given ran aground:

{% capture code_backlog %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2024-12-31")

ships = economics.get_chokepoint_transits(chokepoints="Suez Canal")
tonnes = economics.get_chokepoint_transits(chokepoints="Suez Canal", measure="trade_volume") / 1e6
ships.index, tonnes.index = ships.index.astype(str), tonnes.index.astype(str)

cargo = tonnes.loc["2021-03-01":"2021-04-30", "Total"]


def shortfall(series):
    # what passed minus the average day of 1 January to 22 March 2021, added up from 23 March
    normal = series.loc["2021-01-01":"2021-03-22"].mean()
    return (series - normal).loc["2021-03-23":"2021-04-30"].cumsum()


running = pd.DataFrame({"Ships": shortfall(ships["Total"]), "Millions of tonnes": shortfall(tonnes["Total"])})

# the shortfall on 29 March 2021 by ship type
by_type = pd.Series({kind: shortfall(ships[kind]).loc["2021-03-29"] for kind in ["Container", "Tanker", "Dry Bulk"]})
```
{% endcapture %}
{% include ft-chart.html id="eg-backlog" src="/assets/data/article-charts.json" label="Estimated cargo through the Suez Canal per day, and the running shortfall in cargo and ships since 23 March 2021" code=code_backlog mcp="Using the IMF PortWatch chokepoint transits with the trade volume measure, how many tonnes of cargo passed the Suez Canal on each day from 1 March to 30 April 2021, what was the daily average from 1 January to 22 March 2021, and on which day after 23 March 2021 had the cumulative shortfall against that average been made up?" %}

**Close to six days of cargo was held up, and eleven days after the ship came free all of it had passed.**

Once the canal reopened it ran far above its usual pace, with about a third more ships a day than normal for almost two weeks, and some of the busiest days in the data. The container ships went first and the tankers and bulk carriers followed. The cargo had caught up while the number of ships was still short, which means that the ships let through in those days were larger or fuller than usual.

## A Headline Figure for Goods That Were Only Late

While the ship was still stuck, a figure went around the news that the blockage held up $9.6 billion of trade a day. It came from Lloyd's List, the shipping journal, which itself called its numbers rough calculations.[^lloyds] Whatever the exact value was, those goods all reached their buyers, only later than planned. The delay cost their owners extra ship hire, fuel and missed deliveries, which the ship counts can't measure. Most trade statistics are monthly, and there the episode is even harder to find. The average number of ships per day in each month, for the canal and for the route around the Cape:

{% capture code_monthly %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2024-12-31")

routes = economics.get_chokepoint_transits(chokepoints=["Suez Canal", "Cape of Good Hope"])
routes = routes.xs("Total", axis=1, level=1)
routes.index = routes.index.astype(str)

# the average number of ships per day in each month
per_day = routes.groupby(routes.index.str[:7]).mean().loc["2019-01":"2022-12"]

# March and April 2021 taken together
two_months = routes.loc["2021-03-01":"2021-04-30", "Suez Canal"].mean()
```
{% endcapture %}
{% include ft-chart.html id="eg-monthly" src="/assets/data/article-charts.json" label="Average number of ships per day through the Suez Canal and around the Cape of Good Hope, monthly, 2019 to 2022" code=code_monthly mcp="Using the IMF PortWatch chokepoint transits, what was the average number of ships per day through the Suez Canal and around the Cape of Good Hope in each month from January 2019 to December 2022, and how did March and April 2021 compare with the months around them?" %}

**Over March and April together the canal handled about as many ships as in the weeks before the blockage.**

A weak March and a strong April cancel each other out, and someone who reads only the monthly numbers would hardly know that the canal was closed for most of a week. The Cape route did carry a few more ships a day in those months, but it moves by that much in months without any blockage, so I would not put a number on how many ships went round.

## The Real Strain Was Already in the Ports

The ship counts show that the cargo got through. They can't show what happened when it arrived, a week late and all at once, in ports that were busy to begin with. The Global Supply Chain Pressure Index of the Federal Reserve Bank of New York measures that wider strain. It combines the cost of shipping by sea and air with the delivery times, backlogs and stocks that manufacturers report. It is expressed in standard deviations, a measure of how far a month lies from the long-run average, so zero is normal and a higher number means more strain. The index around the blockage, and since 1998 in the second tab:

{% capture code_pressure %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1998-01-01", end_date="2024-12-31")

pressure = economics.get_supply_chain_pressure_index()
pressure.index = pressure.index.astype(str)
pressure = pressure.loc["1998-01":"2023-12", "World"]

# the highest month before 2020, and the highest of all
before_2020 = pressure.loc[:"2019-12"].idxmax(), pressure.loc[:"2019-12"].max()
peak = pressure.idxmax(), pressure.max()
```
{% endcapture %}
{% include ft-chart.html id="eg-pressure" src="/assets/data/article-charts.json" label="Global Supply Chain Pressure Index, 2019 to 2023 and since 1998" code=code_pressure mcp="What was the New York Fed Global Supply Chain Pressure Index in each month from January 2019 to December 2023, what was its highest value before 2020 and in which month, and when did it peak?" %}

**In the month before the Ever Given ran aground, supply chains were already under more strain than in any month before 2020.**

The previous high had come in the spring of 2011, after the earthquake and tsunami in Japan disrupted its factories and the suppliers around them. In 2021 the index kept rising after the blockage and only peaked at the end of the year, at more than twice its level of the month before the Ever Given ran aground. Some of the rise in the spring may well be the Ever Given's, because a week's worth of delayed ships reached European ports within a few days. But the index had been climbing since the autumn of 2020 and went on climbing for months after the queue at the canal was gone, and the spring of 2021 looks like the months around it. That is only my reading, because a monthly index built from 27 series can't separate one week at one canal from everything else that went on in 2021.

## Then and Now: In 2024 the Ships Stayed Away for a Year

Less than three years later the canal lost its ships in a very different way. In November 2023, weeks after the war in Gaza began, the Houthi rebels in Yemen started to attack merchant ships in the Red Sea, the approach to the canal from the south, and said they would go on until food and medicine reached Gaza. In December the large container lines, Maersk and Hapag-Lloyd among them, stopped sending their ships through.[^houthi] They sailed around the Cape instead, which an IMF analysis found added ten days or more to the average delivery.[^imf] Ships per day through the canal and around the Cape in 2023 and 2024, in the second tab from 2019 to December 2025, and in the third the pressure index:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

routes = economics.get_chokepoint_transits(chokepoints=["Suez Canal", "Cape of Good Hope"])
routes = routes.xs("Total", axis=1, level=1)
routes.index = routes.index.astype(str)

# the average number of ships per day, by month and by year
monthly = routes.groupby(routes.index.str[:7]).mean()
per_day = monthly.loc["2023-01":"2024-12"]  # the first tab
since_2019 = monthly.loc["2019-01":"2025-12"]  # the second tab
per_year = routes.groupby(routes.index.str[:4]).mean().loc["2023":"2025"]

# how many fewer ships passed the canal in 2024 than in 2023
fewer = routes["Suez Canal"].groupby(routes.index.str[:4]).sum().loc["2023":"2024"].diff().iloc[-1]

pressure = economics.get_supply_chain_pressure_index()
pressure.index = pressure.index.astype(str)
pressure = pressure.loc["2023-01":"2024-12"]
```
{% endcapture %}
{% include ft-chart.html id="eg-then-now" src="/assets/data/article-charts.json" label="Ships per day through the Suez Canal and around the Cape of Good Hope, 2023 to 2024 and 2019 to 2025, and the Global Supply Chain Pressure Index, 2023 and 2024" code=code_then_now mcp="Using the IMF PortWatch chokepoint transits, what was the average number of ships per day through the Suez Canal and around the Cape of Good Hope in each month from January 2019 to December 2025 and on average in 2023, 2024 and 2025, and what was the New York Fed Global Supply Chain Pressure Index in each month of 2024?" %}

**In 2024 the canal lost nearly half of its ships, and this time there was no queue to make up.**

The ships had taken the long way round, so nothing was waiting at either end, and the Cape route carried about three quarters more ships than the year before. Most of them did not come back. In December 2025 the canal still handled little more than half the ships of 2023, and the route around Africa was still far busier than before the attacks. Over 2024 as a whole the canal missed about 12,400 ships. At the worst moment of the Ever Given's six days, it was 270 ships behind.

Yet the pressure index stayed close to its long-run average through 2024, whereas in 2021 it had reached a record. My reading is that the state of the system counted for more than the size of the disruption. In 2021 demand for goods was high and ports and ships were full, so there was no room to absorb a week's delay. In 2024 there were enough ships to sail the longer route. The data shows both outcomes, but it can't prove that explanation.

For a disruption at a chokepoint, a narrow passage that many ships depend on, I would watch the daily ship counts, which show within days whether ships are waiting or leaving, and the count on the other route, which shows which of the two it is. Next to that, the pressure index from before the event gives an idea of how much slack there is to absorb it.

[^aground]: [Al Jazeera, live coverage of the Suez Canal blockage, 25 March 2021](https://www.aljazeera.com/economy/2021/3/25/suez-canal-still-blocked-causing-massive-shipping-jam-live){:target="_blank"}
[^freed]: [PBS NewsHour (Associated Press), "Giant container ship that blocked Suez Canal is set free", 29 March 2021](https://www.pbs.org/newshour/world/giant-container-ship-that-blocked-suez-canal-is-set-free){:target="_blank"}
[^lloyds]: [Al Jazeera (Bloomberg), "Suez blockage seen halting $9.6bn a day of ship traffic", 25 March 2021](https://www.aljazeera.com/economy/2021/3/25/suez-blockage-seen-halting-9-6-billion-a-day-of-ship-traffic){:target="_blank"}
[^houthi]: [Al Jazeera, "Shipping companies pause Red Sea journeys after Houthi attacks", 15 December 2023](https://www.aljazeera.com/news/2023/12/15/yemen-rebels-hit-cargo-ship-in-latest-red-sea-attack){:target="_blank"}
[^imf]: [IMF Blog, "Red Sea Attacks Disrupt Global Trade", 7 March 2024](https://www.imf.org/en/Blogs/Articles/2024/03/07/Red-Sea-Attacks-Disrupt-Global-Trade){:target="_blank"}

### Data and method

**Source:** IMF PortWatch, "[Daily Chokepoint Transit Calls and Trade Volume Estimates](https://portwatch.imf.org/pages/chokepoints){:target="_blank"}", for the Suez Canal and the Cape of Good Hope, 1 January 2019 to 31 December 2025; and the Federal Reserve Bank of New York's [Global Supply Chain Pressure Index](https://www.newyorkfed.org/research/policy/gscpi){:target="_blank"}, January 1998 to December 2024.

**How the series is built:** PortWatch reads the transits from the position signals that ships broadcast, collected by satellite. A ship is counted once when it crosses the boundary drawn around a chokepoint, on that day in UTC. Its cargo is estimated as its carrying capacity times a load factor derived from its draft. The pressure index is the common component of 27 series on transport costs and manufacturers' delivery times, backlogs and stocks, after the part explained by demand is removed.

**What I did to it:** I took the average of 1 January to 22 March 2021 as the ordinary day (55.0 ships and 2.48 million tonnes), subtracted it from each day from 23 March 2021 and added up the differences for the running shortfall. For the monthly charts I divided each month's transits by its number of days. The pressure index is used as published.

**Limits:** the ordinary day is an average of eleven weeks in which daily counts ran from 40 to 69 ships, so a shortfall of a few dozen ships is within the noise. After 11 April 2021 the count also drifted a little below that average again. The tonnes are estimates and say nothing about the value of the cargo or about what the delay cost its owners in charter, fuel and late deliveries. The New York Fed estimates the whole index again with each release, so its monthly values can shift by a few hundredths. The reasons I give for the difference between 2021 and 2024 are a reading and are not tested here.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Serkan Arslanalp, Robin Koepke and Jasper Verschuur, "[Tracking Trade from Space: An Application to Pacific Island Countries](https://www.imf.org/en/Publications/WP/Issues/2021/08/20/Tracking-Trade-from-Space-An-Application-to-Pacific-Island-Countries-464345){:target="_blank"}" (IMF Working Paper, 2021), the method behind the ship counts. Gianluca Benigno, Julian di Giovanni, Jan J. J. Groen and Adam I. Noble, "[The GSCPI: A New Barometer of Global Supply Chain Pressures](https://www.newyorkfed.org/research/staff_reports/sr1017){:target="_blank"}" (Federal Reserve Bank of New York Staff Report 1017, 2022). Parisa Kamali, Robin Koepke, Alessandra Sozzi and Jasper Verschuur, "[Red Sea Attacks Disrupt Global Trade](https://www.imf.org/en/Blogs/Articles/2024/03/07/Red-Sea-Attacks-Disrupt-Global-Trade){:target="_blank"}" (IMF Blog, 7 March 2024).

{% include ft-charts-script.html %}
