---
title: "The Swedish Banking Crisis: Why Rates Hit 500% in 1992"
seo_title: "Swedish Banking Crisis of the 1990s: The Nordic Bank Bust"
date: 2028-02-08 15:00:00 +0100
last_modified_at: 2026-12-10
permalink: /articles/nordic-banking-crisis-1990s
excerpt: "On 17 and 18 September 1992 Swedish banks paid 500% a year to borrow overnight from the Riksbank. Two months later the krona floated and lost 11.8% against the D-mark in a day. Finland and Norway went through the same sequence."
description: "The Swedish banking crisis of the 1990s in data: credit at 156% of GDP, a 500% interest rate in September 1992 and house prices down 47% in Finland."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Sweden, Finland and Norway freed their banks to lend in the 1980s while their currencies stayed fixed. Within eight years all three states owned banks, and all three currencies floated."
key_points:
  - "Credit to households and companies rose to 156% of GDP in Sweden at the end of 1990 from 107% at the end of 1985, and house prices after inflation then fell 31% in Sweden, 40% in Norway and 47% in Finland."
  - "The Riksbank's marginal rate was 500% on 17 and 18 September 1992. The krona floated on 19 November and a D-mark cost 11.8% more kronor the next day."
  - "Finnish unemployment went to 17.6% in December 1993 from 2.9% in July 1989, and Finnish house prices after inflation were not back at their high of 1989 until 2010."
cover:
  image: /assets/images/articles/nordic-banking-crisis-1990s/cover.jpg
  alt: "The dark granite head office of Sveriges Riksbank in Stockholm, a block of eight floors with rows of square windows set deep in rough stone, seen from the street corner."
  credit: "Head office of Sveriges Riksbank at Brunkebergstorg, Stockholm, photo by Carl von Blixen, 11 August 2007, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Sveriges_Riksbanks_huvudkontor_vid_Brunkebergstorg.jpg"
  position: "50% 40%"
  creator: "Carl von Blixen"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 17 and 18 September 1992 Swedish banks paid 500% a year to borrow overnight from the Riksbank, the Swedish central bank. Three weeks earlier the same rate had been 16%.

Why would a central bank charge its own banks 500%? Sweden had promised a fixed exchange rate, investors were selling kronor, and a very high rate for one night makes it expensive to bet against a currency. But Swedish banks were at that moment losing their capital on property loans, and a week later the government had to guarantee them. The defence failed on 19 November 1992, and a D-mark cost 11.8% more kronor the next day. Finland and Norway went through the same sequence in the same years: credit set free, a property boom, failing banks, and a currency that could not be held. A country with a fixed exchange rate has one interest rate, and it can't use it for the currency and for the banks at once. I follow the three countries from 1980 to 1999 with the credit, policy rate and exchange rate series of the Bank for International Settlements, the OECD's house prices and unemployment rates, and the Global Macro Database.

## Swedish Credit Rose to 156% of GDP From 107% in Five Years

Until the middle of the 1980s the authorities in all three countries decided how much banks could lend, or at what rate. Norway [lifted](https://www.norges-bank.no/contentassets/ed5dd397dce345338046a22c7e07f959/hele_heftet.pdf){:target="_blank"} its limits on bank lending in 1984. Sweden [removed](https://www.riksbank.se/globalassets/media/riksbanken-350-ar/tidslinjen/fran-kris-till-norm/397-461-from-crisis-to-targeting-inflation_eng.pdf){:target="_blank"} its ceiling on bank lending on 21 November 1985, and in Finland banks [were free](https://www.econstor.eu/bitstream/10419/211695/1/bof-rdp1994-007.pdf){:target="_blank"} to set the rate on new loans from 1986. Banks that had rationed credit for decades could compete for market share. Credit to households and companies as a share of GDP, per country:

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

**In Sweden the ratio rose to 156% at the end of 1990, from 107% at the end of 1985.** Before that it had hardly moved: it was 105% at the start of 1980. Norway started a year earlier and from a higher level, and went to 180% in the second quarter of 1989 from 140% at the end of 1984.

Finland's line needs a second look. It rose to 116% at the end of 1989 from 100% at the end of 1985, less than the other two, and then kept rising to 164% at the end of 1992, when nobody was lending. By then GDP was falling and the markka had been devalued, and Finnish companies that sold only at home had borrowed heavily in foreign currency. Their debt grew in markka without a single new loan being made.

The measure counts all credit, from banks, finance companies and foreign lenders, so it also catches the lending that went around the banks.

## Finnish House Prices Fell 47% After Inflation

The new credit went into property. The banks lost most on offices and shops, for which no long series exists for the three countries, so I use house prices, which followed the same course. House prices after inflation, and in money of the day in the second tab:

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

The three booms peaked in the order in which credit was set free. With the average of 1985 at 100, Norwegian house prices after inflation peaked at 126 in the second quarter of 1987, Finnish prices at 163 in the second quarter of 1989 and Swedish prices at 141 in the first quarter of 1990. **From there Finnish house prices fell 47% after inflation, to the second quarter of 1993.** Norway's fell 40% and Sweden's 31%.

In money of the day the falls were 37%, 26% and 21%, and that is the number that counts for a bank, because a loan is not indexed to inflation. A house bought with a loan of 80% of its price at the Finnish peak was worth less than the loan four years later.

The banks failed in the same order as the house prices turned. In Norway the first bank failed in the autumn of 1988, a regional one. The state [set up](https://www.norges-bank.no/contentassets/ed5dd397dce345338046a22c7e07f959/hele_heftet.pdf){:target="_blank"} a Government Bank Insurance Fund in March 1991, and at the end of that year it was the only owner of Christiania Bank and Fokus Bank, the second and third largest commercial banks. Den norske Bank, the largest, followed late in 1992. In Finland the central bank [took control](https://www.econstor.eu/bitstream/10419/211695/1/bof-rdp1994-007.pdf){:target="_blank"} of Skopbank on 19 September 1991. In Sweden Nordbanken, the third largest bank and 71% owned by the state, reported heavy loan losses in the autumn of 1991, and Gota Bank [was insolvent](https://www.bundesbank.de/resource/blob/759002/03689367c8ffa00eee42b65c0d266a13/472B63F073F071307366337C94F8C870/2015-06-23-stockholm-01-paper-englund-data.pdf){:target="_blank"} on 9 September 1992. The Global Macro Database dates the start of the three crises in 1987, 1990 and 1991.

Recovery took long. Norwegian house prices after inflation were back at their high in the third quarter of 1999 and Swedish prices in the first quarter of 2001. Finnish prices were not back until the third quarter of 2010, 21 years after the peak.

## The Riksbank Charged 500% to Hold the Krona

All three currencies were tied to the ecu, the basket of European currencies that came before the euro, Sweden's from 17 May 1991. A fixed rate only holds as long as investors believe it will, and in 1992 they had reasons to doubt it: unemployment was rising, the banks needed state money and German rates were high after reunification. The Riksbank's marginal rate in the second half of 1992, and three-month rates in the three countries in the second tab:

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

Finland gave up first and let the markka float on 8 September 1992. The selling moved to the krona. The Riksbank raised its marginal rate, the rate at which banks borrow from it overnight, to 24% from 16% that day and to 75% the next morning. The series shows each step a day after it was announced, so the 75% appears from 10 to 14 September and 20% on the two days after.

On 16 September, the day the pound left the European exchange rate mechanism, the Riksbank [said](https://www.riksbank.se/globalassets/media/riksbanken-350-ar/tidslinjen/fran-kris-till-norm/397-461-from-crisis-to-targeting-inflation_eng.pdf){:target="_blank"} that 75% "was inadequate to halt the outflow of currency". **It set the rate at 500%, where it stood on 17 and 18 September.**

A rate of 500% a year is about 1.4% for one night. Somebody who borrows kronor to sell them, expecting a devaluation of 10% within days, still comes out ahead at that price, so the rate only works when it convinces people that the devaluation isn't coming. For a few weeks it did. The rate went to 50% on 21 September, the morning after the government presented an emergency package, and was back at 12% on 2 November.

The cost fell on banks and property companies with short funding. The three-month rate in the Swedish money market averaged 20.2% in September 1992, against 11.6% in June. And on 24 September, six days after the 500%, the government [announced](https://ec.europa.eu/economy_finance/publications/pages/publication14098_en.pdf){:target="_blank"} that the state would guarantee the depositors and other creditors of every Swedish bank. A central bank defending a peg with high rates while its banks are failing is working against itself, and [Mexico found the same in its peso crisis of 1994](/articles/tequila-crisis-1994), where the central bank ran out of dollars instead.

## The Krona Lost 11.8% Against the D-Mark in a Day

The second wave of selling came in November, and this time the Riksbank let go. The price of one D-mark in each of the three currencies, with the krona on its own in the second tab:

{% capture code_fx %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2016-12-31")

# each currency against the US dollar on each day
rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
rates = rates[["Sweden", "Finland", "Norway", "Germany"]].dropna(how="all")

# the BIS shows the D-mark and the markka in euros, at the fixed rates of 1999
dmark = rates["Germany"] * 1.95583
markka = rates["Finland"] * 5.94573

# the price of one D-mark in each currency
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
```
{% endcapture %}
{% include ft-chart.html id="nbc-fx" src="/assets/data/article-charts.json" label="Price of one D-mark in Swedish kronor, Finnish markka and Norwegian kroner on each day from January 1991 to December 1995" code=code_fx mcp="What was the exchange rate of the Swedish krona, the Finnish markka, the Norwegian krone and the German mark against the US dollar on each day from 2 January 1991 to 29 December 1995, according to the BIS?" %}

On 19 November 1992 the Riksbank [let the krona float](https://www.riksbank.se/en-gb/about-the-riksbank/history/historical-timeline/1900-1999/interest-rate-500--the-krona-floats/){:target="_blank"}. A D-mark cost 3.77 kronor that day and 4.21 the next. **The krona lost 11.8% against the D-mark in a day**, and it kept falling: a D-mark cost 4.80 kronor at the end of 1993 and 5.43 on 24 April 1995, 44% more than on the last day of the peg.

Finland had gone the same way in two steps. It devalued by 12.3% against the ecu on 15 November 1991, which made a D-mark 8.8% dearer in a day, and the float of 8 September 1992 added 15.3% in a day. At its weakest, on 24 February 1993, the markka bought a third less D-mark than at the start of 1991. Norway held out longest and lost least. It floated on 10 December 1992, the D-mark rose 5.7% that day, and the krone never fell more than 10.3% below its last fixed rate.

The floats ended the conflict between the two aims. With no exchange rate left to defend, the Riksbank's rate was 9.75% in February 1993, and a currency that is a fifth cheaper makes exports easier to sell. How much of the recovery came from that is my reading. The data shows that rates fell after the floats and that output turned up in 1994, and it can't separate the currency from the recovery in the rest of Europe.

## Finnish Unemployment Went to 17.6% From 2.9%

The bank losses were one part of the cost, and the smaller one. Unemployment in the three countries, real GDP in the second tab and government debt in the third:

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

**Finnish unemployment went to 17.6% in December 1993 from 2.9% in July 1989.** About a fifth of Finnish exports went to the Soviet Union in the 1980s and that trade collapsed in 1991, so the banks explain part of the rise and not all of it. Swedish unemployment rose to 9.9% in January 1994 from 1.3% in July 1989. In Norway, where house prices had turned in 1987, it peaked at 6.8% in March 1993.

Output shows the same ranking. Finnish real GDP was 9.7% lower in 1993 than in 1990 and passed its 1990 level in 1996. Sweden's was 4.3% lower in 1993 and was back in 1995. Norway's economy grew in every one of those years.

What the states did for the banks was much the same in the three countries. The shareholders of the failed banks lost their shares and the state became the owner. Sweden and Finland also guaranteed all creditors of their banks, which Norway did not, and they moved the bad loans into separate companies that could take years to sell the property: Securum and Retriva in Sweden, Arsenal in Finland.

Knut Sandal of Norges Bank [added up](https://www.norges-bank.no/contentassets/ed5dd397dce345338046a22c7e07f959/hele_heftet.pdf){:target="_blank"} what that cost. The gross outlay was 9.0% of GDP in Finland, 3.6% in Sweden and 2.0% in Norway, measured against the GDP of 1997. After sales of shares and assets the net cost was 5.3% in Finland and 0.2% in Sweden.

Set that against the debt tab. Finnish government debt rose to 56.2% of GDP in 1994 from 13.8% in 1990, more than 42 points, and the banks account for 9 of them. The rest was the recession, through lower tax income and higher benefits.

## Then and Now: Spain Repeated It From 2007, Inside the Euro

Spain's house prices peaked in 2007, 15 years after the Nordic floats, with the same ingredients and one difference: Spain had no currency of its own to let go. Its house prices after inflation from 2000 to 2016, with credit, unemployment and government debt in the other tabs:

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

The boom was larger than any of the Nordic ones. Spanish house prices after inflation more than doubled between 2000 and the third quarter of 2007, and credit to households and companies went to 234% of GDP in the second quarter of 2010 from 112% at the start of 2000. **Prices then fell 42% after inflation, to the fourth quarter of 2013**, between Norway's 40% and Finland's 47%.

The rescue of the banks followed the Nordic pattern. The state [took a stake of 45%](https://ec.europa.eu/dgs/economy_finance/evaluation/pdf/spain_final_report_en.pdf){:target="_blank"} in Bankia in May 2012, and on 20 July 2012 the euro area countries approved loans of up to €100 billion for Spain's banks, of which Spain [used](https://www.esm.europa.eu/assistance/spain){:target="_blank"} €41.3 billion. In November 2012 it set up Sareb, which the European Stability Mechanism itself [calls](https://www.esm.europa.eu/publications/safeguarding-euro/spain-banks-esm-first-programme){:target="_blank"} a 'bad bank'. It took over about 200,000 loans and properties, valued at €50.8 billion, from the banks that had received state money.

What Spain could not copy was the float. Its exchange rate was the euro's, so the adjustment had to come through wages and jobs. Unemployment went to 26.4% in February 2013 from 7.9% in May 2007 and was 18.5% in December 2016, and government debt rose to 104% of GDP in 2014 from 36% in 2007. Finnish unemployment, at its worst, was 17.6%. I would not put the whole difference down to the exchange rate, because Spanish unemployment was high before the boom as well, but the series show no fast recovery like the one that followed the floats of 1992.

For anyone who wants to see the next one coming, I would watch the same two series as in the first two charts, credit against GDP and house prices after inflation, and how the country's exchange rate is set. In Sweden and Norway the credit ratio rose by 40 to 50 points of GDP in about five years, and in Spain by more than 120 points in ten. Finland shows that the ratio alone isn't enough, because its credit rose least before the peak and its house prices rose most. In these four cases the countries that could let their currency go did so within two years of the first bank rescue, and the one that could not had unemployment of 18.5% nine years after its house prices peaked.


### Data and method

**Source:** the Bank for International Settlements' total credit to the private non-financial sector, its daily central bank policy rates and its daily exchange rates against the US dollar, 1980 to 2016; the OECD's analytical house price indicators, its three-month interbank rates and its monthly unemployment rates, 1980 to 2016; and the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025) for real GDP, government debt and the first year of each banking crisis.

**How the series is built:** the BIS credit series counts loans and debt securities owed by households and non-financial companies to any lender, at home or abroad, against GDP. The OECD's real house price index is the nominal index divided by the price index of consumer spending. The BIS policy rate for Sweden in 1992 is the Riksbank's marginal rate. The Global Macro Database marks the first year of a systemic banking crisis with a 1, following the chronologies of Reinhart and Rogoff and of Laeven and Valencia.

**What I did to it:** I rebased house prices to the average of the four quarters of 1985 and real GDP to 1990. For the price of a D-mark I divided each currency's dollar rate by the D-mark's dollar rate on the same day. The BIS shows the D-mark and the markka before 1999 in euros, so I first multiplied them by the fixed conversion rates of 1.95583 D-mark and 5.94573 markka per euro. Falls in house prices run from the highest quarter between 1986 and 1992 to the lowest quarter after it.

**Limits:** house prices stand in for commercial property, where the banks lost most and prices fell further. The BIS series shows each step of the Riksbank's rate a day after it was announced, so the 500% of 16 September 1992 appears on 17 and 18 September. Chronologies date banking crises differently: the database starts Finland's in 1990, a year before the takeover of Skopbank, and Norway's in 1987, four years before the state's bank fund. Unemployment rates are the OECD's monthly series, which differ a little from yearly national figures. The dates of the bank rescues, the fiscal costs and the deregulation steps come from the papers below and not from the series.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Thorvald Grung Moe, Jon A. Solheim and Bent Vale (editors), "[The Norwegian Banking Crisis](https://www.norges-bank.no/contentassets/ed5dd397dce345338046a22c7e07f959/hele_heftet.pdf){:target="_blank"}" (Norges Bank Occasional Papers No. 33, 2004), with Knut Sandal's chapter on how the three countries resolved their banks and what it cost. Lars Jonung, "[The Swedish model for resolving the banking crisis of 1991-93. Seven reasons why it was successful](https://ec.europa.eu/economy_finance/publications/pages/publication14098_en.pdf){:target="_blank"}" (European Economy Economic Papers 360, 2009), on the guarantee, the Bank Support Authority and the bad banks. Seppo Honkapohja, "[The 1990's financial crises in Nordic countries](https://www.econstor.eu/bitstream/10419/212126/1/bof-rdp2009-005.pdf){:target="_blank"}" (Bank of Finland Research Discussion Papers 5/2009), which compares the three crises and their recoveries.

{% include ft-charts-script.html %}
