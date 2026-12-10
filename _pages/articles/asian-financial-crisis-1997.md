---
title: "The Asian Financial Crisis of 1997: How the Baht's Fall Spread"
seo_title: "Asian Financial Crisis 1997: Causes and How It Spread"
date: 2028-06-27 15:00:00 +0200
last_modified_at: 2028-06-27
permalink: /articles/asian-financial-crisis-1997
excerpt: "Thailand let the baht float on 2 July 1997. By 31 December the baht, the Indonesian rupiah and the South Korean won had each lost between 47.3% and 47.6% of their dollar value, and in 1998 Indonesia's economy shrank 13.1%."
description: "The Asian financial crisis of 1997 in data: its causes, how the baht's float reached Indonesia and Korea within six months, and why GDP fell up to 13.1% in 1998."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "One currency of a mid-sized economy gave way in July 1997, and by December two larger economies were asking the IMF for money. The data shows the order in which the currencies fell, what the countries had in common and what it cost them."
key_points:
  - "The baht lost 18.8% of its dollar value on 2 July 1997. By 31 December the baht, the rupiah and the won had each lost between 47.3% and 47.6%."
  - "Thailand's current account deficit was 8.0% of GDP in 1995 and 1996, and credit to its companies and households went from 112.7% of GDP in early 1990 to 220.5% in mid-1997."
  - "Real GDP fell 13.1% in Indonesia and 7.6% in Thailand in 1998. Thailand's output passed its level of 1996 in 2001 and Indonesia's in 2002."
cover:
  image: /assets/images/articles/asian-financial-crisis-1997/cover.jpg
  alt: "A tall, unfinished concrete tower with empty window openings and bare balconies stands between finished glass office and apartment buildings in Bangkok under a grey sky."
  credit: "Sathorn Unique Tower in Bangkok, left unfinished after 1997, 10 July 2021, photo by Supanut Arunoprayote, CC BY 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Sathorn_Unique_Tower_(II).jpg"
  position: "50% 30%"
  creator: "Supanut Arunoprayote"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

On 2 July 1997 Thailand stopped defending the baht, and a dollar that had cost 24.52 baht the day before cost 30.18. By 31 December 1997 the baht, the Indonesian rupiah and the South Korean won had each lost between 47.3% and 47.6% of their dollar value.

How did the fall of one currency reach two larger economies within six months? The three countries had the same weak point: banks and companies had borrowed dollars for short periods while the exchange rate was held steady, and lenders who lost money in one country called in their loans in the next. The rupiah was 20% down after 63 trading days and the won after 105. It matters because none of this needed a link through trade. A country could be hit through its creditors, even with a small deficit of its own. I follow Thailand, Indonesia, South Korea, Malaysia and the Philippines from 1990 to 2004 with the daily exchange rates of the Bank for International Settlements, its credit statistics, the World Bank's reserve data and the Global Macro Database.

## Three Currencies Lost Almost Half Their Value in Six Months

Before July 1997 all five currencies were pegged to the dollar or managed closely against it. The dollar value of the baht, the rupiah and the won with 1 July 1997 at 100, the six months after the float in the second tab and the Malaysian ringgit and the Philippine peso in the third:

{% capture code_currencies %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1996-01-01", end_date="1998-12-31")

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
```
{% endcapture %}
{% include ft-chart.html id="afc-currencies" src="/assets/data/article-charts.json" label="Dollar value of the Thai baht, the Indonesian rupiah, the Korean won, the Malaysian ringgit and the Philippine peso, daily from 1996 to 1998, 1 July 1997 = 100" code=code_currencies mcp="What were the daily BIS exchange rates of Thailand, Indonesia, South Korea, Malaysia and the Philippines against the US dollar from 1 July 1997 to 31 December 1998, and how much did each change between 1 July 1997 and 31 December 1997?" %}

**With 1 July 1997 at 100, the baht stood at 52.4 on 31 December 1997, the rupiah at 52.7 and the won at 52.5.** The three reached almost the same point by very different roads. The baht lost 18.8% on the first day and was 20% down after 12 trading days. The peso needed 58 trading days for that, the rupiah 63 and the ringgit 64.

Korea came last. On 31 October 1997, four months after the float, the won had lost 8.2%. It crossed the 20% line on 25 November, 105 trading days after 1 July, and by 23 December it had lost more than half. That order is what makes this a story of contagion, the spread of a crisis from one country to another. One shock on one day would have moved the five currencies together. These fell one after the other, each a few weeks after the one before.

The rupiah went much further than the rest. At its lowest, on 17 June 1998, a dollar cost 15,250 rupiah against 2,451 on 1 July 1997, a loss of 83.9%. The baht's low was a loss of 56.3% and the ringgit's one of 46.6%, both in January 1998.

## Thailand Borrowed 8% of GDP a Year From Abroad

Thailand shows the causes most clearly. Its economy had grown 8.5% a year from 1990 to 1996, and the growth was financed with credit and with money from abroad. The current account, the balance with the rest of the world on trade and income, with credit as a share of GDP in the second tab and the reserves in months of imports in the third:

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

**Thailand's current account deficit was 8.0% of GDP in both 1995 and 1996, and credit to its companies and households went from 112.7% of GDP in the first quarter of 1990 to 220.5% in the second quarter of 1997.** A deficit of that size means the country borrowed 8% of what it produced from foreigners each year. As long as the baht was fixed, a Thai bank could borrow dollars cheaply, lend baht at a higher rate and treat the difference as profit without exchange rate risk.

The same measures do not explain who fell next. Indonesia's deficit averaged 2.4% of GDP from 1990 to 1996 and Korea's 1.5%, far below Thailand's 6.8%. Thailand also had the most reserves of the three by the usual yardstick: at the end of 1996 they paid for 5.1 months of imports, against 3.5 in Indonesia and 2.3 in Korea.

What the three shared was the kind of debt, and that is not in these series. When the IMF [approved its credit for Thailand](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr9737){:target="_blank"}, it put the country's external debt at 50% of GDP, some 40% of it short-term. Loans of a few months have to be renewed all the time, and a lender who doubts the exchange rate does not renew. Short-term dollar debt against a defended exchange rate had also been the weak point when [the Mexican peso lost half its value in 1994](/articles/tequila-crisis-1994). My reading is that lenders treated the countries of the region alike once Thailand had shown what could happen to them. The data shows the order of the falls and does not prove the motive.

## Five of the Ten Currency Crises of 1998 Were in East Asia

The rescue came country by country, in the order of the falls. The IMF approved a credit of about $3.9 billion for Thailand on 20 August 1997, inside a package that [came to $17.2 billion](https://www.imf.org/external/np/exr/ib/2000/062300.htm){:target="_blank"}. Indonesia followed on 5 November with [about $10 billion](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr9750){:target="_blank"} from the IMF and Korea on 4 December with about $21 billion. With the money of other lenders the loans for the three countries [totalled $118 billion](https://www.federalreservehistory.org/essays/asian-financial-crisis){:target="_blank"}. The number of countries that the Global Macro Database marks as being in a currency crisis in each year, with banking crises in the second tab:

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

**The database counts ten currency crises in 1998 among the 160 countries it covers, and five of them are Thailand, Indonesia, South Korea, Malaysia and the Philippines.** Russia is one of the other five. The peak of the decade is 1994, with 20.

The second tab matters more for what came next. Each of the five also has a banking crisis, in 1997 for four of them and in 1998 for Indonesia. Economists call that combination a twin crisis, and the two halves feed each other. A bank that owes dollars and is owed baht or rupiah becomes insolvent when the currency halves. An insolvent bank stops lending and cannot repay its foreign creditors, who then sell the currency. A country with only a currency crisis pays more for its imports, while a country with both also loses the banks that would have financed the recovery.

## Indonesia's Economy Shrank 13.1% in 1998

The loss of credit reached output the year after the currencies fell. Real GDP growth of Thailand, Indonesia and South Korea from 1996 to 1999, with Malaysia and the Philippines in the second tab and the level of output in the third:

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

**Real GDP fell 13.1% in Indonesia in 1998, 7.6% in Thailand, 7.4% in Malaysia and 4.9% in South Korea.** Thailand's economy had already shrunk 2.8% in 1997, so in 1998 its output was 10.2% below the level of 1996.

The ranking follows the currencies. The Philippines, where the peso fell least, lost 0.5% of its output. Indonesia, where a dollar cost more than six times as many rupiah in June 1998 as a year earlier, had the deepest fall in output, and consumer prices there were 85.6% higher in September 1998 than a year before. In the other four countries inflation stayed below 11%. A debt in dollars that is six times as large in local money cannot be repaid out of local sales, whatever the interest rate.

The third tab shows how long the damage lasted. Korea's output was 12.8% above its level of 1996 by 1999. Thailand passed that level in 2001 and Indonesia in 2002, five and six years after the float.

## Thailand's Deficit of 8.0% Became a Surplus of 12.5%

The foreign money that had financed the deficits was gone, so the deficits had to go too. The current account from 1994 to 2001, with investment as a share of GDP in the second tab and the reserves in months of imports in the third:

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

**Thailand's current account went from a deficit of 8.0% of GDP in 1996 to a surplus of 12.5% in 1998, and its investment from 42.9% of GDP to 19.6%.** Korea went from a deficit of 3.9% to a surplus of 10.3% in the same two years. These surpluses came from spending that stopped. Companies that could not borrow did not build, and what they no longer built they no longer imported.

Investment did not come back with output. In 2001 it was 24.3% of GDP in Thailand and 26.1% in Indonesia, where both had been close to 40% before 1997. Some of the old level had gone into buildings that nobody needed, so the lower share is partly a correction. The surpluses went into reserves instead. At the end of 1999 Indonesia's paid for 6.1 months of imports and Korea's for 6.0, against 3.5 and 2.3 at the end of 1996.

Malaysia took a different road and did not go to the IMF. In September 1998 it [pegged the ringgit to the dollar and put controls on capital](https://www.imf.org/external/pubs/nft/op/207/){:target="_blank"}. From 2 September 1998 to 20 July 2005 the series stays between 3.75 and 3.83 ringgit per dollar. Its economy shrank 7.4% in 1998, about as much as Thailand's, and was 5.5% above its level of 1996 a year later. Korea recovered faster with an IMF programme and Thailand slower, so these numbers do not settle which approach worked better.

## Then and Now: From 2013 to 2015 the Rupiah Fell 33.8% Without a Crisis

Sixteen years later foreign money left the region again. On 22 May 2013 the chairman of the Federal Reserve, Ben Bernanke, [testified to Congress](https://www.federalreserve.gov/newsevents/testimony/bernanke20130522a.htm){:target="_blank"} about the bank's bond purchases of $85 billion a month, and from that day to the end of 2015, the month in which the Fed [raised its interest rate](https://www.federalreserve.gov/newsevents/pressreleases/monetary20151216a.htm){:target="_blank"}, the dollar rose against all five currencies. The dollar value of the rupiah after 1 July 1997 and after 22 May 2013, with the ringgit and the baht in the next tabs and growth in the fourth:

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

**The rupiah lost 33.8% of its dollar value between 22 May 2013 and 24 September 2015, and the ringgit 32.1% up to 29 September 2015.** For the ringgit that is not far from the 46.6% it had lost at its lowest point in January 1998. The difference is in the speed and in what followed. The falls of 2013 to 2015 took 28 months. From 2013 to 2015 the economies of Indonesia and Malaysia both grew a little over 5% a year, and the database marks no currency crisis and no banking crisis in any of the five countries.

The deficit does not explain it. Indonesia's current account deficit was 3.1% of GDP in 2013, larger than the 2.8% of 1996. Two other things had changed. The reserves were larger: at the end of 2012 Indonesia's paid for 5.6 months of imports and Malaysia's for 7.0, against 3.5 and 3.4 at the end of 1996. And there was no peg left to break, so nobody had borrowed dollars on the assumption that the rate would hold, and the currency could give way a little every month.

That second point is my reading, because these datasets do not show in which currency and for how long a country's banks and companies have borrowed. It is the number I would look for first in any country with a managed exchange rate: the foreign currency debt that falls due within a year, set against the reserves. The usual yardstick said little in 1997: Thailand's reserves paid for 5.1 months of imports at the end of 1996, and the baht was the first to go.

### Data and method

**Source:** the daily US dollar exchange rates of the Bank for International Settlements, 1996 to 2015; its quarterly series of credit to the private non-financial sector as a share of GDP, 1990 to 1997; the World Bank's total reserves in months of imports, which come from the IMF's International Financial Statistics, 1990 to 2015; and the current account, investment, real GDP, consumer price inflation and the yearly currency crisis and banking crisis markers of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1990 to 2015.

**How the series is built:** the exchange rate is one quote of the local currency per dollar for each trading day. Credit is the debt of companies and households to all lenders, set against the GDP of the last four quarters. Reserves are the total at the end of the year, divided by the monthly imports of goods and services. The crisis markers are 1 for a year in which the database counts a crisis and 0 for a year without one.

**What I did to it:** I took the inverse of each exchange rate to get the dollar value of the currency and rebased it to 1 July 1997, the last day of the baht's peg, and to 22 May 2013. Days without a quote in one of the five currencies carry the previous one. I counted trading days from those two dates, calculated growth as the change of real GDP on the year before, rebased the level of output to 1996 and counted the crisis markers per year, with the five countries apart from the rest.

**Limits:** short-term foreign debt and the dollars that central banks had already sold forward are not in these datasets, so the reserves in months of imports look safer for 1996 than they were. The amounts and dates of the IMF credits, the Thai debt figures and the Malaysian measures come from the sources linked in the text. Yearly GDP hides the worst quarters, and a yearly crisis marker says nothing about depth. The series show when things moved and in which order. Why they moved is the reading of those sources and mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Steven Radelet and Jeffrey Sachs, "[The Onset of the East Asian Financial Crisis](https://ideas.repec.org/p/nbr/nberwo/6680.html){:target="_blank"}" (NBER Working Paper 6680, 1998), an early diagnosis that puts the panic of foreign lenders at the centre. Timothy Lane, Atish Ghosh, Javier Hamann, Steven Phillips, Marianne Schulze-Ghattas and Tsidi Tsikata, "[IMF-Supported Programs in Indonesia, Korea, and Thailand: A Preliminary Assessment](https://www.imf.org/external/pubs/ft/op/op178/){:target="_blank"}" (IMF Occasional Paper 178, 1999), the IMF staff's own first review of the three programmes. Kanitta Meesook and others, "[Malaysia: From Crisis to Recovery](https://www.imf.org/external/pubs/nft/op/207/){:target="_blank"}" (IMF Occasional Paper 207, 2001), on the country that chose a peg and capital controls.

{% include ft-charts-script.html %}
