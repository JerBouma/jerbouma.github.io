---
title: "Smoot-Hawley: US Exports Fell 67% in Three Years"
seo_title: "Smoot-Hawley Tariff Act Effects: US Trade Fell by Two Thirds"
date: 2028-10-24 15:00:00 +0200
last_modified_at: 2027-12-07
permalink: /articles/smoot-hawley-tariff-act
excerpt: "In June 1930 the United States raised its duties on imports, half a year into a depression. Within three years two thirds of its exports were gone, and the tariff was only part of the reason."
description: "Smoot-Hawley Tariff Act effects in data: US exports fell 66.7% from 1929 to 1932 and from 5.7% to 3.3% of GDP. What the tariff, deflation and other countries did."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the summer of 1930, with the Great Depression under way, Congress raised hundreds of import duties. What followed for American trade became the best-known warning in trade policy."
cover:
  image: /assets/images/articles/smoot-hawley-tariff-act/cover.jpg
  alt: "A black and white photograph of two older men in three-piece suits standing side by side in front of a stone building, the man on the right wearing round glasses."
  credit: "Representative Willis C. Hawley (left) and Senator Reed Smoot in Washington, 11 April 1929, National Photo Company, Library of Congress, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Smoot_and_Hawley_standing_together,_April_11,_1929.jpg"
  position: "50% 30%"
  creator: "National Photo Company"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the 1920s, while American cities boomed, the farms did badly. Crop prices had fallen through the decade, and Republicans in Congress saw higher duties on farm imports as a way to help farmers and to win their votes. The bill that came out of it carries the names of its two sponsors: Willis Hawley of Oregon, who chaired the committee of the House that writes tax laws, and Reed Smoot of Utah, who chaired the finance committee of the Senate. While it was still in Congress, the stock market crashed in October 1929, and by the time it reached President Herbert Hoover the country was sliding into the Great Depression.

This is the story of what happened to American trade after Hoover signed it, and of how much of that the tariff can be blamed for. I follow exports, imports, GDP and prices of the United States per year with the Global Macro Database, and the exports of 65 countries in dollars.

## A Bill for Farmers Became a Bill for Everyone

Once the bill was on the table, nearly every member of Congress wanted protection for the industries back home, and the duties spread from crops to factory goods. Smoot had the sugar beet growers of Utah to think of, who competed with sugar from Cuba. The version that passed the House raised more than eight hundred tariff rates and cut fewer than a hundred. More than a thousand economists signed a letter that asked Hoover for a veto, and some of the people around him, Henry Ford among them, argued against the bill as well.[^cfr] He signed it in the middle of June 1930, with the depression already under way:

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

**Within three years two thirds of American exports were gone, and imports fell just as far.**

A tariff is a tax on imports, so the act by itself would explain fewer imports. Exports fell as well, because other countries bought less when their own incomes were falling, and because many of them saw the act as an attempt to shut out their goods. The damage took a long time to repair, and only during the Second World War did American exports and imports pass their dollar value of 1929 again.

## Trade Shrank Faster Than the Economy

A country in a depression buys less of everything, foreign goods included, so part of the fall is simply the depression. The American economy, measured by its GDP in dollars, shrank by more than two fifths in the same three years. Dividing trade by GDP takes the size of the economy and the price level out of the picture, and what is left still fell:

{% capture code_share %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2025-12-31")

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

# the three tabs, and where the shares stood in 2025
tabs = {"1925 to 1940": share.loc["1925":"1940"], "1900 to 1975": share.loc["1900":"1975"], "1900 to 2025": share.loc["1900":"2025"]}
in_2025 = share.loc["2025"]
```
{% endcapture %}
{% include ft-chart.html id="sh-share" src="/assets/data/article-charts.json" label="Exports and imports of goods and services as a share of GDP in the United States, 1925 to 1940, 1900 to 1975 and 1900 to 2025" code=code_share mcp="What were exports and imports as a share of GDP in the United States in each year from 1900 to 2025 according to the Global Macro Database, in which year after 1929 was each share back at its 1929 level, and where did both stand in 2025?" %}

**By 1932 trade was a smaller part of the American economy than in any year since at least 1900.**

Had trade only followed the economy down, its share would have stayed where it was. Instead exports went from almost 6% of GDP to just over 3%, and that part did not come back when the economy recovered. In 1934 Congress gave the president the power to lower duties in agreements with other countries one by one,[^cfr] which slowly began to undo the act. Even so, apart from the years of aid to Europe after the war, exports stayed below their share of 1929 until the early 1970s. The tariff of 1930 stands at the start of that period of about forty years, next to the depression and the war.

After that, trade became a far larger part of the American economy. In 2025 exports were about 11% of GDP, almost twice their share of 1929, and imports about 14%.

## Falling Prices Made Every Duty Heavier

Part of what looks like a collapse of trade was a collapse of prices, and the falling prices raised the tariff as well. Many American duties were set as a fixed amount, so many cents per pound or per yard. A duty of 2 cents on a pound of goods that costs 10 cents is a fifth of the price. When the price falls by a quarter the duty is still 2 cents, and it is suddenly more than a quarter of the price. Prices in the shops fell year after year:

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

**Prices in the United States fell by about a quarter in four years.**

That makes the effect of the act hard to read from its text. Douglas Irwin, an economist who has studied the tariff in detail, estimated that the higher rates of 1930 cut American imports by a few percent on their own, and that falling prices working on the fixed duties cut them by somewhat more. Together, the two explain nearly a quarter of the fall in the amount of goods the country imported in the two years after the act, by his estimate.[^irwin] These are estimates from a model, since yearly figures show how far trade fell but can't split that into its causes.

## The Rest of the World Answered

One country's imports are another country's exports, so the fall spread. Angry at what they saw as an American attack on their exports, governments raised their own duties against American goods and others and set quotas on how much could come in.[^cfr] In 1931 Britain stopped exchanging pounds for gold at a fixed rate, the pound fell, and currencies started to move against each other as well. Britain, which had stood for free trade for most of a century, even introduced a general tariff of its own in 1932.[^britain] Countries that were run very differently lost their exports almost in step:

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

**Exports in dollars fell in every one of the 65 countries with data, and in most of them by more than half.**

That points to causes they shared: falling incomes, falling prices and a growing wall of barriers. Countries that lived from one or two raw materials, such as Chile with its copper and nitrate, were among those hit hardest. Jakob Madsen, who studied the trade of seventeen countries, estimated that the barriers, including the duties that falling prices made heavier, did a little more damage to world trade than the fall in incomes.[^madsen] By that count the American act was one barrier among many.

## Then and Now: In 2009 Trade Fell and Came Back

There is a later episode in which incomes fell and tariffs did not rise. In the financial crisis of 2008, when banks stopped lending to each other and to their customers, trade around the world dropped within months, and Congress passed no tariff act. Here are the two falls side by side, each measured from the year before it started:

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

**The fall after 1929 took until after the war to undo, and the fall of 2009 about two years.**

Both episodes start alike, with trade falling much more than the economy. In 2009, however, prices hardly fell, so no duty grew heavier on its own, and trade recovered as soon as incomes did.

Two episodes prove little, and the depression of the 1930s was far deeper than the recession of 2009. But they point the same way as the work of Irwin and Madsen: a fall in income takes trade down quickly and trade returns when income does, while barriers keep it down for much longer. Taking barriers away works the other way, as [China's exports after it joined the WTO in 2001](/articles/china-wto-accession) showed. In 2025 the United States raised its duties again, to the highest average level since the 1930s.[^yale] For anyone who follows what that does, the series to watch is trade as a share of GDP, because trade in dollars also moves with incomes and prices. Next to that, I would follow the price level wherever duties are fixed amounts, and what the trading partners do with their own duties in the year after.

[^cfr]: [James M. Lindsay, "TWE Remembers: Herbert Hoover Signs the Smoot-Hawley Tariff Law", Council on Foreign Relations, 17 June 2013](https://www.cfr.org/blog/twe-remembers-herbert-hoover-signs-smoot-hawley-tariff-law){:target="_blank"}
[^irwin]: [Douglas Irwin, "The Smoot-Hawley Tariff: A Quantitative Assessment", The Review of Economics and Statistics, 1998](https://ideas.repec.org/a/tpr/restat/v80y1998i2p326-334.html){:target="_blank"}
[^madsen]: [Jakob Madsen, "Trade Barriers and the Collapse of World Trade During the Great Depression", Southern Economic Journal, 2001](https://ideas.repec.org/a/wly/soecon/v67y2001i4p848-868.html){:target="_blank"}
[^britain]: [UK Parliament, Hansard, debate on the Import Duties Act, 5 May 1932](https://api.parliament.uk/historic-hansard/commons/1932/may/05/import-duties-act-1932){:target="_blank"}
[^yale]: [The Budget Lab at Yale, "State of U.S. Tariffs: August 7, 2025"](https://budgetlab.yale.edu/research/state-us-tariffs-august-7-2025){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly: exports, imports, GDP, the consumer price index and the GDP deflator of the United States from 1900 to 1975 and from 2008 to 2016, exports and imports as a share of GDP up to 2025, and the exports in US dollars of the 65 countries that have a value in every year from 1925 to 1938.

**How the series is built:** exports and imports are goods and services together, in millions of dollars at the prices of each year. The shares of GDP divide them by GDP at current prices. For other countries the database converts the national figures to dollars at the exchange rate of each year.

**What I did to it:** the falls are the change between two years, mostly 1929 and 1932, the lowest year for exports. Exports after inflation are the dollar value divided by the GDP deflator. For the comparison between countries I only used the change within each country, because the dollar levels of some countries in the database are on a different scale, and I counted the countries whose exports had more than halved. The comparison with 2008 puts both series at 100 in the year before the fall.

**Limits:** the data is yearly, so it can't show the months around June 1930, and 1930 is half a year under each tariff. The GDP deflator is not the price of exports, which fell more, so exports after inflation fell less than 56.4%. The British fall of 62.0% in dollars is 47.2% in pounds, because the pound left gold in September 1931, and the devaluation of the dollar in 1933 and 1934 lifts the dollar exports of other countries from 1933. Tariff rates are not in the data: the split between the tariff, deflation and income comes from the papers of Irwin and Madsen, and the dates and the count of tariff rates from the historical literature.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Douglas Irwin, "[The Smoot-Hawley Tariff: A Quantitative Assessment](https://ideas.repec.org/a/tpr/restat/v80y1998i2p326-334.html){:target="_blank"}" (The Review of Economics and Statistics, 1998), with the estimates of what the act and the deflation did to imports. Jakob Madsen, "[Trade Barriers and the Collapse of World Trade During the Great Depression](https://ideas.repec.org/a/wly/soecon/v67y2001i4p848-868.html){:target="_blank"}" (Southern Economic Journal, 2001), with the split of the fall in world trade for 17 countries. Douglas Irwin, "[Changes in U.S. Tariffs: Prices or Policies?](https://ideas.repec.org/p/nbr/nberwo/5665.html){:target="_blank"}" (NBER Working Paper 5665, 1996), on how import prices moved the average American tariff between 1865 and 1973.

{% include ft-charts-script.html %}
