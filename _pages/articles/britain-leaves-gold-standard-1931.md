---
title: "Why Britain Left the Gold Standard in 1931"
seo_title: "Why Did Britain Leave the Gold Standard in 1931?"
date: 2030-06-18 15:00:00 +0200
last_modified_at: 2030-06-18
permalink: /articles/britain-leaves-gold-standard-1931
excerpt: "On 21 September 1931 Britain stopped selling gold at a fixed price. The pound fell 27.9% against the dollar between 1930 and 1932, prices kept falling, and output passed its level of 1929 in 1934."
description: "Why Britain left the gold standard in 1931, with data: a pound 27.9% lower against the dollar, Bank Rate at 2% within a year and output above 1929 by 1934."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Defending the pound needed higher interest rates with one worker in seven unemployed. Britain gave up the gold parity instead, and the countries that held on longest recovered last."
key_points:
  - "Gold payments were suspended on 21 September 1931, after the loss of more than £200 million of gold and foreign currency in two months. The pound averaged $3.50 in 1932, 27.9% below the $4.86 of 1930."
  - "Bank Rate minus inflation was 8.3% in 1931 with unemployment at 14.9%. Off gold, Bank Rate was cut to 2% by 30 June 1932, and consumer prices fell another 4.6% between 1931 and 1933."
  - "British real GDP passed its level of 1929 in 1934. France stayed on gold until 1936 and was 16.4% below its own in 1938. Britain also put a tariff on imports in 1932, and yearly data cannot separate the two."
cover:
  image: /assets/images/articles/britain-leaves-gold-standard-1931/cover.jpg
  alt: "Black-and-white photograph of three men in dark suits and hats walking along a Paris pavement in 1930, with the bearded Montagu Norman, Governor of the Bank of England, in the middle carrying a coat over his arm."
  credit: "Montagu Norman (centre), Governor of the Bank of England, in Paris for a meeting of bankers on the Young Plan loan, 26 May 1930, Agence Meurisse, Bibliothèque nationale de France, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:H%C3%B4tel_Georges_V_-_r%C3%A9union_des_banquiers,_%C3%A9mission_des_actions_du_plan_Young_-_M._Montagu_Norman_-_btv1b90483940.jpg"
  position: "50% 35%"
  creator: "Agence de presse Meurisse"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Monday 21 September 1931 the Bank of England stopped selling gold at a fixed price, six years after the pound had been put back on gold at $4.86. In 1930 the pound averaged $4.86. In 1932, its first full year off gold, it averaged $3.50, which is 27.9% less.

Why did Britain leave? Staying would have taken higher interest rates in a country where 14.9% of the workforce was out of work, and more than £200 million of gold and foreign currency had left London in two months. What came after matters for anyone who watches a fixed exchange rate. Prices did not rise, interest rates fell, and output passed its level of 1929 in 1934, while France, which stayed on gold until 1936, was 16.4% below its own in 1938. A fixed rate ties a country's interest rate to what the holders of its currency ask for, and leaving gives that rate back. I follow the episode from 1925 to 1938 with the Bank of England's millennium dataset and the yearly series of the Global Macro Database.

## The Pound Fell 27.9% Against the Dollar

Under the gold standard the Bank of England sold gold at a fixed price in pounds and the United States did the same in dollars, which held the rate between the two currencies at $4.86. From 21 September 1931 the Bank no longer did, and the market set the rate. Dollars per pound from 1925 to 1938, with the pound in French francs in the second tab:

{% capture code_pound %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

millennium = economics.get_millennium_of_macroeconomic_data(series=["$/£ exchange rate", "Nominal ERI"])
millennium.index = millennium.index.astype(str)

# each currency per dollar, so francs per pound is the ratio of the two
rates = economics.get_exchange_rates(period="yearly")
rates.index = rates.index.astype(str)
francs = rates["France"] / rates["United Kingdom"]

pound = pd.DataFrame(
    {"Dollars": millennium["$/£ exchange rate"], "French francs": francs, "Basket": millennium["Nominal ERI"]}
).loc["1925":"1938"]

# the last full year on gold at 100
indexed = pound / pound.loc["1930"] * 100
change_1930_to_1932 = pound.loc["1932"] / pound.loc["1930"] - 1
```
{% endcapture %}
{% include ft-chart.html id="gs31-pound" src="/assets/data/article-charts.json" label="US dollars per pound, the pound in dollars and French francs and the pound against a basket of currencies, yearly from 1925 to 1938" code=code_pound mcp="In the Bank of England's millennium of macroeconomic data, what were the dollar exchange rate of the pound and the nominal effective exchange rate index in each year from 1925 to 1938, and by how much did both change between 1930 and 1932?" %}

**The pound averaged $4.86 in 1930 and $3.50 in 1932, a fall of 27.9%.** The average of 1931 sits in between at $4.53, because that year has almost nine months at the old rate and three months of a floating one.

After 1933 the dollar rate hides half of the story, because in that year the United States left gold as well. By 1934 the pound was back at $5.04, above the old rate, and the first tab alone would suggest the devaluation had been undone. The franc shows that it had not. France kept its gold parity until 1936, so the pound in francs is close to the pound in gold, and that was 28.1% below 1930 in 1932 and 40.0% below in 1935.

Other countries followed one after another, and the advantage over each of them lasted until it left too. Against the Bank of England's basket of trading partners the pound was 24.5% lower in 1932 than in 1930 and 12.8% lower in 1938.

## Borrowing Cost 8.3% After Inflation With 14.9% Out of Work

A gold parity is defended with a high interest rate, which pays foreigners to keep their money in London. In the summer of 1931 banks failed in Austria and Germany, foreign deposits there were frozen, and holders of pounds started to ask for gold. The Bank raised Bank Rate, the rate at which it lent to the London money market, from 2.5% to 3.5% on 23 July and to 4.5% on 30 July. It went no further until the day gold was given up. What that rate meant at home while prices were falling, with the current account in the second tab:

{% capture code_strain %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

strain = millennium[
    [
        "Bank Rate (%, calendar year average)",
        "Consumer price inflation",
        "Unemployment rate",
        "Current account (as a % of nominal GDP)",
    ]
].astype(float)

# a simple real rate: Bank Rate minus the change in consumer prices of the same year
strain["Bank Rate minus inflation"] = strain["Bank Rate (%, calendar year average)"] - strain["Consumer price inflation"]
average_1925_to_1930 = strain.loc["1925":"1930", "Bank Rate minus inflation"].mean()
strain = strain.loc["1925":"1938"]

exports = millennium["Export volumes"].astype(float)
exports_1929_to_1931 = exports.loc["1931"] / exports.loc["1929"] - 1
```
{% endcapture %}
{% include ft-chart.html id="gs31-strain" src="/assets/data/article-charts.json" label="Bank Rate, Bank Rate minus inflation and the unemployment rate in the United Kingdom, 1925 to 1931, and the current account balance as a share of GDP, 1925 to 1938" code=code_strain mcp="In the Bank of England's millennium of macroeconomic data, what were the calendar year average of Bank Rate, consumer price inflation, the unemployment rate and the current account as a share of GDP in the United Kingdom in each year from 1925 to 1938, and what was Bank Rate minus inflation in 1931?" %}

**Bank Rate averaged 4.0% in 1931 while consumer prices fell 4.3%, so borrowing cost 8.3% after inflation in a year when 14.9% of the workforce had no job.** Between 1925 and 1930 the same measure had averaged 5.8%. A higher Bank Rate would have added to it one for one. My reading is that this is why the rate stopped at 4.5%. The data shows what a higher rate would have cost and cannot confirm the motive.

Money was leaving through trade as well. The current account went from a surplus of 2.0% of GDP in 1929 to a deficit of 2.5% in 1931, the largest of the years 1925 to 1938, after export volumes had fallen 30.7% in two years.

So the Bank borrowed. It raised £50 million from the American and French central banks at the start of August, and the government raised another £80 million in New York and Paris. On 21 September the Chancellor of the Exchequer, Philip Snowden, [told the House of Commons](https://api.parliament.uk/historic-hansard/commons/1931/sep/21/gold-standard-amendment-bill){:target="_blank"} that both were used up: "Altogether, during the last two months, we have lost in gold and foreign exchanges a sum of more than £200,000,000." Parliament passed the Gold Standard (Amendment) Act the same day. Reserves that run out faster than credit can be raised came back in later episodes, for example when [Mexico spent its reserves on the peso in 1994](/articles/tequila-crisis-1994).

## Consumer Prices Fell Another 4.6% After the Devaluation

A currency that loses more than a quarter of its value makes imports dearer, and Britain bought much of its food and raw materials abroad. Consumer, import and wholesale prices with 1930 at 100, and the yearly change in consumer prices in the second tab:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

millennium = economics.get_millennium_of_macroeconomic_data(
    series=["Consumer price index", "Import prices", "Wholesale/producer price index", "Consumer price inflation"]
)
millennium.index = millennium.index.astype(str)
millennium = millennium.astype(float).loc["1925":"1938"]

inflation = millennium["Consumer price inflation"]

# price levels with the last full year on gold at 100
prices = millennium[["Consumer price index", "Import prices", "Wholesale/producer price index"]]
prices = prices / prices.loc["1930"] * 100
change_1931_to_1933 = prices.loc["1933"] / prices.loc["1931"] - 1
```
{% endcapture %}
{% include ft-chart.html id="gs31-prices" src="/assets/data/article-charts.json" label="Consumer prices, import prices and wholesale prices in the United Kingdom, 1925 to 1938, 1930 = 100, and the yearly change in consumer prices" code=code_prices mcp="In the Bank of England's millennium of macroeconomic data, what were the consumer price index, import prices and the wholesale price index of the United Kingdom in each year from 1925 to 1938 with 1930 set to 100, and by how much did each change between 1931 and 1933?" %}

**Consumer prices fell 4.6% between 1931 and 1933 and did not rise in 1934.** In 1938 they were 2.8% below their level of 1930.

Import prices explain most of it. In pounds they fell 10.7% between 1931 and 1933, in spite of the lower exchange rate. World prices of food and raw materials were falling faster than the pound, and suppliers such as the Scandinavian countries let their currencies fall with it, so their goods did not get dearer in pounds at all.

That is also the limit of the episode as a guide. It happened while prices abroad were falling and factories at home stood idle, and it says little about a currency that falls while prices abroad are rising.

## Bank Rate Stayed at 2% for Seven Years

With no parity to defend, the interest rate could be set for the economy at home. Bank Rate went to 6% on the day gold was given up and came down in six steps between 18 February and 30 June 1932, to 2%. It stayed there until 24 August 1939. Bank Rate, the consol yield and mortgage rates, with investment and money in the second tab:

{% capture code_money %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

millennium = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Bank Rate (%, calendar year average)",
        "Consols / long-term government bond yields",
        "Mortgage rates",
        "Real investment",
        "Broad Money",
    ]
)
millennium.index = millennium.index.astype(str)
millennium = millennium.astype(float).loc["1925":"1938"]

rates = millennium[["Bank Rate (%, calendar year average)", "Consols / long-term government bond yields", "Mortgage rates"]]

# investment and money with the year gold was given up at 100
investment_and_money = millennium[["Real investment", "Broad Money"]]
investment_and_money = investment_and_money / investment_and_money.loc["1931"] * 100
investment_1932_to_1938 = millennium.loc["1938", "Real investment"] / millennium.loc["1932", "Real investment"] - 1
```
{% endcapture %}
{% include ft-chart.html id="gs31-money" src="/assets/data/article-charts.json" label="Bank Rate, the consol yield and mortgage rates in the United Kingdom, 1925 to 1938, and real investment and broad money, 1931 = 100" code=code_money mcp="In the Bank of England's millennium of macroeconomic data, what were the calendar year average of Bank Rate, the consol yield, mortgage rates, real investment and broad money in the United Kingdom in each year from 1925 to 1938, and by how much did real investment rise between 1932 and 1938?" %}

**The yield on consols, the government's long-term borrowing rate, fell from 4.4% in 1931 to 2.9% in 1935.** Mortgage rates followed more slowly, from 5.9% in 1931 to 4.8% in 1938. Real investment rose 49.5% between 1932 and 1938, and broad money was 34.4% higher in 1938 than in 1931.

The rate after inflation fell much further than Bank Rate did. It was 8.3% in 1931 and 2.0% in 1934. Of that fall of 6.3 percentage points, 2.0 came from the lower Bank Rate and 4.3 from prices that stopped falling. The devaluation ended the deflation without starting an inflation, and for borrowers that was worth twice as much as the rate cuts.

## Output Passed Its Level of 1929 in 1934

The countries that left gold early came out of the depression early. Real GDP is output at constant prices, here with 1929 at 100. The United Kingdom, the United States and France, with groups of countries by the year they left gold in the second tab:

{% capture code_output %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

left_in_1931 = ["United Kingdom", "Sweden", "Norway", "Denmark", "Finland"]
gold_bloc = ["France", "Netherlands", "Belgium", "Switzerland"]

gdp = economics.get_gross_domestic_product(inflation_adjusted=True)
gdp.index = gdp.index.astype(str)
gdp = gdp[["United States", *left_in_1931, *gold_bloc]].astype(float).loc["1925":"1938"]

# real GDP with the last year before the depression at 100
gdp = gdp / gdp.loc["1929"] * 100

# the plain average of each group
groups = pd.DataFrame(
    {
        "Left gold in 1931": gdp[left_in_1931].mean(axis=1),
        "United States (1933)": gdp["United States"],
        "On gold until 1935 or 1936": gdp[gold_bloc].mean(axis=1),
    }
)

unemployment = economics.get_unemployment_rate(countries=["United Kingdom", "United States"], period="yearly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1925":"1938"]
```
{% endcapture %}
{% include ft-chart.html id="gs31-output" src="/assets/data/article-charts.json" label="Real GDP of the United Kingdom, the United States and France, 1925 to 1938, 1929 = 100, the average of countries by the year they left gold, and unemployment rates" code=code_output mcp="What was the inflation-adjusted gross domestic product of the United Kingdom, the United States, France, Sweden, Norway, Denmark, Finland, the Netherlands, Belgium and Switzerland in each year from 1925 to 1938 with 1929 set to 100, and in which year did each pass its level of 1929 again?" %}

**British real GDP was 5.4% below 1929 in 1931, passed that level in 1934 and stood 17.3% above it in 1938.** Unemployment fell from 15.4% in 1932 to 7.7% in 1937.

The United States left gold in 1933, had its low in that year at 26.3% below 1929, and was back at the old level in 1936. France stayed until 1936 and was 16.4% below 1929 in 1938.

The pattern holds beyond these three. Sweden, Norway and Denmark left in the same month as Britain and Finland a month later, and in 1935 the average of the five stood 12.3% above 1929. The average of France, the Netherlands, Belgium and Switzerland was 10.4% below. Barry Eichengreen and Jeffrey Sachs found the same order for industrial production in European countries in their paper of 1985.

A note of caution is due here. Britain's depression was shallower to begin with, it had no banking collapse like the American one, and it put a general tariff on imports in 1932. The timing fits the exchange rate, and yearly data cannot separate it from the rest.

## Then and Now: The Lira Fell 27.0% and Inflation Stayed Below 5%

Italy went through the same sequence in 1992. The lira was tied to the D-mark in the European Exchange Rate Mechanism, the Banca d'Italia raised its policy rate to 15% on 4 September 1992 to hold it there, and on 17 September the lira left. The lira in D-marks from January 1992 to December 1996, with the policy rate and inflation in the second tab and the current account in the third:

{% capture code_lira %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1988-01-01", end_date="1997-12-31")

# the BIS gives each currency per dollar, and the lira and the D-mark before 1999 in euros
rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
lire_per_mark = (rates["Italy"] * 1936.27) / (rates["Germany"] * 1.95583)
lire_per_mark = lire_per_mark.dropna().loc["1992-01-02":"1996-12-31"]

# the value of the lira in D-marks, the last day before the first devaluation at 100
lira = lire_per_mark.loc["1992-09-11"] / lire_per_mark * 100

policy_rate = economics.get_central_bank_policy_rate(period="daily")
policy_rate.index = policy_rate.index.astype(str)
policy_rate = policy_rate["Italy"].ffill()
month_end_rate = policy_rate.groupby(policy_rate.index.str[:7]).last()

prices = economics.get_consumer_price_index(countries="Italy", period="monthly", oecd_source=True)
prices.index = prices.index.astype(str)
inflation = prices["Italy"].pct_change(12)

rate_and_inflation = pd.DataFrame({"Policy rate": month_end_rate, "Inflation": inflation}).loc["1991-01":"1996-12"]

current_account = economics.get_current_account_balance_to_gdp_ratio(countries="Italy")
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["1988":"1996"]
```
{% endcapture %}
{% include ft-chart.html id="gs31-lira" src="/assets/data/article-charts.json" label="The Italian lira in D-marks, daily from 2 January 1992 to 31 December 1996, the Italian policy rate and inflation, and the current account balance as a share of GDP" code=code_lira mcp="What were the daily US dollar exchange rates of Italy and Germany from 2 January 1992 to 31 December 1996 and the lira per D-mark rate that follows from them, what was the Italian central bank policy rate over the same period, and what was Italy's current account balance as a share of GDP in each year from 1988 to 1996?" %}

**At the end of 1994 the lira bought 27.0% fewer D-marks than on 11 September 1992, and inflation had not passed 4.9% in any month in between.** The policy rate came down from 15% to 7% by May 1994. The current account went from a deficit of 2.2% of GDP in 1992 to a surplus of 0.7% in 1993 and of 2.8% in 1996.

The years after were uneven. Output fell 0.9% in 1993, the lira stood 40.0% below its old level on 17 March 1995, and inflation reached 5.7% in August of that year before it came down. On 25 November 1996 Italy went back into the mechanism at 990 lire per D-mark, against 765 before it left.

For a currency held at a fixed rate, the series to watch are those of 1931. One is the policy rate after inflation next to unemployment, and the other is the reserves next to the credit lines. When the first shows that the rate cannot go much higher and the second is running down, the peg rests on borrowed money. What happens after it breaks depends on prices abroad and on spare capacity at home, and in 1931 and in 1992 both worked in favour of the country that devalued.

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1) for the dollar rate, the basket, Bank Rate, prices, unemployment, the current account, yields, investment and money of the United Kingdom, 1925 to 1938; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} for yearly exchange rates, real GDP and unemployment by country, 1925 to 1938, and for Italy's current account and real GDP, 1988 to 1996; the daily US dollar exchange rates and central bank policy rates of the [Bank for International Settlements](https://data.bis.org/){:target="_blank"} and the OECD's monthly consumer price index for Italy, 1991 to 1996. The dates of the Bank Rate changes are from the Bank of England's [Bank Rate history](https://www.bankofengland.co.uk/boeapps/database/Bank-Rate.asp){:target="_blank"}, and the credits and the loss of more than £200 million from the Commons debate of 21 September 1931.

**How the series is built:** every series before 1940 is yearly, and the exchange rates and Bank Rate are averages over the year. The Global Macro Database gives each currency per US dollar and puts the currencies that later joined the euro in euros at their fixed conversion rates, which leaves ratios between years unchanged. Real GDP before 1940 is a reconstruction by historians.

**What I did to it:** I divided francs per dollar by pounds per dollar to get the pound in francs, and set the exchange rates and prices to 100 in 1930, the last full year on gold, and real GDP to 100 in 1929. Bank Rate minus inflation is the average of Bank Rate over the year minus the change in consumer prices in that year. The group lines are plain averages of the countries' GDP indices: the United Kingdom, Sweden, Norway, Denmark and Finland for 1931, and France, the Netherlands, Belgium and Switzerland for the countries that stayed. For the lira I converted the Italian and German series back to lire and D-marks (1936.27 and 1.95583 per euro) and divided one by the other.

**Limits:** yearly averages cannot show the weeks around 21 September 1931, and the average of 1931 mixes the old rate with the floating one. The unweighted group averages give Finland the same weight as the United Kingdom. The real rate uses inflation over the same year, where a borrower cares about the next one. The comparison of countries shows the order of the recoveries. It cannot show what caused them, since tariffs, banking failures and budgets differed as well.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Barry Eichengreen and Jeffrey Sachs, "[Exchange Rates and Economic Recovery in the 1930s](https://doi.org/10.1017/S0022050700035178){:target="_blank"}" (The Journal of Economic History, 1985, vol. 45, no. 4), which compares European countries by when they devalued. House of Commons, "[Gold Standard (Amendment) Bill](https://api.parliament.uk/historic-hansard/commons/1931/sep/21/gold-standard-amendment-bill){:target="_blank"}" (Hansard, 21 September 1931), with the Chancellor's account of the two months before and the letters between the Bank and the government.

{% include ft-charts-script.html %}
