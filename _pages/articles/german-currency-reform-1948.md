---
title: "Germany's 1948 Currency Reform Cut the Money Stock by 89%"
seo_title: "German Currency Reform of 1948: The Deutsche Mark Explained"
date: 2029-01-02 15:00:00 +0100
last_modified_at: 2029-01-02
permalink: /articles/german-currency-reform-1948
excerpt: "On 20 June 1948 the Deutsche Mark replaced the Reichsmark, and the money issued by the central bank came out 89.2% smaller than in 1945. Output per person in West Germany was 2.5 times as high in 1960 as in 1948."
description: "The German currency reform of 1948 in data: the Deutsche Mark cut the money stock by 89.2%, prices were freed, and output per person grew 2.5 times by 1960."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Germany had eight times as much money as before the war and nothing in the shops to spend it on. One weekend in June 1948 replaced the money, and a few days later most of the price controls went as well."
key_points:
  - "The money issued by the German central bank was 8.5 times as large in 1945 as in 1936, while official prices had risen 16.7%. After the reform of 20 June 1948 it was 89.2% smaller than in 1945."
  - "Real GDP per person in West Germany grew 18.4% in 1949 and was 2.5 times as high in 1960 as in 1948, against 1.7 times in France and 1.4 times in the United Kingdom."
  - "Output per person had already grown 16.2% in 1947, before the reform, and unemployment went to 8.2% in 1950 from 3.4% in 1948. Savers kept 6.50 Deutsche Marks of every 100 Reichsmarks."
cover:
  image: /assets/images/articles/german-currency-reform-1948/cover.jpg
  alt: "Black and white photograph of a long queue of men and women in coats and hats under a large tree in Frankfurt am Main on 20 June 1948, with a second line of people along a wall in the background."
  credit: "People queueing to exchange their money in Frankfurt am Main, 20 June 1948, photo Bundesdienste für Heimatfragen, provided by Zeitgut Verlag, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Waehrungsschlange_1948-Frankfurt-aM.jpg"
  position: "50% 60%"
  creator: "Bundesdienste für Heimatfragen"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On Sunday 20 June 1948 every person in the three western zones of occupied Germany could hand in 40 Reichsmarks and get 40 Deutsche Marks for them. The rest of the old money was converted in the months after, and savers ended up with 6.50 Deutsche Marks for every 100 Reichsmarks in the bank.

What did taking away nine tenths of a country's money do to its economy? The money issued by the central bank was 89.2% smaller in 1948 than in 1945, and within days most price controls were lifted as well. Real GDP per person grew 18.4% in 1949 and was 2.5 times as high in 1960 as in 1948. The reform shows what money is for. With prices fixed by law and far too much money around, the Reichsmark had stopped working as a means of payment, and people traded goods for goods. A currency that could buy things again brought those goods back to the shops. The yearly figures also show that output was growing before the reform, and that the first two years after it cost jobs. I follow money, prices, output, unemployment and government debt with the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} from 1930 to 1960, and Poland from 1987 to 1996.

## Germany Had 8.5 Times as Much Money and the Same Prices

The German government paid for rearmament and the war largely by borrowing from the Reichsbank and from the banks. A price stop of November 1936 kept prices where they were, and rationing decided who got what. The money was there, but it could not push prices up, which economists call repressed inflation. Money and official consumer prices, with the money stock around the reform on the second tab:

{% capture code_money %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1936-01-01", end_date="1955-12-31")

# M0: notes and coins plus the balances of banks at the central bank
# the database expresses German money in euros: back to marks at 1.95583 per euro, in billions
money = economics.get_money_supply().xs("Germany", axis=1, level=1)[["M0", "M1", "M2"]].astype(float)
money.index = money.index.astype(str)
money = money * 1.95583 / 1000

prices = economics.get_consumer_price_index(period="yearly")["Germany"].astype(float)
prices.index = prices.index.astype(str)

index = pd.DataFrame({"Money (M0)": money["M0"], "Consumer prices": prices})
index = index.loc["1936":"1945"] / index.loc["1936"] * 100

times_1936_to_1945 = money.loc["1945", "M0"] / money.loc["1936", "M0"]
m0_1945_to_1948 = money.loc["1948", "M0"] / money.loc["1945", "M0"] - 1
m2_1943_to_1948 = money.loc["1948", "M2"] / money.loc["1943", "M2"] - 1
```
{% endcapture %}
{% include ft-chart.html id="dm-money" src="/assets/data/article-charts.json" label="Money issued by the central bank and official consumer prices in Germany with 1936 at 100, 1936 to 1945, and the money stock M0, M1 and M2 of Germany in billions of marks, 1936 to 1955" code=code_money mcp="What were the M0 and M2 money supply and the consumer price index of Germany in each year from 1936 to 1950 according to the Global Macro Database, and by how much did M0 fall between 1945 and 1948?" %}

**The money issued by the central bank was 8.5 times as large in 1945 as in 1936, and official consumer prices had risen 16.7%.** After the surrender the occupying powers kept the price stop and the ration cards in place. A worker was paid in Reichsmarks at the wages of 1936, and the ration card bought too little to live on. Anything beyond the ration had to come from the black market at many times the legal price, or from barter.

So the Reichsmark stopped doing its job. Firms paid each other in goods and held on to their stocks, since a sale at the legal price brought in money that bought nothing. The economist Henry Wallich, who wrote the standard account in 1955, described how people went out to the countryside each weekend to barter with farmers. In May 1948 workers stayed away from their jobs for 9.5 hours a week on average, according to the figures David Henderson collected.

The second tab shows what the reform did. The American, British and French military governments had founded a new central bank, the Bank deutscher Länder, on 1 March 1948, and the new notes had been printed in the United States. Wages, prices and rents went over at one Deutsche Mark for one Reichsmark. Debts were cut to a tenth. Bank balances were also converted at ten to one, with half of the new balance blocked, and in October 1948 seven tenths of that blocked half was cancelled, which is where the 6.50 per 100 comes from. The money stock that includes savings deposits, M2, was 85.5% smaller in 1948 than in 1943, the final year before the reform for which the database has it.

## Prices Rose 17.5% Once and Then Stayed Flat

New money alone would not have filled the shops at the old prices. Ludwig Erhard, who ran the economic administration of the American and British zones, used the same days to lift the price controls and rationing on most manufactured goods, with a law of 24 June 1948. Basic foods, rents, coal and steel stayed controlled for longer. Inflation per year, with three neighbours on the second tab:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1945-01-01", end_date="1960-12-31")

countries = ["Germany", "France", "United Kingdom", "Italy"]

# per year: the change in the average price level on the year before
inflation = economics.get_inflation_rate(period="yearly")[countries].astype(float)
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1946":"1960"]

average_1952_to_1960 = inflation.loc["1952":"1960"].mean()
```
{% endcapture %}
{% include ft-chart.html id="dm-prices" src="/assets/data/article-charts.json" label="Consumer price inflation per year in West Germany, 1946 to 1960, and in West Germany, France, the United Kingdom and Italy, 1946 to 1960" code=code_prices mcp="What was the yearly inflation rate of Germany, France, the United Kingdom and Italy in each year from 1946 to 1960 according to the Global Macro Database, and what was the average for each country from 1952 to 1960?" %}

**Consumer prices rose 17.5% in 1949 and fell 6.2% in 1950.** The rise is the step from controlled prices to market prices, and it came in the second half of 1948. People spent their new money at once, and by the autumn prices were rising fast enough for the trade unions to call a general strike on 12 November 1948. The Bank deutscher Länder tightened credit in the same month, and prices came down again during 1949.

After that step the new currency held its value better than those of the neighbours. From 1952 to 1960 inflation averaged 1.3% a year in West Germany, against 3.9% in the United Kingdom and 4.9% in France. The occupying powers had made the central bank independent of the German governments and had limited what it could lend them.

## Output per Person Grew 18.4% in 1949, After 16.2% in 1947

The shops filled up on the Monday after the reform, by every account of the time. "The spirit of the country changed overnight," Wallich wrote. Goods that firms had kept back were for sale again, and a wage was worth working for. The index of industrial production of the two zones went to 78% of its 1936 level in December 1948 from 51% in June, and absenteeism fell to 4.2 hours a week by October. Output per person with 1948 at 100, next to three other countries, with the growth per year on the second tab and unemployment on the third:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1945-01-01", end_date="1960-12-31")

countries = ["Germany", "France", "United Kingdom", "Italy"]

gdp_per_person = economics.get_real_gross_domestic_product_per_capita()[countries].astype(float)
gdp_per_person.index = gdp_per_person.index.astype(str)

level = gdp_per_person.loc["1946":"1960"] / gdp_per_person.loc["1948"] * 100
growth = gdp_per_person["Germany"].pct_change().loc["1947":"1960"]

times_1948_to_1960 = gdp_per_person.loc["1960"] / gdp_per_person.loc["1948"]
per_year_1950_to_1960 = (gdp_per_person.loc["1960"] / gdp_per_person.loc["1950"]) ** (1 / 10) - 1

unemployment = economics.get_unemployment_rate(period="yearly")["Germany"].astype(float)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1946":"1960"]
```
{% endcapture %}
{% include ft-chart.html id="dm-output" src="/assets/data/article-charts.json" label="Real GDP per person with 1948 at 100 in West Germany, France, the United Kingdom and Italy, 1946 to 1960, the change in real GDP per person in West Germany per year, 1947 to 1960, and unemployment in West Germany, 1946 to 1960" code=code_output mcp="What was the real GDP per capita of Germany, France, the United Kingdom and Italy in each year from 1946 to 1960 according to the Global Macro Database, and what was the unemployment rate of Germany in each year from 1946 to 1960?" %}

**Real GDP per person in West Germany grew 18.4% in 1949 and was 2.5 times as high in 1960 as in 1948.** France came to 1.7 times over those twelve years and the United Kingdom to 1.4 times.

The second tab is the caution. Output per person had grown 16.2% in 1947 and 17.6% in 1948, so the recovery did not start in June 1948. The economic historian Werner Abelshauser argued in the 1970s that the repair of the railways and the coal supply in 1947 was the turning point, and that the jump in the statistics after the reform is partly output that firms had made earlier and kept hidden. Others, among them Albrecht Ritschl, recalculated the production figures and found that most of the jump after June 1948 was real. A yearly series can't settle that. My reading is that Germany started from very low and had most of its factories and skilled workers left, so it would have grown anyway, and that the reform decided how fast.

The third tab shows what the first years cost. Money was scarce after the reform, firms that had kept people on for nothing had to pay them from then on in a currency that was worth something, and refugees from the east kept arriving. **Unemployment went to 8.2% in 1950 from 3.4% in 1948**, and it took until 1956 to get back to that level. It was 1.0% in 1960.

## Investment Went to 31.9% of GDP and Exports to 12.9%

From 1950 to 1960 West German output per person grew 7.1% a year, long after the shelves were full. What kept it going? A fifth of output went into investment in 1948, and exports hardly existed. On 19 September 1949 the Deutsche Mark was devalued to 4.20 per dollar from 3.33, and it stayed at that rate through the 1950s while German prices rose less than those abroad. Investment and exports as a share of GDP:

{% capture code_shares %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1948-01-01", end_date="1960-12-31")

investment = economics.get_investment_to_gdp_ratio()["Germany"].astype(float)
exports = economics.get_exports_to_gdp_ratio()["Germany"].astype(float)

shares = pd.DataFrame({"Investment": investment, "Exports": exports})
shares.index = shares.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="dm-shares" src="/assets/data/article-charts.json" label="Investment and exports of West Germany as a share of GDP, 1948 to 1960" code=code_shares mcp="What were the investment to GDP ratio and the exports to GDP ratio of Germany in each year from 1948 to 1960 according to the Global Macro Database?" %}

**Investment was 31.9% of GDP in 1960, against 19.9% in 1948, and exports 12.9%, against 1.8%.** Firms were allowed to write off new machines quickly and paid for most of them out of their own profits, since savers had little left to lend. Marshall Plan aid, which started in April 1948, paid for imports of food and raw materials in the first years. The rise in the export share is of the size that [China's exports made after it joined the WTO in 2001](/articles/china-wto-accession), from 22% to 36% of GDP, and West Germany did it from almost nothing.

## The Reich's Debt Went With the Reichsmark

The other side of the money was the debt. The banks, savings banks and insurers of Germany held claims on the Reich where their customers held deposits and policies, and the reform cancelled those claims. Government debt as a share of GDP, with France and the United Kingdom on the second tab:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1930-01-01", end_date="1960-12-31")

countries = ["Germany", "France", "United Kingdom"]

debt_to_gdp = economics.get_government_debt_to_gdp_ratio()[countries].astype(float)
debt_to_gdp.index = debt_to_gdp.index.astype(str)

before_and_after = debt_to_gdp.loc[["1943", "1950"]]
```
{% endcapture %}
{% include ft-chart.html id="dm-debt" src="/assets/data/article-charts.json" label="Government debt of Germany as a share of GDP, 1930 to 1960, with no figures for 1944 to 1949, and government debt of West Germany, France and the United Kingdom as a share of GDP, 1946 to 1960" code=code_debt mcp="What was the government debt to GDP ratio of Germany, France and the United Kingdom in 1943 and in each year from 1946 to 1960 according to the Global Macro Database?" %}

**German government debt was 171.6% of GDP in 1943 and 17.7% in 1950.** The United Kingdom, which won the war and honoured its bonds, owed 215.3% of GDP in 1950. So the new West German state started with a budget that had almost no interest to pay.

Savers paid for that. A family with 10,000 Reichsmarks in the bank had 650 Deutsche Marks left, while the owner of a house, a factory or a block of shares kept it, with the mortgage or the bank loan on it cut to a tenth. That was hard to defend, and a law of 1952 tried to repair part of it with a levy of half the value of the property people had owned on 21 June 1948, to be paid over 30 years to those who had lost theirs. The reform also split the country. The Soviet Union answered with a currency of its own in its zone and blocked the roads and railways to West Berlin in the night to 24 June 1948.

## Then and Now: Poland Freed Its Prices in 1990 and Output Fell First

On 1 January 1990 Poland did the two things of 1948 in one day. The government of Tadeusz Mazowiecki, with Leszek Balcerowicz as finance minister, freed most prices, stopped the central bank from paying for the budget and fixed the zloty at 9,500 to the dollar. Poland had the same starting point of controlled prices, long queues, empty shops and more money than there were goods. Inflation per year, with output per person on the second tab and unemployment on the third:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="1996-12-31")

inflation = economics.get_inflation_rate(period="yearly")["Poland"].astype(float)
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1987":"1996"]

gdp_per_person = economics.get_real_gross_domestic_product_per_capita()["Poland"].astype(float)
gdp_per_person.index = gdp_per_person.index.astype(str)
level = gdp_per_person.loc["1987":"1996"] / gdp_per_person.loc["1989"] * 100

unemployment = economics.get_unemployment_rate(period="yearly")["Poland"].astype(float)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1990":"1996"]
```
{% endcapture %}
{% include ft-chart.html id="dm-then-now" src="/assets/data/article-charts.json" label="Consumer price inflation in Poland per year, 1987 to 1996, real GDP per person in Poland with 1989 at 100, 1987 to 1996, and unemployment in Poland, 1990 to 1996" code=code_then_now mcp="What were the yearly inflation rate and the real GDP per capita of Poland in each year from 1987 to 1996, and its unemployment rate in each year from 1990 to 1996, according to the Global Macro Database?" %}

Poland took the old money away through prices, where Germany had replaced the notes. Consumer prices were on average 567.9% higher in 1990 than in 1989, which made the savings in zloty worth a fraction of what they had been. The shops filled within weeks, as they had in Frankfurt and Hamburg. **Inflation was 76.8% in 1991 and 19.8% in 1996**, so the way down took years, where West Germany had one step and was done.

Output is where the two part. Polish real GDP per person fell 8.9% between 1989 and 1991 and passed the level of 1989 again in 1994. Unemployment went to 16.4% in 1993 from 6.3% in 1990. West Germany in 1948 had private firms with idle machines and hidden stocks, and they could sell more the next morning. Poland had state factories that made things nobody wanted at free prices, and they had to shrink before anything new could grow. By 1996 output per person was 15.4% above 1989.

For anyone who looks at a country that frees its prices or replaces its currency, three series say most. The first is money against official prices before the reform, since that gap is the size of the loss somebody has to take, whether through a conversion rate or through inflation. The second is who can lend to the government afterwards. The Deutsche Mark held its value in the years in which the central bank could refuse, and it would not have if the new state had been able to borrow from it the way the Reich did. The third is unemployment in the first two years, which rose in both countries and is the point at which such a reform is most likely to be turned back. West Germany had its general strike five months after the reform, and Erhard kept the prices free.


### Data and method

**Source:** the M0, M1 and M2 money supply, the consumer price index, yearly inflation, real GDP per person, unemployment, investment and exports as a share of GDP and government debt as a share of GDP of Germany, France, the United Kingdom, Italy and Poland come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1930 to 1960 and 1987 to 1996.

**How the series is built:** the database joins the figures of the German Reich to 1945 to those of the western zones of occupation and the Federal Republic after it. Yearly inflation is the change in the average consumer price level of a year on the year before. M0 is the notes and coins in circulation plus the balances that banks hold at the central bank, and M2 adds demand, savings and time deposits. Real GDP per person is GDP at constant prices divided by the population.

**What I did to it:** money and official prices are set to 100 in 1936, the year of the price stop, and output per person to 100 in 1948 for the four countries and in 1989 for Poland. The database expresses German money in euros, so I converted it back to marks at 1.95583 per euro, which counts a Reichsmark and a Deutsche Mark as one unit. The fall in M0 compares 1948 with 1945 and the fall in M2 compares 1948 with 1943, the last years the database has before the reform. Growth per year from 1950 to 1960 is the compound rate. The averages of inflation are plain averages of the yearly figures.

**Limits:** the figures for 1945 to 1949 are reconstructions for zones of occupation in which much of trade was barter, and the territory before and after 1945 is not the same, so the fall in the money stock also holds the smaller country. A yearly series can't show the weeks around 20 June 1948: the conversion terms, the dates, the industrial production index and the hours of absenteeism come from the literature. Official prices before the reform leave out the black market, so the 17.5% of 1949 measures legal prices only. The database has no German debt figure from 1944 to 1949.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Friedrich Lutz, "[The German Currency Reform and the Revival of the German Economy](https://doi.org/10.2307/2549853){:target="_blank"}" (Economica, 1949), written within a year of the reform, with the conversion terms and the first figures. David Henderson, "[German Economic Miracle](https://www.econlib.org/library/Enc/GermanEconomicMiracle.html){:target="_blank"}" (The Concise Encyclopedia of Economics), a short account with the industrial production and absenteeism figures and the quotations from Henry Wallich's Mainsprings of the German Revival (1955). Barry Eichengreen and Albrecht Ritschl, "[Understanding West German Economic Growth in the 1950s](https://doi.org/10.1007/s11698-008-0035-7){:target="_blank"}" (Cliometrica, 2009), on how much of the growth was catching up from a low start. David Lipton and Jeffrey Sachs, "[Creating a Market Economy in Eastern Europe: The Case of Poland](https://www.brookings.edu/articles/creating-a-market-economy-in-eastern-europe-the-case-of-poland/){:target="_blank"}" (Brookings Papers on Economic Activity, 1990), by two advisers of the Polish government, written in the first months of the plan.

{% include ft-charts-script.html %}
