---
title: "Ever Given: What Six Days in the Suez Canal Cost Trade"
seo_title: "Ever Given and the Suez Canal: The Economic Impact"
date: 2027-06-22 15:00:00 +0200
last_modified_at: 2027-06-22
permalink: /articles/ever-given-suez-canal-blockage
excerpt: "When the Ever Given blocked the Suez Canal in March 2021, daily transits fell from 55 ships to 2 and about 14.1 million tonnes of cargo was held up. Eleven days after the ship was freed, all of it had passed."
description: "The economic impact of the Ever Given: Suez Canal transits fell from 55 ships a day to 2 and 14.1 million tonnes of cargo waited. By 9 April 2021 it had all passed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "One ship closed the short route between Asia and Europe for six days in March 2021. The daily ship counts show how much trade waited, and how quickly it got through afterwards."
key_points:
  - "Ships through the Suez Canal fell from an average of 55 a day to 2 on 25 March 2021, and only 44 passed in the five days from 24 to 28 March."
  - "By 29 March about 14.1 million tonnes of cargo had been held up, close to six days of normal traffic, and by 9 April 2021 all of it had passed."
  - "The delay came on top of supply chains that were already strained: the Global Supply Chain Pressure Index stood at 1.94 in February 2021, above any month before 2020, and peaked at 4.43 in December 2021."
cover:
  image: /assets/images/articles/ever-given-suez-canal-blockage/cover.jpg
  alt: "A photo from orbit of the container ship Ever Given lying diagonally across the Suez Canal, with farmland on one bank and desert on the other."
  credit: "The Ever Given in the Suez Canal seen from the International Space Station, 27 March 2021, NASA, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Ever_Given_in_Suez_Canal_viewed_from_ISS.jpg"
  position: "50% 50%"
  creator: "NASA"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 25 March 2021 two ships passed the Suez Canal. In the eleven weeks before, the average had been 55 a day.

What did six days without the canal cost world trade? Measured in cargo, less than the pictures suggested. About 14.1 million tonnes was held up while the container ship Ever Given lay across the channel, and eleven days after it was freed all of that had passed. A blockage of a few days delays trade, and the delay is made up quickly once the route opens again and the waiting ships can go through. I follow the episode with the daily ship counts of IMF PortWatch for the canal and for the route around the Cape of Good Hope, from 2019 to 2025, and with the New York Fed's Global Supply Chain Pressure Index.

## Transits Fell From 55 Ships a Day to 2

The Ever Given, a container ship 400 metres long, ran aground in the southern stretch of the canal on the morning of 23 March 2021 and was freed on 29 March. The canal is the short route between Asia and Europe, and much of what it carries is the container trade that grew so quickly [after China joined the WTO in 2001](/articles/china-wto-accession). The number of ships that passed it on each day of March and April 2021, with the main ship types in the second tab:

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

**From an average of 55 ships a day the count fell to 14 on 24 March and to 2 on 25 March, the lowest day in the data from 2019 to 2025.**

In the five days from 24 to 28 March 44 ships passed, where an ordinary five days would have brought about 275.

The ships that could not pass waited at both ends. The Suez Canal Authority put the queue at [422 ships](https://www.freightwaves.com/news/suez-canal-still-not-back-to-normal-but-its-getting-closer){:target="_blank"} when the Ever Given came free, and the shipping agent Leth Agencies counted 367 at anchor that day. The other option was the route around Africa, which adds ten days or more to the voyage, and the counts further down show that few ships took it.

Then the canal ran above its usual pace. From 30 March to 11 April it handled 73 ships a day on average, with 88 on both 3 April and 9 April. Until then the data had only one busier day, 30 January 2020, with 89.

The second tab shows the order in which the queue went through: 36 container ships on 30 March, against 17 on an ordinary day, and the tankers and bulk carriers in the days after.

## The Cargo That Waited Had Passed by 9 April

A count of ships treats a small feeder and a 400-metre container ship alike, so the better measure is the cargo. PortWatch estimates it for every ship from its capacity and how deep it lies in the water. The running shortfall is the sum, day by day from 23 March, of what passed the canal minus what passes on an ordinary day. The cargo per day, and in the other tabs the running shortfall in tonnes and in ships:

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

On an ordinary day about 2.5 million tonnes of cargo went through the canal. From 24 to 28 March it was 0.3 million tonnes a day.

**By 29 March the shortfall had grown to 14.1 million tonnes, close to six days of normal traffic, and on 9 April 2021 it was back at zero.** The largest day was 3 April, with 4.7 million tonnes. Eleven days after the ship was freed, as much cargo had passed the canal since 23 March as in any ordinary period of that length.

In ships the picture is nearly the same. The shortfall was 270 ships on 29 March, of which 88 were tankers, 84 dry bulk carriers and 74 container ships.

The shortfall in ships was down to 30 on 11 April, so the tonnes caught up before the ships did, which means that the ships that went through in those days were larger or fuller than usual.

Lloyd's List, the shipping journal, valued the traffic through the canal at $5.1 billion a day westbound and $4.5 billion eastbound, and from that came the figure of [$9.6 billion a day](https://www.aljazeera.com/economy/2021/3/25/suez-blockage-seen-halting-9-6-billion-a-day-of-ship-traffic){:target="_blank"} that was widely quoted. The journal called its own numbers rough calculations. Whatever the exact value was, those goods arrived late. The first of the waiting cargo went through on the day after the canal reopened and the last of it eleven days after.

## In the Monthly Figures the Blockage Nearly Disappears

Most trade statistics are monthly, and at that frequency the episode is hard to find. The average number of ships per day in each month, for the canal and for the route around the Cape of Good Hope:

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

The canal averaged 48.2 ships a day in March 2021, down from 56.2 in February. That was the lowest month since July 2020, in the first year of the pandemic, when 47.4 ships a day passed. April 2021 came out at 60.4, the highest month in the data up to then.

**Over March and April 2021 together the canal averaged 54.2 ships a day, against 55.0 in the weeks before the blockage.** A reader of the monthly numbers alone would see a weak month followed by a strong one and no loss.

The Cape route shows how few ships went round. It carried 46.7 ships a day in February, 48.3 in March and 52.2 in April. That is a rise of a few ships a day, and the Cape count moves by that much in months without any blockage, so I would not put a number on the diversions.

## Supply Chains Were Already More Strained Than in Any Month Before 2020

The transit counts show that the cargo got through, but they can't show what happened when it arrived, a week late and all at once, in ports that were busy to begin with. The Global Supply Chain Pressure Index of the Federal Reserve Bank of New York measures that wider strain. It combines the cost of shipping by sea and air with the delivery times, backlogs and stocks that manufacturers report, and it is expressed in standard deviations from its average. The index around the blockage, and since 1998 in the second tab:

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

**In February 2021, the month before the Ever Given ran aground, the index stood at 1.94, above any month before 2020.** The highest reading until then had been 1.55, in April 2011, the month after the earthquake and tsunami in Japan.

The index kept rising after the blockage, to 2.25 in March, 2.73 in April and 3.00 in May 2021, and it peaked at 4.43 in December 2021. Some share of that may be the Ever Given's, because a week of delayed ships reached European ports in the same few days.

But the index had been rising since October 2020, when it was 0.08, and it kept rising for seven months after the queue at the canal was gone. The rise from March to May 2021 looks like the months before and after it. That is my reading, as a monthly index of 27 series can't separate one week at one canal from everything else that went on in 2021.

## Then and Now: In 2024 the Canal Lost Half Its Ships for a Year

A blockage that lasts shows up very differently. In November 2023 attacks on ships in the Red Sea began, and shipping lines started to send their ships around Africa. An IMF analysis of the first two months of 2024 found that the detour [added ten days or more](https://www.imf.org/en/Blogs/Articles/2024/03/07/Red-Sea-Attacks-Disrupt-Global-Trade){:target="_blank"} to the average delivery. Ships per day through the canal and around the Cape in 2023 and 2024, in the second tab from 2019 to December 2025, and in the third the pressure index:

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

**The canal averaged 39.6 ships a day in 2024, against 73.7 in 2023, a fall of 46%.**

The Cape route went from 49.1 ships a day to 87.0. There was no catching up, because nothing was waiting. The ships had taken the long way, and the canal ended December 2024 at 35.7 ships a day.

Most of them did not come back in 2025. The canal averaged 38.6 ships a day over the year, slightly fewer than in 2024, and in December 2025 it was 40.1, a little over half the 73.7 of 2023. That month 84.7 ships a day went round the Cape.

The Ever Given closed the canal completely for six days. The Red Sea attacks took away nearly half its traffic for the whole of 2024, about 12,400 fewer ships than in 2023, against a shortfall of 270 at the end of the six days in 2021.

Yet the pressure index stayed between -0.97 and 0.20 in every month of 2024, around its long-run average, where in 2021 it had been above 2 from March onwards. My reading is that the state of the system counted for more than the size of the disruption. In 2021 demand for goods was high and ports and ships were full, so there was no room to absorb a week's delay. In 2024 there were enough ships to sail the longer route. The data shows both outcomes, but it can't prove that explanation.

For a disruption at a chokepoint I would watch three of the series used here. The daily transits show within days whether ships are waiting or leaving, and the count on the alternative route shows which of the two it is. From the running shortfall in tonnes you can see how much is owed and when it has been made up. Next to that, the pressure index from before the event gives an idea of how much slack there is to absorb it.


### Data and method

**Source:** IMF PortWatch, "[Daily Chokepoint Transit Calls and Trade Volume Estimates](https://portwatch.imf.org/pages/chokepoints){:target="_blank"}", for the Suez Canal and the Cape of Good Hope, 1 January 2019 to 31 December 2025; and the Federal Reserve Bank of New York's [Global Supply Chain Pressure Index](https://www.newyorkfed.org/research/policy/gscpi){:target="_blank"}, January 1998 to December 2024.

**How the series is built:** PortWatch reads the transits from the position signals that ships broadcast, collected by satellite. A ship is counted once when it crosses the boundary drawn around a chokepoint, on that day in UTC. Its cargo is estimated as its carrying capacity times a load factor derived from its draft. The pressure index is the common component of 27 series on transport costs and manufacturers' delivery times, backlogs and stocks, after the part explained by demand is removed.

**What I did to it:** I took the average of 1 January to 22 March 2021 as the ordinary day (55.0 ships and 2.48 million tonnes), subtracted it from each day from 23 March 2021 and added up the differences for the running shortfall. For the monthly charts I divided each month's transits by its number of days. The pressure index is used as published.

**Limits:** the ordinary day is an average of eleven weeks in which daily counts ran from 40 to 69 ships, so a shortfall of a few dozen ships is within the noise. After 11 April 2021 the count also drifted a little below that average again. The tonnes are estimates and say nothing about the value of the cargo or about what the delay cost its owners in charter, fuel and late deliveries. The New York Fed estimates the whole index again with each release, so its monthly values can shift by a few hundredths. The reasons I give for the difference between 2021 and 2024 are a reading and are not tested here.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Serkan Arslanalp, Robin Koepke and Jasper Verschuur, "[Tracking Trade from Space: An Application to Pacific Island Countries](https://www.imf.org/en/Publications/WP/Issues/2021/08/20/Tracking-Trade-from-Space-An-Application-to-Pacific-Island-Countries-464345){:target="_blank"}" (IMF Working Paper, 2021), the method behind the ship counts. Gianluca Benigno, Julian di Giovanni, Jan J. J. Groen and Adam I. Noble, "[The GSCPI: A New Barometer of Global Supply Chain Pressures](https://www.newyorkfed.org/research/staff_reports/sr1017){:target="_blank"}" (Federal Reserve Bank of New York Staff Report 1017, 2022). Parisa Kamali, Robin Koepke, Alessandra Sozzi and Jasper Verschuur, "[Red Sea Attacks Disrupt Global Trade](https://www.imf.org/en/Blogs/Articles/2024/03/07/Red-Sea-Attacks-Disrupt-Global-Trade){:target="_blank"}" (IMF Blog, 7 March 2024).

{% include ft-charts-script.html %}
