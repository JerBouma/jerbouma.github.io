---
title: "The Asian Financial Crisis of 1997: How the Baht's Fall Spread"
seo_title: "Asian Financial Crisis 1997: Causes and How It Spread"
date: 2031-12-02 15:00:00 +0100
last_modified_at: 2030-01-01
permalink: /articles/asian-financial-crisis-1997
excerpt: "A currency crisis in Thailand reached Indonesia and South Korea within six months, and two of the three needed years to recover."
description: "The Asian financial crisis of 1997 in data: its causes, how the baht's float reached Indonesia and Korea within six months, and why GDP fell up to 13.1% in 1998."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the mid-1990s money poured into the fast-growing economies of East Asia. In the summer of 1997 it started to pour out again."
cover:
  image: /assets/images/articles/asian-financial-crisis-1997/cover.jpg
  alt: "A tall, unfinished concrete tower with empty window openings and bare balconies stands between finished glass office and apartment buildings in Bangkok under a grey sky."
  credit: "Sathorn Unique Tower in Bangkok, left unfinished after 1997, 10 July 2021, photo by Supanut Arunoprayote, CC BY 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Sathorn_Unique_Tower_(II).jpg"
  position: "50% 30%"
  creator: "Supanut Arunoprayote"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

In the early 1990s the economies of East Asia grew faster than almost any others, often by close to 10% a year, and Thailand was one of the stars. Its central bank kept the baht steady against the dollar, money from abroad poured in, and Bangkok filled up with new office towers and apartment blocks. From the middle of 1996 things began to go wrong. Exports slowed, property developers ran into trouble, share prices fell and speculators started to bet that the baht would not hold. The Bank of Thailand spent months and much of its reserves defending the currency, until on 2 July 1997 it gave up and let the baht float.[^thailand]

Some of those towers were never finished, and the crisis did not stay in Bangkok either. Within six months it had reached Indonesia and South Korea, two larger economies. How did the fall of one currency travel that far, and what did it cost the people who lived through it?

## One Currency After the Other

Five East Asian currencies, those of Thailand, Indonesia, South Korea, Malaysia and the Philippines, had been pegged (fixed) to the dollar or kept close to it. What the baht, the rupiah and the won were worth in dollars, with 1 July 1997 at 100:

{% capture code_currencies %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1996-01-01", end_date="2025-12-31")

countries = ["Thailand", "Indonesia", "South Korea", "Malaysia", "Philippines"]

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# the BIS quotes each currency per dollar, so the inverse is the dollar value of the currency
quotes = rates[countries].loc["1996-01-02":"1998-12-31"].dropna(how="all").ffill()
value = 1 / quotes
value = value / value.loc["1997-07-01"] * 100

six_months = value.loc["1997-07-01":"1997-12-31"]

# the number of trading days after 1 July 1997 until each currency had lost 20%
days = list(value.index)
after_float = value.loc["1997-07-01":]
days_to_20 = {
    country: days.index(after_float[country][after_float[country] <= 80].index[0]) - days.index("1997-07-01")
    for country in countries
}

lowest = value.min()
lowest_day = value.idxmin()

# the fourth tab: the same dollar value on the last trading day of each month up to December 2025
long_quotes = rates[countries].loc["1996-01-02":"2025-12-31"].dropna(how="all").ffill()
long_value = 1 / long_quotes
long_value = long_value / long_value.loc["1997-07-01"] * 100
monthly = long_value.groupby(long_value.index.str[:7]).last()
```
{% endcapture %}
{% include ft-chart.html id="afc-currencies" src="/assets/data/article-charts.json" label="Dollar value of the Thai baht, the Indonesian rupiah, the Korean won, the Malaysian ringgit and the Philippine peso, daily from 1996 to 1998 and monthly to December 2025, 1 July 1997 = 100" code=code_currencies mcp="What were the daily BIS exchange rates of Thailand, Indonesia, South Korea, Malaysia and the Philippines against the US dollar from 1 July 1997 to 31 December 1998, how much did each change between 1 July 1997 and 31 December 1997, and what was each rate on 31 December 2025?" %}

**By the end of 1997 the baht, the rupiah and the won had each lost about half of their dollar value.** They got there by different roads. The baht dropped sharply on its first day without the peg. Over the summer the peso, the rupiah and the ringgit came under the same pressure, as lenders began to look at the Philippines, Indonesia and Malaysia with the doubts they now had about Thailand. Korea held out longest. Until the autumn the won had hardly moved, and then it collapsed in the weeks before Christmas.

A single shock would have moved the five currencies together. These fell one after the other, which is what economists call contagion, the spread of a crisis from one country to another. The rupiah did not stop at half its value. In the spring of 1998, as Indonesia slid into political turmoil, it kept falling, until a dollar cost more than six times as many rupiah as it had a year earlier.

None of the three got all the way back to its old rate. The baht and the won recovered part of their value in the years after the crisis, while the rupiah kept losing ground long after the crisis was over. In December 2025 the baht bought about three quarters of the dollars it had bought on the last day of its peg, the won about three fifths and the rupiah about a seventh.

## Thailand's Boom Ran on Borrowed Money

Thailand shows the causes most clearly. The current account, a country's balance with the rest of the world on trade and income, in the years before the float:

{% capture code_before %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="1997-12-31")

countries = ["Thailand", "Indonesia", "South Korea"]

# the current account as a share of GDP
current_account = economics.get_current_account_balance_to_gdp_ratio(countries=countries)
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["1990":"1997"]
average_deficit = current_account.loc["1990":"1996"].mean()

# credit to companies and households as a share of GDP, quarterly
credit = economics.get_credit_to_gdp_ratio(countries=countries)
credit.index = credit.index.astype(str)
credit = credit.loc["1990Q1":"1997Q2"]

# total reserves at the end of the year in months of imports
import_cover = economics.get_reserves_import_cover(countries=countries)
import_cover.index = import_cover.index.astype(str)
import_cover = import_cover.loc["1990":"1997"]

# real growth before the crisis
real_gdp = economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True)
real_gdp.index = real_gdp.index.astype(str)
average_growth = real_gdp.pct_change().loc["1990":"1996"].mean()
```
{% endcapture %}
{% include ft-chart.html id="afc-before" src="/assets/data/article-charts.json" label="Current account as a share of GDP, credit to the private non-financial sector as a share of GDP and reserves in months of imports of Thailand, Indonesia and South Korea, 1990 to 1997" code=code_before mcp="What were the current account balance as a share of GDP and the total reserves in months of imports of Thailand, Indonesia and South Korea in each year from 1990 to 1997, and what was the BIS credit to GDP ratio of the three countries in the first quarter of 1990 and the second quarter of 1997?" %}

**In each of the two years before the float Thailand borrowed from abroad about 8% of the value of everything it produced.** As long as the baht was fixed, a Thai bank or finance company could borrow dollars cheaply, lend baht at a higher rate and treat the difference as profit without any exchange rate risk. Much of that money went into property and shares, and credit to Thai companies and households grew from about the size of the economy to about twice its size.

These measures do not explain which country fell next. Indonesia and Korea ran far smaller deficits, and going by reserves measured in months of imports, the usual yardstick, Thailand looked the safest of the three. What they shared was the kind of debt. When the International Monetary Fund (IMF) lent to Thailand, it put the country's foreign debt at half of GDP, much of it in loans of a few months.[^thailand] Such loans have to be renewed all the time, and a lender who doubts the exchange rate simply does not renew them. Short-term dollar debt behind a defended exchange rate had also been the weak point when [the Mexican peso lost half its value in 1994](/articles/tequila-crisis-1994).

Once Thailand had shown what could happen, foreign banks pulled back from countries that looked like it, the Japanese banks that had been major lenders in the region among them.[^fed] The data shows the order of the falls, and why each lender left is my reading of these sources rather than something the numbers prove.

## The IMF Arrived, and So Did the Bank Failures

The rescue came country by country, in the order of the falls: Thailand in August, Indonesia in November and Korea in early December. Including money from other governments and lenders, the loans to the three came to more than $100 billion.[^fed] How many countries were in a currency crisis in each year, according to the Global Macro Database:

{% capture code_crises %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2005-12-31")

five = ["Thailand", "Indonesia", "South Korea", "Malaysia", "Philippines"]

# 1 marks a year in which a country was in a currency crisis or a banking crisis
currency_crises = economics.get_currency_crisis()
currency_crises.index = currency_crises.index.astype(str)

banking_crises = economics.get_banking_crisis()
banking_crises.index = banking_crises.index.astype(str)

counts = pd.DataFrame(
    {
        "Currency crises, the five": currency_crises[five].sum(axis=1),
        "Currency crises, other countries": currency_crises.drop(columns=five).sum(axis=1),
        "Banking crises, the five": banking_crises[five].sum(axis=1),
        "Banking crises, other countries": banking_crises.drop(columns=five).sum(axis=1),
    }
).loc["1990":"2005"]

countries_covered = currency_crises.loc["1998"].notna().sum()
crisis_years = {country: list(currency_crises[country][currency_crises[country] == 1].index) for country in five}
```
{% endcapture %}
{% include ft-chart.html id="afc-crises" src="/assets/data/article-charts.json" label="Number of countries in a currency crisis and in a banking crisis in each year from 1990 to 2005, with Thailand, Indonesia, South Korea, Malaysia and the Philippines counted apart" code=code_crises mcp="In which years between 1990 and 2005 does the Global Macro Database mark a currency crisis and a banking crisis for Thailand, Indonesia, South Korea, Malaysia and the Philippines?" %}

**Half of the currency crises the database counts in 1998 were in these five East Asian countries.** The IMF's money came with conditions. Thailand had to raise taxes, cut spending and close dozens of insolvent finance companies, which could no longer pay their debts. Indonesia closed a group of failing banks, and because nobody knew which deposits the government would stand behind, the IMF later wrote that this sped up the runs on the banks that were left.[^recovery] In Korea, with its reserves almost gone, the Federal Reserve Bank of New York called American banks together on Christmas Eve, and they agreed to keep their short-term loans to Korea in place.[^fed]

Each of the five also had a banking crisis. Economists call that combination a twin crisis, and its two halves feed each other. A bank that owes dollars and is owed baht or rupiah becomes insolvent when the currency halves. An insolvent bank stops lending and cannot repay its foreign creditors, who then sell the currency.

## In Indonesia the Crisis Brought Down a President

The loss of credit hit the economy in the year after the currencies fell. How much the economies of Thailand, Indonesia and South Korea grew or shrank each year:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2004-12-31")

countries = ["Thailand", "Indonesia", "South Korea", "Malaysia", "Philippines"]

# GDP at constant prices and its change on the previous year
real_gdp = economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True)
real_gdp.index = real_gdp.index.astype(str)

growth = real_gdp.pct_change().loc["1996":"1999"]

# the level of output with 1996, the last full year before the float, at 100
level = real_gdp / real_gdp.loc["1996"] * 100
level = level.loc["1996":"2004"]

# consumer price inflation on a year earlier, monthly
inflation = economics.get_inflation_rate(countries=countries, period="monthly")
inflation.index = inflation.index.astype(str)
highest_inflation = inflation.loc["1997":"1999"].max()
```
{% endcapture %}
{% include ft-chart.html id="afc-output" src="/assets/data/article-charts.json" label="Real GDP growth of Thailand, Indonesia, South Korea, Malaysia and the Philippines from 1996 to 1999 and the level of real GDP from 1996 to 2004, 1996 = 100" code=code_output mcp="What was the yearly real GDP growth of Thailand, Indonesia, South Korea, Malaysia and the Philippines in each year from 1996 to 2004, according to the Global Macro Database?" %}

**Indonesia's economy shrank by about 13% in 1998, the deepest fall of the five.** The ranking roughly follows the currencies. The Philippines, where the peso fell least, hardly lost any output. Indonesia also saw prices in the shops rise far faster than in any of the other four countries. A company whose dollar debts had grown sixfold in rupiah could not repay them out of rupiah sales, whatever the interest rate. The poor were hit hardest, and the government needed emergency imports and food subsidies to keep rice in the shops.[^recovery] In May 1998, amid social and political upheaval, President Suharto stepped down.

The IMF later admitted that it had not foreseen how deep the recessions would be and that its first demands for budget cuts had been too tight.[^recovery] For Thailand and Indonesia the damage lasted for years, as their output only got back to its level of 1996 in the early 2000s. Korea's output never fell below that level and was well above it by 1999.

## The Borrowing Stopped and the Deficits Became Surpluses

The foreign money that had financed the deficits was gone, so the deficits had to go too. The current account of the three countries before and after the crisis:

{% capture code_adjustment %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2005-12-31")

countries = ["Thailand", "Indonesia", "South Korea"]

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=countries)
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["1994":"2001"]

# gross capital formation as a share of GDP
investment = economics.get_investment_to_gdp_ratio(countries=countries)
investment.index = investment.index.astype(str)
investment = investment.loc["1994":"2001"]

import_cover = economics.get_reserves_import_cover(countries=countries)
import_cover.index = import_cover.index.astype(str)
import_cover = import_cover.loc["1994":"2001"]

# the ringgit after Malaysia pegged it in September 1998
rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
ringgit = rates["Malaysia"].dropna().loc["1998-09-02":"2005-07-20"]
ringgit_range = (ringgit.min(), ringgit.max())
```
{% endcapture %}
{% include ft-chart.html id="afc-adjustment" src="/assets/data/article-charts.json" label="Current account as a share of GDP, investment as a share of GDP and reserves in months of imports of Thailand, Indonesia and South Korea, 1994 to 2001" code=code_adjustment mcp="What were the current account balance as a share of GDP, investment as a share of GDP and the total reserves in months of imports of Thailand, Indonesia and South Korea in each year from 1994 to 2001?" %}

**By 1998 Thailand earned more from the rest of the world than it spent there, a surplus of about an eighth of its output.** The surpluses came from spending that stopped. Companies that could not borrow did not build, and without the building there was less to import. Investment in Thailand fell by more than half as a share of the economy and did not recover when output did. Some of the earlier investment had gone into buildings that nobody needed, so the lower share is partly a correction. The money from the surpluses went into reserves, and by the end of the decade Indonesia and Korea held far more of them than before the crisis.

Malaysia took a different road and never borrowed from the IMF. In September 1998 its government pegged the ringgit to the dollar and put controls on money leaving the country.[^malaysia] Its economy shrank about as much as Thailand's in 1998 and recovered faster. Korea also recovered quickly, with an IMF programme, and Thailand slowly, so these numbers do not settle which approach worked better.

## Then and Now: In 2013 Foreign Money Left Again

Sixteen years later, in May 2013, the chairman of the Federal Reserve, Ben Bernanke, told Congress that the central bank could start to slow its bond purchases, and investors pulled money out of emerging markets in what became known as the taper tantrum.[^bernanke] The dollar kept rising against the Asian currencies until the Federal Reserve (the Fed) raised its interest rate at the end of 2015. What the rupiah was worth in dollars after the float of 1997 and after Bernanke's testimony:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1996-01-01", end_date="2015-12-31")

countries = ["Indonesia", "Malaysia", "Thailand"]

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)


def path(series, day_zero, trading_days):
    series = series.dropna()
    position = list(series.index).index(day_zero)
    part = series.iloc[position : position + trading_days + 1]
    # the dollar value of the currency with day 0 at 100
    return pd.Series((series.loc[day_zero] / part * 100).to_numpy(), index=range(len(part)))


paths = {}
for country in countries:
    trading_days = len(rates[country].loc["2013-05-22":"2015-12-31"].dropna()) - 1
    paths[country] = pd.DataFrame(
        {
            "From 1 July 1997": path(rates[country], "1997-07-01", trading_days),
            "From 22 May 2013": path(rates[country], "2013-05-22", trading_days),
        }
    )

lowest = {country: paths[country].min() for country in countries}

real_gdp = economics.get_gross_domestic_product(countries=countries, inflation_adjusted=True)
real_gdp.index = real_gdp.index.astype(str)
growth = real_gdp.pct_change().loc["2012":"2015"]

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=countries)
current_account.index = current_account.index.astype(str)

import_cover = economics.get_reserves_import_cover(countries=countries)
import_cover.index = import_cover.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="afc-then-now" src="/assets/data/article-charts.json" label="Dollar value of the Indonesian rupiah, the Malaysian ringgit and the Thai baht after 1 July 1997 and after 22 May 2013, and real GDP growth of the three countries from 2012 to 2015" code=code_then_now mcp="What were the daily BIS exchange rates of Indonesia, Malaysia and Thailand against the US dollar from 22 May 2013 to 31 December 2015, on which day was each highest, and what was the yearly real GDP growth of the three countries from 2012 to 2015?" %}

**Between 2013 and 2015 the rupiah and the ringgit lost about a third of their dollar value, and neither country had a crisis.** The falls took more than two years instead of a few months. Both economies kept growing by about 5% a year, and the database marks no currency crisis and no banking crisis in any of the five countries.

The deficits do not explain the difference, since Indonesia's was a little larger in 2013 than in 1996. Two other things had changed. The central banks held larger reserves, which they had built up after 1998. And there was no peg left to break, so nobody had borrowed dollars on the assumption that the rate would hold, and the currency could give way a little every month.

That second point is my reading, because these datasets do not show in which currency and for how long banks and companies borrowed. In any country with a managed exchange rate, I would first look at the foreign currency debt that falls due within a year, set against the reserves. In 1997 Thailand's reserves looked comfortable by the usual yardstick, and the baht was still the first to go.

[^thailand]: [IMF, press release on the stand-by credit for Thailand, 20 August 1997](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr9737){:target="_blank"}
[^fed]: [Federal Reserve History, The Asian Financial Crisis](https://www.federalreservehistory.org/essays/asian-financial-crisis){:target="_blank"}
[^recovery]: [IMF, Recovery from the Asian Crisis and the Role of the IMF, June 2000](https://www.imf.org/external/np/exr/ib/2000/062300.htm){:target="_blank"}
[^malaysia]: [Kanitta Meesook and others, Malaysia: From Crisis to Recovery, IMF Occasional Paper 207, 2001](https://www.imf.org/external/pubs/nft/op/207/){:target="_blank"}
[^bernanke]: [Federal Reserve, testimony of Ben Bernanke to the Joint Economic Committee, 22 May 2013](https://www.federalreserve.gov/newsevents/testimony/bernanke20130522a.htm){:target="_blank"}

### Data and method

**Source:** the daily US dollar exchange rates of the Bank for International Settlements, 1996 to 2025; its quarterly series of credit to the private non-financial sector as a share of GDP, 1990 to 1997; the World Bank's total reserves in months of imports, which come from the IMF's International Financial Statistics, 1990 to 2015; and the current account, investment, real GDP, consumer price inflation and the yearly currency crisis and banking crisis markers of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1990 to 2015.

**How the series is built:** the exchange rate is one quote of the local currency per dollar for each trading day. Credit is the debt of companies and households to all lenders, set against the GDP of the last four quarters. Reserves are the total at the end of the year, divided by the monthly imports of goods and services. The crisis markers are 1 for a year in which the database counts a crisis and 0 for a year without one.

**What I did to it:** I took the inverse of each exchange rate to get the dollar value of the currency and rebased it to 1 July 1997, the last day of the baht's peg, and to 22 May 2013. For the years up to 2025 I kept the last trading day of each month. Days without a quote in one of the five currencies carry the previous one. I counted trading days from those two dates, calculated growth as the change of real GDP on the year before, rebased the level of output to 1996 and counted the crisis markers per year, with the five countries apart from the rest.

**Limits:** short-term foreign debt and the dollars that central banks had already sold forward are not in these datasets, so the reserves in months of imports look safer for 1996 than they were. The dates and total of the IMF credits, the Thai debt figures and the Malaysian measures come from the sources in the notes. Yearly GDP hides the worst quarters, and a yearly crisis marker says nothing about depth. The series show when things moved and in which order. Why they moved is the reading of those sources and mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Steven Radelet and Jeffrey Sachs, "[The Onset of the East Asian Financial Crisis](https://ideas.repec.org/p/nbr/nberwo/6680.html){:target="_blank"}" (NBER Working Paper 6680, 1998), an early diagnosis that puts the panic of foreign lenders at the centre. Timothy Lane, Atish Ghosh, Javier Hamann, Steven Phillips, Marianne Schulze-Ghattas and Tsidi Tsikata, "[IMF-Supported Programs in Indonesia, Korea, and Thailand: A Preliminary Assessment](https://www.imf.org/external/pubs/ft/op/op178/){:target="_blank"}" (IMF Occasional Paper 178, 1999), the IMF staff's own first review of the three programmes. Kanitta Meesook and others, "[Malaysia: From Crisis to Recovery](https://www.imf.org/external/pubs/nft/op/207/){:target="_blank"}" (IMF Occasional Paper 207, 2001), on the country that chose a peg and capital controls.

{% include ft-charts-script.html %}

