---
title: "Churchill and the Gold Standard: The Pound at $4.86 in 1925"
seo_title: "Churchill's Return to the Gold Standard in 1925 at $4.86"
date: 2031-05-27 15:00:00 +0200
last_modified_at: 2029-08-28
permalink: /articles/churchill-gold-standard-1925
excerpt: "In 1925 Winston Churchill put the pound back on gold at its pre-war rate. Prices and pay were meant to fall to fit that rate, and for six years British workers paid for the gap with their jobs."
description: "Churchill's return to the gold standard in 1925 at $4.86: British prices stood 9.7% too high, unemployment averaged 7.5% and Bank Rate cost 5.8% after inflation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Seven years after the First World War, Britain went back to the gold standard at the rate it had before the war. It looked like a return to normal, and it set the terms for the rest of the decade."
cover:
  image: /assets/images/articles/churchill-gold-standard-1925/cover.jpg
  alt: "Sepia photograph of Winston Churchill in a top hat carrying the budget box through a crowd in London, arm in arm with his wife, with two of their children beside them."
  credit: "Winston Churchill, Chancellor of the Exchequer, walks to Parliament with the budget box, London, 1929, photographer unknown, Spaarnestad collection, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Londen_(Engeland)_Winston_Churchill_(1874-1965)_als_kanselier_van_de_Engelse_schatkamer_(minister,_SFA006011186.jpg"
  position: "40% 20%"
  creator: "Unknown photographer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

When the First World War ended, many people in Britain wanted the world of 1913 back, and in money that meant the gold standard. Before the war anyone could take a pound note to the Bank of England and get a fixed amount of gold for it. The United States did the same with the dollar, so for decades a pound had been worth $4.86. The war ended that. Britain stopped paying out gold in practice in 1914 and by law in 1919, and the pound was left to find its own price.

A committee led by Lord Cunliffe, who had been Governor of the Bank of England through the war, recommended in 1918 that the gold standard be restored once the war was over, and the Bank and the Treasury spent the following years working towards it. What nobody could say in advance was what the old rate would ask of a country whose prices had risen faster than America's during the war, and who would end up paying for it. I follow the episode from 1913 to 1938 with the Bank of England's millennium dataset and the yearly prices and unemployment rates of the Global Macro Database.

## Churchill Put the Pound Back on Gold

In April 1925 Winston Churchill, Chancellor of the Exchequer in Stanley Baldwin's Conservative government, used his first budget to announce the return. He told the House of Commons that "a general licence will be given to the Bank of England for the export of gold bullion from to-day".[^budget] The Bank would sell gold again at the pre-war price, but only in bars of 400 ounces, so no gold coins came back into people's pockets. The gold standard was back for the banks and merchants who dealt in large sums.

Much of the way back had already been covered before he spoke. Just after the war the pound had been far below its old rate, and it climbed in the following years as traders came to expect the return. The pound in dollars, from the last year of the old gold standard to the years after Britain left it again:

{% capture code_pound %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2025-12-31")

# dollars per pound and the pound against a basket of currencies (1913 = 100)
millennium = economics.get_millennium_of_macroeconomic_data(series=["$/£ exchange rate", "Nominal ERI"])
millennium.index = millennium.index.astype(str)
pound = millennium.loc["1913":"1938"]

dollars = pound["$/£ exchange rate"]
rise_1924_to_1926 = dollars.loc["1926"] / dollars.loc["1924"] - 1
low_of_1920 = dollars.loc["1920"] / dollars.loc["1913"] - 1

basket = pound["Nominal ERI"]
basket_1924_to_1926 = basket.loc["1926"] / basket.loc["1924"] - 1

# the same rate up to 2025: the yearly rate is in pounds per dollar, so dollars per pound is its inverse
rates = economics.get_exchange_rates(countries="United Kingdom", period="yearly")
rates.index = rates.index.astype(str)
dollars_to_2025 = 1 / rates.loc["1913":"2025", "United Kingdom"]
average_2025 = dollars_to_2025.loc["2025"]
```
{% endcapture %}
{% include ft-chart.html id="g25-pound" src="/assets/data/article-charts.json" label="US dollars per pound, yearly from 1913 to 1938 and from 1913 to 2025, and the pound against a basket of currencies, 1913 to 1938" code=code_pound mcp="In the Bank of England's millennium of macroeconomic data, what were the dollar exchange rate of the pound and the nominal effective exchange rate index in each year from 1913 to 1938, and by how much did both change between 1924 and 1926? And what was the yearly average of US dollars per pound from 1913 to 2025, and in 2025?" %}

**The return left the pound about a tenth dearer in 1926 than it had been in 1924.**

Against other currencies the rise was even larger. France and Belgium had let their currencies fall far below their pre-war rates, so British exporters met competitors who had become cheaper while they themselves became dearer.

The pound never went back to that rate once it left gold. It was devalued in 1949 and again in 1967, and it has floated since the early 1970s. In 2025 it averaged about $1.32, a little over a quarter of the rate Churchill restored.

## Britain's Prices Had Risen Faster Than America's

Whether the old rate still fitted depended on what had happened to prices since 1913. If prices had risen by the same amount in both countries, $4.86 would buy the same goods as before the war. They had not. Wartime borrowing and printing pushed prices up on both sides of the Atlantic, but more in Britain than in the United States. Consumer prices in both countries, with 1913 at 100:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

prices = economics.get_consumer_price_index(countries=["United Kingdom", "United States"], period="yearly")
prices.index = prices.index.astype(str)
prices = prices.loc["1913":"1931"]

# both price levels with the last full year of the pre-war gold standard at 100
prices = prices / prices.loc["1913"] * 100

# how much more British prices had risen than American prices since 1913
gap = prices["United Kingdom"] / prices["United States"] - 1
```
{% endcapture %}
{% include ft-chart.html id="g25-prices" src="/assets/data/article-charts.json" label="Consumer prices in the United Kingdom and the United States, 1913 to 1931, and the gap between them" code=code_prices mcp="What was the yearly consumer price index of the United Kingdom and the United States from 1913 to 1931 with 1913 set to 100, and by how much had British prices risen more than American prices in 1925 and in 1928?" %}

**At the old rate British goods had become about a tenth dearer than American ones, close to what the pound had just gained.**

So the return to gold asked British prices to come down by that much against American ones, which is the argument John Maynard Keynes made in the summer of 1925, in a pamphlet with a pointed title: The Economic Consequences of Mr. Churchill. Three years later the gap had hardly closed. American prices were falling too, so Britain needed its prices to fall faster than prices in a country where they were already going down.

## Pay Would Not Follow Prices Down

Lower prices only make exporters competitive again when their costs come down as well, and the largest cost is pay. Under a fixed rate there was no other way for Britain to become cheaper. Prices and pay in Britain, with 1924 at 100:

{% capture code_wages %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

millennium = economics.get_millennium_of_macroeconomic_data(
    series=["Consumer price index", "Earnings per head", "Wholesale/producer price index", "Real consumption wages"]
)
millennium.index = millennium.index.astype(str)

# prices, pay and real wages with the last full year before the return to gold at 100
prices_and_pay = millennium.loc["1920":"1931"]
prices_and_pay = prices_and_pay / prices_and_pay.loc["1924"] * 100

change_1924_to_1931 = prices_and_pay.loc["1931"] / 100 - 1
```
{% endcapture %}
{% include ft-chart.html id="g25-wages" src="/assets/data/article-charts.json" label="Consumer prices, wholesale prices, earnings per head and real consumption wages in the United Kingdom, 1920 to 1931, 1924 = 100" code=code_wages mcp="In the Bank of England's millennium of macroeconomic data, what were the consumer price index, the wholesale price index, earnings per head and real consumption wages in the United Kingdom in each year from 1920 to 1931, and by how much did each change between 1924 and 1931?" %}

**Over the next six years prices in the shops came down, and pay hardly moved.**

For someone with a job that was good news, since the same wage bought a little more each year. For an employer who sold abroad it was the opposite. Wholesale prices, which follow world markets, fell far faster than prices in British shops, so their goods earned less while the wage bill stayed nearly the same.

The fight came first in coal. The mine owners, squeezed by falling export prices, wanted lower pay and longer hours, the miners refused, and in May 1926 the Trades Union Congress called a general strike in their support. For nine days much of the country's transport, printing and heavy industry stood still. The strike ended without a deal for the miners, who stayed out alone for most of the rest of the year and went back on worse terms. Even after that defeat, average pay across the country stayed close to its level of 1924 until the end of the decade.

## Jobs Took the Strain

When pay does not fall, the adjustment comes through the number of people in work. Unemployment in Britain and the United States through the 1920s and 1930s:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

unemployment = economics.get_unemployment_rate(countries=["United Kingdom", "United States"], period="yearly")
unemployment.index = unemployment.index.astype(str)

average_1925_to_1929 = unemployment.loc["1925":"1929"].mean()
british_average_1900_to_1913 = unemployment.loc["1900":"1913", "United Kingdom"].mean()
lowest_1925_to_1931 = unemployment.loc["1925":"1931", "United Kingdom"].min()

unemployment = unemployment.loc["1920":"1938"]

# real GDP and export volumes with 1913 at 100
millennium = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders",
        "Export volumes",
    ]
)
millennium.index = millennium.index.astype(str)
output_and_exports = millennium.loc["1913":"1938"]
output_and_exports = output_and_exports / output_and_exports.loc["1913"] * 100
```
{% endcapture %}
{% include ft-chart.html id="g25-jobs" src="/assets/data/article-charts.json" label="Unemployment rate of the United Kingdom and the United States, 1920 to 1938, and real GDP and export volumes of the United Kingdom, 1913 to 1938" code=code_jobs mcp="What was the yearly unemployment rate of the United Kingdom and the United States from 1920 to 1938 and its average from 1925 to 1929, and in the Bank of England's millennium of macroeconomic data what were real GDP and export volumes of the United Kingdom in each year from 1913 to 1938 with 1913 set to 100?" %}

**While America boomed in the late 1920s, British unemployment ran at more than twice the American rate.**

The missing jobs were in the industries that sold abroad. Output at home grew a little, but at the end of the decade Britain still exported less than it had before the war. The old export trades of coal, cotton and shipbuilding were hit hardest, and with them the towns in the north of England, Scotland and South Wales that lived on them.

A note of caution is due here. Unemployment was already high in 1924, before the return, and higher still in 1921, after the short boom that followed the war had collapsed. Those export industries had lost markets during the war, and the pound had been rising since 1920. The rate of 1925 had not started the problem on its own, but it kept it in place, and how much of the unemployment belongs to the exchange rate can't be read from these series.

## Gold Kept Money Dear Until It Broke

A central bank on the gold standard sets its interest rate to keep gold in the country, whatever the economy at home looks like. Bank Rate, the rate at which the Bank of England lent to the London money market, next to inflation:

{% capture code_rate %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

rate = millennium[["Bank Rate (%, calendar year average)", "Consumer price inflation"]].copy()

# a simple real rate: Bank Rate minus the change in consumer prices of the same year
rate["Bank Rate minus inflation"] = rate["Bank Rate (%, calendar year average)"] - rate["Consumer price inflation"]

average_1900_to_1913 = rate.loc["1900":"1913"].mean()
average_1925_to_1930 = rate.loc["1925":"1930"].mean()
average_1933_to_1938 = rate.loc["1933":"1938"].mean()

rate = rate.loc["1920":"1938"]

debt = millennium.loc["1920":"1938", "UK Public sector debt (as a % of nominal GDP: measure 1)"]
gdp_in_pounds = millennium.loc["1920":"1938", "Nominal UK GDP at market prices (£mn)"]

# what came after September 1931
pound = millennium["$/£ exchange rate"]
pound_1932_against_1930 = pound.loc["1932"] / pound.loc["1930"] - 1

real_gdp = millennium["Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders"]
growth_1932_to_1937 = real_gdp.loc["1937"] / real_gdp.loc["1932"] - 1
```
{% endcapture %}
{% include ft-chart.html id="g25-rate" src="/assets/data/article-charts.json" label="Bank Rate, consumer price inflation, Bank Rate minus inflation and public sector debt as a share of GDP in the United Kingdom, 1920 to 1938" code=code_rate mcp="In the Bank of England's millennium of macroeconomic data, what were the calendar year average of Bank Rate, consumer price inflation and public sector debt as a share of GDP in the United Kingdom in each year from 1920 to 1938, and what was the average of Bank Rate minus inflation from 1925 to 1930 and from 1933 to 1938?" %}

**With prices falling year after year, borrowing in the late 1920s cost about twice as much after inflation as it had before the war.**

That weighed on every firm that borrowed and on the government, which still carried the debt of the war. Because the economy did not grow in pounds, that debt was a larger share of it in 1931 than in 1925, although no war was being fought.

The end came from abroad. In the summer of 1931 large banks failed in Austria and Germany, and foreign holders began to pull their money out of London. The Labour government split over the spending cuts that were meant to restore confidence, and a National Government took over in August. A month later the Chancellor, Philip Snowden, told the House of Commons that "we had no alternative but to suspend the gold convertibility of the currency".[^snowden] The pound fell sharply, and with no rate left to defend, Bank Rate was cut to 2% and stayed there until the end of the 1930s.

British unemployment came down from its peak in 1932, and output grew quickly in the years after. In the United States, which held on to gold until 1933, unemployment kept rising until that year. My reading is that the cheaper pound and cheaper money did much of this. The data shows the order of events, however, and can't separate them from the housing boom and the tariffs of the same years.

## Then and Now: Latvia Cut Its Costs to Keep Its Peg

In 2008 Latvia was where Britain had been in 1925. Its currency, the lats, was tied to the euro at a fixed rate, and wages had risen fast in the boom of the years before. When the financial crisis reached the country that autumn, the government borrowed from the IMF and the European Union and chose to keep that fixed rate, or peg, which the IMF's arrangement named as its aim.[^imf] Latvia's unit labour costs, the wage bill for each unit it produced, and its output through the crisis:

{% capture code_latvia %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2014-12-31")

# the pay bill per unit of output, with its highest quarter at 100
labour_costs = economics.get_unit_labour_costs(countries=["Latvia"])
labour_costs.index = labour_costs.index.astype(str)
labour_costs = labour_costs["Latvia"] / labour_costs.loc["2008Q3", "Latvia"] * 100

# real GDP as an index from the quarterly growth rates, with its highest quarter at 100
growth = economics.get_gross_domestic_product_growth(countries=["Latvia"])
growth.index = growth.index.astype(str)
real_gdp = (1 + growth["Latvia"]).cumprod()
real_gdp = real_gdp / real_gdp.loc["2007Q3"] * 100

unemployment = economics.get_unemployment_rate(countries=["Latvia"], period="quarterly")
unemployment.index = unemployment.index.astype(str)

labour_costs = labour_costs.loc["2005Q1":"2014Q4"]
real_gdp = real_gdp.loc["2005Q1":"2014Q4"]
unemployment = unemployment.loc["2005Q1":"2014Q4", "Latvia"]
```
{% endcapture %}
{% include ft-chart.html id="g25-latvia" src="/assets/data/article-charts.json" label="Unit labour costs, real GDP and the unemployment rate of Latvia, quarterly from 2005 to 2014" code=code_latvia mcp="What were the quarterly unit labour costs, real GDP growth and unemployment rate of Latvia from the first quarter of 2005 to the fourth quarter of 2014, by how much did unit labour costs fall between the third quarter of 2008 and the fourth quarter of 2009, and what was the highest quarterly unemployment rate?" %}

**Latvia cut the labour cost of what it produced by about a quarter within five quarters, while pay in Britain had barely moved in six years.**

The peg held, and Latvia adopted the euro at the same rate in 2014. The bill came faster and it was larger. Output fell hard, and at the worst point one worker in five had no job, more than Britain saw at any time in the 1920s.

Both countries show what a fixed rate at the wrong level costs, and they differ in how the bill was spread. Britain kept pay and lost jobs for six years before it lost the rate anyway. Latvia cut its costs quickly and kept the rate, with a much deeper fall in output. A peg defended with reserves alone ends sooner, as [Mexico's peso did in 1994](/articles/tequila-crisis-1994). For a country that holds a fixed rate I would therefore watch its unit labour costs next to those of its trading partners, which show how much adjustment is left, and its unemployment rate, which shows who is paying for it. This would not hold for a country where pay falls as easily as prices, and neither of these two was one.

[^budget]: [Hansard, Winston Churchill on the return to the gold standard, 28 April 1925](https://api.parliament.uk/historic-hansard/commons/1925/apr/28/return-to-gold-standard){:target="_blank"}
[^snowden]: [Hansard, Philip Snowden on the Gold Standard (Amendment) Bill, 21 September 1931](https://api.parliament.uk/historic-hansard/commons/1931/sep/21/gold-standard-amendment-bill){:target="_blank"}
[^imf]: [IMF, press release on Latvia's Stand-By Arrangement, 23 December 2008](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr08345){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1) for the dollar rate of the pound, the effective exchange rate, consumer and wholesale prices, earnings per head, real consumption wages, real and nominal GDP, export volumes, Bank Rate and public sector debt, 1900 to 1938; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for yearly consumer prices and unemployment rates of the United Kingdom and the United States, 1900 to 1938; the yearly exchange rate of the pound against the dollar from 1913 to 2025, from the Global Macro Database and, for recent years, the Bank for International Settlements; and the OECD's quarterly unit labour costs, GDP growth and unemployment rate for Latvia, 2005 to 2014.

**How the series is built:** every British series is one figure per year. The exchange rate and Bank Rate are averages of the year, so 1925 holds four months before the return to gold and 1931 three months after the suspension. The unemployment rates are estimates for the whole labour force made by historians afterwards. Real consumption wages are the dataset's own series of earnings divided by consumer prices.

**What I did to it:** I rebased both consumer price indices to 1913 and divided the British by the American index to get the gap, rebased prices, earnings and real wages to 1924 and GDP and export volumes to 1913, and took Bank Rate minus the inflation of the same year as the rate after inflation. For the dollar rate up to 2025 I inverted the yearly rate in pounds per dollar. For Latvia I built a real GDP index from the quarterly growth rates and set it to 100 in the third quarter of 2007, and set unit labour costs to 100 in the third quarter of 2008, each the highest quarter before the fall.

**Limits:** yearly averages hide the days on which things happened, and the dates of the return, the strike and the suspension come from the sources in the notes. The price gap uses consumer prices and one country, while Britain traded with many, and the Bank of England's own real dollar rate puts 1925 at 5.8% above 1913 where my comparison gives 9.7%. Bank Rate minus the inflation of the same year is a rough real rate, since nobody knew that year's inflation in advance. The series show when things moved. Why they moved is my reading of them.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Redmond, "[The Sterling Overvaluation in 1925: A Multilateral Approach](https://doi.org/10.1111/j.1468-0289.1984.tb00347.x){:target="_blank"}" (The Economic History Review, 1984), which measures the pound of 1925 against a basket of currencies instead of the dollar alone. Barry Eichengreen and Peter Temin, "[The Gold Standard and the Great Depression](https://www.nber.org/papers/w6060){:target="_blank"}" (NBER Working Paper 6060, 1997), on why governments held on to gold while output fell. Olivier Blanchard, Mark Griffiths and Bertrand Gruss, "[Boom, Bust, Recovery: Forensics of the Latvia Crisis](https://www.brookings.edu/articles/boom-bust-recovery-forensics-of-the-latvia-crisis/){:target="_blank"}" (Brookings Papers on Economic Activity, Fall 2013), on Latvia's adjustment under the peg.

{% include ft-charts-script.html %}
