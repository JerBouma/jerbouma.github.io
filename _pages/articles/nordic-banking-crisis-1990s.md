---
title: "The Swedish Banking Crisis: Why Rates Hit 500% in 1992"
seo_title: "Swedish Banking Crisis of the 1990s: The Nordic Bank Bust"
date: 2030-10-08 15:00:00 +0200
last_modified_at: 2029-03-27
permalink: /articles/nordic-banking-crisis-1990s
excerpt: "In the early 1990s Sweden, Finland and Norway all ended up owning their own banks, and in the autumn of 1992 Sweden charged its banks 500% a year to hold on to the krona."
description: "The Swedish banking crisis of the 1990s in data: credit at 156% of GDP, a 500% interest rate in September 1992 and house prices down 47% in Finland."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the 1980s Sweden, Finland and Norway let their banks lend as they liked while keeping their currencies fixed. Few people saw where that would lead."
cover:
  image: /assets/images/articles/nordic-banking-crisis-1990s/cover.jpg
  alt: "The dark granite head office of Sveriges Riksbank in Stockholm, a block of eight floors with rows of square windows set deep in rough stone, seen from the street corner."
  credit: "Head office of Sveriges Riksbank at Brunkebergstorg, Stockholm, photo by Carl von Blixen, 11 August 2007, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Sveriges_Riksbanks_huvudkontor_vid_Brunkebergstorg.jpg"
  position: "50% 40%"
  creator: "Carl von Blixen"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In September 1992 the currency system of Western Europe was coming apart. Finland had just stopped holding its markka at a fixed value. The British pound was days away from being forced out of the European exchange rate mechanism, the arrangement that kept currencies close to one another, and investors were selling Swedish kronor as fast as they could. Sweden had promised to keep the krona fixed, and its central bank, the Riksbank, meant to keep that promise. In the middle of the month it set the rate at which it lent to Swedish banks overnight at 500% a year.

Why would a central bank charge its own banks that much, at a moment when those same banks were losing money on property and needed the state to stand behind them? The answer starts seven years earlier, and not only in Sweden. Finland and Norway went through the same sequence in the same years: banks set free to lend, a boom in property, banks that failed and a currency that could not be held. I follow the three countries from 1980 to 1999 with the Bank for International Settlements' data on credit, interest rates and exchange rates, the OECD's house prices and unemployment rates, and the Global Macro Database.

## The Banks Were Let Off the Leash

For decades the authorities in all three countries had decided how much banks could lend, or at what rate. In the middle of the 1980s that changed within two years. Norway lifted its limits on bank lending in 1984, Sweden removed its ceiling in November 1985, and Finnish banks were free to set the rate on new loans from 1986.[^norges][^finland] Banks now competed for customers, and households and companies were glad to borrow:

{% capture code_credit %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2016-12-31")

# all loans and debt securities of households and non-financial companies, as a share of GDP
credit = economics.get_credit_to_gdp_ratio()
credit.index = credit.index.astype(str)
credit = credit[["Sweden", "Finland", "Norway"]].loc["1980Q1":"1999Q4"]

# the highest ratio of each country and the quarter it was reached
highest = credit.max()
quarter_of_highest = credit.idxmax()

# the year in which the Global Macro Database dates the start of each banking crisis
crisis = economics.get_banking_crisis()
crisis.index = crisis.index.astype(str)
crisis = crisis[["Sweden", "Finland", "Norway"]].loc["1980":"2000"]
crisis_years = {country: crisis[country][crisis[country] == 1].index.tolist() for country in crisis}
```
{% endcapture %}
{% include ft-chart.html id="nbc-credit" src="/assets/data/article-charts.json" label="Total credit to households and non-financial companies as a share of GDP in Sweden, Finland and Norway from 1980 to 1999" code=code_credit mcp="What was the total credit to the private non-financial sector as a share of GDP in Sweden, Finland and Norway in each quarter from 1980 to 1999, according to the BIS, and in which year does the Global Macro Database date the start of a banking crisis in each of them?" %}

**In five years Swedish borrowing went from about the size of the economy to more than one and a half times it.** Norway had started a year earlier and its debts rose just as fast.

Much of the money went into property. Rising prices made the property behind each loan look safer, and that made banks willing to lend more against it.

## House Prices Turned and the Banks Followed

The banks lost most on offices and shops, and house prices fell too. They turned first in Norway, then in Finland and last in Sweden:

{% capture code_houses %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2016-12-31")

countries = ["Sweden", "Finland", "Norway"]

# house prices after inflation and in money of the day, 1985 = 100
real = economics.get_house_prices(inflation_adjusted=True)
real.index = real.index.astype(str)
real = real[countries].loc["1980Q1":"2016Q4"]
real = real / real.loc["1985Q1":"1985Q4"].mean() * 100

nominal = economics.get_house_prices()
nominal.index = nominal.index.astype(str)
nominal = nominal[countries].loc["1980Q1":"1999Q4"]
nominal = nominal / nominal.loc["1985Q1":"1985Q4"].mean() * 100

# the highest price between 1986 and 1992, the lowest after it and the first quarter back at the high
for country in countries:
    peak = real[country].loc["1986Q1":"1992Q4"].idxmax()
    trough = real[country].loc[peak:"1999Q4"].idxmin()
    fall = real[country][trough] / real[country][peak] - 1
    after = real[country].loc[trough:]
    back_at_peak = after[after >= real[country][peak]].index[0]
    print(country, peak, trough, round(fall, 3), back_at_peak)

real = real.loc[:"1999Q4"]
```
{% endcapture %}
{% include ft-chart.html id="nbc-houses" src="/assets/data/article-charts.json" label="House prices after inflation and in money of the day in Sweden, Finland and Norway from 1980 to 1999, with 1985 as 100" code=code_houses mcp="How did the real house price index and the nominal house price index of Sweden, Finland and Norway develop in each quarter from 1980 to 1999 in the OECD data, and when did each real index peak and bottom between 1986 and 1999?" %}

**After inflation, Finnish house prices roughly halved in four years.** For a bank the fall in money of the day is the one that counts, because a loan is not adjusted for inflation. A family that bought at the Finnish peak with a loan of 80% of the price owned a house worth less than its debt four years later, and prices after inflation did not reach their old high again until 2010.

The banks failed one after another. In Norway the trouble started with a regional bank in the autumn of 1988, and by the end of 1991 a state fund set up for the purpose owned the second and third largest commercial banks, Christiania Bank and Fokus Bank. Den norske Bank, the largest, followed a year later.[^norges] In Finland the central bank took over Skopbank in September 1991. In Sweden Nordbanken, already largely owned by the state, reported heavy loan losses that autumn, and Gota Bank was insolvent a year later.[^englund]

## Sweden Defended the Krona at Any Price

All three currencies were tied to the ecu, the basket of European currencies that came before the euro. A fixed rate only holds as long as investors believe it will, and in 1992 they had reasons to doubt it. Unemployment was rising, the banks needed money from the state, and interest rates in Germany were high after reunification, which pulled money towards the D-mark, the German mark. Keeping the krona fixed meant offering higher interest rates than Germany, and in the autumn far higher ones:

{% capture code_rate %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2016-12-31")

# the marginal rate of Sveriges Riksbank on each day
policy = economics.get_central_bank_policy_rate(period="daily")
policy.index = policy.index.astype(str)
marginal_rate = policy["Sweden"].dropna().loc["1992-07-01":"1992-12-31"]

# the days on which the rate changed
steps = marginal_rate[marginal_rate.diff() != 0]

# three-month money market rates, monthly averages
short_rates = economics.get_short_term_interest_rate()
short_rates.index = short_rates.index.astype(str)
short_rates = short_rates[["Sweden", "Finland", "Norway"]].loc["1990-01":"1994-12"]
```
{% endcapture %}
{% include ft-chart.html id="nbc-rate" src="/assets/data/article-charts.json" label="Marginal rate of Sveriges Riksbank on each day from July to December 1992, and the three-month money market rates of Sweden, Finland and Norway from 1990 to 1994" code=code_rate mcp="What was the central bank policy rate of Sweden on each day from 1 July 1992 to 31 December 1992 according to the BIS, and on which days did it change?" %}

Finland gave up first and early in September let the markka float, which means the market now set its price. The selling moved to the krona the same day, and the Riksbank pushed its marginal rate, the rate at which banks borrow from it for one night, from 16% to 75% in two steps. The pressure eased for a few days and the rate came down to 20%. A week after the jump to 75%, on the day Britain left the exchange rate mechanism, the selling was back. The Riksbank raised the rate to 75% again in the morning, said that afternoon that this "was inadequate to halt the outflow of currency" and went to 500%.[^riksbank]

**The rate was meant to frighten off the speculators, and it hit the banks the government was trying to save.** Someone who borrowed kronor for a few days to sell them, expecting a devaluation of a tenth, could still come out ahead even at 500% a year. So the rate only worked for as long as it convinced people that the devaluation wasn't coming, and for a few weeks it did. After an emergency package from the government the rate came down step by step through October, while banks and property companies that funded themselves for short periods paid the price in the meantime. A week after the 500%, the government promised that the state would stand behind the depositors and other creditors of every Swedish bank.[^jonung] A central bank defending its currency with high rates while its banks are failing is working against itself, and [Mexico found the same in its peso crisis of 1994](/articles/tequila-crisis-1994), although there the defence ended because the central bank ran out of dollars.

## In November the Krona Let Go

The second wave of selling came in November, and this time the Riksbank did not fight it. On 19 November 1992 it let the krona float.[^riksbank] Within three weeks Norway gave up as well:

{% capture code_fx %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2025-12-31")

# each currency against the US dollar on each day
rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
rates = rates[["Sweden", "Finland", "Norway", "Germany"]].dropna(how="all")

# the BIS shows the D-mark and the markka in euros, at the fixed rates of 1999
dmark = rates["Germany"] * 1.95583
markka = rates["Finland"] * 5.94573

# the price of one D-mark in each currency, 1991 to 1995
per_dmark = pd.DataFrame(
    {
        "Swedish krona": rates["Sweden"] / dmark,
        "Finnish markka": markka / dmark,
        "Norwegian krone": rates["Norway"] / dmark,
    }
).dropna().loc["1991-01-02":"1995-12-29"]

indexed = per_dmark / per_dmark.iloc[0] * 100

# the change on the first day after each devaluation or float
one_day = per_dmark.pct_change().loc[["1991-11-15", "1992-09-08", "1992-11-20", "1992-12-10"]]

# kronor per D-mark at each month-end up to December 2025 (since 1999 a D-mark is 1/1.95583 of a euro)
krona = (rates["Sweden"] / dmark).dropna().loc["1991-01-02":"2025-12-31"]
krona.index = pd.to_datetime(krona.index)
krona_monthly = krona.resample("ME").last()
change_since_peg = krona.loc["2025-12-31"] / krona.loc["1992-11-19"] - 1
```
{% endcapture %}
{% include ft-chart.html id="nbc-fx" src="/assets/data/article-charts.json" label="Price of one D-mark in Swedish kronor, Finnish markka and Norwegian kroner on each day from January 1991 to December 1995, and in kronor at each month-end up to December 2025" code=code_fx mcp="What was the exchange rate of the Swedish krona, the Finnish markka, the Norwegian krone and the German mark (in euros from 1999) against the US dollar on each day from 2 January 1991 to 31 December 2025, according to the BIS?" %}

**Overnight a D-mark cost an eighth more in kronor, and the krona kept falling for more than two years.** Finland had already been through it twice, with a devaluation in November 1991 and the float that set off the September attack. Finnish companies that had borrowed in D-marks or dollars saw their debts grow every time the markka fell, without taking out a single new loan. Norway's krone lost the least of the three.

The floats ended the conflict between defending the currency and keeping the banks alive. With no exchange rate left to defend, the Riksbank could cut its rate, and by early 1993 the three-month market rate was below 10%. A cheaper krona also made Swedish exports easier to sell. How much of the recovery came from that is my reading: the data shows that rates fell after the floats and that output turned up in 1994, but it can't separate the currency from the recovery in the rest of Europe.

The krona never went back to its old price. The D-mark became part of the euro in 1999 at a fixed rate, so the comparison can carry on through the euro. The krona's strongest moment since the float came in the spring of 2000. In December 2025 a D-mark's worth of euros cost about 5.5 kronor, almost half as much again as on the last day of the peg.

## The Recession Cost More Than the Banks

For most people the crisis meant lost jobs. Finland was hit twice: about a fifth of its exports had gone to the Soviet Union, and that trade collapsed in 1991, just as the banks ran into trouble. Unemployment rose fastest there:

{% capture code_cost %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2016-12-31")

countries = ["Sweden", "Finland", "Norway"]

# the unemployment rate in each month
unemployment = economics.get_unemployment_rate(period="monthly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment[countries].loc["1988-01":"1999-12"]

# output at constant prices, 1990 = 100
gdp = economics.get_gross_domestic_product(inflation_adjusted=True)
gdp.index = gdp.index.astype(str)
gdp = gdp[countries].loc["1985":"2000"]
gdp = gdp / gdp.loc["1990"] * 100

# government debt as a share of GDP
debt = economics.get_government_debt_to_gdp_ratio()
debt.index = debt.index.astype(str)
debt = debt[["Sweden", "Finland"]].loc["1985":"2000"]
```
{% endcapture %}
{% include ft-chart.html id="nbc-cost" src="/assets/data/article-charts.json" label="Unemployment rate and real GDP in Sweden, Finland and Norway, and government debt of Sweden and Finland as a share of GDP, from 1985 to 2000" code=code_cost mcp="What was the monthly unemployment rate of Sweden, Finland and Norway from January 1988 to December 1999 in the OECD data, and what was the government debt to GDP ratio of Sweden and Finland in each year from 1985 to 2000?" %}

**By the end of 1993 more than one Finnish worker in six was out of work.** With the Soviet trade gone, the banks explain only part of that rise. Sweden came out somewhat better, with output back above its 1990 level in 1995, a year before Finland. Norway, where house prices had turned first, had the mildest time of the three, and its output kept growing while Swedish and Finnish output shrank.

What the governments did for the banks was much the same in each country. The shareholders of the failed banks lost their shares and the state became the owner. Sweden and Finland also guaranteed all creditors of their banks, which Norway did not, and they moved the bad loans into separate companies that could take years to sell the property behind them: Securum and Retriva in Sweden, Arsenal in Finland.[^jonung] Selling the shares and the property later brought part of the money back in Finland and almost all of it in Sweden.[^norges]

Government debt shows where the rest of the cost went. In Finland it roughly quadrupled as a share of the economy between 1990 and 1994, and the bank rescues account for only about a fifth of that rise. The rest came from the recession, through lower tax income and higher spending on benefits.

## Then and Now: Spain Had No Currency to Let Go

Spain's house prices peaked in 2007, fifteen years after the Nordic floats, after a boom with the same ingredients. Credit grew even faster than it had in the Nordic countries, and house prices after inflation more than doubled before they turned:

{% capture code_spain %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2016-12-31")

# house prices after inflation, 2000 = 100
house_prices = economics.get_house_prices(inflation_adjusted=True)
house_prices.index = house_prices.index.astype(str)
house_prices = house_prices["Spain"].loc["2000Q1":"2016Q4"]
house_prices = house_prices / house_prices.loc["2000Q1":"2000Q4"].mean() * 100

peak = house_prices.idxmax()
trough = house_prices.loc[peak:].idxmin()
fall = house_prices[trough] / house_prices[peak] - 1

# credit to households and non-financial companies as a share of GDP
credit = economics.get_credit_to_gdp_ratio()
credit.index = credit.index.astype(str)
credit = credit["Spain"].loc["2000Q1":"2016Q4"]

# the unemployment rate in each month
unemployment = economics.get_unemployment_rate(period="monthly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment["Spain"].loc["2000-01":"2016-12"]

# government debt as a share of GDP
debt = economics.get_government_debt_to_gdp_ratio()
debt.index = debt.index.astype(str)
debt = debt["Spain"].loc["2000":"2016"]
```
{% endcapture %}
{% include ft-chart.html id="nbc-spain" src="/assets/data/article-charts.json" label="Real house prices, credit to households and companies as a share of GDP, unemployment rate and government debt of Spain from 2000 to 2016" code=code_spain mcp="How did the real house price index of Spain develop in each quarter from 2000 to 2016 in the OECD data, and what was the total credit to the private non-financial sector of Spain as a share of GDP over the same period according to the BIS?" %}

**Spanish prices then fell by about two fifths after inflation, much like Norway's and Finland's in the 1990s.** The rescue of the banks followed the Nordic pattern. The state took a large stake in Bankia in 2012, the other euro countries lent Spain money for its banks that summer, and in November Sareb took over the bad loans and repossessed property, a company the European Stability Mechanism itself calls a 'bad bank'.[^spain][^esm]

What Spain could not copy was the float. It used the euro, so the adjustment had to come through wages and jobs instead, and at the worst more than a quarter of the Spanish workforce was unemployed. I would not put the whole difference with Finland down to the currency, because Spanish unemployment was high before the boom as well, but the series show no quick recovery like the one that followed the floats of 1992.

For anyone who wants to see the next one coming, I would watch credit against GDP, house prices after inflation and how the country's exchange rate is set. Finland shows that the credit ratio alone isn't enough, because its credit rose least before the peak and its house prices rose most. In these four cases the countries that could let their currency go did so within two years of having to rescue a large bank, and the one that could not was still far from full employment nine years after its house prices peaked.

[^norges]: [Thorvald Grung Moe, Jon A. Solheim and Bent Vale (eds.), The Norwegian Banking Crisis, Norges Bank Occasional Papers No. 33, 2004](https://www.norges-bank.no/contentassets/ed5dd397dce345338046a22c7e07f959/hele_heftet.pdf){:target="_blank"}
[^finland]: [Bank of Finland, Research Discussion Paper 7/1994, on the deregulation of Finnish bank lending](https://www.econstor.eu/bitstream/10419/211695/1/bof-rdp1994-007.pdf){:target="_blank"}
[^englund]: [Peter Englund, conference paper on the Swedish banking crisis, Stockholm, June 2015](https://www.bundesbank.de/resource/blob/759002/03689367c8ffa00eee42b65c0d266a13/472B63F073F071307366337C94F8C870/2015-06-23-stockholm-01-paper-englund-data.pdf){:target="_blank"}
[^riksbank]: [Sveriges Riksbank, From crisis to targeting inflation](https://www.riksbank.se/globalassets/media/riksbanken-350-ar/tidslinjen/fran-kris-till-norm/397-461-from-crisis-to-targeting-inflation_eng.pdf){:target="_blank"}
[^jonung]: [Lars Jonung, The Swedish model for resolving the banking crisis of 1991-93, European Economy Economic Papers 360, 2009](https://ec.europa.eu/economy_finance/publications/pages/publication14098_en.pdf){:target="_blank"}
[^spain]: [European Commission, evaluation of the financial assistance programme for Spain](https://ec.europa.eu/dgs/economy_finance/evaluation/pdf/spain_final_report_en.pdf){:target="_blank"}
[^esm]: [European Stability Mechanism, Spain's banks and the ESM's first programme](https://www.esm.europa.eu/publications/safeguarding-euro/spain-banks-esm-first-programme){:target="_blank"}

### Data and method

**Source:** the Bank for International Settlements' total credit to the private non-financial sector, its daily central bank policy rates and its daily exchange rates against the US dollar, 1980 to 2016 and up to 31 December 2025 for the krona; the OECD's analytical house price indicators, its three-month interbank rates and its monthly unemployment rates, 1980 to 2016; and the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025) for real GDP, government debt and the first year of each banking crisis.

**How the series is built:** the BIS credit series counts loans and debt securities owed by households and non-financial companies to any lender, at home or abroad, against GDP. The OECD's real house price index is the nominal index divided by the price index of consumer spending. The BIS policy rate for Sweden in 1992 is the Riksbank's marginal rate. The Global Macro Database marks the first year of a systemic banking crisis with a 1, following the chronologies of Reinhart and Rogoff and of Laeven and Valencia.

**What I did to it:** I rebased house prices to the average of the four quarters of 1985 and real GDP to 1990. For the price of a D-mark I divided each currency's dollar rate by the D-mark's dollar rate on the same day. The BIS shows the D-mark and the markka before 1999 in euros, so I first multiplied them by the fixed conversion rates of 1.95583 D-mark and 5.94573 markka per euro. Falls in house prices run from the highest quarter between 1986 and 1992 to the lowest quarter after it. The long tab of the krona takes the last day of each month.

**Limits:** house prices stand in for commercial property, where the banks lost most and prices fell further. The BIS series shows each step of the Riksbank's rate a day after it was announced, so the 500% of 16 September 1992 appears on 17 and 18 September. The 24% of 8 September and the 75% of the morning of 16 September were each replaced within a day, and the series doesn't show them. Chronologies date banking crises differently: the database starts Finland's in 1990, a year before the takeover of Skopbank, and Norway's in 1987, four years before the state's bank fund. Unemployment rates are the OECD's monthly series, which differ a little from yearly national figures. The dates of the bank rescues, the fiscal costs and the deregulation steps come from the papers listed under Sources and not from the series.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Thorvald Grung Moe, Jon A. Solheim and Bent Vale (editors), "[The Norwegian Banking Crisis](https://www.norges-bank.no/contentassets/ed5dd397dce345338046a22c7e07f959/hele_heftet.pdf){:target="_blank"}" (Norges Bank Occasional Papers No. 33, 2004), with Knut Sandal's chapter on how the three countries resolved their banks and what it cost. Lars Jonung, "[The Swedish model for resolving the banking crisis of 1991-93. Seven reasons why it was successful](https://ec.europa.eu/economy_finance/publications/pages/publication14098_en.pdf){:target="_blank"}" (European Economy Economic Papers 360, 2009), on the guarantee, the Bank Support Authority and the bad banks. Seppo Honkapohja, "[The 1990's financial crises in Nordic countries](https://www.econstor.eu/bitstream/10419/212126/1/bof-rdp2009-005.pdf){:target="_blank"}" (Bank of Finland Research Discussion Papers 5/2009), which compares the three crises and their recoveries.

{% include ft-charts-script.html %}
