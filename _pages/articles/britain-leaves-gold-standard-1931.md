---
title: "Why Britain Left the Gold Standard in 1931"
seo_title: "Why Did Britain Leave the Gold Standard in 1931?"
date: 2032-08-10 15:00:00 +0200
last_modified_at: 2030-06-18
permalink: /articles/britain-leaves-gold-standard-1931
excerpt: "In September 1931, after a summer in which money poured out of London, Britain stopped selling gold for pounds, and it came out of the Depression years before the countries that held on."
description: "Why Britain left the gold standard in 1931, with data: a pound 27.9% lower against the dollar, Bank Rate at 2% within a year and output above 1929 by 1934."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the summer of 1931 money poured out of London, and the Bank of England had to decide how much it would put up with to keep the pound at its old price in gold."
cover:
  image: /assets/images/articles/britain-leaves-gold-standard-1931/cover.jpg
  alt: "Black-and-white photograph of three men in dark suits and hats walking along a Paris pavement in 1930, with the bearded Montagu Norman, Governor of the Bank of England, in the middle carrying a coat over his arm."
  credit: "Montagu Norman (centre), Governor of the Bank of England, in Paris for a meeting of bankers on the Young Plan loan, 26 May 1930, Agence Meurisse, Bibliothèque nationale de France, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:H%C3%B4tel_Georges_V_-_r%C3%A9union_des_banquiers,_%C3%A9mission_des_actions_du_plan_Young_-_M._Montagu_Norman_-_btv1b90483940.jpg"
  position: "50% 35%"
  creator: "Agence de presse Meurisse"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Monday 21 September 1931 the Bank of England stopped selling gold for pounds. Six years earlier Winston Churchill, then Chancellor of the Exchequer, had [put the pound back on gold](/articles/churchill-gold-standard-1925) at the price it had before the First World War, and for most of the century before that war the Bank's promise to pay gold for its notes had been the anchor of the City of London. By 1931 the world was two years into the Great Depression, banks were failing in Central Europe, and money was leaving London faster than the Bank could replace it.

Why did the country at the centre of the gold standard give it up, and what did that cost or gain it? Holding on would have meant dearer money in a country where work was already scarce, and the years after make one of the clearest tests of what a fixed exchange rate asks of a country. I follow the episode from 1925 to 1938 with the Bank of England's millennium dataset and the yearly series of the Global Macro Database.

## Money Left London in the Summer of 1931

Under the gold standard the Bank of England sold gold at a fixed price in pounds and the United States did the same in dollars, which held the pound at $4.86. Anyone who doubted the pound could swap it for gold, and the Bank's main tool to stop them was Bank Rate, the rate at which it lent to the London money market. A higher rate paid foreigners to keep their money in London.

In May 1931 the largest bank in Austria collapsed, and in July the crisis spread to Germany, where foreign money was frozen in place. With money stuck in Germany, the pressure moved straight to London. Abroad there was also open criticism of Britain's budget, its spending on the unemployed and its trade deficit.[^snowden] The Bank raised Bank Rate twice at the end of July and then went no further.[^bankrate] At home the economy was in no state for dearer money:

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

**Prices were falling, so even a modest Bank Rate cost borrowers more than 8% after inflation, in a year when one worker in seven had no job.**

Falling prices made the burden heavier than the rate suggests. A business that borrowed to pay wages or buy stock had to repay in pounds that bought more each year, while it sold its own goods for less. Every point added to Bank Rate would have come on top of that. My reading is that this is why the Bank stopped where it did. The data shows what a higher rate would have cost, and it cannot confirm the motive.

Trade made it worse. Britain's exports shrank badly as the slump spread around the world, and the country now paid more abroad than it earned, so money left through the ports as well as through the banks.

## The Bank Asked to Be Released From Gold

The Bank borrowed what it could. Early in August it raised credits from the American and French central banks, and the government borrowed more in New York and Paris. In the same month the Labour government split over the spending cuts that were meant to win back confidence, and a National Government took over under the same prime minister, Ramsay MacDonald. In mid-September there was unrest in the Navy over pay cuts. In the words of the Chancellor, Philip Snowden, the news "was recorded in scare headlines in every foreign newspaper".

On Saturday 19 September the Bank wrote to the prime minister and the Chancellor that it was "expedient in the national interest that they should be relieved of their obligation to sell gold". On the Monday Snowden told the House of Commons where the money had gone: "Altogether, during the last two months, we have lost in gold and foreign exchanges a sum of more than £200,000,000."[^snowden] Parliament passed the Gold Standard (Amendment) Act the same day, and from then on the market set the price of the pound. Reserves running out faster than new loans can be raised is a pattern that came back in later crises, for example when [Mexico spent its reserves on the peso in 1994](/articles/tequila-crisis-1994). The pound fell fast:

{% capture code_pound %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2025-12-31")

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

# where it stands: dollars per pound up to the latest complete year
since_1925 = 1 / rates["United Kingdom"].loc["1925":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="gs31-pound" src="/assets/data/article-charts.json" label="US dollars per pound, yearly from 1925 to 1938 and from 1925 to 2025, the pound in dollars and French francs and the pound against a basket of currencies" code=code_pound mcp="In the Bank of England's millennium of macroeconomic data, what were the dollar exchange rate of the pound and the nominal effective exchange rate index in each year from 1925 to 1938, by how much did both change between 1930 and 1932, and what was the yearly average US dollar exchange rate of the pound in each year from 1925 to 2025?" %}

**In its first full year off gold the pound bought more than a quarter fewer dollars than in its last full year on it.**

The dollar soon stops being a fair yardstick, because the United States left gold as well, in 1933, and a year later the pound was back at its old dollar rate. Against the French franc, which stayed tied to gold until 1936, the fall kept going until France gave up gold too. Against Britain's trading partners as a group the pound stayed below its old level for the rest of the decade, though the gap narrowed in the later years, as the last countries on gold let go.

The pound never went back to gold. It was devalued twice more under the fixed rates of the years after the Second World War, in 1949 and 1967, and has floated since the early 1970s. In 2025 it averaged about $1.32, a little more than a quarter of what it bought in 1930.

## The Feared Rise in Prices Never Came

A cheaper pound should make everything bought abroad dearer, and Britain bought much of its food and raw materials abroad. Yet prices went the other way:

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

**Consumer prices fell for two more years after the pound left gold, by about 5% in all.**

World prices of food and raw materials were falling faster than the pound, so even import prices measured in pounds came down. Next to that, suppliers such as the Scandinavian countries had let their currencies go at the same time, so their goods did not get dearer in pounds at all.

That is also the limit of this episode as a guide. It happened while prices abroad were falling and factories at home stood idle, and it says little about a currency that falls while prices abroad are rising.

## Cheap Money for the Rest of the Decade

With no gold price to defend, the Bank could set its rate for the economy at home. Bank Rate went to 6% on the day gold was given up, came down step by step in the first half of 1932, and stayed at 2% until August 1939, on the eve of the Second World War.[^bankrate] Borrowing became cheaper, for short and long loans alike, and investment followed:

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

**Investment rose by about half between 1932 and 1938.**

The larger change was in what borrowing really cost. Measured after inflation, Bank Rate fell by about six percentage points between 1931 and 1934, and two thirds of that came from prices that stopped falling, the rest from the cuts in Bank Rate. A firm or a family that borrowed in 1934 no longer had to repay in pounds that grew dearer every year, and the government paid less on its own borrowing as the yield on its bonds came down.

## The Countries That Left First Recovered First

Sweden, Norway and Denmark left gold in the same month as Britain and Finland a month later, while France, the Netherlands, Belgium and Switzerland held on into the middle of the decade. How quickly each came back depended a great deal on when it let go:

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

**Britain's output was back above its level of 1929 by 1934, while France, which held on to gold until 1936, was still below its own in 1938.**

The United States left in 1933, hit its low that same year and climbed from there. The pattern holds beyond these three: by the middle of the decade the countries that left in 1931 produced a good deal more than in 1929, and those that held on produced less. Barry Eichengreen and Jeffrey Sachs found the same order for industrial production across Europe in a paper of 1985.[^es] In Britain unemployment halved between 1932 and 1937.

A note of caution is due here. Britain's depression was shallower to begin with, it had no banking collapse like the American one, and it put a general tariff on imports in 1932. The timing fits the exchange rate, and yearly data cannot separate it from the rest.

## Then and Now: Italy Let the Lira Go in 1992

Sixty-one years later Italy faced the same choice. The lira was tied to the D-mark in Europe's Exchange Rate Mechanism, a system of fixed rates meant to lead to a single currency, and when money started to leave, the Banca d'Italia raised its rate to 15% early in September 1992. That defence lasted less than two weeks. The lira left the mechanism the day after Britain did on [Black Wednesday](/articles/black-wednesday-1992), and what followed looked a lot like 1931:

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

**Within two years the lira bought about a quarter fewer D-marks, and inflation stayed below 5%.**

As in 1931 the policy rate could come down once there was nothing left to defend, and by the spring of 1994 it had been more than halved. The current account, the balance of what a country earns abroad and what it pays there, went from years of deficit into surplus. The years after were uneven. Output shrank in 1993, the lira hit its low in the spring of 1995, and inflation rose above 5% for a while before it came down again. Late in 1996 Italy rejoined the mechanism at a far lower rate, on its way into the euro.

For a currency held at a fixed rate, the figures to watch are those of 1931. One is the policy rate after inflation next to unemployment, which shows how much more a country can bear. The other is the reserves next to the credit lines, which shows how long it can hold out. When the first leaves no room and the second is running down, the peg rests on borrowed money. What happens after it breaks depends on prices abroad and on spare capacity at home, and in 1931 and in 1992 both worked in favour of the country that let go.

[^snowden]: [Hansard, Philip Snowden on the Gold Standard (Amendment) Bill, 21 September 1931](https://api.parliament.uk/historic-hansard/commons/1931/sep/21/gold-standard-amendment-bill){:target="_blank"}
[^bankrate]: [Bank of England, Bank Rate history](https://www.bankofengland.co.uk/boeapps/database/Bank-Rate.asp){:target="_blank"}
[^es]: [Barry Eichengreen and Jeffrey Sachs, "Exchange Rates and Economic Recovery in the 1930s", The Journal of Economic History, 1985](https://doi.org/10.1017/S0022050700035178){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1) for the dollar rate, the basket, Bank Rate, prices, unemployment, the current account, yields, investment and money of the United Kingdom, 1925 to 1938; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} for yearly exchange rates, real GDP and unemployment by country, 1925 to 1938, the pound in dollars from 1925 to 2025, and for Italy's current account and real GDP, 1988 to 1996; the daily US dollar exchange rates and central bank policy rates of the [Bank for International Settlements](https://data.bis.org/){:target="_blank"} and the OECD's monthly consumer price index for Italy, 1991 to 1996. The dates of the Bank Rate changes are from the Bank of England's [Bank Rate history](https://www.bankofengland.co.uk/boeapps/database/Bank-Rate.asp){:target="_blank"}, and the credits and the loss of more than £200 million from the Commons debate of 21 September 1931.

**How the series is built:** every series before 1940 is yearly, and the exchange rates and Bank Rate are averages over the year. The Global Macro Database gives each currency per US dollar and puts the currencies that later joined the euro in euros at their fixed conversion rates, which leaves ratios between years unchanged. Real GDP before 1940 is a reconstruction by historians.

**What I did to it:** I divided francs per dollar by pounds per dollar to get the pound in francs, took one over pounds per dollar for the pound in dollars from 1925 to 2025, and set the exchange rates and prices to 100 in 1930, the last full year on gold, and real GDP to 100 in 1929. Bank Rate minus inflation is the average of Bank Rate over the year minus the change in consumer prices in that year. The group lines are plain averages of the countries' GDP indices: the United Kingdom, Sweden, Norway, Denmark and Finland for 1931, and France, the Netherlands, Belgium and Switzerland for the countries that stayed. For the lira I converted the Italian and German series back to lire and D-marks (1936.27 and 1.95583 per euro) and divided one by the other.

**Limits:** yearly averages cannot show the weeks around 21 September 1931, and the average of 1931 mixes the old rate with the floating one. The unweighted group averages give Finland the same weight as the United Kingdom. The real rate uses inflation over the same year, where a borrower cares about the next one. The comparison of countries shows the order of the recoveries. It cannot show what caused them, since tariffs, banking failures and budgets differed as well.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Barry Eichengreen and Jeffrey Sachs, "[Exchange Rates and Economic Recovery in the 1930s](https://doi.org/10.1017/S0022050700035178){:target="_blank"}" (The Journal of Economic History, 1985, vol. 45, no. 4), which compares European countries by when they devalued. House of Commons, "[Gold Standard (Amendment) Bill](https://api.parliament.uk/historic-hansard/commons/1931/sep/21/gold-standard-amendment-bill){:target="_blank"}" (Hansard, 21 September 1931), with the Chancellor's account of the two months before and the letters between the Bank and the government.

{% include ft-charts-script.html %}
