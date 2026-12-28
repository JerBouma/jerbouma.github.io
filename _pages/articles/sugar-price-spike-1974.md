---
title: "The 1974 Sugar Price Spike: Five Times the Price in a Year"
seo_title: "The 1974 Sugar Price Spike Explained"
date: 2035-12-04 15:00:00 +0100
last_modified_at: 2035-12-04
permalink: /articles/sugar-price-spike-1974
excerpt: "Raw sugar on the world market cost more than five times as much in November 1974 as a year before. Twelve months later it had lost about three quarters of that price, and after inflation it never came close again."
description: "The 1974 sugar price spike in data: why world sugar went from $0.22 to $1.24 a kilogram in a year, how the end of US quotas played in, and why it fell back."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the autumn of 1974 the President of the United States went on record about the sugar bowl. By 1977 the world had more sugar than it could sell."
cover:
  image: /assets/images/articles/sugar-price-spike-1974/cover.jpg
  alt: "A black and white photograph of a sugar cane field in Cuba around 1904: a man in a white suit and hat sits on a white horse beside tall cane, a worker bends over the cut stalks in front of him, and a woman in a wide hat stands on the right with cut cane piled across the ground."
  credit: "Cutting cane on a Cuban sugar plantation, Detroit Photographic Company, 1904, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Cutting_cane_on_a_Cuban_sugar_plantation_LCCN94504519.jpg"
  position: "50% 50%"
  creator: "Detroit Photographic Company"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 18 November 1974 President Gerald Ford asked Americans to use less sugar. "I urge all Americans to reduce the amount of sugar in cooking and to put in half the amount usually used to sweeten coffee or tea," his statement read. There was no risk of running out, he said, but prices would stay higher than anyone liked "until production catches up with demand".[^ford]

How did one of the cheapest foods in the shop become a matter for the White House? In twelve months the world price of raw sugar went up more than fivefold, and in the twelve months after that it lost about three quarters again. After inflation, November 1974 is the most expensive month for sugar from 1970 to 2025. I follow it in the World Bank's monthly commodity prices, from 1965 to 2025.

## The World Ate More Sugar Than It Grew

The world grew more sugar every year in the early 1970s, and the crop of 1973/74 was the largest on record at the time.[^usda] The trouble was that people ate even more. For three years in a row consumption had run slightly ahead of production, and the stocks that cushion a bad year had been drawn down. When crops failed in several countries in 1974, there was little left to fall back on.[^ford]

The International Sugar Agreement of 1968 was meant to keep the price within a range by holding exports back when sugar was cheap. It could do little when sugar was dear, and it ran out at the end of 1973.[^carter] From then on the world market went where buyers took it, and they took it up fast:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# the average price of each month in US dollars per kilogram
sugar = economics.get_commodity_prices(commodity=["Sugar world"])
sugar.index = sugar.index.astype(str)
data = sugar.loc["1972-01":"1976-12"]

rise = sugar.loc["1974-11", "Sugar world"] / sugar.loc["1973-11", "Sugar world"]
fall = sugar.loc["1975-11", "Sugar world"] / sugar.loc["1974-11", "Sugar world"] - 1
```
{% endcapture %}
{% include ft-chart.html id="sg74-price" src="/assets/data/article-charts.json" label="Average world price of raw sugar of each month in US dollars per kilogram, January 1972 to December 1976" code=code_price mcp="What was the monthly world price of raw sugar in US dollars per kilogram from January 1972 to December 1976 according to the World Bank Pink Sheet?" %}

**Raw sugar went from $0.22 a kilogram in November 1973 to $1.24 in November 1974.**

That is a monthly average, so on the worst days traders paid even more. The rise reached everything with sugar in it, from jam to soft drinks. Ford's request to put half a spoon in your coffee was made in that mood: the White House also set up hearings on the margins of refiners and grocers, and asked its economic advisers to report every week on signs of speculation.[^ford]

## America Lost Its Shield

For most of the twentieth century American shoppers did not pay the world price of sugar. The Sugar Act of 1934 gave every supplier, at home and abroad, a quota for the US market, and the Department of Agriculture set the quotas so that the price stayed where it wanted it. In normal years that kept American sugar well above the world price, which helped the beet and cane farmers of Louisiana, Florida and the West. In 1974 the gap closed from the other side:

{% capture code_us %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# raw sugar in New York and on the world market, US dollars per kilogram
sugar = economics.get_commodity_prices(commodity=["Sugar US", "Sugar world"])
sugar.index = sugar.index.astype(str)
data = sugar.loc["1965-01":"1979-12"]

premium_1965_1971 = data.loc["1965-01":"1971-12", "Sugar US"].mean() / data.loc["1965-01":"1971-12", "Sugar world"].mean()
average_1974 = data.loc["1974-01":"1974-12"].mean()
```
{% endcapture %}
{% include ft-chart.html id="sg74-us" src="/assets/data/article-charts.json" label="Average price of raw sugar in the United States and on the world market of each month in US dollars per kilogram, January 1965 to December 1979" code=code_us mcp="What were the monthly prices of US raw sugar and world raw sugar in US dollars per kilogram from January 1965 to December 1979 according to the World Bank Pink Sheet?" %}

**In the late 1960s Americans paid about two and a half times the world price for raw sugar, and in 1974 they paid the same.**

The quota system was built for a world with too much sugar, and in 1974 it had nothing to offer. The Department of Agriculture raised the amount it allowed into the country in January, but the extra sugar did not arrive in time, and it soon gave up trying to hold the price down. In the same year the House of Representatives voted down a bill to renew the Sugar Act. The law ran out on 31 December 1974, and with it 41 years of quotas.[^usda]

It is tempting to blame the vote for the price, but the data does not support that. The world price had already doubled in the first months of 1974, and the American price only followed it. What the end of the quotas did change was the years after. American sugar now moved with the world price, down as well as up, until the United States brought back import quotas in 1982.

## Sugar Rose Further Than Oil

Sugar was not the only thing that got dearer in those years. The Soviet Union [bought up a large share of the American wheat harvest in 1972](/articles/soviet-grain-deal-1972), and in October 1973, when Arab oil producers cut supplies and embargoed the United States after the Yom Kippur war, the price of oil quadrupled within months. Against that background, sugar still stood out:

{% capture code_boom %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Sugar world", "Wheat US HRW", "Crude oil average"])
prices.index = prices.index.astype(str)

# each price against its own average of 1972
index = prices / prices.loc["1972-01":"1972-12"].mean() * 100
data = index.loc["1972-01":"1977-12"]

highs = data.max()
december_1977 = data.loc["1977-12"]
```
{% endcapture %}
{% include ft-chart.html id="sg74-boom" src="/assets/data/article-charts.json" label="Monthly prices of world sugar, US wheat and crude oil, January 1972 to December 1977, with the average of 1972 at 100" code=code_boom mcp="What were the monthly prices of world sugar, US hard red winter wheat and the average crude oil price from January 1972 to December 1977 according to the World Bank Pink Sheet, indexed to 100 at their average of 1972?" %}

**At its high sugar cost almost eight times its average of 1972, against about three times for wheat and seven times for oil.**

The difference is in what came after. Oil stayed expensive, because the cartel that had raised it could keep it there. Wheat fell back part of the way. Sugar gave up almost all of its rise, and by the end of 1977 it cost about the same as in 1972 while oil still cost almost seven times as much.

## High Prices Brought Their Own Cure

Ford's statement had said as much: sharp rises in the sugar price "have always been temporary, because they stimulated offsetting production increases of sugarcane and sugar beets".[^ford] Three years later President Jimmy Carter could look back on it. "High prices during 1974 and 1975 had stimulated world production, cut world demand, and encouraged the development of high fructose corn syrup, a direct competitor with beet and cane sugar," he wrote to the Senate.[^carter] Growers planted more, buyers used less, and American corn refiners got the push they needed for a sweetener made from corn starch, which the Department of Agriculture had already called "of great potential economic importance".[^usda]

After inflation the high of 1974 has never been matched:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# the monthly world sugar price in dollars of December 2025
sugar = economics.get_commodity_prices(commodity=["Sugar world"])["Sugar world"]
real = economics.get_commodity_prices(commodity=["Sugar world"], deflate_with="United States")["Sugar world"]

# no US consumer price index for October 2025: the middle of September and November
real = sugar.loc["1970-01":] / (sugar / real).loc["1970-01":].interpolate()
real.index = real.index.astype(str)
data = real.loc["1970-01":"2025-12"]

november_1974, october_1980, december_2025 = data.loc[["1974-11", "1980-10", "2025-12"]]
```
{% endcapture %}
{% include ft-chart.html id="sg74-real" src="/assets/data/article-charts.json" label="Average world price of raw sugar of each month in US dollars per kilogram of December 2025, January 1970 to December 1985 and January 1970 to December 2025" code=code_real mcp="What was the monthly world price of raw sugar from January 1970 to December 2025 according to the World Bank Pink Sheet in real terms, deflated with United States consumer prices?" %}

**In dollars of December 2025, sugar cost $7.80 a kilogram in November 1974 and $0.32 in December 2025.**

The producing and importing countries tried again to hold the price in a band. The International Sugar Agreement of 1977 aimed for 11 to 21 cents a pound, about $0.24 to $0.46 a kilogram, defended with export quotas and a reserve of sugar held back in the exporting countries.[^carter] It did not stop a second spike in 1980, which reached less than half of the old high after inflation, and in the 1980s the price fell to a fraction of it. By then American soft drink makers were moving to corn syrup.

## Then and Now: The Rise of 2009 to 2011 Was Half as Steep

The world price climbed hard once more from 2009. In 2009 India, one of the largest growers and eaters of sugar, expected its output to fall by about 40%, because farmers had moved to better-paying crops, and it had to buy millions of tons abroad.[^voa] Bad weather in Brazil, the largest exporter, came on top of it. The price rose for two years, with a dip in 2010, and the two rises look very different when both are counted from the month before they started and corrected for inflation:

{% capture code_2009 %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# the monthly world sugar price in dollars of December 2025
sugar = economics.get_commodity_prices(commodity=["Sugar world"])["Sugar world"]
real = economics.get_commodity_prices(commodity=["Sugar world"], deflate_with="United States")["Sugar world"]

# no US consumer price index for October 2025: the middle of September and November
real = sugar.loc["1970-01":] / (sugar / real).loc["1970-01":].interpolate()
real.index = real.index.astype(str)


def after(series: pd.Series, month: str, length: int = 36) -> pd.Series:
    """The series from a month to 36 months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position : position + length + 1]
    return (window / series.loc[month] * 100).reset_index(drop=True)


data = pd.DataFrame({"From December 1973": after(real, "1973-12"), "From December 2008": after(real, "2008-12")})
highs = data.max()
```
{% endcapture %}
{% include ft-chart.html id="sg74-2009" src="/assets/data/article-charts.json" label="Real world sugar price by months from December 1973 and from December 2008, with that month at 100, 36 months" code=code_2009 mcp="What was the monthly world price of raw sugar from December 1973 to December 1976 and from December 2008 to December 2011 according to the World Bank Pink Sheet in real terms, deflated with United States consumer prices?" %}

**After inflation, sugar rose to more than four times its starting level in 1974 and to less than two and a half times in 2011.**

The rise of 2009 also took longer to reach its high, about two years instead of eleven months, and it ended at about an eighth of the real price of 1974. My reading is that a market with more growers and a substitute in corn syrup had more room to give than the market of 1974, which ran on thin stocks and had few alternatives. The data shows the size and timing of the rises, not why they differ. For anyone who follows sugar, the series I would watch are the stocks left at the end of each season, measured against a year's consumption, and the weather over the cane fields of Brazil and India.

[^ford]: [Gerald R. Ford, Statement on Sugar Imports, 18 November 1974, The American Presidency Project](https://www.presidency.ucsb.edu/documents/statement-sugar-imports-0){:target="_blank"}
[^usda]: [Roy A. Ballinger, A History of Sugar Marketing Through 1974, Agricultural Economic Report No. 382, US Department of Agriculture, March 1978](https://ageconsearch.umn.edu/record/307665){:target="_blank"}
[^carter]: [Jimmy Carter, International Sugar Agreement, 1977: Message to the Senate Transmitting the Agreement, 25 January 1978, The American Presidency Project](https://www.presidency.ucsb.edu/documents/international-sugar-agreement-1977-message-the-senate-transmitting-the-agreement){:target="_blank"}
[^voa]: [Heda Bayron, "As Indian Sugar Production Falls, World Prices Surge", Voice of America, 2 November 2009](https://www.voanews.com/amp/a-13-2009-08-20-voa18-68805402/412404.html){:target="_blank"}

### Data and method

**Source:** monthly prices of raw sugar on the world market and in the United States, US hard red winter wheat and crude oil are from the World Bank's [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), January 1960 to December 2025. The history of the quota system and the record crop of 1973/74 are from the Department of Agriculture's history of sugar marketing, and the policy of 1974 and 1977 from the statements of Presidents Ford and Carter.

**How the series is built:** the Pink Sheet gives the average price of each month in US dollars per kilogram, to the cent. The world price is the International Sugar Agreement price of raw sugar free on board at Caribbean ports. The US price is raw sugar delivered to New York, under the quota system until the end of 1974. Crude oil is the average of Brent, Dubai and West Texas Intermediate.

**What I did to it:** the real prices are the monthly prices corrected with US consumer prices, in dollars of December 2025, from January 1970. For the comparison with wheat and oil I set each price to 100 at its own average of 1972. For the two rises I counted the months from December 1973 and December 2008 and set those months to 100. Raw sugar averaged $0.22 a kilogram in November 1973, $1.24 in November 1974 and $0.30 in November 1975, 5.6 times as much and then 76% less. From 1965 to 1971 the US price averaged 2.5 times the world price, and in 1974 both averaged $0.65. In dollars of December 2025 sugar cost $1.82 in December 1973, $7.80 in November 1974, $3.40 in October 1980, $0.40 in December 2008, $0.96 in January 2011 and $0.32 in December 2025.

**Limits:** monthly averages hide the highs of single trading days. The prices are given to the cent, so the small moves of the 1960s and early 1970s show as steps. No US consumer price index was published for October 2025, so the real price of that month uses the middle of the index of September and November. That corn syrup and wider growing made the market of 2009 calmer than that of 1974 is my reading, not something the data proves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Pink Sheet directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Roy A. Ballinger, "[A History of Sugar Marketing Through 1974](https://ageconsearch.umn.edu/record/307665){:target="_blank"}" (US Department of Agriculture, 1978), on the quota system from 1934 to its end and the sugar agreements before it. Jimmy Carter, "[Message to the Senate Transmitting the International Sugar Agreement, 1977](https://www.presidency.ucsb.edu/documents/international-sugar-agreement-1977-message-the-senate-transmitting-the-agreement){:target="_blank"}" (1978), on what the boom left behind and how the new agreement was meant to prevent another.

{% include ft-charts-script.html %}
