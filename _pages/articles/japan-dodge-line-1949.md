---
title: "Japan's Post-War Inflation and How the Dodge Line Ended It"
seo_title: "The Dodge Line: How Japan Ended Its Post-War Inflation in 1949"
date: 2035-06-19 15:00:00 +0200
last_modified_at: 2035-06-19
permalink: /articles/japan-dodge-line-1949
excerpt: "Between 1944 and 1949 consumer prices in Japan rose about a hundredfold. In 1949 a balanced budget and a fixed rate of 360 yen to the dollar stopped it, and in 1950 prices fell."
description: "The Dodge Line in data: Japan's prices rose a hundredfold from 1944 to 1949, until a balanced budget and 360 yen to the dollar stopped the inflation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "After the surrender Japan rebuilt its mines and steel works with money from its central bank. In 1949 Washington sent a banker from Detroit to stop it."
cover:
  image: /assets/images/articles/japan-dodge-line-1949/cover.jpg
  alt: "A black-and-white photograph of a steam train at Nippori Station in Tokyo, with people sitting on the front of the locomotive and crowded on the platform, many with bags for the food they went to buy in the countryside."
  credit: "Food-buying train at Nippori Station, Tokyo, 1946, unknown photographer, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Buying_train_at_Nippori_Station.jpg"
  position: "50% 45%"
  creator: "Unknown photographer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 17 February 1946 every bank account in Japan was frozen. Old banknotes would soon be worth nothing unless they were paid into a bank, and from the frozen accounts a family could take out a fixed sum in new notes each month: 300 yen for the head of the household and 100 yen for each other member.[^mof1] The aim was to stop the inflation that had followed the surrender six months earlier by taking most of the money out of people's hands at once. Within six weeks the notes in circulation had fallen by more than half. Before the year was out, prices were rising fast again.

Why did it take until 1949 to stop? Because the money kept coming. First the state paid out what it owed for the war, to soldiers coming home and to the firms that had worked for the army. Then it used the Bank of Japan to pay for the rebuilding of coal mines, steel works and power plants. Between 1944 and 1949 consumer prices rose about a hundredfold. Prices only steadied after Joseph Dodge, a banker from Detroit sent by Washington, made the government balance all its accounts at once and tied the yen to the dollar at 360. I follow it with the Global Macro Database for Japan, by year from 1936 to 1960, and compare it with Israel's stabilisation plan of 1985.

## Savers Lost Almost Everything

Japan came out of the war with its cities burnt and its people short of almost everything. Food was rationed, the ration was not enough to live on, and trains left Tokyo packed with people going to the countryside to trade clothes and savings for rice. In the months after the surrender the state paid soldiers coming home, paid war contractors in advance and paid firms for the businesses closed during the war, and it did so with money from the central bank.[^mof1] The government set official prices for the most important goods in March 1946, but by the autumn inflation had already run past them, and the gap with black-market prices kept growing. Prices rose year after year until 1949:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1930-01-01", end_date="2025-12-31")

cpi = economics.get_consumer_price_index(countries="Japan", period="yearly")["Japan"]
cpi.index = cpi.index.astype(str)

# the consumer price level with 1936 = 100
prices = cpi / cpi.loc["1936"] * 100

to_1956 = prices.loc["1936":"1956"]
to_2025 = prices.loc["1936":"2025"]
inflation_2025 = cpi.loc["2025"] / cpi.loc["2024"] - 1
```
{% endcapture %}
{% include ft-chart.html id="jdl-prices" src="/assets/data/article-charts.json" label="Consumer prices in Japan on a log scale, 1936 to 1956 and 1936 to 2025, 1936 = 100" code=code_prices mcp="According to the Global Macro Database, what was the consumer price index of Japan in each year from 1936 to 2025, and how did the level of 1949 compare with 1944, and the level of 2025 with 1949?" %}

**In 1949 consumer prices in Japan were about a hundred times their level of 1944.**

In 1946 prices were already about twenty times their level of 1944, before the state bank that paid for the rebuilding even existed. Anyone who had saved in yen during the war lost almost all of it in real terms. The same went for the holders of war bonds and the banks that had lent to the state, which in the end is how the government's war debt shrank.

Prices did nothing like it again in the decades that followed. Consumer prices kept rising through the years of fast growth, by almost a quarter in 1974 after the first oil crisis, and then hardly at all for about twenty years. In 2025 Japanese consumer prices rose 3.2%, and they were about nine times their level of 1949.

## The Printing Press Paid for the Rebuilding

At the end of 1946 the government decided where the little coal and steel the country had would go first: to the coal mines and the steel works themselves, then to power plants and fertiliser. The money for it came from a new state bank, the Reconstruction Finance Bank, which opened in January 1947 and lent to those industries on easy terms. It raised most of its money by selling bonds to the Bank of Japan, so most of its lending was paid for with new money from the central bank. Economists call that money base money: the banknotes and the bank reserves that a central bank creates itself. In Japan the result became known as the inflation of the Reconstruction Finance Bank.[^mof1] On paper the main budget of 1947 had no deficit, but the state bank's lending sat outside it, and so did the subsidies that were hidden in the trade accounts:

{% capture code_money %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1945-01-01", end_date="1955-12-31")

base_money = economics.get_money_supply(countries="Japan", measure="M0")["Japan"]
inflation = economics.get_inflation_rate(countries="Japan", period="yearly")["Japan"]
base_money.index = base_money.index.astype(str)
inflation.index = inflation.index.astype(str)

money = pd.DataFrame({"Base money (M0)": base_money.pct_change(), "Consumer prices": inflation}).loc["1947":"1955"]
```
{% endcapture %}
{% include ft-chart.html id="jdl-money" src="/assets/data/article-charts.json" label="The yearly change of base money (M0) and of consumer prices in Japan, 1947 to 1955" code=code_money mcp="According to the Global Macro Database, how much did base money (M0) and consumer prices in Japan change in each year from 1947 to 1955?" %}

**Base money grew 62% in 1948 and hardly at all in 1949.**

Inflation was already slowing in 1948, when the mines and steel works produced more and the shops had more to sell. What changed in 1949 was the source of the money. In December 1948 Washington sent General MacArthur, the head of the occupation, a nine-point plan to stabilise the economy.[^frus] In February 1949 Joseph Dodge, the president of the Detroit Bank, arrived in Tokyo to carry it out. His budget for the fiscal year from April 1949 had to balance across all of the government's accounts together, the special accounts and the state's agencies included, and the Reconstruction Finance Bank stopped lending.[^mof2] The subsidies did not go away at once. They even rose that year, because imports had to be paid for at the new exchange rate, but they had to fit into a budget that balanced.

## One Rate of 360 Yen to the Dollar

Before 1949 Japan had no single exchange rate. Each export and import was settled at its own rate, which meant the government paid part of the price of many goods out of its trade funds, and nobody could see how much. The occupation authorities fixed one rate of 360 yen to the dollar, which took effect on 25 April 1949.[^mof2] From then on firms that exported had to earn their dollars at the same price as everyone else:

{% capture code_yen %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2025-12-31")

yen = economics.get_exchange_rates(countries="Japan", period="yearly")["Japan"]
yen.index = yen.index.astype(str)

to_1956 = yen.loc["1940":"1956"]
to_2025 = yen.loc["1940":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="jdl-yen" src="/assets/data/article-charts.json" label="Yen per US dollar on a log scale, yearly averages, 1940 to 1956 and 1940 to 2025" code=code_yen mcp="According to the Global Macro Database, how many yen did a US dollar cost on average in each year from 1940 to 2025?" %}

**A dollar cost about 4 yen before the war and 360 yen from 1949.**

A country can only hold a fixed rate if it doesn't keep creating new money, because otherwise its prices rise faster than those abroad and its exports stop selling. With the budget balanced and the Reconstruction Finance Bank no longer lending, Japan could hold it. The rate held for more than twenty years, through the [fast growth of the 1950s and 1960s](/articles/japan-economic-miracle), until the United States stopped selling gold for dollars in August 1971. In 2025 a dollar cost about 150 yen on average.

## The Dodge Recession Hardly Shows in the Yearly Figures

The stabilisation was hard on many people. With no more cheap loans from the state bank, firms had to cut costs, many small firms went under, and the state cut its own payroll. In 1949 the government announced that almost 90,000 workers of the national railways would lose their jobs. In July the president of the railways, Sadanori Shimoyama, was found dead on the tracks, and later that month an unmanned train ran into a crowd at Mitaka station. After those two incidents the union's fight against the dismissals collapsed.[^ndl] These months became known in Japan as the Dodge recession. The figures for the whole economy show a slowdown and no fall:

{% capture code_output %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1935-01-01", end_date="1960-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries="Japan")["Japan"]
per_person.index = per_person.index.astype(str)

# real GDP per person with 1936 = 100, and its change per year
output = pd.DataFrame({"Real GDP per person, 1936 = 100": per_person / per_person.loc["1936"] * 100}).loc["1935":"1960"]
growth = per_person.pct_change().loc["1946":"1960"]
```
{% endcapture %}
{% include ft-chart.html id="jdl-output" src="/assets/data/article-charts.json" label="Real GDP per person in Japan, 1935 to 1960, 1936 = 100, and its change per year, 1946 to 1960" code=code_output mcp="According to the Global Macro Database, what was the real GDP per capita of Japan in each year from 1935 to 1960, and how much did it change in each year from 1946 to 1960?" %}

**In 1946 output per person was about half its level of 1941, and it took until 1956 to pass it.**

For 1949 as a whole output per person grew about 3%, slower than in the two years before. Then help came from abroad. In June 1950 the Korean War began, and the American forces bought goods and services in Japan on a large scale. In 1951 those orders brought in dollars equal to a quarter of what Japan exported.[^mof2] Prices rose 18% that year, but this was a boom in demand from abroad, paid in dollars, and it faded once the war ended. Economic historians have long argued about whether the Dodge Line would have worked without the war. My reading is that it ended the inflation, and the war ended the recession that came with it.

## Then and Now: Israel Used the Same Recipe in 1985

Thirty-six years later Israel stopped a much faster inflation in much the same way. In 1984 prices there rose almost fivefold in a year. On 1 July 1985 the government of Shimon Peres cut the budget deficit, mostly by cutting food subsidies, devalued the shekel and then held it fixed, and agreed a freeze of wages with the trade unions and employers.[^brookings] Inflation in both countries, by years from the year of the plan:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1945-01-01", end_date="1990-12-31")

inflation = economics.get_inflation_rate(countries=["Japan", "Israel"], period="yearly")
inflation.index = inflation.index.astype(str)


def from_plan(series: pd.Series, year: int) -> list:
    """The series from two years before to four years after the year of the plan."""
    return list(series.loc[str(year - 2) : str(year + 4)])


then_now = pd.DataFrame(
    {"Japan, plan of 1949": from_plan(inflation["Japan"], 1949), "Israel, plan of 1985": from_plan(inflation["Israel"], 1985)},
    index=range(-2, 5),
)
```
{% endcapture %}
{% include ft-chart.html id="jdl-then-now" src="/assets/data/article-charts.json" label="Consumer price inflation in Japan and Israel from two years before to four years after the year of each plan, 1949 and 1985" code=code_then_now mcp="According to the Global Macro Database, what was the yearly consumer price inflation of Japan from 1947 to 1953 and of Israel from 1983 to 1989?" %}

**Japan went from inflation of about 80% to falling prices within two years. Israel's inflation fell to about 20% within two years and stayed close to that for years.**

The [Israeli plan](/articles/israel-stabilisation-plan-1985) started from far higher inflation, and wages and contracts there were tied to the price index, so every rise pushed the next one along. Japan in 1949 had no such ties to the price index, and it was run by an occupation authority that did not need to win an election. Both plans did the same two things: they cut off the government's access to new money and gave prices a fixed point in the dollar. For a later case, the series to watch are the ones that showed it in Japan: how fast the central bank's money grows, whether the government's spending outside the main budget is counted, and whether the exchange rate can be held without new money behind it.

[^mof1]: [Ministry of Finance, Japan, "Fiscal and Monetary Policies in the Environment of Postwar Inflation", policy history 1945-1971, Part 1, Chapter 1](https://www.mof.go.jp/english/pri/publication/policy_1945-1971/Part1-Chapter1.pdf){:target="_blank"}
[^mof2]: [Ministry of Finance, Japan, "Fiscal and Monetary Policies as the Economy Stabilized", policy history 1945-1971, Part 1, Chapter 2](https://www.mof.go.jp/english/pri/publication/policy_1945-1971/Part1-Chapter2.pdf){:target="_blank"}
[^frus]: [Foreign Relations of the United States, 1948, Volume VI, Document 701, statement by General MacArthur of 19 December 1948](https://history.state.gov/historicaldocuments/frus1948v06/d701){:target="_blank"}
[^ndl]: [National Diet Library, "Modern Japan in archives", chapter 5, the dismissals at the national railways in 1949](https://www.ndl.go.jp/modern/e/cha5/description11.html){:target="_blank"}
[^brookings]: [Dany Bahar, "How Shimon Peres saved the Israeli economy", Brookings, 2016](https://www.brookings.edu/articles/how-shimon-peres-saved-the-israeli-economy/){:target="_blank"}

### Data and method

**Source:** the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025) for Japan and Israel: the consumer price index and consumer price inflation, base money (M0), the exchange rate against the US dollar and real GDP per person, yearly from 1936 to 2025.

**How the series is built:** the figures for the war and occupation years are historical reconstructions, made at a time when official prices and black-market prices were far apart. The exchange rate is the average of the year. Before April 1949 it is an official rate of the time, while trade was in effect settled at a different rate for each product. Base money is the banknotes in circulation and the deposits banks hold at the Bank of Japan, at the end of the year.

**What I did to it:** consumer prices and real GDP per person are set to 100 in 1936, the last full year before the war with China began in 1937. Base money growth is the change on the year before. For the comparison with Israel, the years are counted from the year of each plan, 1949 and 1985.

**Limits:** yearly data can't show the weeks after the deposit freeze of February 1946 or the months of the Dodge recession. The dates, the withdrawal limits, the budget rules and the railway dismissals come from the sources and not from the data, and the reasons I give for the difference with Israel are my reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** the Ministry of Finance's policy history for 1945 to 1971, "[Fiscal and Monetary Policies in the Environment of Postwar Inflation](https://www.mof.go.jp/english/pri/publication/policy_1945-1971/Part1-Chapter1.pdf){:target="_blank"}" and the chapter after it, the official account of the budgets, the state bank and the exchange rate in these years. Dany Bahar, "[How Shimon Peres saved the Israeli economy](https://www.brookings.edu/articles/how-shimon-peres-saved-the-israeli-economy/){:target="_blank"}" (Brookings, 2016), a short account of the plan of 1985 and its numbers.

{% include ft-charts-script.html %}
