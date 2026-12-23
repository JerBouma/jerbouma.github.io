---
title: "The First Globalisation: Trade Took 80 Years to Get Back"
seo_title: "First Globalization 1870-1914: Trade Before the War in Data"
date: 2034-05-02 15:00:00 +0200
last_modified_at: 2034-05-02
permalink: /articles/first-globalisation-1870-1914
excerpt: "In 1913 Britain sold a third of what it made abroad. Across 21 economies, two world wars and the Depression cut exports to less than a twentieth of output, and only from 1995 did they stay above the level of 1913 again."
description: "The first globalisation in data: exports reached a third of British GDP by 1913, fell below 5% of output in 21 economies by 1943 and beat 1913 for good in 1995."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Before 1914 a Londoner could buy goods and shares from every continent without leaving his bed. Then two wars and a depression closed the borders, and reopening them took most of a century."
cover:
  image: /assets/images/articles/first-globalisation-1870-1914/cover.jpg
  alt: "Painting of the inauguration ceremony of the Suez Canal at Port Said in 1869, with crowds in white robes on the beach, three decorated pavilions, flags and a line of sailing ships and steamers on the horizon."
  credit: "The inauguration of the Suez Canal at Port Said, 1869, Édouard Riou, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:L%27inauguration_du_canal_de_Suez,_17_November_1869_Gal18_riou_001f.jpg"
  position: "50% 55%"
  creator: "Édouard Riou"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1919, with the peace talks in Paris behind him, John Maynard Keynes looked back at the world that had ended in August 1914. "The inhabitant of London could order by telephone, sipping his morning tea in bed, the various products of the whole earth, in such quantity as he might see fit, and reasonably expect their early delivery upon his doorstep," he wrote, and by the same means "adventure his wealth in the natural resources and new enterprises of any quarter of the world".[^keynes] Most people of his time took that world for granted.

How far had trade really gone before 1914, and how long did it take to get back there? In 1913 Britain sold a third of what it made abroad, and across 21 economies with records for the whole period exports were about a seventh of output. Two wars and the Depression cut that to less than a twentieth, and it took until 1995 for the 21 to stay above the level of 1913 again. It shows how much of an open world economy rests on peace and on rules that countries keep, and how slowly it comes back once those are gone. I follow it in the yearly exports, output and current accounts of the Global Macro Database, from 1870 to 2025.

## Steam and Cables Made the World One Market

Several things came together around 1870. The Suez Canal opened in 1869 and cut weeks off the voyage from Europe to India and China. Steamships with more efficient engines took over from sail on the long routes, and railways opened up the American prairie and the plains of Argentina and Russia. Since 1866 a telegraph cable had run under the Atlantic, so a merchant in Liverpool could know the price of wheat in Chicago on the same day. Most large economies also tied their currencies to gold in the 1870s, which made a pound, a mark, a franc and a dollar worth a fixed amount of each other.

Grain was the first to feel it. Cheap American wheat came into Europe in such quantities that farmers asked for protection, and Germany raised its duties on grain in 1879, France in 1892 with the Méline tariff.[^grain] Trade kept growing with the economies all the same, and in the last years before the war it grew faster than they did:

{% capture code_open %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="1913-12-31", rounding=None)

# exports of goods and services as a share of GDP, both in the country's own currency
exports_to_gdp = economics.get_exports_to_gdp_ratio()
exports_to_gdp.index = exports_to_gdp.index.astype(str)

four = exports_to_gdp[["United Kingdom", "Germany", "France", "United States"]].loc["1870":"1913"]

# exports in dollars in 1913 against 1872, the first year with all four
exports_usd = economics.get_exports(usd=True)
exports_usd.index = exports_usd.index.astype(str)
growth = exports_usd.loc["1913", four.columns] / exports_usd.loc["1872", four.columns]
```
{% endcapture %}
{% include ft-chart.html id="fg-open" src="/assets/data/article-charts.json" label="Exports as a share of GDP of the United Kingdom, Germany, France and the United States, 1870 to 1913" code=code_open mcp="What were the exports to GDP ratios of the United Kingdom, Germany, France and the United States in each year from 1870 to 1913 according to the Global Macro Database?" %}

**In 1913 Britain sold a third of its output abroad, and Germany almost a quarter.**

For Britain that was a record. Its share had sagged to a quarter around 1900, in years of tariffs abroad and falling prices, and it rose by about a third in the decade before the war. The United States sold only 7% of its output abroad, because its home market was so large, yet its exports were worth five times as much in 1913 as in 1872. Of the 21 economies with records for the whole period, 13 sold a larger share of their output abroad in 1913 than in 1870. Taken together the group did not, but only because the United States, which sold so little abroad, grew to more than two fifths of its output.

## Britain Lent Abroad What It Earned Abroad

Goods were only half of it. London was the place where the world borrowed, and British savers bought the bonds of American railways, Argentine ports, Canadian provinces and, as Keynes put it, "any substantial municipality in any continent". It did not always go well. In 1890 Barings, one of the oldest banks in the City, nearly failed on its Argentine loans, and the Bank of England had to organise a rescue ([the Baring crisis of 1890](/articles/baring-crisis-1890)). British lending abroad dwindled for a decade after that, and then came back larger than before:

{% capture code_lend %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="1913-12-31", rounding=None)

# the current account: trade in goods and services plus income from abroad, as a share of GDP
current_account = economics.get_current_account_balance_to_gdp_ratio()["United Kingdom"]
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["1870":"1913"]

# the trade balance alone, as a share of GDP
trade_balance = economics.get_trade_balance()["United Kingdom"]
gdp = economics.get_gross_domestic_product()["United Kingdom"]
trade_to_gdp = (trade_balance / gdp).loc["1870":"1913"]
```
{% endcapture %}
{% include ft-chart.html id="fg-lend" src="/assets/data/article-charts.json" label="Current account surplus of the United Kingdom as a share of GDP, 1870 to 1913" code=code_lend mcp="What was the current account balance to GDP ratio of the United Kingdom in each year from 1870 to 1913 according to the Global Macro Database?" %}

**In 1913 Britain lent abroad almost a tenth of its income.**

The surplus on the current account is what a country has left to lend or invest abroad after it has paid for its imports. Britain's came almost entirely from its earlier lending: over these years its exports and imports roughly balanced, and the surplus was the interest and dividends on what it had invested abroad before. The old loans paid for the new ones, and many of them paid for railways and ships that carried wheat and meat back to Britain.

## Two Wars and a Depression Undid It

In the summer of 1914 the system behind this trade stopped within days. The stock exchanges of London and New York closed ([for months](/articles/stock-market-closed-1914)), ships were taken for the war, and the warring countries blockaded each other. The United States and other countries far from the fighting sold more to the warring ones, so across the 21 economies the share even rose during the war, and by 1920 it was still above its level of 1913. Then came the Depression. The United States raised its duties with the [Smoot-Hawley tariff of 1930](/articles/smoot-hawley-tariff-act), other countries answered with their own, and Britain [left the gold standard in 1931](/articles/britain-leaves-gold-standard-1931), followed by most others. Trade shrank much faster than output:

{% capture code_world %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31", rounding=None)

# exports and GDP in millions of US dollars, converted by the Global Macro Database
exports = economics.get_exports(usd=True)
gdp = economics.get_gross_domestic_product(usd=True)
exports.index = exports.index.astype(str)
gdp.index = gdp.index.astype(str)

# the economies with both in every year from 1870 to 2025
countries = [c for c in exports.columns if c in gdp.columns and exports[c].notna().all() and gdp[c].notna().all()]

# their exports against their GDP, so the large economies weigh more
world = exports[countries].sum(axis=1) / gdp[countries].sum(axis=1)
level_1913 = world.loc["1913"]
first_above = world.loc["1946":][world.loc["1946":] >= level_1913].index[0]
above_for_good = int(world.loc["1946":][world.loc["1946":] < level_1913].index[-1]) + 1
```
{% endcapture %}
{% include ft-chart.html id="fg-world" src="/assets/data/article-charts.json" label="Exports against GDP of 21 economies with data in every year, 1870 to 1950 and 1870 to 2025" code=code_world mcp="What were the exports and the GDP in US dollars of the United Kingdom, France, Italy, Japan, Canada, Australia, Argentina, Brazil and Sweden in 1913, 1932, 1943, 1950 and 1995 according to the Global Macro Database?" %}

**The 21 economies sold 15% of their output abroad in 1913, and less than 5% in 1943.**

After the Second World War governments rebuilt trade on purpose, with fixed exchange rates against the dollar and, from 1947, the General Agreement on Tariffs and Trade, which cut duties round by round. It took decades. In 1950 the share was still below a tenth. It passed its level of 1913 again in 1979, when oil and other raw materials were expensive, slipped back below it in the 1980s and stayed above it from 1995 to 2025. That was more than 80 years after the war began.

## Britain Never Got Back

The countries came back at very different speeds. France and the United States stayed above their own levels of 1913 from the late 1980s, and Germany, which had lost most of its trade twice, from 1997. Britain is the one that never did after 1945:

{% capture code_back %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31", rounding=None)

exports_to_gdp = economics.get_exports_to_gdp_ratio()
exports_to_gdp.index = exports_to_gdp.index.astype(str)

four = exports_to_gdp[["United Kingdom", "Germany", "France", "United States"]].loc["1870":"2025"]

# the first year after which each stayed above its own level of 1913
for country in four.columns:
    after = four[country].loc["1946":].dropna()
    below = after[after < four.loc["1913", country]]
    print(country, "never" if below.index[-1] == after.index[-1] else int(below.index[-1]) + 1)
```
{% endcapture %}
{% include ft-chart.html id="fg-back" src="/assets/data/article-charts.json" label="Exports as a share of GDP of Britain and Germany, and of France and the United States, 1870 to 2025" code=code_back mcp="What were the exports to GDP ratios of the United Kingdom, Germany, France and the United States in 1913, 1950, 2022 and 2025 according to the Global Macro Database?" %}

**In 2025 British exports were 31% of GDP, still below the 34% of 1913.**

Britain came closest in 2022, at just above 34%. Part of the reason is that it was already so open in 1913, as the workshop, shipper and banker of the world. In my reading the rest is what the wars took from it: the overseas investments it sold to pay for them, and the markets it lost to the United States and later to Germany and Japan. Germany ended up selling 40% of its output abroad in 2025, far above its level of before the war.

## Then and Now: Trade Stopped Outgrowing Output After 2008

The second globalisation ran faster than the first. Across 151 economies with records from 1990, which together make up almost the whole world economy, exports rose from 18% of output in 1990 to 30% in 2008, helped by the end of the Soviet bloc and [China's entry into the World Trade Organization in 2001](/articles/china-wto-accession). After 2008 the rise stopped:

{% capture code_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2025-12-31", rounding=None)

exports = economics.get_exports(usd=True)
gdp = economics.get_gross_domestic_product(usd=True)
exports.index = exports.index.astype(str)
gdp.index = gdp.index.astype(str)

# every economy with exports and GDP in every year from 1990 to 2025
countries = [c for c in exports.columns if c in gdp.columns and exports[c].notna().all() and gdp[c].notna().all()]
world = (exports[countries].sum(axis=1) / gdp[countries].sum(axis=1)).loc["1990":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="fg-now" src="/assets/data/article-charts.json" label="Exports against GDP of 151 economies, 1990 to 2025" code=code_now mcp="What were the exports and the GDP in US dollars of the United States, China, Germany, Japan, India, the United Kingdom and France in 1990, 2008 and 2025 according to the Global Macro Database?" %}

**World exports were 30% of output in 2008 and 29% in 2025.**

Exports reached the level of 2008 again only in 2022, a year of very high energy and food prices, and fell back after it. Between 2008 and 2025 trade paused. The 21 economies of the longer record still sold a fifth of their output abroad in 2025, against 15% in 1913. The first globalisation shows that such a rise is never automatic. It rested on cheap transport, money that could be exchanged at a known rate and governments that kept their borders open, and when the last two went it took most of a century to rebuild. The series to watch are exports as a share of output for the world and for the largest traders, the tariffs they put on each other, and how much the lending countries invest abroad.

[^keynes]: [John Maynard Keynes, The Economic Consequences of the Peace (1919), chapter II, "Europe Before the War"](https://www.gutenberg.org/files/15776/15776-h/15776-h.htm#CHAPTER_II){:target="_blank"}
[^grain]: [Kevin H. O'Rourke, "The European Grain Invasion, 1870–1913", Journal of Economic History, 1997](https://doi.org/10.1017/S0022050700019537){:target="_blank"}

### Data and method

**Source:** exports, GDP, the trade balance and the current account balance come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly, 1870 to 2025.

**How the series is built:** exports cover goods and services. The ratio of exports to GDP compares the two in the country's own currency at current prices. For the groups of economies, exports and GDP in US dollars, converted by the database, are summed over the countries and then divided, so the large economies weigh more. The current account adds income from abroad, such as interest and dividends, to the balance of trade in goods and services.

**What I did to it:** the 21 economies are the ones with exports and GDP in dollars in every year from 1870 to 2025, and the 151 the ones with both in every year from 1990 to 2025. The year a country got back to its level of 1913 is the first year after which it never fell below that level again. First touches that did not last, such as 1979 for the 21 economies, are named in the chart notes.

**Limits:** values at current prices rise and fall with prices, so years of expensive commodities lift the ratio. Before 1914 exports and GDP are reconstructions by historians, and the dollar values depend on the exchange rates the database uses. Germany changes borders several times. The group of 21 leaves out Germany, the Netherlands, Belgium and India, which miss years during the wars.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Kevin O'Rourke and Jeffrey Williamson, "[When did globalisation begin?](https://doi.org/10.1017/S1361491602000023){:target="_blank"}" (European Review of Economic History, 2002), on why the integration of markets after 1820 counts as the start. Antoni Estevadeordal, Brian Frantz and Alan Taylor, "[The Rise and Fall of World Trade, 1870-1939](https://academic.oup.com/qje/article-abstract/118/2/359/1899490){:target="_blank"}" (Quarterly Journal of Economics, 2003), on how much of the rise came from the gold standard and cheaper transport, and of the fall from their end.

{% include ft-charts-script.html %}
