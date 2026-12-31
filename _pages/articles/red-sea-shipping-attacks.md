---
title: "The Red Sea Attacks: How Ships Went Around Africa"
seo_title: "Red Sea Shipping Attacks and the Suez Canal: What the Ship Counts Show"
date: 2037-08-11 15:00:00 +0200
last_modified_at: 2037-08-11
permalink: /articles/red-sea-shipping-attacks
excerpt: "After the Houthi attacks of late 2023, the ships passing the Bab el-Mandeb Strait fell from about 75 a day to 35, and many more sailed around Africa. In December 2025 the strait saw 33 a day."
description: "Red Sea shipping attacks and the Suez Canal: ships through the Bab el-Mandeb fell from about 75 a day to 35 within three months, and container ships went around Africa."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the winter of 2023 a rebel group in Yemen began to fire drones and missiles at merchant ships in the Red Sea. The shipping lines did not wait to see how far it would go."
cover:
  image: /assets/images/articles/red-sea-shipping-attacks/cover.jpg
  alt: "A cargo ship loaded with containers sails away from the camera across a dark blue sea, with another ship far ahead of it and a grey navy frigate on the right."
  credit: "The French frigate Languedoc escorts a convoy in the Red Sea, 9 October 2026, Armée française, Licence Ouverte 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:20261009_LANGUEDOC.jpg"
  position: "50% 55%"
  creator: "Armée française"
  license: "https://www.etalab.gouv.fr/licence-ouverte-open-licence"
---

On 19 November 2023 a helicopter landed on the deck of the Galaxy Leader, a car carrier sailing empty through the southern Red Sea on its way to India. Armed men from the Houthi movement, which controls much of Yemen, took over the ship and steered it with its crew of 25 to a Yemeni port.[^galaxy] The Houthis said they would go after ships linked to Israel for as long as the war in Gaza went on. In the weeks that followed, drones and missiles were fired at ship after ship, and many of them had no link to Israel at all.

How much shipping left the Red Sea, and where did it go? Within three months fewer than half as many ships passed the Bab el-Mandeb Strait, the narrow entrance at the southern end of the Red Sea, and far more sailed around the southern tip of Africa instead. That matters because the Red Sea and the Suez Canal are the short sea route between Asia and Europe, and the ship counts show how quickly trade gives up a route when there is a way around it. The story is told with IMF PortWatch's daily count of the ships passing the world's maritime chokepoints, from 2019 to 2025, with a look at the Strait of Hormuz in 2026.

## The Ships Stopped Coming Within a Month

For the first few weeks most ships kept going. Then, in mid-December, after a near miss involving the Maersk Gibraltar, Maersk and Hapag-Lloyd, two of the largest container lines, told their ships to stop before the strait.[^maersk] Within days others did the same. The United States set up a naval coalition to protect the shipping lanes, and from 12 January 2024 American and British aircraft struck Houthi targets in Yemen. The number of ships through the strait went the other way:

{% capture code_attacks %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2023-08-01", end_date="2024-06-30")

# ships per day through the Bab el-Mandeb, as a 7-day average
strait = economics.get_chokepoint_transits(chokepoints="Bab el-Mandeb", transform="sma:7")
strait = strait.loc["2023-09-01":"2024-06-30", "Total"]
```
{% endcapture %}
{% include ft-chart.html id="rsa-attacks" src="/assets/data/article-charts.json" label="Ships through the Bab el-Mandeb Strait per day, September 2023 to June 2024" code=code_attacks mcp="Using the IMF PortWatch chokepoint transits, how many ships passed the Bab el-Mandeb Strait each day from September 2023 to June 2024, as a 7-day average, and what was the daily average from January to October 2023?" %}

**By February 2024 fewer than half as many ships passed the strait as in 2023: about 35 a day, against about 75.**

The strikes did not bring the ships back. If anything, traffic fell further in the weeks after them, because a shipping line had to weigh the risk of being caught up in a fight between navies and the Houthis next to the risk of an attack. A ship's owner pays for war-risk insurance on each voyage through such waters, and its crew can refuse to sail there. For most lines the safer choice was to stay out of the Red Sea altogether.

## Container Ships Left First

Not every kind of ship left at the same pace. A container line runs a fixed weekly service with a string of ships that carry the goods of thousands of customers, so when one line pulls out, dozens of ships leave the route at once. Bulk carriers, which carry grain, ore and coal, and tankers are more often hired for a single voyage, by owners who can each decide for themselves. Container ships were gone within weeks, while bulk carriers held on for longer:

{% capture code_types %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2023-01-01", end_date="2024-12-31")

strait = economics.get_chokepoint_transits(chokepoints="Bab el-Mandeb", period="monthly")
strait = strait[["Container", "Tanker", "Dry Bulk"]]

# ships per day in each month, set to 100 for January to October 2023
strait = strait.div(strait.index.days_in_month, axis=0)
strait = strait / strait.loc["2023-01":"2023-10"].mean() * 100
```
{% endcapture %}
{% include ft-chart.html id="rsa-types" src="/assets/data/article-charts.json" label="Container ships, tankers and bulk carriers through the Bab el-Mandeb Strait, 2023 and 2024" code=code_types mcp="Using the IMF PortWatch chokepoint transits, how many container ships, tankers and dry bulk carriers passed the Bab el-Mandeb Strait in each month of 2023 and 2024, and how does each month compare with the average month of January to October 2023?" %}

**In January 2024 only a fifth of the usual number of container ships came through, while bulk carriers were close to normal.**

Over the rest of 2024 the gap narrowed, but it did not close. Bulk carriers and tankers settled at about half their usual number, container ships at less than a third. In my reading that is the difference between a business that sells a reliable schedule and one that sells a single trip. A container line that sends one ship through and loses it has broken a promise to every customer on the service, while the owner of a bulk carrier can take a higher insurance bill on one voyage and decide again on the next.

## What the Strait Lost, the Cape Gained

The alternative was the route the ships took before the Suez Canal opened in 1869: south along the coast of Africa and around the Cape of Good Hope. For a ship from Asia to northern Europe it adds thousands of kilometres, and an IMF analysis found that it added ten days or more to the average delivery.[^imf] What the strait lost in container ships, the Cape gained, almost ship for ship:

{% capture code_detour %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2022-12-01", end_date="2024-12-31")

# container ships per day in each month at both ends of the detour
routes = economics.get_chokepoint_transits(chokepoints=["Bab el-Mandeb", "Cape of Good Hope"], period="monthly")
boxes = routes.xs("Container", axis=1, level=1).loc["2023-01":"2024-12"]
boxes = boxes.div(boxes.index.days_in_month, axis=0)

# all ships per day through the Suez Canal and around the Cape, 7-day average
ships = economics.get_chokepoint_transits(chokepoints=["Suez Canal", "Cape of Good Hope"], transform="sma:7")
ships = ships.xs("Total", axis=1, level=1).loc["2023-01-01":"2024-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="rsa-detour" src="/assets/data/article-charts.json" label="Container ships through the Bab el-Mandeb and around the Cape, and all ships through Suez and around the Cape, 2023 and 2024" code=code_detour mcp="Using the IMF PortWatch chokepoint transits, how many container ships passed the Bab el-Mandeb Strait and the Cape of Good Hope per day in each month of 2023 and 2024, and how many ships of all types passed the Suez Canal and the Cape each day?" %}

**For the rest of 2024 about 14 fewer container ships a day came through the strait, and about 13 more went around the Cape.**

That near match is what a detour looks like in the data. The containers still reached Europe, only later. Much of the cost fell on Egypt. A ship that goes around Africa pays nothing to use the Suez Canal, and the canal's revenue fell to $7.2 billion in the year to June 2024, from $9.4 billion the year before, with only the second half of that year hit by the attacks.[^suez] For a country that was already short of dollars, that was a large loss.

How a single blocked ship had closed the same canal for six days in 2021 [is its own story](/articles/ever-given-suez-canal-blockage). The difference with the Red Sea is how long it lasted: the jam of 2021 cleared within days, while the attacks kept ships away for more than two years.

## Most Ships Had Not Come Back by December 2025

In 2025 the conflict changed shape more than once. In spring the United States bombed Houthi targets for weeks, and on 6 May Oman announced that the two sides had agreed to stop attacking each other.[^truce] The deal covered American ships, not shipping as a whole. In July the Houthis attacked two Greek-operated bulk carriers within two days. The Magic Seas sank, according to the Houthis, and three seafarers on the Eternity C were killed.[^sunk] Even after the ceasefire in Gaza in October 2025, the shipping lines did not hurry back:

{% capture code_stands %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

routes = economics.get_chokepoint_transits(chokepoints=["Bab el-Mandeb", "Cape of Good Hope"], period="monthly")
routes = routes.xs("Total", axis=1, level=1)

# ships per day in each month
routes = routes.div(routes.index.days_in_month, axis=0)
```
{% endcapture %}
{% include ft-chart.html id="rsa-stands" src="/assets/data/article-charts.json" label="Ships through the Bab el-Mandeb Strait and around the Cape of Good Hope per day, 2019 to 2025" code=code_stands mcp="Using the IMF PortWatch chokepoint transits, how many ships passed the Bab el-Mandeb Strait and the Cape of Good Hope per day in each month from January 2019 to December 2025?" %}

**In December 2025 about 33 ships a day passed the Bab el-Mandeb, less than half the number of 2023.**

Container ships were the furthest from coming back, at about six a day against close to 20 before the attacks. A line that returns to the Red Sea has to rebuild its whole timetable, and it only does that when it trusts that it won't have to change it again a few months later. Two years after the Galaxy Leader was taken, the shipping lines did not have that trust, and about 70% more ships went around the Cape of Good Hope than before the attacks.

## Then and Now: Hormuz Had No Way Around

At the end of February 2026 the United States and Israel went to war with Iran, and within days shipping through the Strait of Hormuz, the only sea route in and out of the Persian Gulf, came to a near-total halt.[^hormuz] Iran had threatened to close the strait many times before, but until then ships had always kept sailing. Within ten days Hormuz had lost more of its ships than the Red Sea did in three months:

{% capture code_hormuz %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2023-09-01", end_date="2026-06-30")

daily = economics.get_chokepoint_transits(chokepoints=["Bab el-Mandeb", "Strait of Hormuz"])
daily = daily.xs("Total", axis=1, level=1)


def from_start(chokepoint, start, days=90):
    """Ships per day from the start, average of the 60 days before = 100."""
    at = daily.index.get_loc(start)
    before = daily[chokepoint].iloc[at - 60 : at].mean()
    return (daily[chokepoint].iloc[at : at + days + 1] / before * 100).reset_index(drop=True)


red_sea = from_start("Bab el-Mandeb Strait", "2023-11-19")
hormuz = from_start("Strait of Hormuz", "2026-02-28")
```
{% endcapture %}
{% include ft-chart.html id="rsa-hormuz" src="/assets/data/article-charts.json" label="Ships through the Bab el-Mandeb and the Strait of Hormuz in the 90 days after the attacks began" code=code_hormuz mcp="Using the IMF PortWatch chokepoint transits, how many ships passed the Bab el-Mandeb Strait each day in the 90 days from 19 November 2023, and the Strait of Hormuz in the 90 days from 28 February 2026, compared with the average of the 60 days before each date?" %}

**Hormuz lost almost all of its ships within days, and three months later it had about a twentieth of its usual traffic, against close to half in the Red Sea.**

The Red Sea had a way around it, so the ships that could not risk it took the long route, and the rest went on sailing. The Gulf has none. A tanker loading in Kuwait or Qatar has to pass Hormuz or stay where it is, so most of that trade stopped instead of taking another route.

For a professional watching a chokepoint, the ship counts are the first series to look at, because they show within days what trade statistics show months later. The second is what lies on the other side of the detour: when there is a longer route, the counts there show how much trade moved instead of stopping. Next to that, I would watch what the shipping lines themselves say about returning, which in the Red Sea counted for more than any truce.

[^galaxy]: [Dawn (AFP), Houthis seize Israel-linked ship in Red Sea, 21 November 2023](https://www.dawn.com/news/1791095){:target="_blank"}
[^maersk]: [Al Jazeera, Shipping companies pause Red Sea journeys after Houthi attacks, 15 December 2023](https://www.aljazeera.com/news/2023/12/15/yemen-rebels-hit-cargo-ship-in-latest-red-sea-attack){:target="_blank"}
[^imf]: [Parisa Kamali, Robin Koepke, Alessandra Sozzi and Jasper Verschuur, Red Sea Attacks Disrupt Global Trade, IMF Blog, 7 March 2024](https://www.imf.org/en/Blogs/Articles/2024/03/07/Red-Sea-Attacks-Disrupt-Global-Trade){:target="_blank"}
[^suez]: [The National, Egypt's Suez Canal revenue fell 23% in last fiscal year due to Houthi attacks, 18 July 2024](https://www.thenationalnews.com/business/2024/07/18/egypts-suez-canal-revenue-fell-23-in-last-fiscal-year-due-to-houthi-attacks){:target="_blank"}
[^truce]: [Al Jazeera, Trump says bombing of Yemen to stop as Oman confirms US-Houthi ceasefire, 6 May 2025](https://www.aljazeera.com/news/2025/5/6/trump-says-bombing-of-yemen-to-stop-as-oman-confirms-us-houthi-ceasefire){:target="_blank"}
[^sunk]: [PBS NewsHour (AP), Yemen's Houthi rebels attack Red Sea ship, killing 3, after claiming they sank another, 8 July 2025](https://www.pbs.org/newshour/world/yemens-houthi-rebels-attack-red-sea-ship-killing-3-after-claiming-they-sank-another){:target="_blank"}
[^hormuz]: [Insurance Journal, Strait of Hormuz Shipping Is at Near-Total Halt, JMIC Says, 6 March 2026](https://amp.insurancejournal.com/news/international/2026/03/06/860782.htm){:target="_blank"}

### Data and method

**Source:** IMF PortWatch, "[Daily Chokepoint Transit Calls and Trade Volume Estimates](https://portwatch.imf.org/pages/chokepoints){:target="_blank"}", for the Bab el-Mandeb Strait, the Suez Canal, the Cape of Good Hope and the Strait of Hormuz, daily from 1 January 2019; used to 31 December 2025, and to 29 May 2026 for Hormuz.

**How the series is built:** PortWatch reads ship movements from the position signals that ships broadcast, collected by satellite. A ship is counted once when it crosses the line drawn around a chokepoint, on that day, and is sorted by type: container ships, tankers, dry bulk carriers, general cargo and roll-on roll-off ships. A ship that sails with its signal switched off is not counted, which happened in both conflicts, so the counts are a lower bound.

**What I did to it:** I took the average of January to October 2023 as the usual level before the attacks. For the monthly charts I divided each month's count by its number of days. The daily charts of 2023 and 2024 are 7-day averages; the comparison of the two straits uses the daily counts. For the comparison of the two straits I set each to 100 at its average of the 60 days before 19 November 2023, the day the Galaxy Leader was taken, and 28 February 2026, the last day before traffic through Hormuz fell, and counted the days from those dates.

**Limits:** the counts show how many ships passed, not how much they carried or what they paid. Freight rates, insurance premiums and the canal's tolls are not in the data, so the cost of the detour and Egypt's lost income rest on the sources cited. The events come from the sources cited.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads PortWatch directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Serkan Arslanalp, Robin Koepke and Jasper Verschuur, "[Tracking Trade from Space: An Application to Pacific Island Countries](https://www.imf.org/en/Publications/WP/Issues/2021/08/20/Tracking-Trade-from-Space-An-Application-to-Pacific-Island-Countries-464345){:target="_blank"}" (IMF Working Paper, 2021), the method behind the ship counts. Parisa Kamali, Robin Koepke, Alessandra Sozzi and Jasper Verschuur, "[Red Sea Attacks Disrupt Global Trade](https://www.imf.org/en/Blogs/Articles/2024/03/07/Red-Sea-Attacks-Disrupt-Global-Trade){:target="_blank"}" (IMF Blog, 7 March 2024), the first reading of the ship counts after the attacks began.

{% include ft-charts-script.html %}
