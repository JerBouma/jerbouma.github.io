---
title: "Sweden's 1931 Price-Level Target: Steady Prices Off Gold"
seo_title: "Sweden's Price-Level Targeting in the 1930s Explained"
date: 2034-11-07 15:00:00 +0100
last_modified_at: 2034-11-07
permalink: /articles/sweden-price-level-target-1930s
excerpt: "When Sweden left gold in September 1931, its government promised to keep the purchasing power of the krona at home. Consumer prices stayed within about 4% of their 1931 level for five years."
description: "Sweden's price-level target of 1931 in data: the krona left gold, prices stayed within 4% of 1931 for five years and French prices fell by almost a quarter."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Sweden left the gold standard in the autumn of 1931 and needed something else to tie its money to. It picked the prices people paid in the shops."
cover:
  image: /assets/images/articles/sweden-price-level-target-1930s/cover.jpg
  alt: "Black and white view across the water in central Stockholm, with the Riksbank building and its arched front behind tall poplars and willows on the left, and the long front of the Royal Palace beyond a stone bridge on the right."
  credit: "Sago-Konst AB, Stockholm, Slottet och Riksbanken, postcard, 1950s, public domain (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Stockholm,_Slottet_och_Riksbanken,_1950-talet.jpg"
  position: "50% 50%"
  creator: "Sago-Konst AB"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Saturday 26 September 1931 the Swedish finance minister, Felix Hamrin, asked the economist Gustav Cassel to write a statement for the government. The Riksbank had almost no gold or foreign currency left, and it wanted to stop exchanging its notes for gold. Cassel worked on the text into the night and sent it to the minister by messenger.[^bj] The government agreed the next day, and Hamrin's declaration that Sunday evening ended with one sentence that became Sweden's monetary policy. Policy would aim "with every available means to maintain the Swedish krona's domestic purchasing power".[^riksbank]

No central bank had made stable prices at home its goal before. Did it work? Swedish consumer prices stayed within about 4% of their 1931 level for five years, while prices in France, which kept the gold standard, fell by almost a quarter. However, most of that gap came from leaving gold, because Britain left a week earlier without such a promise and its prices moved in much the same way. I follow Sweden, Britain and France from 1925 to 1940 with the Global Macro Database, and end with the inflation target Sweden chose in 1993.

## Sweden Left Gold a Week After Britain

Britain suspended the gold standard on 21 September 1931, and the selling moved to the krona straight away. The Riksbank raised its discount rate, the rate at which it lent to banks, to 6% and then to 8%, but its reserves ran out within a week. On 27 September it stopped paying out gold for its notes.[^riksbank] Against the pound the krona moved little, but against the French franc, which was still tied to gold, it kept falling for four years:

{% capture code_krona %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="1940-12-31")

# yearly exchange rates in local currency per dollar from the Global Macro Database
fx = economics.get_exchange_rates(countries=["Sweden", "United Kingdom", "France"], period="yearly")
fx.index = fx.index.astype(str)

# the price of a pound and a franc in kronor, with 1930 = 100
krona = fx[["United Kingdom", "France"]].rdiv(fx["Sweden"], axis=0)
krona.columns = ["Pound", "French franc"]
krona = (krona / krona.loc["1930"] * 100).loc["1927":"1939"]
```
{% endcapture %}
{% include ft-chart.html id="swk-krona" src="/assets/data/article-charts.json" label="Price of a pound and a French franc in Swedish kronor, yearly average, 1930 = 100, 1927 to 1939" code=code_krona mcp="Using the Global Macro Database, what were the yearly exchange rates per US dollar of Sweden, the United Kingdom and France from 1927 to 1939, and how many kronor did a pound and a French franc cost in each year compared with 1930?" %}

**By 1935 a French franc cost almost 80% more kronor than in 1930, while a pound cost only about 7% more.**

Norway and Denmark left gold in the same weeks, and much of the world that traded with Britain followed sterling. What was new in Sweden was what it put in place of gold. The last time the krona had been cut loose from gold was during the First World War, when Swedish prices more than doubled, and many people expected the same to happen again. Hamrin's sentence was meant to reassure them that the krona would keep its value at home, whatever happened to it abroad.

## A Weekly Price Index and a Promise

One sentence was hardly a policy, and it took eight months to turn it into one. The Riksbank asked three economists, Cassel, David Davidson and Eli Heckscher, how to go about it, and on their advice it began to calculate its own consumer price index every week, so it could see quickly whether prices were moving. By then the fear had changed from inflation to deflation, and in May 1932 the Riksdag, the Swedish parliament, approved a programme that said falling prices should be resisted "just as strongly" as rising ones.[^bj] Swedish prices still slipped for two more years, and then came back:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1925-01-01", end_date="2025-12-31")

# the yearly consumer price index of each country, with 1931 = 100
cpi = economics.get_consumer_price_index(countries=["Sweden", "United Kingdom", "France"], period="yearly")
cpi.index = cpi.index.astype(str)
cpi = cpi[["Sweden", "United Kingdom", "France"]]

prices = (cpi / cpi.loc["1931"] * 100).loc["1925":"1940"]

# Sweden alone from 1925 to 2025, also with 1931 = 100
sweden = (cpi["Sweden"] / cpi.loc["1931", "Sweden"] * 100).loc["1925":"2025"]

# Swedish prices during the First World War, against 1913
war = Economics(start_date="1910-01-01", end_date="1925-12-31")
war_cpi = war.get_consumer_price_index(countries="Sweden", period="yearly")
war_cpi.index = war_cpi.index.astype(str)
war_rise = war_cpi.loc["1918", "Sweden"] / war_cpi.loc["1913", "Sweden"]
```
{% endcapture %}
{% include ft-chart.html id="swk-prices" src="/assets/data/article-charts.json" label="Consumer prices in Sweden, the United Kingdom and France, 1931 = 100, 1925 to 1940, and Sweden from 1925 to 2025" code=code_prices mcp="Using the Global Macro Database, what was the yearly consumer price index of Sweden, the United Kingdom and France from 1925 to 1940 with 1931 set to 100, and the index of Sweden from 1925 to 2025 with 1931 set to 100?" %}

**Swedish consumer prices stayed within about 4% of their 1931 level until 1936, while French prices fell by almost a quarter by 1935.**

The low point was 1933, when Swedish prices were about 4% below 1931, and by 1936 they were back where they had started. That is close to what the Riksbank promised. However, the British line runs almost on top of the Swedish one, and Britain had no price target. Leaving gold stopped the fall in prices in both countries, and the data can't tell how much the promise added on top of that. The economists Claes Berg and Lars Jonung, who went through the Riksbank's records, credit the target with keeping consumer prices steady during the recovery and with giving people a fixed point for what to expect. The krona lost a lot of its value against gold, yet prices in the shops did not jump.

The level Sweden set out to hold in 1931 did not survive the war. By 2025 Swedish consumer prices were almost 40 times as high as in 1931, which the second tab shows on a scale where each step up is the same multiple.

## Output Fell Less Than in France

Sweden still had its own crisis. In March 1932 the financier Ivar Kreuger shot himself in Paris, and his group of match and industrial companies, one of the largest in the world, turned out to be built on debt and forged accounts. Sweden's largest banks had lent heavily to it, and the state had to lend to one of them to keep it open.[^riksbank] The economy as a whole held up better than that suggests:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="1940-12-31")

# real GDP from the Global Macro Database, with 1929 = 100
gdp = economics.get_gross_domestic_product(countries=["Sweden", "United Kingdom", "France"], inflation_adjusted=True)
gdp.index = gdp.index.astype(str)
gdp = gdp[["Sweden", "United Kingdom", "France"]]

output = (gdp / gdp.loc["1929"] * 100).loc["1925":"1939"]
```
{% endcapture %}
{% include ft-chart.html id="swk-output" src="/assets/data/article-charts.json" label="Real GDP of Sweden, the United Kingdom and France, 1929 = 100, 1925 to 1939" code=code_output mcp="Using the Global Macro Database, what was the inflation-adjusted gross domestic product of Sweden, the United Kingdom and France in each year from 1925 to 1939 with 1929 set to 100?" %}

**Sweden's output was back above its 1929 level by 1934, while France's was still about a sixth below it in 1935.**

Even in its worst year, 1932, Sweden produced only about 2% less than in 1929. Britain followed much the same path, a little lower and back at the same time. France, which held on to gold until 1936, kept sliding until 1935 and was still below its 1929 level in 1939. The [comparison by the year each country left gold](/articles/britain-leaves-gold-standard-1931) shows the same pattern across Europe, so the price target is not what sets Sweden apart here. My reading is that it gave the Riksbank room to cut interest rates without people fearing that prices would run away, though the data shows the outcome and not the cause.

## The Krona Was Tied to the Pound in 1933

The board of the Riksbank watched the price index, but its minutes show it worried most about the exchange rate against the pound.[^bj] In July 1933 it stopped letting the krona float and fixed it at 19.40 kronor to the pound, about 7% weaker than the old gold parity.[^riksbank] Britain was keeping its own prices steady by then, so tying the krona to sterling and keeping Swedish prices steady were for a few years the same thing. Borrowing also became far more expensive in France:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="1940-12-31")

# the yearly short-term interest rate and the yearly inflation rate from the Global Macro Database
rate = economics.get_short_term_interest_rate(countries=["Sweden", "France"], period="yearly", gmdb_source=True)
inflation = economics.get_inflation_rate(countries=["Sweden", "France"], period="yearly")
rate.index = rate.index.astype(str)
inflation.index = inflation.index.astype(str)

# the rate after inflation: the rate minus the change in consumer prices in the same year
real_rate = (rate - inflation)[["Sweden", "France"]].loc["1929":"1939"]
```
{% endcapture %}
{% include ft-chart.html id="swk-rates" src="/assets/data/article-charts.json" label="Short-term interest rate minus inflation in Sweden and France, 1929 to 1939" code=code_rates mcp="Using the Global Macro Database, what were the yearly short-term interest rates and inflation rates of Sweden and France from 1929 to 1939, and what was the interest rate minus inflation in each year?" %}

**From 1932 to 1935 a French borrower paid about 8% a year after inflation, more than twice as much as a Swedish one.**

When prices fall, even a low interest rate is expensive, because the money a borrower pays back buys more than the money they borrowed. French rates were low on paper, but French prices fell year after year. In Sweden money was not cheap at first either. The Riksbank kept its rate high for months after leaving gold and was criticised for it in the Riksdag. Only from 1934, with the discount rate at 2.5% and prices rising a little, did borrowing cost little after inflation.

The programme was tested once more. In 1937 prices rose faster in both Sweden and Britain, and the economists around the government drafted a memorandum for a stronger krona to hold them back. The finance minister, Ernst Wigforss, was not convinced, and when news came that raw material prices were falling again in London, the plan was dropped.[^riksbank] The price target faded after that, and in 1939, with war coming, the krona was tied to the dollar instead.

## Then and Now: Sweden Chose an Inflation Target in 1993

Sixty years later Sweden lost a fixed exchange rate again. After a defence that took the Riksbank's overnight rate to 500%, the krona was set free on 19 November 1992, in the middle of [a banking crisis](/articles/nordic-banking-crisis-1990s). Two months later, in January 1993, the Riksbank announced that it would aim for inflation of 2% a year, with a margin of one percentage point either way, from 1995.[^target] For most of the years after that, prices rose more slowly than the target:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")

# the yearly consumer price index of Sweden from 1994 = 100, against a path of 2% a year
cpi = economics.get_consumer_price_index(countries="Sweden", period="yearly")
cpi.index = cpi.index.astype(str)
level = cpi.loc["1994":"2025", ["Sweden"]] / cpi.loc["1994", "Sweden"] * 100
level["Path"] = [100 * 1.02 ** step for step in range(len(level))]
gap = level["Sweden"] / level["Path"] - 1

# yearly inflation of Sweden from the Global Macro Database
inflation = economics.get_inflation_rate(countries="Sweden", period="yearly")
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1985":"2025"]

average_before = inflation.loc["1985":"1992", "Sweden"].mean()
average_target = inflation.loc["1995":"2021", "Sweden"].mean()
```
{% endcapture %}
{% include ft-chart.html id="swk-then-now" src="/assets/data/article-charts.json" label="Consumer prices in Sweden against a path of 2% a year from 1994, 1994 to 2025, and yearly inflation, 1985 to 2025" code=code_then_now mcp="Using the Global Macro Database, what was the yearly consumer price index of Sweden from 1994 to 2025 with 1994 set to 100, and the yearly inflation rate of Sweden from 1985 to 2025?" %}

**By 2021 Swedish prices were about a fifth below a path of 2% a year from 1994, and in 2025 still about 9% below it.**

Inflation averaged about 6% a year from 1985 to 1992 and about 1.2% from 1995 to 2021, below the target in most years. An inflation target lets such misses go, and each year starts again from wherever prices are. A price-level target, like that of 1931, would have made up for them, and from the 2010s it would have asked the Riksbank for more inflation, much as the programme of 1932 asked for prices to recover a little. When energy prices soared after Russia's invasion of Ukraine in 2022, Swedish prices rose by more than 8% in both 2022 and 2023, which closed about half of the gap. In 2025 they rose by less than 1%.

For anyone following a central bank with an inflation target, the yearly rate shows only part of the record. The series to watch next to it is the price level against the path the target implies, because it keeps the misses that the yearly rate forgets, in either direction. Sweden in the 1930s was the first trial of a target that keeps them, and a steady pound made it easier to hold.

[^bj]: [Claes Berg and Lars Jonung, "Pioneering Price Level Targeting: The Swedish Experience 1931-1937", Institute for International Economic Studies, Stockholm University, Seminar Paper 642, 1998](https://ideas.repec.org/p/hhs/iiessp/0642.html){:target="_blank"}
[^riksbank]: [Sveriges Riksbank, Money and Power: The History of Sveriges Riksbank, "From the first to the second world war"](https://www.riksbank.se/globalassets/media/riksbanken-350-ar/tidslinjen/fran-varldskrig-till-varldskrig/255-321-from-the-first-war-to-the-second_eng.pdf){:target="_blank"}
[^target]: [Sveriges Riksbank, History of the inflation target](https://www.riksbank.se/en-gb/monetary-policy/the-inflation-target/history-of-the-inflation-target/){:target="_blank"}

### Data and method

**Source:** the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025) for the yearly exchange rates, consumer prices, real GDP, short-term interest rates and inflation of Sweden, the United Kingdom and France from 1925 to 1940, and Swedish consumer prices and inflation to 2025.

**How the series is built:** the database joins national statistics and historical studies into one yearly series per country, chained across changes of currency, so French figures are in euros throughout. The consumer price index is the yearly cost-of-living index of each country, not the weekly index the Riksbank built in 1931. The short-term interest rate is a money market or discount rate, depending on the country and year.

**What I did to it:** I divided kronor per dollar by pounds or francs per dollar to get the price of a pound and a franc in kronor, and set them to 100 in 1930, the last full year on gold. Consumer prices are set to 100 in 1931, the year Sweden left gold, and real GDP to 100 in 1929, the last year before the depression. The rate after inflation is the yearly short-term rate minus the change in consumer prices in the same year. For the last chart I set Swedish consumer prices to 100 in 1994, the year before the target applied, and drew a path that rises by 2% a year from there. The averages of inflation cover 1985 to 1992, before the krona floated, and 1995 to 2021, before the energy shock.

**Limits:** yearly averages smooth over the weeks around September 1931 and the Kreuger crash, when the krona moved most. Consumer prices of the 1930s were collected from fewer shops and goods than modern indices, and the database's index for Sweden is not the one the Riksbank followed, which Berg and Jonung found kept within 3 points of its September 1931 level until 1936. The rate after inflation uses inflation in the same year, not what borrowers expected. The consumer price index of the last chart includes mortgage interest costs, so on the Riksbank's own target measures the gap to the 2% path may differ. The data shows that Sweden's prices held and its economy recovered, not how much of that came from the target and how much from leaving gold.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Claes Berg and Lars Jonung, "[Pioneering price level targeting: The Swedish experience 1931-1937](https://ideas.repec.org/a/eee/moneco/v43y1999i3p525-551.html){:target="_blank"}" (Journal of Monetary Economics, 1999, vol. 43, no. 3), the published version of the study of the Riksbank's records. Barry Eichengreen and Jeffrey Sachs, "[Exchange Rates and Economic Recovery in the 1930s](https://doi.org/10.1017/S0022050700035178){:target="_blank"}" (The Journal of Economic History, 1985, vol. 45, no. 4), which compares European countries by when they devalued.

{% include ft-charts-script.html %}
