---
title: "Churchill and the Gold Standard: The Pound at $4.86 in 1925"
seo_title: "Churchill's Return to the Gold Standard in 1925 at $4.86"
date: 2029-08-28 15:00:00 +0200
last_modified_at: 2029-08-28
permalink: /articles/churchill-gold-standard-1925
excerpt: "On 28 April 1925 Winston Churchill put the pound back on gold at $4.86, the rate of 1913. British prices were 9.7% too high for it, pay did not fall, and unemployment stayed above 6.7% until the rate was given up in 1931."
description: "Churchill's return to the gold standard in 1925 at $4.86: British prices stood 9.7% too high, unemployment averaged 7.5% and Bank Rate cost 5.8% after inflation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A country can choose its exchange rate, and then its prices and wages have to fit it. Britain chose the rate of 1913 with the prices of 1925, and spent six years finding out which of the two would give."
key_points:
  - "The pound returned to gold on 28 April 1925 at $4.86, 10.0% above its average of $4.42 in 1924, when British consumer prices had risen 9.7% more than American prices since 1913."
  - "From 1924 to 1931 consumer prices fell 10.8% and earnings per head 3.6%. Unemployment averaged 7.5% from 1925 to 1929, against 3.1% in the United States."
  - "Gold payments were suspended on 21 September 1931. The pound averaged $3.50 in 1932, Bank Rate was 2% from 1933 to 1938 and unemployment fell from 15.4% in 1932 to 7.7% in 1937."
cover:
  image: /assets/images/articles/churchill-gold-standard-1925/cover.jpg
  alt: "Sepia photograph of Winston Churchill in a top hat carrying the budget box through a crowd in London, arm in arm with his wife, with two of their children beside them."
  credit: "Winston Churchill, Chancellor of the Exchequer, walks to Parliament with the budget box, London, 1929, photographer unknown, Spaarnestad collection, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Londen_(Engeland)_Winston_Churchill_(1874-1965)_als_kanselier_van_de_Engelse_schatkamer_(minister,_SFA006011186.jpg"
  position: "40% 20%"
  creator: "Unknown photographer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 28 April 1925 Winston Churchill, the Chancellor of the Exchequer, told the House of Commons that the pound was convertible into gold again, at the price it had before the First World War. That made a pound worth $4.86. In 1924 it had averaged $4.42, so the currency went up 10.0% while British prices stayed where they were.

Why did the old rate hurt? British consumer prices had risen 9.7% more than American prices since 1913, so at the old rate British goods were too dear abroad, and the only way to close that gap under a fixed rate was for prices and pay to fall. Prices fell 10.8% between 1924 and 1931 and pay 3.6%, and the difference showed up as unemployment, which averaged 7.5% from 1925 to 1929. A fixed exchange rate moves the adjustment from the currency to wages and jobs, and that holds for any peg. I follow the episode from 1913 to 1938 with the Bank of England's millennium dataset and the yearly prices and unemployment rates of the Global Macro Database.

## The Pound Went Up 10.0% to the Rate of 1913

Under the gold standard the Bank of England sold gold at a fixed price in pounds and the United States did the same in dollars, which fixed the rate between the two at $4.86. Britain stopped paying out gold in practice in 1914 and by law in 1919. Dollars per pound from 1913 to 1938, with the pound against a basket of currencies in the second tab:

{% capture code_pound %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

# dollars per pound and the pound against a basket of currencies (1913 = 100)
millennium = economics.get_millennium_of_macroeconomic_data(series=["$/£ exchange rate", "Nominal ERI"])
millennium.index = millennium.index.astype(str)
pound = millennium.loc["1913":"1938"]

dollars = pound["$/£ exchange rate"]
rise_1924_to_1926 = dollars.loc["1926"] / dollars.loc["1924"] - 1
low_of_1920 = dollars.loc["1920"] / dollars.loc["1913"] - 1

basket = pound["Nominal ERI"]
basket_1924_to_1926 = basket.loc["1926"] / basket.loc["1924"] - 1
```
{% endcapture %}
{% include ft-chart.html id="g25-pound" src="/assets/data/article-charts.json" label="US dollars per pound and the pound against a basket of currencies, yearly from 1913 to 1938" code=code_pound mcp="In the Bank of England's millennium of macroeconomic data, what were the dollar exchange rate of the pound and the nominal effective exchange rate index in each year from 1913 to 1938, and by how much did both change between 1924 and 1926?" %}

**The pound averaged $4.42 in 1924 and $4.86 in 1926, 10.0% more.** It had been as low as $3.66 in 1920, a quarter below the old rate, and much of the way back was covered before Churchill spoke, because traders expected the return.

In [his budget speech](https://api.parliament.uk/historic-hansard/commons/1925/apr/28/return-to-gold-standard){:target="_blank"} he said that "a general licence will be given to the Bank of England for the export of gold bullion from to-day". The Bank would sell gold in bars of 400 ounces at the pre-war price, and no gold coins came back into circulation.

Against other currencies the rise was larger than against the dollar. The Bank of England's index of the pound against the currencies of its trading partners stood at 140.4 in 1926, with 1913 at 100, and 13.3% above 1924. France and Belgium had let their currencies fall far below the pre-war rates, so British exporters met competitors who had become cheaper while they became dearer.

## British Prices Stood 9.7% Too High

Whether $4.86 was the right rate depends on what had happened to prices in both countries since it last applied. If prices had risen by the same amount on both sides, the old rate would fit again. Consumer prices in both countries with 1913 at 100, and the gap between them in the second tab:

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

**In 1925 British consumer prices stood at 194.7 and American prices at 177.5, so British goods had become 9.7% dearer than American goods at the rate of 1913.** That is close to the 10.0% by which the pound had just gone up. The return to gold asked for a fall in British prices of about a tenth compared with American ones. John Maynard Keynes made that argument in the summer of 1925 in his pamphlet The Economic Consequences of Mr. Churchill.

Three years later little of it had happened. The gap was 8.2% in 1928, because American prices had fallen as well, by 2.2% since 1925. Britain needed its prices to fall faster than prices in a country where they were falling too.

## Prices Fell 10.8% and Pay 3.6%

A lower price level only restores competitiveness when costs come down with it, and the largest cost is pay. Consumer prices, wholesale prices and earnings per head with 1924 at 100, and what those earnings bought in the second tab:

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

**Between 1924 and 1931 consumer prices fell 10.8% and earnings per head 3.6%, so the real wage of someone in work rose 8.0%.** This is the decomposition that explains the rest of the article. The real wage is pay divided by prices. Prices did what the exchange rate asked of them, and pay did so for a third of the way. Wholesale prices, which follow world markets, fell 40.7%.

Employers who sold abroad therefore got lower prices and paid nearly the same wages. The coal industry tried to cut pay in 1926, the miners refused, and the general strike of 4 to 12 May 1926 was called in their support. In that year real GDP fell 3.1% and export volumes 8.1%. From then until 1930 earnings per head stayed within 2% of their level of 1924.

## Unemployment Averaged 7.5% in the Good Years

When pay does not fall, the adjustment comes through the number of people in work. The unemployment rate of the United Kingdom and the United States from 1920 to 1938, with British output and exports in the second tab:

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

**British unemployment averaged 7.5% from 1925 to 1929 and did not fall below 6.7% in any year the pound was on gold.** In the United States, where the same years were a boom, the average was 3.1%. Britain's own average from 1900 to 1913 had been 5.3%.

The second tab shows where the jobs were missing. In 1929 real GDP was 10.2% above 1913, and export volumes were 15.3% below it.

A caution is due here. Unemployment was 7.1% in 1924, before the return, and 11.0% in 1921. The pound had been rising since 1920 and the old export industries of coal, cotton and shipbuilding had lost markets during the war. The rate of 1925 kept a problem in place that it had not started alone. How much of the 7.5% belongs to the exchange rate cannot be read from these series.

## Borrowing Cost 5.8% After Inflation Until Gold Went

A central bank on gold sets its interest rate to keep gold in the country, whatever the economy at home looks like. Bank Rate was the rate at which the Bank of England lent to the London money market. Bank Rate and inflation from 1920 to 1938, with the rate after inflation in the second tab and the public debt in the third:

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

**Bank Rate averaged 4.6% from 1925 to 1930 while prices fell more than 1% a year, which made 5.8% after inflation, against 2.7% from 1900 to 1913.**

The government felt it too. Public debt was 173.3% of GDP in 1925 and 180.7% in 1931, in years without a war, because GDP in pounds did not grow: it was £4,272 million in 1924 and £4,224 million in 1931.

After the banking failures in Austria and Germany in 1931 foreign holders withdrew their money from London, and on 21 September 1931 the Chancellor, Philip Snowden, [told the House of Commons](https://api.parliament.uk/historic-hansard/commons/1931/sep/21/gold-standard-amendment-bill){:target="_blank"} that "we had no alternative but to suspend the gold convertibility of the currency". The pound averaged $3.50 in 1932, and with no rate to defend Bank Rate averaged 2% in every year from 1933 to 1938.

Unemployment went from 15.4% in 1932 to 7.7% in 1937 and real GDP grew 22.9% in those five years. In the United States, which kept its gold price until 1933, unemployment reached 24.9% in that year. My reading is that the cheaper pound and cheaper money did much of this. The data shows the order of events and cannot separate them from the housing boom and the tariffs of the same years.

## Then and Now: Latvia Kept Its Peg and Cut Labour Costs 26.2%

In 2008 Latvia was where Britain had been in 1925, and it did what the fixed rate asked. The lats was pegged at 0.702804 per euro, wages had risen fast in the boom before, and in December 2008 the government borrowed from the IMF and the European Union and chose to keep the peg. The [IMF's arrangement of 23 December 2008](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr08345){:target="_blank"}, of about €1.68 billion, named keeping the peg as its aim. Latvia's labour costs and output from 2005 to 2014, with unemployment in the second tab:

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

**Latvia's unit labour costs fell 26.2% between the third quarter of 2008 and the fourth quarter of 2009, where British earnings fell 3.6% in seven years.** The peg held, and Latvia adopted the euro at the same rate on 1 January 2014.

The price was paid faster and it was larger. Real GDP fell 23.4% from the third quarter of 2007 to the third quarter of 2010, and unemployment went from 5.4% at the end of 2007 to 20.6% in the first quarter of 2010. At the end of 2014 output was 10.6% below its high and unemployment was 10.4%.

Both countries show what a fixed rate at the wrong level costs, and they differ in how the bill was spread. Britain kept pay and lost jobs for six years before it lost the rate anyway. Latvia cut pay within five quarters and kept the rate, with an unemployment rate above anything Britain saw in the 1920s. A peg defended with reserves alone ends sooner, as [Mexico's peso did in 1994](/articles/tequila-crisis-1994). For a country that holds a fixed rate I would therefore watch unit labour costs next to those of its trading partners, which show how much adjustment is left, and the unemployment rate, which shows who is paying for it. The finding would not hold for a country where pay falls as easily as prices, and neither of these two was one.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1) for the dollar rate of the pound, the effective exchange rate, consumer and wholesale prices, earnings per head, real consumption wages, real and nominal GDP, export volumes, Bank Rate and public sector debt, 1900 to 1938; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for yearly consumer prices and unemployment rates of the United Kingdom and the United States, 1900 to 1938; and the OECD's quarterly unit labour costs, GDP growth and unemployment rate for Latvia, 2005 to 2014.

**How the series is built:** every British series is one figure per year. The exchange rate and Bank Rate are averages of the year, so 1925 holds four months before the return to gold and 1931 three months after the suspension. The unemployment rates are estimates for the whole labour force made by historians afterwards. Real consumption wages are the dataset's own series of earnings divided by consumer prices.

**What I did to it:** I rebased both consumer price indices to 1913 and divided the British by the American index to get the gap, rebased prices, earnings and real wages to 1924 and GDP and export volumes to 1913, and took Bank Rate minus the inflation of the same year as the rate after inflation. For Latvia I built a real GDP index from the quarterly growth rates and set it to 100 in the third quarter of 2007, and set unit labour costs to 100 in the third quarter of 2008, each the highest quarter before the fall.

**Limits:** yearly averages hide the days on which things happened, and the dates of the return, the strike and the suspension come from the sources linked in the text. The price gap uses consumer prices and one country, while Britain traded with many, and the Bank of England's own real dollar rate puts 1925 at 5.8% above 1913 where my comparison gives 9.7%. Bank Rate minus the inflation of the same year is a rough real rate, since nobody knew that year's inflation in advance. The series show when things moved. Why they moved is my reading of them.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Redmond, "[The Sterling Overvaluation in 1925: A Multilateral Approach](https://doi.org/10.1111/j.1468-0289.1984.tb00347.x){:target="_blank"}" (The Economic History Review, 1984), which measures the pound of 1925 against a basket of currencies instead of the dollar alone. Barry Eichengreen and Peter Temin, "[The Gold Standard and the Great Depression](https://www.nber.org/papers/w6060){:target="_blank"}" (NBER Working Paper 6060, 1997), on why governments held on to gold while output fell. Olivier Blanchard, Mark Griffiths and Bertrand Gruss, "[Boom, Bust, Recovery: Forensics of the Latvia Crisis](https://www.brookings.edu/articles/boom-bust-recovery-forensics-of-the-latvia-crisis/){:target="_blank"}" (Brookings Papers on Economic Activity, Fall 2013), on Latvia's adjustment under the peg.

{% include ft-charts-script.html %}
