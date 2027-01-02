---
title: "The 2023 Panama Canal Drought: Who Lost Their Place"
seo_title: "Panama Canal Drought 2023: What the Ship Counts Show"
date: 2038-05-18 15:00:00 +0200
last_modified_at: 2038-05-18
permalink: /articles/panama-canal-drought-2023
excerpt: "When the lake that feeds the Panama Canal ran low in 2023, the ships passing it fell from 33 a day to about 20. Container ships kept their places; bulk carriers fell to less than a quarter of their usual number."
description: "Panama Canal drought 2023: ships through the canal fell from 33 a day to about 20 by January 2024, container ships held on and bulk carriers fell by three quarters."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The Panama Canal lifts every ship up to a lake in the middle of Panama and lowers it again, with fresh water that only rain can replace. In 2023 the rain did not come, and the canal had to decide who could still pass."
cover:
  image: /assets/images/articles/panama-canal-drought-2023/cover.jpg
  alt: "A large tanker sits in a lock chamber of the Agua Clara locks, pulled by a tugboat, with the flat basins that store the lock water on the left and green hills behind."
  credit: "Agua Clara Locks, Panama Canal, September 2019, Mariordo (Mario Roberto Durán Ortiz), CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Agua_Clara_Locks_09_2019_0744.jpg"
  position: "50% 55%"
  creator: "Mario Roberto Durán Ortiz"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On 8 November 2023 a buyer paid almost $4 million at an auction of the Panama Canal Authority, only for the right to take a gas tanker through the canal a week later. According to the bidding documents it was the Japanese energy company Eneos.[^auction] It was a record at the time, and the reason for it was plain: the canal had far fewer places to offer, because Gatun Lake, the reservoir that feeds its locks, was running low after the driest October in the canal's records.

How much shipping did the canal lose, and who lost it? By January 2024 about 40% fewer ships passed the canal than in an ordinary day of 2022, and the loss was very uneven: container ships kept coming through almost as before, while bulk carriers, the ships that carry grain, coal and ore, nearly disappeared. That matters because a canal with too little water has to ration its capacity, and the rules it rations by decide which trade gets through. The story is told with IMF PortWatch's daily count of the ships passing the canal, from 2019 to 2026.

## A Canal That Runs on Rain

The Panama Canal doesn't cut through Panama at sea level. Ships are lifted by locks to Gatun Lake, sail across it, and are lowered again on the other side. Every lift uses fresh water from the lake, about 200 million litres for a single ship, and most of it flows out to sea when the ship is lowered.[^water] In a normal year the rainy season refills the lake. In 2023, a year of El Niño, a warming of the Pacific that tends to bring less rain to Panama, it didn't. October, usually one of the wettest months, had 41% less rain than usual, and the canal called it the driest October since its records began 73 years earlier.[^october]

The canal first limited how deep ships could sit in the water, so that they carried less cargo. From 30 July 2023 it capped the number of ships at 32 a day, and in November it cut the number to 24, against 34 to 36 on a normal day.[^eia] It planned to go down further, to 18 a day by February 2024. The ship count fell in two steps:

{% capture code_ships %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2021-12-01", end_date="2024-12-31")

# ships per day through the Panama Canal, as a 7-day average
canal = economics.get_chokepoint_transits(chokepoints="Panama Canal", transform="sma:7")
canal = canal.loc["2022-01-01":"2024-12-31", "Total"]
```
{% endcapture %}
{% include ft-chart.html id="pcd-ships" src="/assets/data/article-charts.json" label="Ships through the Panama Canal per day, 2022 to 2024" code=code_ships mcp="Using the IMF PortWatch chokepoint transits, how many ships passed the Panama Canal each day from January 2022 to December 2024, as a 7-day average, and what was the daily average in 2022?" %}

**By January 2024 about 20 ships a day passed the canal, against 33 on an average day in 2022.**

The summer limit hardly showed in the count, at about two ships a day fewer than in 2022. The November cut was of another size. In December the rain turned out a little better than feared, so the canal dropped its plan for 18 a day and went back to 24 from the middle of January, after a month at 22. The worst weeks came just after that, at the end of January, when fewer than 18 ships a day passed on average.

## Container Ships Kept Their Place in the Queue

A cut of that size raises the question of who gets the places that are left. The canal works with a booking system, in which a ship reserves a day to pass weeks in advance, and the rest queue at anchor or bid for a slot in an auction. In December 2023 the canal set out who would come first at the larger locks: full container ships had priority, and only after them came the gas carriers and car carriers, in order of how much each customer used the canal.[^priority] Bulk carriers were not on the list at all. For them it meant the wait at anchor:

{% capture code_types %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2022-01-01", end_date="2024-12-31")

canal = economics.get_chokepoint_transits(chokepoints="Panama Canal", period="monthly")
canal = canal[["Container", "Tanker", "Dry Bulk"]]

# ships per day in each month, set to 100 for the average of 2022
canal = canal.div(canal.index.days_in_month, axis=0)
canal = canal / canal.loc["2022-01":"2022-12"].mean() * 100
```
{% endcapture %}
{% include ft-chart.html id="pcd-types" src="/assets/data/article-charts.json" label="Container ships, tankers and bulk carriers through the Panama Canal, 2022 to 2024" code=code_types mcp="Using the IMF PortWatch chokepoint transits, how many container ships, tankers and dry bulk carriers passed the Panama Canal in each month from January 2022 to December 2024, and how does each month compare with the average month of 2022?" %}

**In January 2024 container ships were at close to nine tenths of their 2022 number, and bulk carriers at less than a quarter.**

In my reading the split follows from how the two trades work. A container line runs a fixed weekly service for thousands of customers and pays tolls on every voyage, year in, year out, so it books far ahead and is the canal's most valuable customer. A bulk carrier is usually hired for one voyage at a time, often at short notice, to take a load of soybeans or corn from the US Gulf coast to Asia. It has no booking and no ranking, and when the wait at anchor runs into weeks, the cheaper choice is to take the long way around. The gas carriers sat in between: their cargoes were worth enough to pay millions at an auction. Where the bulk carriers went instead is hard to see in the counts, because from November 2023 the [Red Sea attacks](/articles/red-sea-shipping-attacks) also emptied the other short route to Asia.

## Traffic Was Back by the End of 2024

In 2024 the rain returned. The lake rose again, and in June the canal said it would offer 35 places a day from August.[^eia] The tankers and bulk carriers came back over the summer, the bulk carriers last and never quite all of them:

{% capture code_stands %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

canal = economics.get_chokepoint_transits(chokepoints="Panama Canal", period="monthly")
canal = canal[["Total", "Dry Bulk"]]

# ships per day in each month
canal = canal.div(canal.index.days_in_month, axis=0)
```
{% endcapture %}
{% include ft-chart.html id="pcd-stands" src="/assets/data/article-charts.json" label="All ships and bulk carriers through the Panama Canal per day, 2019 to 2025" code=code_stands mcp="Using the IMF PortWatch chokepoint transits, how many ships of all types and how many dry bulk carriers passed the Panama Canal per day in each month from January 2019 to December 2025?" %}

**In December 2025 about 32 ships a day passed the canal, close to the 33 of 2022, but bulk carriers were a fifth below their 2022 number.**

By the end of 2024 the total was about back to where it had been, and it stayed there through 2025. The data can't say why the bulk carriers stayed fewer. My guess is that a part of the grain trade kept to the routes it had found during the drought, because a trader who was pushed out once has reason to keep another route open.

For the economy as a whole the drought was a small shock. As the article on [the supply chain crisis of 2021](/articles/supply-chain-crisis-2021) shows, the prices of goods hardly reacted to it. For the grain and gas traders who depend on the canal, it was a large one.

## Then and Now: In 2026 the Bulk Carriers Gave Way Again

In the spring of 2026 the canal was full for the opposite reason. After the Strait of Hormuz closed at the start of March, Asian buyers turned to American oil and gas, and almost all American liquefied petroleum gas bound for Asia passes the canal. The canal handled 36 to 38 ships a day, some gas carriers paid more than $4 million at auction to skip the queue, and ships without a booking waited for days.[^hormuz] Then the lake ran low again, and from 3 September the canal cut its places to 34 a day, with fewer at the large locks.[^dtn] The same ships gave way as in 2023:

{% capture code_again %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2023-01-01", end_date="2026-11-30")

canal = economics.get_chokepoint_transits(chokepoints="Panama Canal", period="monthly")
canal = canal[["Dry Bulk", "Container", "Tanker", "Total"]]

# ships per day in each month, January to November of 2023, 2025 and 2026
canal = canal.div(canal.index.days_in_month, axis=0)
years = {year: canal.loc[f"{year}-01":f"{year}-11"] for year in ["2023", "2025", "2026"]}
```
{% endcapture %}
{% include ft-chart.html id="pcd-again" src="/assets/data/article-charts.json" label="Bulk carriers, container ships, tankers and all ships through the Panama Canal per day in 2023, 2025 and 2026" code=code_again mcp="Using the IMF PortWatch chokepoint transits, how many dry bulk carriers, container ships and tankers passed the Panama Canal per day in each month from January to November of 2023, 2025 and 2026?" %}

**From September to November 2026 bulk carriers were down by more than a third on a year earlier, while container ships hardly changed.**

The cut of 2026 was far smaller than the one of 2023, and so was the fall in ships, but the order was the same. When the canal runs short of places, whether because of a war elsewhere or a dry year in Panama, the booking rules and the auction decide who passes, and the bulk carriers are the first to be left at anchor.

For a professional who follows grain, gas or shipping, the count of bulk carriers through the canal is the series to watch, because it moves first. Next to that, I would watch the level of Gatun Lake in the dry season and the canal's notices on the number of places a day, which announce a cut weeks before it shows in the count. The auction prices tell how badly the ships that remain want to pass.

[^auction]: [gCaptain (Bloomberg), LPG Tanker Pays Record $4 Million for Panama Canal Slot, 8 November 2023](https://gcaptain.com/lpg-tanker-pays-record-4-million-for-panama-canal-slot/){:target="_blank"}
[^water]: [Carbon Brief, Drought behind Panama Canal's 2023 shipping disruption 'unlikely' without El Niño, 1 May 2024](https://carbonbrief.org/drought-behind-panama-canals-2023-shipping-disruption-unlikely-without-el-nino){:target="_blank"}
[^october]: [Panama Canal Authority, The driest month of October since 1950, 31 October 2023](https://pancanal.com/en/the-driest-month-of-october-since-1950){:target="_blank"}
[^eia]: [US Energy Information Administration, Panama Canal traffic to increase as drought conditions ease, 27 June 2024](https://www.eia.gov/todayinenergy/detail.php?id=62408){:target="_blank"}
[^priority]: [Panama Canal Authority, Advisory to Shipping A-54-2023, 15 December 2023](https://cdn.gac.com/prod/docs/ADV54-2023-Increase-in-the-Number-of-Booking-Slots-in-the-Panamax-and-Neopanamax-Locks-and-Other-Modifications-to-the-Transit-Reservation-System.pdf){:target="_blank"}
[^hormuz]: [Gulf News, Oil, gas tanker traffic explodes at Panama canal as global energy routes shift amid Mideast war, 17 April 2026](https://gulfnews.com/business/energy/oil-tanker-traffic-explodes-at-panama-canal-as-global-energy-routes-shift-amid-mideast-war-1.500509612){:target="_blank"}
[^dtn]: [DTN, Panama Canal Authority Adopts New Transit Restrictions, 2 September 2026](https://www.dtnpf.com/agriculture/web/ag/columns/cash-market-moves/article/2026/09/02/panama-canal-authority-adopts-new){:target="_blank"}

### Data and method

**Source:** IMF PortWatch, "[Daily Chokepoint Transit Calls and Trade Volume Estimates](https://portwatch.imf.org/pages/chokepoints){:target="_blank"}", for the Panama Canal, daily from 1 January 2019; used to 31 December 2025, and to 30 November 2026 for the comparison with 2026.

**How the series is built:** PortWatch reads ship movements from the position signals that ships broadcast, collected by satellite. A ship is counted once when it crosses the line drawn around the canal, on that day, and is sorted by type: container ships, tankers (including gas carriers), dry bulk carriers, general cargo and roll-on roll-off ships. The canal authority counts its transits in its own way, so its daily numbers run a few ships above these.

**What I did to it:** I took the average of 2022 as the usual level before the drought. For the monthly charts I divided each month's count by its number of days. The daily chart is a 7-day average. For the comparison of 2023, 2025 and 2026 I put the same months of each year side by side, January to November, because November 2026 is the last full month in the data.

**Limits:** the counts show how many ships passed, not what they paid or how long they waited. Tolls, auction prices and waiting times come from the sources cited, as do the canal's limits and their dates. The counts can't show where the ships that stayed away went instead, because the Red Sea attacks changed the other routes at the same time.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads PortWatch directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Serkan Arslanalp, Robin Koepke and Jasper Verschuur, "[Tracking Trade from Space: An Application to Pacific Island Countries](https://www.imf.org/en/Publications/WP/Issues/2021/08/20/Tracking-Trade-from-Space-An-Application-to-Pacific-Island-Countries-464345){:target="_blank"}" (IMF Working Paper, 2021), the method behind the ship counts. World Weather Attribution, "[Low water levels in Panama Canal due to increasing demand exacerbated by El Niño event](https://www.worldweatherattribution.org/low-water-levels-in-panama-canal-due-to-increasing-demand-exacerbated-by-el-nino-event/){:target="_blank"}" (2024), on how much of the 2023 drought came from El Niño.

{% include ft-charts-script.html %}
