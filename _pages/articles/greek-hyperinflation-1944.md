---
title: "The Greek Hyperinflation of 1944: Prices Up 8 Trillion-Fold"
date: 2030-08-27 15:00:00 +0200
last_modified_at: 2030-08-27
permalink: /articles/greek-hyperinflation-1944
excerpt: "Consumer prices in Greece rose 61,987% in 1944, and by 1946 the price level was 8.3 trillion times that of 1939. Three occupying armies were paid with new banknotes while output per person fell 73.3%."
description: "The Greek hyperinflation of 1944 in data: prices rose 61,987% in a year and 8.3 trillion times between 1939 and 1946, while output per person fell 73.3%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "An occupied country had to pay for three foreign armies with an economy that had lost most of its output. The banknotes that paid for them ended with a new drachma worth 50 billion old ones, and that one failed too."
key_points:
  - "Consumer prices in Greece rose 61,987% in 1944, and the price level of 1946 was 8.3 trillion times that of 1939. In the eight years before the war prices had risen 3.2% a year."
  - "Real GDP per person fell 73.3% between 1939 and 1945 and passed the level of 1939 again in 1959. In France the lowest year was 41.4% below 1939 and in the Netherlands 52.6%."
  - "The new drachma of 11 November 1944 failed twice, because the budget stayed in deficit. Inflation averaged 15.8% a year from 1947 to 1954 and stayed under 6% from 1955, after the deficit had gone from 12.7% of GDP in 1950 to 3.0% in 1953."
cover:
  image: /assets/images/articles/greek-hyperinflation-1944/cover.jpg
  alt: "Colour photograph from above of a square in Athens packed with tens of thousands of people carrying flags and placards, with long red and blue banners on poles and palm trees in the foreground."
  credit: "The crowd in the main square of Athens listens to Prime Minister Georgios Papandreou, 18 October 1944, photo by Captain Tanner, War Office official photographer, Imperial War Museums (TR 2500), public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_New_Government_of_Greece_Enters_Athens,_18_October_1944_TR2500.jpg"
  position: "50% 45%"
  creator: "Captain Tanner, War Office official photographer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1944 consumer prices in Greece rose 61,987%, and by 1946 the price level was 8.3 trillion times that of 1939. In the eight years before the war, from 1932 to 1939, prices had risen 3.2% a year on average.

How does a country get to such a number, and how does it get out again? Greece was occupied from April 1941 by Germany, Italy and Bulgaria, and the Greek state had to pay for their armies. It did so with new banknotes, in an economy where output per person fell 73.3% between 1939 and 1945. On 11 November 1944, a month after the liberation of Athens, a new drachma replaced the old one at one for 50 billion. That drachma failed as well, because the government spent far more than it collected, and prices only settled once the budget did. This is the mechanism behind nearly every hyperinflation: a state that has lost its income and keeps paying. I follow prices, output, the budget and the debt of Greece with the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} from 1927 to 1960, and Venezuela from 2008 to 2023.

## Prices Rose 8.3 Trillion Times in Seven Years

German troops crossed the border on 6 April 1941 and entered Athens on 27 April. Prices went up 147.3% in that first year and 3,358.6% in 1942, the year of the famine. Inflation per year on a log scale, with the price level on the second tab:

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

**The price level of 1946 was 8.3 trillion times that of 1939.** Most of that came in two years. The figure for 1944 is 61,987%, which is the same as 70.9% a month for twelve months, and the figure for 1945 is larger again, because a yearly figure compares the average of one year with the average of the year before and the worst weeks fell at the end of 1944.

Those weeks are in the work of Steve Hanke and Nicholas Krus, who collected every known hyperinflation in one table. Economists use the definition of Phillip Cagan, for whom a hyperinflation starts in the month in which prices rise more than 50%. By the price of the gold sovereign in drachmas, the Greek one peaked in October 1944 at 13,800% in a month, which means that prices doubled about every four days. The Bank of Greece printed its largest note, of 100 billion drachmas, on 5 November 1944.

## Output per Person Fell 73.3% While Three Armies Had to Be Paid

Why Greece, and why this size? The occupiers charged the cost of their armies to the Greek state, at first 1.5 billion drachmas a month each for the Germans and the Italians. Taxes came nowhere near that, so the Bank of Greece had to hand over new notes. At the same time there was less and less to buy with them. Real GDP per person with 1939 at 100, next to two other occupied countries on the second tab:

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

**Real GDP per person in Greece fell 73.3% between 1939 and 1945.** Two thirds of the output per person was already gone by 1942. The country was split between three occupiers, and the grain that Greece used to import no longer came in. The famine that followed killed about 5% of the population, by the estimate of the historian Violetta Hionidou.

France and the Netherlands paid occupation costs too, and their output fell as well, by 41.4% and 52.6% in the lowest year, 1944. Both were back above 1939 within five years of that low, France in 1947 and the Netherlands in 1949. Greece needed until 1959, after output per person had grown 10.0% a year for fourteen years.

Prices in the other occupied countries rose on a different scale. Between 1939 and 1946 they became 5.7 times as high in France, 2.4 times in Belgium, 1.9 times in the Netherlands and 1.6 times in Norway. My reading is that the difference lies in what was left to tax and to ration. In those countries the administration kept collecting taxes and most of what people needed was sold at controlled prices. In Greece the state lost most of its income in the first year, so nearly all of the occupation bill became new money. The data shows the size of the two falls and can't prove the link between them.

## The New Drachma Failed Twice Because the Budget Was Empty

The German army left Athens on 12 October 1944 and the government came back from exile on 18 October. On 11 November it brought in a new drachma, worth 50 billion old ones and fixed at 600 to the British military pound. The database has no budget figures for the war years, so the chart can only show the years on either side. Government revenue and spending as a share of GDP, with the deficit on the second tab:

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

**In 1948 the government collected 14.0% of GDP, against 21.5% in 1939, and spent 21.7%.** Three years after the war the state took in a third less of a much smaller economy than before it, and the deficit was 7.7% of GDP.

For the months right after the liberation the numbers come from Gail Makinen, who studied this stabilisation. The reform of November 1944 changed the currency and left taxes and spending as they were. In December 1944 and January 1945 the receipts of the government covered 2.3% of what it spent. The limit on borrowing from the Bank of Greece that was part of the reform was passed within two months, and prices rose again.

A second attempt came in June 1945 under Kyriakos Varvaressos, who devalued to 2,000 drachmas to the pound. Receipts covered about half of spending in the months that followed, and he resigned on 1 September. The third was the agreement with Britain of 24 January 1946, with a British loan of £10 million to back the notes, a Currency Committee of five whose members all had to agree to a new issue of notes, and sales of gold sovereigns by the Bank of Greece. Receipts covered more than half of spending from March 1946. Then the civil war began, and it lasted until 1949.

## Inflation Stayed Under 6% From 1955, With a Debt of 12.4% of GDP

The deficits of the civil war years were large, 9.9% of GDP on average from 1948 to 1952, and they did not bring the hyperinflation back. A large part of the difference was foreign money. President Truman asked Congress on 12 March 1947 for $400 million for Greece and Turkey, and the Marshall Plan gave Greece $706.7 million between April 1948 and June 1952. Inflation per year from 1947, with the government debt on the second tab:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1927-01-01", end_date="1960-12-31")

inflation = economics.get_inflation_rate(period="yearly")["Greece"].astype(float)
debt_to_gdp = economics.get_government_debt_to_gdp_ratio()["Greece"].astype(float)
inflation.index = inflation.index.astype(str)
debt_to_gdp.index = debt_to_gdp.index.astype(str)

after_the_war = inflation.loc["1947":"1954"].mean()
last_year_of_6_or_more = inflation[inflation >= 0.06].index[-1]
late_fifties = inflation.loc["1955":"1960"].mean()
debt = debt_to_gdp.loc[["1939", "1948", "1955"]]
```
{% endcapture %}
{% include ft-chart.html id="grd-after" src="/assets/data/article-charts.json" label="Consumer price inflation in Greece per year, 1947 to 1960, and government debt of Greece as a share of GDP, 1927 to 1960, with no figures for 1940 to 1947" code=code_after mcp="What was the yearly inflation rate of Greece in each year from 1947 to 1960 and its government debt to GDP ratio in 1939, 1948 and 1955 according to the Global Macro Database?" %}

Inflation was 18.9% in 1947 and 43.2% in 1948, and averaged 15.8% a year from 1947 to 1954. That is high, and it is a different thing from prices that double every four days. The budget closed after the civil war, with a deficit of 12.7% of GDP in 1950 and 3.0% in 1953. On 9 April 1953 the drachma was devalued once more, to 30,000 per dollar from 15,000, and in 1954 a new drachma replaced 1,000 old ones. **From 1955 inflation stayed under 6%, and it averaged 2.9% a year from 1955 to 1960.** It had taken eleven years from the first new drachma.

The second tab shows who paid for the war in the end. The government debt was 71.6% of GDP in 1939. In 1948, the first year after the war with a figure, it was 13.2%, and in 1955 it was 12.4%. A debt in drachmas does not survive a price level that is trillions of times higher, and neither does a bank deposit, an insurance policy or a pension. The state came out of the hyperinflation almost without domestic debt, and the people who had saved in drachmas came out without savings. For an investor this is the part that the yearly inflation figures understate, because a loss like that is never made good when prices settle.

## Then and Now: Venezuela Reached the Same Numbers Without a War

The yearly inflation of Venezuela in 2018 was 65,374%, close to the 61,987% of Greece in 1944. No army occupied Venezuela. Oil brought in more than 90% of its exports and more than 60% of the income of the government, and a barrel of Brent cost $108.86 on average in 2013 and $44.05 in 2016, after [the oil price fall of 2014](/articles/oil-price-crash-2014). The two countries by years since 1944 and 2018, with output per person on the second tab and Venezuela's budget on the third:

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

**Government revenue in Venezuela went from 31.1% of GDP in 2011 to 6.9% in 2018, the year in which the government spent 37.9%.** This is the picture that is missing for Greece, where nobody kept national accounts during the occupation. The gap was filled by the central bank. The UN's economic commission for Latin America estimates that money creation paid for more than 20% of GDP a year on average from 2016 to 2018.

Output followed the same path as in Greece. Real GDP per person in Venezuela was 72.9% lower in 2020 than in 2013, against the 73.3% of Greece between 1939 and 1945. After that the two part ways. Ten years after its last high Greece was back at 56.5% of the level of 1939, and Venezuela stood at 30.8% of 2013.

The way out differed too. Venezuela took five zeros off its currency in 2018 and six more on 1 October 2021, and the notes changed while the financing behind them did not, as in Greece in November 1944. Inflation came down when the government let go of its price controls in 2019, allowed payments in dollars and cut what it spent, to 11.1% of GDP in 2020. By the count of the central bank, December 2021 closed a full year with monthly inflation under 50%. Five years after 1944 Greece had inflation of 14.3%, and five years after 2018 Venezuela had 337.5%. Greece got its budget covered by foreign aid for the years it could not cover it itself, and Venezuela had no such lender.

For anyone who looks at a country with very high inflation, the two cases say the same thing. A new currency or a number of zeros less changes the notes, and prices follow the budget. The series to watch are government revenue as a share of GDP, the deficit and who finances it, and output per person, because a state that has lost most of its tax base will not close the gap with a decree. What would change the outlook is money from outside or a tax system that works again, and in Greece it took both.


### Data and method

**Source:** yearly inflation, real GDP per person and government revenue, spending, deficit and debt as a share of GDP of Greece, France, the Netherlands, Belgium, Norway and Venezuela come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1927 to 1960 and 2008 to 2023. The monthly price of Brent, 2013 and 2016, comes from the World Bank's [commodity price data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before, chained across the currency reforms of 1944 and 1954 for Greece and of 2018 and 2021 for Venezuela. Real GDP per person is GDP at constant prices divided by the population.

**What I did to it:** the price level is the yearly inflation rates from 1940 multiplied together, with 1939 set to 1. The monthly rate for 1944 is the twelfth root of the yearly rise. Output per person is set to 100 in 1939, and for the comparison with Venezuela in 1939 and 2013, the last high before each fall. The deficit is shown as a positive number. The inflation of 1946 is left out of the bar chart of the years after the war. Venezuela's output per person is read with ten decimals, because the database expresses it in a currency that has lost fourteen zeros.

**Limits:** the database has no budget and debt figures for Greece from 1940 to 1947, so the collapse of tax revenue during the occupation comes from the literature and can't be seen in the charts. The monthly peak of October 1944, the occupation payments, the receipts of the government in 1944 to 1946 and the contents of the three stabilisations also come from the literature. Sources differ on the peak month: Hanke and Krus put it in October 1944 by the price of the gold sovereign, and Makinen in November 1944. Prices and output for the war years are reconstructions, and Venezuela published few statistics between 2015 and 2019.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Gail Makinen, "[The Greek Stabilization of 1944-46](https://ideas.repec.org/a/aea/aecrev/v74y1984i5p1067-74.html){:target="_blank"}" (American Economic Review, 1984), on why the first two attempts failed and the third nearly worked, with the monthly receipts and spending of the government. Sophia Lazaretou, "[Greece: from 1833 to 1949](https://www.bnb.bg/bnbweb/groups/public/documents/bnb_publication/pub_np_seemhn_02_04_en.pdf){:target="_blank"}" (in South-Eastern European Monetary and Economic Statistics from the Nineteenth Century to World War II, 2014), the monetary history and the data of the drachma. Steve Hanke and Nicholas Krus, "[World Hyperinflations](https://www.cato.org/working-paper/world-hyperinflations){:target="_blank"}" (Cato Working Paper 8, 2012), the table of all known hyperinflations with their peak month. Giovanni Pittaluga, Elena Seghezza and Pierluigi Morelli, "[The political economy of hyperinflation in Venezuela](https://ideas.repec.org/a/kap/pubcho/v186y2021i3d10.1007_s11127-019-00766-5.html){:target="_blank"}" (Public Choice, 2021), on the fiscal origin of the Venezuelan case.

{% include ft-charts-script.html %}
