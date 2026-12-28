---
title: "Oil at $10 in 1998: The Lowest Real Price Since 1973"
seo_title: "The 1998 Oil Price Low: Why Oil Fell to $10 a Barrel"
date: 2036-03-25 15:00:00 +0100
last_modified_at: 2036-03-25
permalink: /articles/oil-at-10-dollars-1998
excerpt: "Brent crude averaged $9.80 a barrel in December 1998, about half its price of November 1997. After inflation no month since the oil embargo of 1973 had been as cheap, and a year later the price was more than two and a half times as high."
description: "The 1998 oil price low in data: how OPEC's Jakarta decision and the Asian crisis took Brent to $9.80 a barrel, and how a cut in March 1999 brought it back."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "At the end of 1997 OPEC decided to pump more oil, just as the economies of East Asia went into a deep crisis. A year later the producers were still trying to stop the slide."
cover:
  image: /assets/images/articles/oil-at-10-dollars-1998/cover.jpg
  alt: "A large crude oil tanker with a dark green hull and a white superstructure lies alongside an offshore oil loading terminal of steel platforms and walkways, on a calm blue sea under a hazy sky."
  credit: "The tanker Abqaiq at the Mina al-Bakr oil terminal in the Persian Gulf, 2003, Photographer's Mate 2nd Class Andrew M. Meyers, US Navy, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Tanker_offshore_terminal.jpg"
  position: "50% 50%"
  creator: "Andrew M. Meyers, US Navy"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 29 November 1997 the oil ministers of OPEC, meeting in Jakarta, announced that their members could produce about a tenth more oil from the first day of 1998. Most of that oil was already being pumped, as the group had been producing well above its old ceiling, and the new one made it official. Traders read it as a sign that the cartel would not hold anything back, and the price of Brent fell on the news.[^jakarta]

How did a modest change of quotas end with the cheapest oil in a generation? It met a crisis that was spreading through East Asia at the same time, and the two together almost halved the price of a barrel in little more than a year. In December 1998 Brent averaged less than $10, and after inflation no month since the oil embargo of 1973 had been as cheap. I follow it in the World Bank's monthly commodity prices, from 1970 to 2025.

## OPEC Pumped More Just as Asia Needed Less

The crisis had started in Thailand. On 2 July 1997 the Thai government stopped defending the baht, which lost a large part of its value within weeks. The same thing then happened in Indonesia, Malaysia and South Korea, where banks and companies had borrowed heavily in dollars. Factories closed and imports were cut back, and a region whose fast growth had been one of the main reasons for the rising demand for oil in the 1990s suddenly needed far less of it. World oil consumption rose by less than 1% in 1998.[^verleger]

So OPEC had agreed to sell more oil, or at least to stop pretending it sold less, in the same months that its customers in Asia started to buy less. With more oil on offer than the world needed, stocks grew and the price slid month after month:

{% capture code_fall %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# the average price of each month in US dollars per barrel
brent = economics.get_commodity_prices(commodity=["Crude oil Brent"])
brent.index = brent.index.astype(str)
data = brent.loc["1996-01":"1998-12"]

fall = brent.loc["1998-12", "Crude oil Brent"] / brent.loc["1997-11", "Crude oil Brent"] - 1
```
{% endcapture %}
{% include ft-chart.html id="o98-fall" src="/assets/data/article-charts.json" label="Average price of Brent crude oil of each month in US dollars per barrel, January 1996 to December 1998" code=code_fall mcp="What was the monthly price of Brent crude oil in US dollars per barrel from January 1996 to December 1998 according to the World Bank Pink Sheet?" %}

**Brent averaged $19 a barrel in the month of the Jakarta meeting and $9.80 in December 1998, about half as much.**

OPEC tried to stop the fall during 1998. In June its members and several producers outside the group, Mexico, Norway, Russia and Oman among them, agreed to cut their output together. Not every member kept to its share, and the price kept going down.[^march] Oil producers outside the cartel felt it as well. Russia, which depended on oil for much of its export income, [stopped paying its debts in August 1998](/articles/russia-1998-default), and in December Exxon and Mobil [agreed to merge](/articles/exxon-mobil-merger-1999) to cut their costs.

## Copper and Aluminium Fell With It

East Asia also bought much of the world's copper and aluminium, for its building sites, its factories and its power lines. Neither metal had anything to do with OPEC, and their prices went down in the same months:

{% capture code_asia %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Crude oil Brent", "Copper", "Aluminum"])
prices.index = prices.index.astype(str)

# each price against its own average of January to June 1997, before the crisis began
index = prices / prices.loc["1997-01":"1997-06"].mean() * 100
data = index.loc["1997-01":"1998-12"]

december_1998 = data.loc["1998-12"]
```
{% endcapture %}
{% include ft-chart.html id="o98-asia" src="/assets/data/article-charts.json" label="Monthly prices of Brent crude oil, copper and aluminium, January 1997 to December 1998, with the average of January to June 1997 at 100" code=code_asia mcp="What were the monthly prices of Brent crude oil, copper and aluminium from January 1997 to December 1998 according to the World Bank Pink Sheet, indexed to 100 at their average of January to June 1997?" %}

**By December 1998 oil had lost half of its price from the first half of 1997, copper about two fifths and aluminium about a fifth.**

Copper began to slide as soon as the baht was let go, while oil held up until the Jakarta meeting and only fell after it. By the end of 1998 oil had lost more than both metals, which fits a market that got extra supply on top of weaker demand. My reading is that OPEC's decision set off the fall in oil and the crisis in Asia kept it going. The data shows the timing, not the size of each cause.

## The Economist Expected $5 Oil, and Oil Came Back

In early March 1999 the price had hardly moved from its low, and The Economist ran a cover story called "Drowning in oil". Finding and pumping oil had become so cheap, it argued, that $5 a barrel might be around the corner.[^verleger] That same month the oil ministers of Saudi Arabia, Venezuela, Algeria and Iran met their Mexican counterpart and agreed on a further cut, on top of the one of 1998.[^march] On 23 March OPEC confirmed it in Vienna: from 1 April its members would pump about 1.7 million barrels a day less, and Mexico, Norway, Oman and Russia promised a smaller cut of their own.[^cuts] OPEC did not quite reach its target, but its output fell sharply in the first month,[^april] and by then East Asia was recovering:

{% capture code_cut %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Crude oil Brent", "Copper", "Aluminum"])
prices.index = prices.index.astype(str)

# each price against December 1998, the month Brent reached its low
from_low = prices / prices.loc["1998-12"] * 100
data = from_low.loc["1998-12":"2000-12"]

december_1999 = data.loc["1999-12"]
```
{% endcapture %}
{% include ft-chart.html id="o98-cut" src="/assets/data/article-charts.json" label="Monthly prices of Brent crude oil, copper and aluminium, December 1998 to December 2000, with December 1998 at 100" code=code_cut mcp="What were the monthly prices of Brent crude oil, copper and aluminium from December 1998 to December 2000 according to the World Bank Pink Sheet, indexed to 100 in December 1998?" %}

**A year after its low, Brent cost more than two and a half times as much, while copper and aluminium had gained about a fifth to a quarter.**

On the way down, oil had moved with the metals Asia bought. On the way up it went far ahead of them, which is where OPEC's cut shows. The recovery in Asia lifted copper and aluminium a little, while oil passed its level of before the crisis within the year. The low prices also had an effect that lasted longer than the cut: oil companies had cut their spending on new fields in 1999, and that left less new supply for the years that followed.[^verleger]

## The Cheapest Oil Since 1973

A barrel at $10 was not the lowest price in dollars of the day. In the early 1970s oil had cost a few dollars, but a dollar bought far more then. Corrected for the rise in American consumer prices, the low of 1998 stands out against the long history of the barrel:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# the monthly Brent price in dollars of December 2025
brent = economics.get_commodity_prices(commodity=["Crude oil Brent"])["Crude oil Brent"]
real = economics.get_commodity_prices(commodity=["Crude oil Brent"], deflate_with="United States")["Crude oil Brent"]

# no US consumer price index for October 2025: the middle of September and November
real = brent / (brent / real).interpolate()
real.index = real.index.astype(str)
data = real.loc["1970-01":"2025-12"]

december_1998, april_2020, december_2025 = data.loc[["1998-12", "2020-04", "2025-12"]]
cheaper_before = data.loc[:"1998-11"][data.loc[:"1998-11"] <= december_1998]
```
{% endcapture %}
{% include ft-chart.html id="o98-real" src="/assets/data/article-charts.json" label="Average price of Brent crude oil of each month in US dollars per barrel of December 2025, January 1970 to December 2005 and January 1970 to December 2025" code=code_real mcp="What was the monthly price of Brent crude oil from January 1970 to December 2025 according to the World Bank Pink Sheet in real terms, deflated with United States consumer prices?" %}

**In dollars of December 2025, Brent cost about $19 a barrel in December 1998, the lowest price since the months before the oil embargo of 1973.**

The collapse of 1986, when Saudi Arabia gave up holding back its oil and flooded the market, had left the price at about $28 in the same dollars. In 1998 it went a third lower. Even the spring of 2020, when the pandemic emptied the roads and [one American contract briefly traded below zero](/articles/negative-oil-prices-2020), did not take the monthly average of Brent that low after inflation.

In December 2025 Brent averaged $63 a barrel, about three times the real price of the low of 1998. In dollars of the day it was more than six times as much.

## Then and Now: After 2014, Oil Took Far Longer to Come Back

Seventeen years later OPEC made almost the same choice. On 27 November 2014, with the price already falling, its ministers in Vienna decided not to cut their output and to let the market find its level, as told in [the article on the oil price crash of 2014](/articles/oil-price-crash-2014). This time the extra oil came from American shale wells rather than from OPEC itself, and the cartel wanted to keep its share. Counted from the month of each meeting and corrected for inflation, the two falls started out much alike:

{% capture code_2014 %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# the monthly Brent price in dollars of December 2025
brent = economics.get_commodity_prices(commodity=["Crude oil Brent"])["Crude oil Brent"]
real = economics.get_commodity_prices(commodity=["Crude oil Brent"], deflate_with="United States")["Crude oil Brent"]

# no US consumer price index for October 2025: the middle of September and November
real = brent / (brent / real).interpolate()
real.index = real.index.astype(str)


def after(series: pd.Series, month: str, length: int = 36) -> pd.Series:
    """The series from a month to 36 months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position : position + length + 1]
    return (window / series.loc[month] * 100).reset_index(drop=True)


data = pd.DataFrame({"From November 1997": after(real, "1997-11"), "From November 2014": after(real, "2014-11")})
lows = data.min()
```
{% endcapture %}
{% include ft-chart.html id="o98-2014" src="/assets/data/article-charts.json" label="Real Brent price by months from November 1997 and from November 2014, with that month at 100, 36 months" code=code_2014 mcp="What was the monthly price of Brent crude oil from November 1997 to November 2000 and from November 2014 to November 2017 according to the World Bank Pink Sheet in real terms, deflated with United States consumer prices?" %}

**The real price lost about half after 1997 and about three fifths after 2014, but the first time it was back above its starting level within two years, and the second time it was still a quarter below it after three.**

The difference is in what brought the price back. In 1999 the producers' cut met a recovering Asia. After 2014 the shale wells could start pumping again as soon as the price rose, and the cut that OPEC agreed with Russia and others at the end of 2016 only lifted the price part of the way. For anyone who follows oil, the series I would watch in such a fall are how much the members of OPEC actually pump against their quotas, and the growth of oil demand in the economies that buy most of the new barrels.

[^jakarta]: ["OPEC quota hike triggers oil price drop", Oil & Gas Journal, 8 December 1997](https://www.ogj.com/home/article/17241517/opec-quota-hike-triggers-oil-price-drop){:target="_blank"}
[^verleger]: [Philip K. Verleger, Jr., "Third Oil Shock: Real or Imaginary? Consequences and Policy Alternatives", Peterson Institute for International Economics, Policy Brief 00-4, April 2000](https://www.piie.com/sites/default/files/publications/pb/pb00-4.pdf){:target="_blank"}
[^march]: [David Knott, "Crude oil price rises as OPEC pledges cuts", Oil & Gas Journal, 22 March 1999](https://www.ogj.com/home/article/17229908/crude-oil-price-rises-as-opec-pledges-cuts){:target="_blank"}
[^cuts]: ["Production cuts affirmed at OPEC meeting", Oil & Gas Journal, 29 March 1999](https://www.ogj.com/home/article/17230755/production-cuts-affirmed-at-opec-meeting){:target="_blank"}
[^april]: [David Knott, "OPEC slashes output but falls short of target", Oil & Gas Journal, 24 May 1999](https://www.ogj.com/home/article/17230357/opec-slashes-output-but-falls-short-of-target){:target="_blank"}

### Data and method

**Source:** monthly prices of Brent crude oil, copper and aluminium are from the World Bank's [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), January 1960 to December 2025. The OPEC decisions of 1997, 1998 and 1999 are from the reports of the Oil & Gas Journal, and world oil consumption in 1998 and The Economist's cover story from Philip Verleger's policy brief, which quotes the International Energy Agency for consumption. The new OPEC ceiling of 27.5 million barrels a day replaced one of about 25 million, while the group already produced more than 28 million.

**How the series is built:** the Pink Sheet gives the average price of each month in US dollars. Brent is crude oil from the North Sea in dollars per barrel, copper and aluminium the London Metal Exchange prices of grade A copper and high-grade primary aluminium, in dollars per ton.

**What I did to it:** the real prices are the monthly Brent prices corrected with US consumer prices, in dollars of December 2025. For the comparison with copper and aluminium I set each price to 100 at its own average of January to June 1997, before the crisis, and again to 100 in December 1998 for the recovery. For the two falls I counted the months from November 1997 and November 2014 and set those months to 100. Brent averaged $24.20 a barrel in October 1996, $19.00 in November 1997, $9.80 in December 1998 and $25.60 in December 1999, 48% less in the 13 months after the Jakarta meeting and 2.6 times as much in the year after the low. Against the first half of 1997, Brent stood at 50, copper at 60 and aluminium at 78 in December 1998, and against December 1998 Brent stood at 261, copper at 120 and aluminium at 124 in December 1999. In dollars of December 2025 Brent cost $38.10 in November 1997, $28.10 in July 1986, $19.40 in December 1998, $29.40 in April 2020 and $62.70 in December 2025. After November 2014 the real price reached its low of 39 in January 2016 and stood at 76 in November 2017.

**Limits:** monthly averages hide the lows of single trading days, which can lie below the December average of $9.80. No US consumer price index was published for October 2025, so the real price of that month uses the middle of the index of September and November. In the early 1970s most crude was sold at prices posted by the oil companies, so the comparison of 1998 with 1973 is a rough one. That OPEC's decision set off the fall in oil and the Asian crisis kept it going is my reading of the timing, not something the data proves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Pink Sheet directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Philip K. Verleger, Jr., "[Third Oil Shock: Real or Imaginary? Consequences and Policy Alternatives](https://www.piie.com/sites/default/files/publications/pb/pb00-4.pdf){:target="_blank"}" (Peterson Institute for International Economics, 2000), on how the low prices of 1998 cut investment in new oil and set up the rise that followed. James D. Hamilton, "[Historical Oil Shocks](https://www.nber.org/papers/w16790){:target="_blank"}" (NBER Working Paper 16790, 2011), on the oil price moves since 1859 and what was behind each of them, including the fall of 1997 and 1998.

{% include ft-charts-script.html %}
