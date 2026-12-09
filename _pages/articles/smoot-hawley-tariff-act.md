---
title: "Smoot-Hawley: US Exports Fell 67% in Three Years"
seo_title: "Smoot-Hawley Tariff Act Effects: US Trade Fell by Two Thirds"
date: 2027-06-13 09:00:00 +0200
last_modified_at: 2027-06-13
permalink: /articles/smoot-hawley-tariff-act
excerpt: "The United States exported $5.9 billion of goods and services in 1929 and $2.0 billion in 1932, a fall of 66.7%. The Smoot-Hawley tariff of June 1930 explains part of it, and falling incomes and falling prices explain more."
description: "Smoot-Hawley Tariff Act effects in data: US exports fell 66.7% from 1929 to 1932 and from 5.7% to 3.3% of GDP. What the tariff, deflation and other countries did."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Congress raised import duties in June 1930, half a year into a depression. Trade fell by two thirds, and the data shows how much of that a tariff can be blamed for."
key_points:
  - "Exports of the United States fell from $5.9 billion in 1929 to $2.0 billion in 1932, a fall of 66.7%, and imports fell 65.3% between 1929 and 1933."
  - "GDP in dollars fell 43.1% over the same three years, so exports went from 5.7% to 3.3% of GDP, lower than in any year from 1900 to 1931."
  - "Exports in dollars fell in all 65 countries with data and more than halved in 48 of them, and research puts about a quarter of the fall in American import volumes on the tariff."
cover:
  image: /assets/images/articles/smoot-hawley-tariff-act/cover.jpg
  alt: "A black and white photograph of two older men in three-piece suits standing side by side in front of a stone building, the man on the right wearing round glasses."
  credit: "Representative Willis C. Hawley (left) and Senator Reed Smoot in Washington, 11 April 1929, National Photo Company, Library of Congress, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Smoot_and_Hawley_standing_together,_April_11,_1929.jpg"
  position: "50% 30%"
  creator: "National Photo Company"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1932 the United States exported $2.0 billion of goods and services. In 1929 that had been $5.9 billion, so two thirds of the country's exports were gone within three years.

What did the Smoot-Hawley tariff do to trade? President Hoover signed the Tariff Act of 1930 on 17 June 1930, and by 1932 exports were 66.7% lower than in 1929 and imports 65.2%. Most of that fall came from the depression and from falling prices, and the tariff added to it. It matters because a tariff rarely arrives alone: incomes, prices and the response of other countries all move at the same time, and the trade figures show the sum. I follow exports, imports, GDP and prices of the United States per year with the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, from 1925 to 1940, and the exports of 65 countries in dollars from 1925 to 1938.

## Exports Fell 66.7% in Three Years and Imports 65.3%

The act is named after Senator Reed Smoot of Utah and Representative Willis Hawley of Oregon, and it started in 1929 as help for farmers. By the time it had passed Congress it covered industry as well: the version that passed the House raised 845 tariff rates and cut 82. More than 1,000 economists signed a letter that asked Hoover for a veto, and [he signed it anyway](https://www.cfr.org/blog/twe-remembers-herbert-hoover-signs-smoot-hawley-tariff-law){:target="_blank"}. Exports and imports in dollars, with both against GDP on the second tab:

{% capture code_trade %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1925-01-01", end_date="1945-12-31")

data = pd.DataFrame(
    {
        "Exports": economics.get_exports(countries="United States")["United States"],
        "Imports": economics.get_imports(countries="United States")["United States"],
        "GDP": economics.get_gross_domestic_product(countries="United States")["United States"],
    }
).astype(float)
data.index = data.index.astype(str)

# the change since 1929, in dollars of each year
change = data / data.loc["1929"] - 1
one_year = data.loc["1930"] / data.loc["1929"] - 1

# the first year in which each was above its value of 1929 again
later = data.loc["1930":]
first_year_above = {column: later[later[column] > data[column].loc["1929"]].index[0] for column in ["Exports", "Imports"]}

# in billions of dollars, and as an index with 1929 at 100
billions = (data[["Exports", "Imports"]] / 1000).loc["1925":"1940"]
index = (data / data.loc["1929"] * 100).loc["1925":"1940"]
```
{% endcapture %}
{% include ft-chart.html id="sh-trade" src="/assets/data/article-charts.json" label="Exports and imports of goods and services of the United States in billions of dollars, 1925 to 1940, and exports, imports and GDP with 1929 at 100" code=code_trade mcp="What were the exports, the imports and the gross domestic product of the United States in each year from 1925 to 1940 according to the Global Macro Database, and how much lower was each of them in 1932 and 1933 than in 1929?" %}

**Exports fell 66.7% between 1929 and 1932, from $5.9 billion to $2.0 billion, and imports fell 65.3% between 1929 and 1933, from $5.6 billion to $1.9 billion.** A quarter of both was already gone in 1930, the year of the act: exports were 25.2% lower than in 1929 and imports 25.8%.

A tariff is a tax on imports, so the act alone would explain a fall in imports, but exports fell just as much. Other countries bought less because their own incomes were falling, and several of them raised duties against American goods in return. The recovery took long as well. Exports in dollars were above their level of 1929 again in 1945 and imports in 1943, both in the middle of a war.

## Trade Fell From 5.7% to 3.3% of GDP

A country in a depression buys less of everything, foreign goods included. So the first question is how much of the fall is simply the depression. The second tab of the chart above gives the start of an answer: GDP in dollars fell 43.1% between 1929 and 1932, and exports 66.7%. Dividing the one by the other takes the size of the economy and the price level out of the picture. Exports and imports as a share of GDP, with the years from 1900 to 1975 on the second tab:

{% capture code_share %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1975-12-31")

share = pd.DataFrame(
    {
        "Exports": economics.get_exports_to_gdp_ratio(countries="United States")["United States"],
        "Imports": economics.get_imports_to_gdp_ratio(countries="United States")["United States"],
    }
).astype(float)
share.index = share.index.astype(str)

# was the share of 1932 lower than in every earlier year since 1900?
lowest_since_1900 = (share.loc[:"1931"] > share.loc["1932"]).all()

before = share.loc["1925":"1929"].mean()
after = share.loc["1933":"1939"].mean()

# the years in which each share was at or above its level of 1929 again
later = share.loc["1930":]
back = {column: list(later[later[column] >= share[column].loc["1929"]].index[:3]) for column in share.columns}
```
{% endcapture %}
{% include ft-chart.html id="sh-share" src="/assets/data/article-charts.json" label="Exports and imports of goods and services as a share of GDP in the United States, 1925 to 1940 and 1900 to 1975" code=code_share mcp="What were exports and imports as a share of GDP in the United States in each year from 1925 to 1940 according to the Global Macro Database, and in which year after 1929 was each share back at its 1929 level?" %}

**Exports went from 5.7% of GDP in 1929 to 3.3% in 1932, and imports from 5.3% to 3.2%.** Both were lower than in any year from 1900 to 1931. Had trade only followed the economy down, exports would have fallen 43.1% and the share would have stayed where it was. The other 23.6 percentage points of the fall come from trade shrinking faster than income.

That part did not come back with the economy. From 1933 to 1939 exports averaged 3.9% of GDP, against 5.8% from 1925 to 1929. On the second tab exports are above their share of 1929 in 1946 and 1947, the years of post-war aid to Europe, and after that not until 1973. Imports got there in 1971. The United States traded less with the rest of the world for about 40 years, and the tariff of 1930 stands at the start of that period.

## Prices Fell 24.6% and Made Every Fixed Duty Heavier

Part of what looks like a trade collapse is a price collapse, and the falling prices also raised the tariff. Many American duties were specific, a fixed number of cents per pound or per yard. A duty of 2 cents on a pound that costs 10 cents is a tariff of 20%. When the price falls by a quarter the duty is the same 2 cents, and the tariff is about 27%. Consumer price inflation per year, with the price level on the second tab and exports after inflation on the third:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1924-01-01", end_date="1940-12-31")

data = pd.DataFrame(
    {
        "Consumer prices": economics.get_consumer_price_index(countries="United States", period="yearly")["United States"],
        "GDP deflator": economics.get_gross_domestic_product_deflator(countries="United States")["United States"],
        "Exports": economics.get_exports(countries="United States")["United States"],
    }
).astype(float)
data.index = data.index.astype(str)

inflation = data["Consumer prices"].pct_change().loc["1925":"1940"]
price_fall = data[["Consumer prices", "GDP deflator"]].loc[["1932", "1933"]] / data[["Consumer prices", "GDP deflator"]].loc["1929"] - 1

# exports after inflation: the dollar value divided by the price of everything the country produces
data["Exports after inflation"] = data["Exports"] / data["GDP deflator"]
change = data[["Exports", "Exports after inflation"]].loc["1932"] / data[["Exports", "Exports after inflation"]].loc["1929"] - 1

# a duty of 2 cents on a pound of 10 cents, before and after the price falls by a quarter
tariff_before = 2 / 10
tariff_after = 2 / (10 * 0.75)

# as an index with 1929 at 100
index = (data / data.loc["1929"] * 100).loc["1925":"1940"]
```
{% endcapture %}
{% include ft-chart.html id="sh-prices" src="/assets/data/article-charts.json" label="Consumer price inflation in the United States per year, 1925 to 1940, the consumer price index and the GDP deflator with 1929 at 100, and exports in dollars and after inflation" code=code_prices mcp="Using the Global Macro Database, what were the consumer price index and the GDP deflator of the United States in each year from 1929 to 1933, how much did each fall between 1929 and 1933, and how much did exports fall between 1929 and 1932 after dividing them by the GDP deflator?" %}

**Consumer prices in the United States fell 24.6% between 1929 and 1933, with falls of 8.9% in 1931 and 10.3% in 1932.** With the price of everything the country produces taken out, exports fell 56.4% between 1929 and 1932 where the dollar figure says 66.7%. So roughly a tenth of the 1929 value disappeared through prices, and the rest was goods that were no longer shipped.

The deflation is also why the effect of the act is hard to read from its text. Douglas Irwin estimated that the higher rates of 1930 by themselves cut imports by 4% to 8%, and that deflation working on the specific duties cut them by another 8% to 10%. The volume of American imports fell by about 40% in the two years after June 1930, and he puts nearly a quarter of that on the higher effective tariff, which leaves three quarters for the depression. These are estimates from a model, since the yearly data shows the fall and can't split it.

## Exports More Than Halved in 48 of 65 Countries

One country's imports are another country's exports, so the same fall shows up everywhere. The figures of different countries can only be compared in one currency, which makes this a comparison in dollars. Exports of three large economies with 1929 at 100, and three more on the second tab:

{% capture code_world %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1925-01-01", end_date="1938-12-31")

# exports of every country in millions of US dollars, for the countries with a value in every year
exports = economics.get_exports(usd=True).astype(float)
exports.index = exports.index.astype(str)
exports = exports.loc["1925":"1938"].dropna(axis=1)

change = exports.loc["1932"] / exports.loc["1929"] - 1
countries = len(change)
fell = (change < 0).sum()
more_than_halved = (change <= -0.5).sum()
median = change.median()
rank_united_states = change.rank().loc["United States"]

# the United Kingdom in pounds, to see what the fall of the pound adds
pounds = economics.get_exports(countries="United Kingdom")["United Kingdom"].astype(float)
pounds.index = pounds.index.astype(str)
change_in_pounds = pounds.loc["1932"] / pounds.loc["1929"] - 1

# as an index with 1929 at 100
selection = ["United States", "United Kingdom", "Germany", "Canada", "France", "Netherlands"]
index = exports[selection] / exports[selection].loc["1929"] * 100
```
{% endcapture %}
{% include ft-chart.html id="sh-world" src="/assets/data/article-charts.json" label="Exports of the United States, the United Kingdom, Germany, Canada, France and the Netherlands in US dollars with 1929 at 100, 1925 to 1938" code=code_world mcp="Using the Global Macro Database, what were the exports in US dollars of the United States, the United Kingdom, Germany, Canada, France and the Netherlands in each year from 1929 to 1933, as an index with 1929 at 100?" %}

**Exports in dollars were lower in 1932 than in 1929 in all 65 countries with data, and in 48 of them they had more than halved.** The median country lost 56.9%. The United States, at 66.7%, had the eleventh largest fall of the 65, and among the countries above it were exporters of one or two raw materials, such as Chile with its copper and nitrate.

The six countries in the chart lost between 57.5% (Germany) and 66.7% in three years, which is close together for economies that were run so differently. That fits a cause they shared, which was falling income and falling prices everywhere, and a tariff war on top of it. Jakob Madsen estimated for 17 countries that the volume of world trade fell by about a third between 1929 and 1932: 14% because of lower incomes, 8% because of tariff increases that governments chose, 5% because deflation raised existing duties and 6% because of quotas and other barriers. By that count trade barriers did about as much damage as the depression itself, and the American act was one of many.

## Then and Now: In 2009 Exports Fell 13.8% and Were Back in a Year

The same data has a later case in which income fell and tariffs did not rise. After the financial crisis of 2008, trade around the world dropped within months, and Congress passed no tariff act. The two episodes by years since their peak, with imports on the second tab and exports as a share of GDP on the third:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1929-01-01", end_date="2016-12-31")

data = pd.DataFrame(
    {
        "Exports": economics.get_exports(countries="United States")["United States"],
        "Imports": economics.get_imports(countries="United States")["United States"],
        "GDP": economics.get_gross_domestic_product(countries="United States")["United States"],
        "Exports to GDP": economics.get_exports_to_gdp_ratio(countries="United States")["United States"],
        "Consumer prices": economics.get_consumer_price_index(countries="United States", period="yearly")["United States"],
    }
).astype(float)
data.index = data.index.astype(str)


def since(series: pd.Series, start: str, years: int = 8) -> pd.Series:
    """The series from a starting year, as an index with that year at 100."""
    position = series.index.get_loc(start)
    return (series.iloc[position : position + years + 1] / series.loc[start] * 100).reset_index(drop=True)


starts = {"From 1929": "1929", "From 2008": "2008"}
exports = pd.DataFrame({name: since(data["Exports"], start) for name, start in starts.items()})
imports = pd.DataFrame({name: since(data["Imports"], start) for name, start in starts.items()})
share = pd.DataFrame({name: since(data["Exports to GDP"], start) for name, start in starts.items()})

first_year = data.loc["2009"] / data.loc["2008"] - 1
share_of_gdp = data["Exports to GDP"].loc["2008":"2011"]
```
{% endcapture %}
{% include ft-chart.html id="sh-then-now" src="/assets/data/article-charts.json" label="Exports, imports and exports as a share of GDP of the United States by years since 1929 and since 2008, with the first year at 100" code=code_then_now mcp="Using the Global Macro Database, what were the exports, the imports and exports as a share of GDP of the United States in each year from 2008 to 2016, and how do they compare, as an index with the first year at 100, with the same series from 1929 to 1937?" %}

**Exports of the United States fell 13.8% in 2009 and were 1.2% above their level of 2008 in 2010.** Imports fell 22.3% and were back in 2011. Eight years after the peak, exports in dollars were 21.8% higher in 2016 than in 2008, where they were 32.0% lower in 1937 than in 1929.

Both episodes start alike, with trade falling much more than the economy. GDP in dollars fell 2.0% in 2009, and exports went from 12.4% to 10.9% of GDP in one year. The recovery was very different. In 2011 exports were 13.6% of GDP, above the share of 2008, where after 1929 that took until 1946. Prices did not help the tariff along either, because consumer prices fell 0.4% in 2009 and rose again the year after.

Two episodes prove little, and the first depression was far deeper than the second. But they point the same way as the estimates of Irwin and Madsen. A fall in income takes trade down quickly, and trade returns when income does. Barriers keep it down after that, and taking them away works the other way, as in [China's exports after it joined the WTO in 2001](/articles/china-wto-accession). For anyone who looks at a new tariff, the series to watch is trade as a share of GDP, because trade in dollars also moves with income and prices. Next to that it helps to follow the price level wherever duties are fixed amounts, and what the trading partners do to their own duties in the year after.


### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly: exports, imports, GDP, the consumer price index and the GDP deflator of the United States from 1900 to 1975 and from 2008 to 2016, and the exports in US dollars of the 65 countries that have a value in every year from 1925 to 1938.

**How the series is built:** exports and imports are goods and services together, in millions of dollars at the prices of each year. The shares of GDP divide them by GDP at current prices. For other countries the database converts the national figures to dollars at the exchange rate of each year.

**What I did to it:** the falls are the change between two years, mostly 1929 and 1932, the lowest year for exports. Exports after inflation are the dollar value divided by the GDP deflator. For the comparison between countries I only used the change within each country, because the dollar levels of some countries in the database are on a different scale, and I counted the countries whose exports had more than halved. The comparison with 2008 puts both series at 100 in the year before the fall.

**Limits:** the data is yearly, so it can't show the months around June 1930, and 1930 is half a year under each tariff. The GDP deflator is not the price of exports, which fell more, so exports after inflation fell less than 56.4%. The British fall of 62.0% in dollars is 47.2% in pounds, because the pound left gold in September 1931, and the devaluation of the dollar in 1933 and 1934 lifts the dollar exports of other countries from 1933. Tariff rates are not in the data: the split between the tariff, deflation and income comes from the two papers below, and the dates and the count of tariff rates from the historical literature.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Douglas Irwin, "[The Smoot-Hawley Tariff: A Quantitative Assessment](https://ideas.repec.org/a/tpr/restat/v80y1998i2p326-334.html){:target="_blank"}" (The Review of Economics and Statistics, 1998), with the estimates of what the act and the deflation did to imports. Jakob Madsen, "[Trade Barriers and the Collapse of World Trade During the Great Depression](https://ideas.repec.org/a/wly/soecon/v67y2001i4p848-868.html){:target="_blank"}" (Southern Economic Journal, 2001), with the split of the fall in world trade for 17 countries. Douglas Irwin, "[Changes in U.S. Tariffs: Prices or Policies?](https://ideas.repec.org/p/nbr/nberwo/5665.html){:target="_blank"}" (NBER Working Paper 5665, 1996), on how import prices moved the average American tariff between 1865 and 1973.

{% include ft-charts-script.html %}
