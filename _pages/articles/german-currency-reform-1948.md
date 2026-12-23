---
title: "Germany's 1948 Currency Reform Cut the Money Stock by 89%"
seo_title: "German Currency Reform of 1948: The Deutsche Mark Explained"
date: 2033-06-07 15:00:00 +0200
last_modified_at: 2031-01-14
permalink: /articles/german-currency-reform-1948
excerpt: "In June 1948 West Germany swapped its worn-out money for a new one and freed most prices within days. The shops filled up, and savers paid for it."
description: "The German currency reform of 1948 in data: the Deutsche Mark cut the money stock by 89.2%, prices were freed, and output per person grew 2.5 times by 1960."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Three years after the war, Germans had money in their pockets and next to nothing in the shops to spend it on. One week in June 1948 changed both."
cover:
  image: /assets/images/articles/german-currency-reform-1948/cover.jpg
  alt: "Black and white photograph of a long queue of men and women in coats and hats under a large tree in Frankfurt am Main on 20 June 1948, with a second line of people along a wall in the background."
  credit: "People queueing to exchange their money in Frankfurt am Main, 20 June 1948, photo Bundesdienste für Heimatfragen, provided by Zeitgut Verlag, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Waehrungsschlange_1948-Frankfurt-aM.jpg"
  position: "50% 60%"
  creator: "Bundesdienste für Heimatfragen"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In the spring of 1948 the war had been over for three years, and Germany was still run by the four powers that had won it. Its cities were full of rubble, millions of refugees and expellees from the east were looking for somewhere to live, and a worker's wage bought little more than what the ration card allowed. The shops had almost nothing on their shelves. Goods were swapped for other goods, and on weekends people from the cities went out to the countryside to barter with farmers for food.

On Sunday 20 June 1948 the American, British and French zones got a new currency, the Deutsche Mark, and a few days later most of the price controls went as well. This is the story of why Germany's old money had stopped working, what the reform took away and from whom, and how much of what came after it can be credited to that one week.

## Money That Could Not Buy Anything

The German government paid for rearmament and then for the war largely by borrowing from the Reichsbank, its central bank, and from the other banks. That created money, and normally so much new money pushes prices up. A price stop of November 1936, a legal freeze on prices, kept them where they were, and from the start of the war rationing decided who got what. Economists call this repressed inflation, money that is there but is not allowed to show up in prices.

**After the surrender the occupying powers kept the price stop and the ration cards, and the old money slowly stopped being money.** A worker was paid in Reichsmarks at the wages of 1936, and anything beyond the ration had to come from the black market at many times the legal price. Firms paid each other in goods and held on to what they had in store, since a sale at the legal price brought in money that bought nothing. In May 1948 workers stayed away from their jobs for more than a full working day a week on average.[^henderson]

## One Weekend Replaced the Money

The western powers founded a new central bank, the Bank deutscher Länder, in March 1948, and the new notes had been printed in the United States. On the Sunday each person could hand in 40 Reichsmarks and get 40 Deutsche Marks for them. Wages, prices and rents were converted at one for one, debts were cut to a tenth, and bank balances were converted at ten to one, with part of the new balance blocked and later cancelled.[^lutz] All through the war the money had piled up behind the frozen prices, and the reform took almost all of it away:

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

**The money issued by the central bank came out of the reform almost nine tenths smaller than at the end of the war.** By 1945 there had been eight and a half times as much of it as in 1936, while official prices had hardly moved. The reform brought the money down to the level of the prices, so that what was left could buy something again.

## Erhard Let the Prices Go

New money alone would not have filled the shops at the old prices. Ludwig Erhard, who ran the economic administration of the American and British zones, used the same week to lift the controls and the rationing on most manufactured goods. Basic foods, rents, coal and steel stayed controlled for longer. The shops filled up on the Monday after the reform with goods that firms had kept back. "The spirit of the country changed overnight," the economist Henry Wallich wrote in 1955, in what became the standard account.[^henderson] Prices made one jump as the controls went, and then the new money held its value:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1945-01-01", end_date="2025-12-31")

countries = ["Germany", "France", "United Kingdom", "Italy"]

# per year: the change in the average price level on the year before
inflation_to_2025 = economics.get_inflation_rate(period="yearly")[countries].astype(float)
inflation_to_2025.index = inflation_to_2025.index.astype(str)
inflation = inflation_to_2025.loc["1946":"1960"]

average_1952_to_1960 = inflation.loc["1952":"1960"].mean()

# Germany up to the latest complete year
germany_to_2025 = inflation_to_2025["Germany"].loc["1946":"2025"]
highest_after_1949 = germany_to_2025.loc["1950":"2025"].idxmax()
```
{% endcapture %}
{% include ft-chart.html id="dm-prices" src="/assets/data/article-charts.json" label="Consumer price inflation per year in West Germany, 1946 to 1960, in West Germany, France, the United Kingdom and Italy, 1946 to 1960, and in Germany, 1946 to 2025" code=code_prices mcp="What was the yearly inflation rate of Germany, France, the United Kingdom and Italy in each year from 1946 to 1960 according to the Global Macro Database, what was the average for each country from 1952 to 1960, and what was the yearly inflation rate of Germany from 1961 to 2025?" %}

**Prices rose by more than a sixth in the year after the controls went, and then came down again.** People spent their new money at once. By the autumn prices rose fast enough for the trade unions to call a general strike in November, and the Bank deutscher Länder tightened credit in the same month.

After that step the Deutsche Mark held its value better than the pound or the franc. The occupying powers had made the central bank independent of the German governments and limited what it could lend them, and the new state could not pay its bills with the printing press the way the Reich had. The mark kept that reputation until the euro took its place in 1999. Prices rose fast again in 2022, when Russia's invasion of Ukraine drove up the price of gas and oil, and inflation that year was the highest in Germany since 1949. In 2025 it was 2.3%.

## The Shops Filled, but the Recovery Had Started Before

With wages worth something again, people came back to their jobs. Industrial production in the American and British zones rose by about half between June and December 1948.[^henderson] Output per person rose fast in the year after the reform, and faster than in France, Britain or Italy for years after that:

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

**By 1960 output per person in West Germany was two and a half times its level of 1948.**

Output per person had grown about as fast in 1947 and 1948 as it did in 1949, so the recovery did not start in June 1948. Werner Abelshauser, an economic historian, argued in the 1970s that the repair of the railways and the coal supply in 1947 was the turning point, and that the jump in the statistics after the reform is partly output that firms had made earlier and kept hidden. Others, among them Albrecht Ritschl, recalculated the production figures and found that most of the jump was real.[^er] A yearly series can't settle that. My reading is that Germany started from very low and had most of its factories and skilled workers left, so it would have grown anyway, and that the reform decided how fast.

The first years also cost jobs. Money was scarce, firms that had kept people on for next to nothing now had to pay them in a currency that was worth something, and refugees from the east kept arriving. Unemployment more than doubled by 1950 and took until 1956 to get back to where it was before the reform.

## Machines and Exports Kept It Going

West German output kept growing fast through the 1950s, long after the shelves were full. In September 1949 the Deutsche Mark was devalued against the dollar, and it stayed at that rate through the decade while German prices rose less than those abroad, so German goods got cheaper for foreign buyers every year. Investment and exports took over:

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

**Investment rose to almost a third of output, and exports from almost nothing to an eighth.** Firms could write off new machines quickly and paid for most of them out of their own profits, since savers had little left to lend. Marshall Plan aid, which started in the spring of 1948, paid for imports of food and raw materials in the first years. The rise in exports was about as large as the one [China made after it joined the WTO in 2001](/articles/china-wto-accession).

## Savers Paid, and the Reich's Debt Disappeared

The other side of the old money was the Reich's debt. Against their customers' deposits and policies, German banks, savings banks and insurers held claims on the Reich, and the reform cancelled those claims. Most of what the Reich had borrowed for the war went with the old money:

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

**In 1950 West Germany owed less than a fifth of a year's output, while Britain, which had won the war and honoured its bonds, owed more than twice its output.** So the new state started with a budget that had almost no interest to pay.

Savers paid for that. A family with 10,000 Reichsmarks in the bank had 650 Deutsche Marks left, while the owner of a house, a factory or a block of shares kept it, with the mortgage or the bank loan on it cut to a tenth.[^lutz] A law of 1952 tried to repair part of this. It put a levy of half their value on the property people had owned at the reform, to be paid over 30 years to those who had lost theirs. The reform also split the country. The Soviet Union answered with a currency of its own in its zone and blocked the roads and railways to West Berlin a few days later.

## Then and Now: Poland Freed Its Prices in 1990

On 1 January 1990 Poland freed its prices and stabilised its money on one day. The government of Tadeusz Mazowiecki, with Leszek Balcerowicz as finance minister, freed most prices, stopped the central bank from paying for the budget and fixed the zloty against the dollar.[^ls] Poland started from the same queues, empty shops and too much money. Unlike West Germany it kept its old money, so higher prices had to do the work of the conversion:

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

**Consumer prices were several times higher in 1990 than in 1989, and it took years before they calmed down.** That made the savings in zloty worth a fraction of what they had been. Inflation was still close to a fifth in 1996, where West Germany had one step and was done.

Output is where the two part. Polish output per person fell for two years and only passed its level of 1989 again in 1994, and by 1993 about one worker in six was unemployed. West Germany in 1948 had private firms with idle machines and hidden stocks, and they could sell more the next morning. Poland had state factories that made things nobody wanted at free prices, and they had to shrink before anything new could grow.

For a country that frees its prices or replaces its currency, I would look first at money against official prices before the reform. That gap is the loss somebody has to take, through a conversion rate or through inflation. Next to that, unemployment in the first two years rose in both countries, and that is when such a reform is most likely to be turned back. West Germany had its general strike five months after the reform, and Erhard kept the prices free.

[^henderson]: [David Henderson, "German Economic Miracle", The Concise Encyclopedia of Economics](https://www.econlib.org/library/Enc/GermanEconomicMiracle.html){:target="_blank"}
[^lutz]: [Friedrich Lutz, "The German Currency Reform and the Revival of the German Economy", Economica, 1949](https://doi.org/10.2307/2549853){:target="_blank"}
[^er]: [Barry Eichengreen and Albrecht Ritschl, "Understanding West German Economic Growth in the 1950s", Cliometrica, 2009](https://doi.org/10.1007/s11698-008-0035-7){:target="_blank"}
[^ls]: [David Lipton and Jeffrey Sachs, "Creating a Market Economy in Eastern Europe: The Case of Poland", Brookings Papers on Economic Activity, 1990](https://www.brookings.edu/articles/creating-a-market-economy-in-eastern-europe-the-case-of-poland/){:target="_blank"}


### Data and method

**Source:** the M0, M1 and M2 money supply, the consumer price index, yearly inflation, real GDP per person, unemployment, investment and exports as a share of GDP and government debt as a share of GDP of Germany, France, the United Kingdom, Italy and Poland come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1930 to 1960 and 1987 to 1996, and the yearly inflation of Germany up to 2025.

**How the series is built:** the database joins the figures of the German Reich to 1945 to those of the western zones of occupation and the Federal Republic after it. Yearly inflation is the change in the average consumer price level of a year on the year before. M0 is the notes and coins in circulation plus the balances that banks hold at the central bank, and M2 adds demand, savings and time deposits. Real GDP per person is GDP at constant prices divided by the population.

**What I did to it:** money and official prices are set to 100 in 1936, the year of the price stop, and output per person to 100 in 1948 for the four countries and in 1989 for Poland. The database expresses German money in euros, so I converted it back to marks at 1.95583 per euro, which counts a Reichsmark and a Deutsche Mark as one unit. The fall in M0 compares 1948 with 1945 and the fall in M2 compares 1948 with 1943, the last years the database has before the reform. Growth per year from 1950 to 1960 is the compound rate. The averages of inflation are plain averages of the yearly figures.

**Limits:** the figures for 1945 to 1949 are reconstructions for zones of occupation in which much of trade was barter, and the territory before and after 1945 is not the same, so the fall in the money stock also holds the smaller country. A yearly series can't show the weeks around 20 June 1948: the conversion terms, the dates, the industrial production index and the hours of absenteeism come from the literature. Official prices before the reform leave out the black market, so the 17.5% of 1949 measures legal prices only. The database has no German debt figure from 1944 to 1949.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Friedrich Lutz, "[The German Currency Reform and the Revival of the German Economy](https://doi.org/10.2307/2549853){:target="_blank"}" (Economica, 1949), written within a year of the reform, with the conversion terms and the first figures. David Henderson, "[German Economic Miracle](https://www.econlib.org/library/Enc/GermanEconomicMiracle.html){:target="_blank"}" (The Concise Encyclopedia of Economics), a short account with the industrial production and absenteeism figures and the quotations from Henry Wallich's Mainsprings of the German Revival (1955). Barry Eichengreen and Albrecht Ritschl, "[Understanding West German Economic Growth in the 1950s](https://doi.org/10.1007/s11698-008-0035-7){:target="_blank"}" (Cliometrica, 2009), on how much of the growth was catching up from a low start. David Lipton and Jeffrey Sachs, "[Creating a Market Economy in Eastern Europe: The Case of Poland](https://www.brookings.edu/articles/creating-a-market-economy-in-eastern-europe-the-case-of-poland/){:target="_blank"}" (Brookings Papers on Economic Activity, 1990), by two advisers of the Polish government, written in the first months of the plan.

{% include ft-charts-script.html %}
