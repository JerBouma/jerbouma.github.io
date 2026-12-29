---
title: "Florida's Freezes and How Brazil Took Over Orange Juice"
seo_title: "Florida Citrus Freezes of the 1980s and Orange Juice Prices"
date: 2036-08-26 15:00:00 +0200
last_modified_at: 2036-08-26
permalink: /articles/florida-freezes-orange-juice
excerpt: "Hard freezes in the 1980s halved Florida's orange crop and made a can of frozen orange juice about a third dearer. Brazil filled the gap, and by the mid-1980s it sold about four fifths of the world's orange juice concentrate."
description: "The Florida citrus freezes of the 1980s in data: how they pushed up orange juice prices, why Brazil took over the market and how it compares with Hurricane Ian in 2022."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For most of the century, the orange juice Americans drank came from Florida. A run of cold nights in the 1980s changed where it came from, and it never changed back."
cover:
  image: /assets/images/articles/florida-freezes-orange-juice/cover.jpg
  alt: "A sandy track between two rows of dense, dark green orange trees full of yellow and green oranges in a grove near Sebring, Florida, under a clear blue sky."
  credit: "Florida orange grove, Sebring, Mmacbeth, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Florida_orange_grove.JPG"
  position: "50% 45%"
  creator: "Mmacbeth"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In March 1990, a few months after the Christmas freeze of 1989, a reporter drove with the grower Irvin Barwick through the hills around Clermont in central Florida, past green grass and rows of dead brown trees. "I believed in these sandhills," Barwick said. "And up to Christmas '89, I would have said Lake County was still the best place to grow citrus. But after December, I can't say that." The groves his company looked after had shrunk from about 4,500 acres to perhaps 500 overnight, and the business, started by a group of postal workers in the 1920s, was closing down.[^csm]

What did the freezes of the 1980s do to the price of orange juice, and why did Brazil end up with the market? Each hard freeze killed trees, the Florida crop halved within five years and a can of frozen orange juice in an American shop cost about a third more. The price came down again because Brazil, where it doesn't freeze, could make the juice Florida no longer could, and after 1990 it fell for most of a decade. It shows how a supply shock in one region can move an industry for good once another region is ready to take over. I follow it in the monthly retail price of frozen orange juice of the US Bureau of Labor Statistics, 1980 to 2025.

## Four Freezes in Nine Years

In January 1977 a hard freeze hit the Florida groves, and from then on the United States bought more orange juice concentrate abroad than it sold.[^wb] The 1980s were worse. A freeze in January 1981 cut the orange crop by about 34 million boxes, and there were more in 1982, at Christmas 1983 and in January 1985. Florida grew almost 213 million boxes of oranges in the season of 1979/80 and about 107 million in 1984/85, half as many.[^wb] Then came the Christmas freeze of 1989, from 23 to 25 December, which left growers little time to recover from 1983 and 1985.[^nws]

Most Florida oranges are not eaten but squeezed, and much of the juice was sold frozen, as a concentrate in a small can that you mixed with water at home. That can is where the freezes showed up:

{% capture code_freeze %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

# US city average price of a can of frozen orange juice concentrate, US dollars per 16 ounces
prices = economics.get_average_prices(items="Orange juice, frozen concentrate", period="monthly")
prices.index = prices.index.astype(str)
data = prices.loc["1980-01":"1991-12"]

after_1983 = data.loc["1985-12"] / data.loc["1983-12"] - 1
after_1989 = data.loc["1990-07"] / data.loc["1989-12"] - 1
```
{% endcapture %}
{% include ft-chart.html id="oj-freeze" src="/assets/data/article-charts.json" label="US city average retail price of frozen orange juice concentrate in US dollars per 16 ounces, January 1980 to December 1991" code=code_freeze mcp="What was the monthly US city average retail price of frozen concentrated orange juice according to the Bureau of Labor Statistics from January 1980 to December 1991?" %}

**Two years after the Christmas freeze of 1983, a can of frozen orange juice cost about a third more.**

The price did not jump overnight. Processors had juice in storage, and frozen fruit that was picked in time could still be squeezed, so the shortage reached the shops over the following months. The freeze of 1989 worked the same way: by the summer of 1990 the can cost more than a quarter more than at Christmas. In between, in 1986, the price fell back for a while, and it rose again in 1988 without a freeze, which is a reminder that the weather was not the only thing that moved it.

## Brazil Filled the Gap

The first orange juice concentrate plant in Brazil opened in 1962 in Bebedouro, in the state of São Paulo, the year of an earlier Florida freeze. Through the 1960s and 1970s the Brazilian industry grew mostly for the European market, in a supporting role next to Florida.[^wb] The freezes changed that. Every time Florida lost a crop, American juice makers needed concentrate from somewhere else, and São Paulo had the trees, the factories and, with tankers and tank farms for juice in bulk, a cheap way to ship it.

**By the mid-1980s Brazil sold about four out of every five tons of orange juice concentrate traded in the world.**

It supplied more than 94% of the concentrate the United States imported in the 1980s, and its own harvest of 1985/86 was a record.[^wb] A few large firms such as Cutrale and Citrosuco did most of the processing and sold to the big brands under long-term deals. The Florida growers fought back with trade cases. In 1987 the United States put an anti-dumping duty on Brazilian frozen concentrate. By then Brazil had already become the largest producer of orange juice concentrate in the world.[^wb]

## The Groves Moved South and the Price Fell Back

Many growers in the north of Florida's citrus belt gave up. After the freezes of 1983 and 1985 the state lost some 2,000 to 2,500 growers, according to its growers' cooperative. Lake County had been the second-largest citrus county in Florida, and the two freezes cut its groves from about 117,000 acres to 12,000.[^csm] Others planted again, often further south, where cold nights are rarer. Corrected for inflation, the price of the can went the other way in the 1990s:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

# US city average price of a can of frozen orange juice concentrate, US dollars per 16 ounces
prices = economics.get_average_prices(items="Orange juice, frozen concentrate", period="monthly")
prices = prices["Orange juice, frozen concentrate"]
cpi = economics.get_consumer_price_index(countries="United States", period="monthly")["United States"]
prices.index = prices.index.astype(str)
cpi.index = cpi.index.astype(str)

# no price or consumer price index for October 2025: the middle of September and November
prices = prices.loc["1980-01":"2025-12"].interpolate()
cpi = cpi.loc["1980-01":"2025-12"].interpolate()

# in dollars of December 2025
real = prices * cpi.loc["2025-12"] / cpi

high_1990, low_1998, december_2025 = real.loc[["1990-07", "1998-02", "2025-12"]]
```
{% endcapture %}
{% include ft-chart.html id="oj-real" src="/assets/data/article-charts.json" label="US city average retail price of frozen orange juice concentrate per 16 ounces in US dollars of December 2025, January 1980 to December 2000 and January 1980 to December 2025" code=code_real mcp="What was the monthly US city average retail price of frozen concentrated orange juice according to the Bureau of Labor Statistics from January 1980 to December 2025, and what was it in dollars of December 2025 after correcting for US consumer prices?" %}

**After inflation, a can of frozen orange juice cost about 45% less in early 1998 than at its high in the summer of 1990.**

The price fell for most of the 1990s, while Brazil kept selling more and the new groves in the south of Florida came into bearing, which takes a young tree some five to seven years.[^csm] I think those two together brought it down, but that is my reading: the price shows what happened, not who made it happen. The high of July 1990 was also the highest real price of the can from 1980 to 2025. In December 2025 the can cost $4.82, about a sixth less than in July 1990 after inflation.

## Then and Now: Hurricane Ian Hit a Smaller Florida

On 28 September 2022 Hurricane Ian came ashore on Florida's southwest coast and crossed the state through its citrus groves. It damaged about 375,000 acres of citrus, and in December the Department of Agriculture expected about 18 million boxes of oranges for the season, against 41 million the season before.[^ap] Florida was already much smaller by then. Citrus greening, a bacterial disease spread by an insect, had been found in the state in 2005, and from the 2003 to the 2023 season Florida's citrus production fell by 94%.[^uf] Brazil had greening too, and its crop of 2024/25 was the second smallest in 37 years after a hot, dry season.[^fdc] This time there was no healthy supplier to take over:

{% capture code_2022 %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

# US city average price of a can of frozen orange juice concentrate, US dollars per 16 ounces
prices = economics.get_average_prices(items="Orange juice, frozen concentrate", period="monthly")
prices = prices["Orange juice, frozen concentrate"]
cpi = economics.get_consumer_price_index(countries="United States", period="monthly")["United States"]
prices.index = prices.index.astype(str)
cpi.index = cpi.index.astype(str)

# no price or consumer price index for October 2025: the middle of September and November
prices = prices.loc["1980-01":"2025-12"].interpolate()
cpi = cpi.loc["1980-01":"2025-12"].interpolate()
real = prices * cpi.loc["2025-12"] / cpi


def after(series: pd.Series, month: str, length: int = 39) -> pd.Series:
    """The series from a month to 39 months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position : position + length + 1]
    return (window / series.loc[month] * 100).reset_index(drop=True)


data = pd.DataFrame({"From December 1989": after(real, "1989-12"), "From September 2022": after(real, "2022-09")})
highs = data.max()
```
{% endcapture %}
{% include ft-chart.html id="oj-2022" src="/assets/data/article-charts.json" label="Real US retail price of frozen orange juice concentrate by months from December 1989 and from September 2022, with that month at 100, 39 months" code=code_2022 mcp="What was the monthly US city average retail price of frozen concentrated orange juice according to the Bureau of Labor Statistics from December 1989 to March 1993 and from September 2022 to December 2025, corrected for US consumer prices?" %}

**After inflation, the can cost about 60% more in December 2025 than in the month Ian struck, against at most about a quarter more after the freeze of 1989.**

After 1989 the price came down within two years, because Brazil could grow more. After 2022 it kept going up for more than three years, with both large growers short of fruit at the same time. In the 1980s the shortage was in Florida alone and Brazil could make up for it. In the 2020s both had a disease in their trees, and there was nobody left to make up for them. For anyone who follows orange juice, the numbers I would watch are the crop forecasts for Florida and for São Paulo, which the Department of Agriculture and Brazil's growers' research fund publish during the season, and the share of trees in both that carry greening.

[^csm]: [Laurent Belsie, "December Zap Reshapes Industry", The Christian Science Monitor, 8 March 1990](https://www.csmonitor.com/1990/0308/afruit.html){:target="_blank"}
[^wb]: [Carlos Alberto Primo Braga and Simão Davi Silber, Brazilian Frozen Concentrated Orange Juice: The Folly of Unfair Trade Cases, World Bank Working Paper WPS 687, May 1991](https://documents1.worldbank.org/curated/en/266601468770342361/pdf/multi0page.pdf){:target="_blank"}
[^nws]: [National Weather Service Tampa Bay, The "Christmas Day" Freeze, fact sheet, December 1989](https://www.weather.gov/media/tbw/paig/PresAmFreeze1989.pdf){:target="_blank"}
[^ap]: [Curt Anderson, "Florida orange production down by 36 percent after twin hurricanes", Associated Press via PBS News, 9 December 2022](https://www.pbs.org/newshour/nation/florida-orange-production-down-by-36-percent-after-twin-hurricanes){:target="_blank"}
[^uf]: [University of Florida, Emerging Pathogens Institute, "Citrus greening disease in Florida: What to know", 10 November 2025](https://epi.ufl.edu/2025/11/10/citrus-greening-disease-in-florida-what-to-know/){:target="_blank"}
[^fdc]: [Daniel Cooper, "Final Forecast for Brazil's Orange Season", Citrus Industry, 10 April 2025 (from Fundecitrus)](https://citrusindustry.net/2025/04/10/final-forecast-brazils-orange-season/){:target="_blank"}

### Data and method

**Source:** the monthly US city average retail price of frozen concentrated orange juice is from the US Bureau of Labor Statistics' Average Price Data (series APU0000713111), January 1980 to December 2025, and the US consumer price index from the Bureau of Labor Statistics. The Florida and Brazilian crops, trade shares and the history of the Brazilian industry are from Braga and Silber's World Bank paper of 1991, the freeze of 1989 from the National Weather Service, the effect on growers from the Christian Science Monitor, and Hurricane Ian, greening and the Brazilian crop of 2024/25 from the sources in the notes.

**How the series is built:** the Bureau of Labor Statistics collects the price of a 12-ounce can of frozen orange juice concentrate in shops across the United States every month and publishes it per 16 ounces, in dollars of the day. The series starts in January 1980, so the freeze of January 1977 is not in it.

**What I did to it:** the real price is the monthly price corrected with the US consumer price index, in dollars of December 2025. Neither the price nor the index was published for October 2025, so that month uses the middle of September and November for both. For the comparison of 1989 and 2022 I set the real price to 100 in December 1989 and in September 2022 and counted the months from there, 39 months, the length to December 2025. The can cost $1.12 in December 1980 and $1.47 in October 1981, $1.38 in December 1983 and $1.82 in December 1985, $1.80 in December 1989 and $2.29 in July 1990, and $2.78 in September 2022 and $4.82 in December 2025. In dollars of December 2025 it cost $5.69 in July 1990 and $3.14 in February 1998.

**Limits:** the series is a retail price, so it includes the margins of processors, shippers and shops and reacts to a freeze later and less than the wholesale price of concentrate. Frozen concentrate in a can is a smaller part of the orange juice Americans buy than it was in the 1980s, so the later years follow a smaller product. That Brazil and the new groves in southern Florida brought the price down in the 1990s is my reading, not something the price series proves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Carlos Alberto Primo Braga and Simão Davi Silber, "[Brazilian Frozen Concentrated Orange Juice: The Folly of Unfair Trade Cases](https://documents1.worldbank.org/curated/en/266601468770342361/pdf/multi0page.pdf){:target="_blank"}" (World Bank, 1991), on how the Brazilian industry grew with the Florida freezes and the trade cases that followed. Laurent Belsie, "[December Zap Reshapes Industry](https://www.csmonitor.com/1990/0308/afruit.html){:target="_blank"}" (The Christian Science Monitor, 1990), on what the freeze of 1989 did to the growers of central Florida.

{% include ft-charts-script.html %}
