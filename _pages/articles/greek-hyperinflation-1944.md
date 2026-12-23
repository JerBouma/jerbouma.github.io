---
title: "The Greek Hyperinflation of 1944: Prices Up 8 Trillion-Fold"
date: 2032-11-23 15:00:00 +0100
last_modified_at: 2030-08-27
permalink: /articles/greek-hyperinflation-1944
excerpt: "Occupied Greece paid for three foreign armies with new banknotes until the drachma stopped working as money, and it took more than ten years and foreign aid to get prices under control again."
description: "The Greek hyperinflation of 1944 in data: prices rose 61,987% in a year and 8.3 trillion times between 1939 and 1946, while output per person fell 73.3%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the spring of 1941 German troops marched into Athens, and Greece was divided between three occupying powers. What happened to its money over the next few years is still one of the most extreme cases on record."
cover:
  image: /assets/images/articles/greek-hyperinflation-1944/cover.jpg
  alt: "Colour photograph from above of a square in Athens packed with tens of thousands of people carrying flags and placards, with long red and blue banners on poles and palm trees in the foreground."
  credit: "The crowd in the main square of Athens listens to Prime Minister Georgios Papandreou, 18 October 1944, photo by Captain Tanner, War Office official photographer, Imperial War Museums (TR 2500), public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_New_Government_of_Greece_Enters_Athens,_18_October_1944_TR2500.jpg"
  position: "50% 45%"
  creator: "Captain Tanner, War Office official photographer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the winter of 1940 Greece had held off an Italian invasion and pushed the Italian army back into Albania. The drachma was tied to the British pound, prices had risen only slowly for years and British credits paid for the war. Then, in April 1941, the German army came over the northern border, and within weeks Athens was occupied. The country was split between Germany, Italy and Bulgaria, and it stayed that way for three and a half years.

This is the story of how an occupied country lost its currency, and of how long it took to get a working one back. Seventy years later Venezuela went through much the same.

## The Occupiers Sent Their Bill to Athens

The Greek state that stayed behind under the occupation had lost most of its tax income. On top of its own spending, it was also made to pay for the German, Italian and Bulgarian troops. The Bank of Greece covered both by printing notes.[^lazaretou] With every new issue there was more money chasing fewer goods. How fast Greek prices rose, year by year:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1930-01-01", end_date="1950-12-31")

# per year: the change in the average price level on the year before
inflation = economics.get_inflation_rate(period="yearly")["Greece"].astype(float)
inflation.index = inflation.index.astype(str)

# the price level, with 1939 at 1
level = (1 + inflation.loc["1940":]).cumprod()
level.loc["1939"] = 1.0
level = level.sort_index()

before_the_war = inflation.loc["1932":"1939"].mean()
per_month_1944 = (1 + inflation.loc["1944"]) ** (1 / 12) - 1
times_1939_to_1946 = level.loc["1946"]
```
{% endcapture %}
{% include ft-chart.html id="grd-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Greece per year, 1940 to 1950, and the consumer price level with 1939 at 1, 1939 to 1950, both on a log scale" code=code_inflation mcp="What was the yearly inflation rate of Greece in each year from 1939 to 1950 according to the Global Macro Database, and how many times higher was the price level of 1946 than that of 1939?" %}

**By 1946 prices were about eight trillion times as high as before the war.** In 1942, the year of the famine, prices already rose many times over, but the worst came in the last year of the occupation. Economists call it hyperinflation when prices rise by more than half in a single month, and by that measure Greece was in one from late 1943 until the end of 1944.[^lazaretou]

At the worst point, in October 1944, prices doubled about every four days.[^hanke] Money lost half its value in less than a week, so people spent it the moment they got it. Whoever could turned to British gold sovereigns, which are gold coins, and held on to those instead of notes. The drachma was still legal tender, and in November the Bank of Greece printed its largest note, for 100 billion drachmas.

## A Country That Lost Most of What It Made

Printing money alone does not explain how far prices went. At the same time there was less and less to buy. Greece had always imported much of its grain, and with the country cut into three zones under three occupiers, that grain no longer came in. The usual measure of how much a country makes is real GDP per person, the output of the economy after inflation divided by the number of people. How far it fell in Greece, and in two other occupied countries:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1930-01-01", end_date="1960-12-31")

countries = ["Greece", "France", "Netherlands", "Belgium", "Norway"]

gdp_per_person = economics.get_real_gross_domestic_product_per_capita()[countries].astype(float)
gdp_per_person.index = gdp_per_person.index.astype(str)

level = gdp_per_person / gdp_per_person.loc["1939"] * 100

fall = level.loc["1945", "Greece"] / 100 - 1
lowest = level.loc["1940":"1946"].min() / 100 - 1
greece_above_1939 = level["Greece"].loc["1940":][level["Greece"].loc["1940":] > 100].index[0]
growth_after = (gdp_per_person["Greece"].loc["1959"] / gdp_per_person["Greece"].loc["1945"]) ** (1 / 14) - 1

# how many times prices rose between 1939 and 1946 in the occupied countries
inflation = economics.get_inflation_rate(period="yearly")[countries].astype(float)
inflation.index = inflation.index.astype(str)
prices_1946 = (1 + inflation.loc["1940":"1946"]).prod()
```
{% endcapture %}
{% include ft-chart.html id="grd-output" src="/assets/data/article-charts.json" label="Real GDP per person with 1939 at 100 in Greece, 1930 to 1960, and in Greece, France and the Netherlands, 1938 to 1960" code=code_output mcp="What was the real GDP per capita of Greece, France and the Netherlands in each year from 1938 to 1960 according to the Global Macro Database, and in which year was each country back above its level of 1939?" %}

**Output per person fell by almost three quarters during the occupation.** Most of that fall had already happened by 1942. The worst of the famine came in the first winter of the occupation, and the historian Violetta Hionidou estimates that the famine killed about 5% of the population.

France and the Netherlands also paid occupation costs and also lost a large part of their output. Both were back above their pre-war level before the end of the 1940s, while Greece only got there in 1959. Yet prices in France and the Netherlands rose a few times over at most, nowhere near trillions of times. My reading is that the difference lies in what was left of the state. In France and the Netherlands the administration kept collecting taxes and most goods were sold at controlled prices. In Greece the state lost its income almost at once, so nearly all of the bill became new money. The data shows how large the falls in output were, but it can't prove what made prices behave so differently.

## The New Drachma Changed the Notes but Not the Budget

The German army left Athens in October 1944, and the government came back from exile a week later. On 11 November 1944 it introduced a new drachma, worth 50 billion old ones. The database has no budget figures for the war years. What the state collected and spent before the war and after it:

{% capture code_budget %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1932-01-01", end_date="1960-12-31")

revenue = economics.get_government_revenue_to_gdp_ratio()["Greece"]
spending = economics.get_government_expenditure_to_gdp_ratio()["Greece"]
balance = economics.get_government_deficit_to_gdp_ratio()["Greece"]

# the deficit as a positive number, all as a share of GDP
budget = pd.DataFrame({"Revenue": revenue, "Spending": spending, "Deficit": -balance}).astype(float)
budget.index = budget.index.astype(str)

before_and_after = budget.loc[["1939", "1948"]]
deficit_1948_to_1952 = budget["Deficit"].loc["1948":"1952"].mean()
deficit_1953_to_1960 = budget["Deficit"].loc["1953":"1960"].mean()
```
{% endcapture %}
{% include ft-chart.html id="grd-budget" src="/assets/data/article-charts.json" label="Government revenue and spending of Greece as a share of GDP, 1932 to 1960, with no figures for 1940 to 1947, and the government deficit as a share of GDP, 1948 to 1960" code=code_budget mcp="What were the government revenue, government expenditure and government deficit of Greece as a share of GDP in 1939 and in each year from 1948 to 1960 according to the Global Macro Database?" %}

**Three years after the war the state's revenue, as a share of the economy, was still a third lower than in 1939, and the economy itself was much smaller.** A gap like this is why the reform of November 1944 did not hold. It changed the currency and left taxes and spending as they were. In the first two months the government's receipts covered barely 2% of what it spent, the limit on borrowing from the central bank was soon broken, and prices started rising again.[^makinen]

A second attempt came in the summer of 1945 under Kyriakos Varvaressos, who devalued the drachma, lowering its value against other currencies. Receipts improved, but not by enough, and he resigned within a few months. The third attempt was an agreement with Britain early in 1946. It came with a British loan behind the notes, a Currency Committee whose members all had to agree before any new money was issued, and sales of gold sovereigns by the central bank.[^makinen] It nearly worked. Then civil war broke out, and it lasted until 1949.

## Foreign Aid Bought the Time to Fix the Budget

The deficits of the civil war years were still large, and this time they did not bring the hyperinflation back. A large part of the reason was money from abroad. In March 1947 President Truman asked Congress for aid to Greece and Turkey, and the Marshall Plan followed a year later.[^truman] From then on much of the gap in the budget was filled with money from outside instead of new notes. How prices behaved once the aid arrived, and in the decades after:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1927-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(period="yearly")["Greece"].astype(float)
debt_to_gdp = economics.get_government_debt_to_gdp_ratio()["Greece"].astype(float)
inflation.index = inflation.index.astype(str)
debt_to_gdp.index = debt_to_gdp.index.astype(str)

# the first tab runs to 1960, the second to 2025
to_1960 = inflation.loc["1947":"1960"]
to_2025 = inflation.loc["1947":"2025"]

after_the_war = inflation.loc["1947":"1954"].mean()
last_year_of_6_or_more = to_1960[to_1960 >= 0.06].index[-1]
late_fifties = inflation.loc["1955":"1960"].mean()
debt = debt_to_gdp.loc[["1939", "1948", "1955"]]
highest_after_1973 = to_2025.loc["1973":].max()
in_2022_and_2025 = to_2025.loc[["2022", "2025"]]
```
{% endcapture %}
{% include ft-chart.html id="grd-after" src="/assets/data/article-charts.json" label="Consumer price inflation in Greece per year, 1947 to 1960 and 1947 to 2025, and government debt of Greece as a share of GDP, 1927 to 1960, with no figures for 1940 to 1947" code=code_after mcp="What was the yearly inflation rate of Greece in each year from 1947 to 2025 and its government debt to GDP ratio in 1939, 1948 and 1955 according to the Global Macro Database?" %}

**Prices settled only once the budget did, and that took until the mid-1950s.** In the years of the civil war prices still rose by more than a tenth in most years, which is high but a different thing from prices doubling every few days. Once the fighting was over, the government closed most of its deficit, devalued once more and introduced yet another drachma. From 1955, more than ten years after the first new drachma, inflation stayed under 6% a year.

The government debt shows who paid for the war in the end. The government owed about seven tenths of a year's GDP before the war, and a small fraction of that after it. A debt in drachmas does not survive a price level that is trillions of times higher, and neither does a bank deposit, an insurance policy or a pension. The state came out of the hyperinflation almost without domestic debt, and the people who had saved in drachmas came out without their savings. That loss is never made good once prices settle down.

Prices stayed calm until the early 1970s. After 1973, when the Arab oil embargo quadrupled the price of oil, Greek inflation went above a quarter in a year and stayed in double digits for about twenty years. It came down in the 1990s as Greece prepared to join the euro, which it did in 2001. Prices even fell for a few years during the [debt crisis that began in 2010](/articles/greek-debt-crisis-2010). The jump in energy prices after Russia invaded Ukraine pushed it above 9% in 2022, and in 2025 prices in Greece rose 2.9%.

## Then and Now: Venezuela Got There Without a War

In 2018 prices in Venezuela rose about as much in a year as Greek prices had in 1944, and no army had occupied the country. Oil brought in nearly all of its exports and a large part of the government's income. In [the oil price fall that began in 2014](/articles/oil-price-crash-2014) a barrel lost more than half its price. How the two hyperinflations compare, year by year:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

greece = Economics(start_date="1939-01-01", end_date="1949-12-31")
venezuela = Economics(start_date="2008-01-01", end_date="2023-12-31", rounding=10)

inflation_greece = greece.get_inflation_rate(period="yearly")["Greece"].astype(float)
inflation_venezuela = venezuela.get_inflation_rate(period="yearly")["Venezuela"].astype(float)
output_greece = greece.get_real_gross_domestic_product_per_capita()["Greece"].astype(float)
output_venezuela = venezuela.get_real_gross_domestic_product_per_capita()["Venezuela"].astype(float)
for series in (inflation_greece, inflation_venezuela, output_greece, output_venezuela):
    series.index = series.index.astype(str)

# inflation from four years before to five years after 1944 and 2018
by_year = pd.DataFrame(
    {
        "Greece, from 1944": inflation_greece.loc["1940":"1949"].to_numpy(),
        "Venezuela, from 2018": inflation_venezuela.loc["2014":"2023"].to_numpy(),
    },
    index=range(-4, 6),
)

# real GDP per person over the ten years after the last high, with that year at 100
by_peak = pd.DataFrame(
    {
        "Greece, from 1939": (output_greece.loc["1939":"1949"] / output_greece.loc["1939"] * 100).to_numpy(),
        "Venezuela, from 2013": (output_venezuela.loc["2013":"2023"] / output_venezuela.loc["2013"] * 100).to_numpy(),
    },
    index=range(0, 11),
)
lowest = by_peak.min() / 100 - 1

# the budget of Venezuela as a share of GDP
revenue = venezuela.get_government_revenue_to_gdp_ratio()["Venezuela"].astype(float)
spending = venezuela.get_government_expenditure_to_gdp_ratio()["Venezuela"].astype(float)
budget = pd.DataFrame({"Revenue": revenue, "Spending": spending})
budget.index = budget.index.astype(str)

# Brent in US dollars per barrel, the average of 2013 and of 2016
brent = venezuela.get_commodity_prices()["Crude oil Brent"].astype(float)
brent.index = brent.index.astype(str)
brent_2013 = brent.loc["2013-01":"2013-12"].mean()
brent_2016 = brent.loc["2016-01":"2016-12"].mean()
```
{% endcapture %}
{% include ft-chart.html id="grd-then-now" src="/assets/data/article-charts.json" label="Consumer price inflation in Greece by years since 1944 and in Venezuela by years since 2018 on a log scale, real GDP per person over the ten years after 1939 and 2013 with those years at 100, and government revenue and spending of Venezuela as a share of GDP, 2008 to 2023" code=code_then_now mcp="What was the yearly inflation rate of Venezuela in each year from 2014 to 2023, and what were its government revenue and government expenditure as a share of GDP in each of those years, according to the Global Macro Database?" %}

**Venezuela's government lost most of its income, kept spending, and had the central bank print the difference.** Revenue went from about a third of GDP to under a tenth within seven years, while spending stayed far higher.[^venezuela] For Greece this picture is missing, because nobody kept national accounts during the occupation. In Venezuela, output per person fell almost exactly as far as it had in Greece.

Venezuela also took zeros off its currency, twice, and as in Greece in November 1944 that did not stop the rise. Inflation only came down after the government dropped most of its price controls, let people pay in dollars and cut its spending hard. Five years on, Venezuela's prices still rose by more than 300% a year, far more than Greece's had. Greece had foreign aid to carry it through the years it could not cover its budget itself, and Venezuela had no such lender.

For anyone looking at a country with very high inflation, the series I would watch are government revenue as a share of GDP, the deficit and who finances it, and output per person, because a state that has lost most of its tax base will not close the gap with a decree. What would change the outlook is money from outside or a tax system that works again, and Greece needed both.

[^lazaretou]: [Sophia Lazaretou, "Greece: from 1833 to 1949", Bank of Greece, 2014](https://www.bnb.bg/bnbweb/groups/public/documents/bnb_publication/pub_np_seemhn_02_04_en.pdf){:target="_blank"}
[^hanke]: [Steve Hanke and Nicholas Krus, "World Hyperinflations", Cato Institute, 2012](https://www.cato.org/working-paper/world-hyperinflations){:target="_blank"}
[^makinen]: [Gail Makinen, "The Greek Stabilization of 1944-46", American Economic Review, 1984](https://ideas.repec.org/a/aea/aecrev/v74y1984i5p1067-74.html){:target="_blank"}
[^truman]: [Harry Truman, special message to Congress on Greece and Turkey, March 1947](https://www.trumanlibrary.gov/library/public-papers/56/special-message-congress-greece-and-turkey-truman-doctrine){:target="_blank"}
[^venezuela]: [Giovanni Pittaluga, Elena Seghezza and Pierluigi Morelli, "The political economy of hyperinflation in Venezuela", Public Choice, 2021](https://ideas.repec.org/a/kap/pubcho/v186y2021i3d10.1007_s11127-019-00766-5.html){:target="_blank"}

### Data and method

**Source:** yearly inflation, real GDP per person and government revenue, spending, deficit and debt as a share of GDP of Greece, France, the Netherlands, Belgium, Norway and Venezuela come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1927 to 1960 and 2008 to 2023, and for the inflation of Greece up to 2025. The monthly price of Brent, 2013 and 2016, comes from the World Bank's [commodity price data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before, chained across the currency reforms of 1944 and 1954 for Greece and of 2018 and 2021 for Venezuela. Real GDP per person is GDP at constant prices divided by the population.

**What I did to it:** the price level is the yearly inflation rates from 1940 multiplied together, with 1939 set to 1. The monthly rate for 1944 is the twelfth root of the yearly rise. Output per person is set to 100 in 1939, and for the comparison with Venezuela in 1939 and 2013, the last high before each fall. The deficit is shown as a positive number. The inflation of 1946 is left out of the bar chart of the years after the war. Venezuela's output per person is read with ten decimals, because the database expresses it in a currency that has lost fourteen zeros.

**Limits:** the database has no budget and debt figures for Greece from 1940 to 1947, so the collapse of tax revenue during the occupation comes from the literature and can't be seen in the charts. The monthly peak of October 1944, the occupation payments, the receipts of the government in 1944 to 1946 and the contents of the three stabilisations also come from the literature. Sources differ on the peak month: Hanke and Krus put it in October 1944 by the price of the gold sovereign, and Makinen in November 1944. Prices and output for the war years are reconstructions, and Venezuela published few statistics between 2015 and 2019.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Gail Makinen, "[The Greek Stabilization of 1944-46](https://ideas.repec.org/a/aea/aecrev/v74y1984i5p1067-74.html){:target="_blank"}" (American Economic Review, 1984), on why the first two attempts failed and the third nearly worked, with the monthly receipts and spending of the government. Sophia Lazaretou, "[Greece: from 1833 to 1949](https://www.bnb.bg/bnbweb/groups/public/documents/bnb_publication/pub_np_seemhn_02_04_en.pdf){:target="_blank"}" (in South-Eastern European Monetary and Economic Statistics from the Nineteenth Century to World War II, 2014), the monetary history and the data of the drachma. Steve Hanke and Nicholas Krus, "[World Hyperinflations](https://www.cato.org/working-paper/world-hyperinflations){:target="_blank"}" (Cato Working Paper 8, 2012), the table of all known hyperinflations with their peak month. Giovanni Pittaluga, Elena Seghezza and Pierluigi Morelli, "[The political economy of hyperinflation in Venezuela](https://ideas.repec.org/a/kap/pubcho/v186y2021i3d10.1007_s11127-019-00766-5.html){:target="_blank"}" (Public Choice, 2021), on the fiscal origin of the Venezuelan case.

{% include ft-charts-script.html %}
