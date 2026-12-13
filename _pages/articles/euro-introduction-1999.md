---
title: "The Euro's Introduction in 1999: Eleven Currencies, One Rate"
seo_title: "Euro Introduction 1999: Economic Effects on Yields and Prices"
date: 2027-01-05 15:00:00 +0100
last_modified_at: 2027-01-05
permalink: /articles/euro-introduction-1999
excerpt: "In April 1995 Italy paid 6.32 percentage points more than Germany to borrow for ten years. In December 1998, the last month of the lira, it paid 0.13. The euro then lost 30% against the dollar in 22 months."
description: "The euro's introduction in 1999 and its economic effects: Italy's yield gap with Germany fell from 6.32 points to 0.13 and the euro lost 30% against the dollar."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Eleven countries gave up their own currency and interest rate on 1 January 1999. Bond markets had priced it in beforehand, and the differences between the countries moved from yields into prices and trade."
key_points:
  - "Italy's ten-year yield was 6.32 percentage points above Germany's in April 1995 and 0.13 points above it in December 1998, the last month before the euro."
  - "The euro started at $1.1790 on 4 January 1999 and fell 30.0% to $0.8252 on 26 October 2000. It did not get back to its first-day value until 23 May 2003."
  - "From 1998 to 2007 consumer prices rose 31.9% in Spain and 14.4% in Germany under one policy rate, and in November 2011 the Italian gap with Germany was back at 5.18 points."
cover:
  image: /assets/images/articles/euro-introduction-1999/cover.jpg
  alt: "Two glass office towers seen from the street against a cloudy sky: the Eurotower in Frankfurt, where the European Central Bank had its seat when the euro was introduced."
  credit: "The Eurotower in Frankfurt, the seat of the European Central Bank when the euro was introduced, October 2017, Szilas, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Eurotower,_Frankfurt,_2017-10-13-3.jpg"
  position: "50% 40%"
  creator: "Szilas"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In April 1995 the Italian government paid 13.41% to borrow for ten years, which was 6.32 percentage points more than the German government paid. In December 1998, the last month in which Italy borrowed in lire, it paid 4.0%, and the gap with Germany was 0.13 points.

What did the introduction of the euro in 1999 do to the economies that joined? Most of the effect on interest rates came before the first day, because investors stopped asking to be paid for the risk that the lira or the peseta would be devalued. After that the eleven countries had one exchange rate and one policy rate, so the differences between them showed up in prices and in trade. That matters for any currency union, because a country inside one can't devalue when it has become too expensive. I follow Germany, Italy, Spain, Portugal and Ireland from 1993 to 2012, and the yield gaps up to December 2025, with the OECD's ten-year government bond yields, the daily exchange rates and policy rates of the Bank for International Settlements, and the consumer prices and current accounts of the Global Macro Database.

## Italy's Gap With Germany Fell From 6.32 Points to 0.13

A low long-term interest rate was one of the conditions for joining the euro. The Maastricht Treaty of 1992 asked a candidate for a rate at most two percentage points above that of the three members with the lowest inflation, next to limits on inflation, the budget deficit and the public debt. I measure how close a country came with the yield gap, which is a country's ten-year government bond yield minus Germany's in the same month. The ten-year yields of Italy, Spain and Germany from 1993 to 1999, with the gap in the second tab:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1993-01-01", end_date="1999-12-31")

yields = economics.get_long_term_interest_rate(countries=["Germany", "Italy", "Spain"], period="monthly", rounding=6)

# the gap with Germany, as a fraction (0.0632 is 6.32 percentage points)
gap = yields.sub(yields["Germany"], axis=0)
```
{% endcapture %}
{% include ft-chart.html id="euro-yields" src="/assets/data/article-charts.json" label="Ten-year government bond yields of Italy, Spain and Germany, monthly, 1993 to 1999" code=code_yields mcp="What was the monthly ten-year government bond yield of Germany, Italy and Spain from January 1993 to December 1999, and how large was the gap between the Italian and the German yield in each month?" %}

**Between April 1995 and December 1998 the Italian gap with Germany went from 6.32 percentage points to 0.13.** Spain's went from 5.00 points to 0.21 over the same months.

The Italian yield itself fell by 9.41 points, and the German one by 3.22, so about two thirds of what Italy gained came from closing the gap and one third from yields falling everywhere.

Most of it happened well before the launch. By December 1997 the Italian gap was 0.41 points, five months before the European Council chose the eleven members in May 1998. A yield gap between two currencies pays for three things: the chance of a devaluation, higher expected inflation, and the chance of a default. The lira had been pushed out of the European exchange rate mechanism in September 1992, and investors remembered it. A fixed date for a shared currency took away the first two, and the market priced what was left at almost nothing.

From 1999 to 2007 the Italian gap averaged 0.26 points and was never above 0.46 in any month, although the countries behind the bonds had very different public debts.

## The Euro Lost 30% Against the Dollar in 22 Months

On 31 December 1998 the conversion rates were [fixed for good](https://www.ecb.europa.eu/press/pr/date/1998/html/pr981231_2.en.html){:target="_blank"}: one euro was 1.95583 German marks, 1936.27 Italian lire or 6.55957 French francs. The euro was a currency for banks and markets first, and notes and coins followed on 1 January 2002. Its price in dollars from the first trading day to the end of 2008:

{% capture code_dollar %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2008-12-31")

exchange_rates = economics.get_exchange_rates(period="daily")

# the BIS quotes euros per US dollar: turn it around to dollars per euro
dollars_per_euro = (1 / exchange_rates["Euro Area"]).dropna()

first = dollars_per_euro.iloc[0]
low_day = dollars_per_euro.loc[:"2002-12-31"].idxmin()
fall = dollars_per_euro[low_day] / first - 1
back_at_first_value = dollars_per_euro.loc[low_day:][dollars_per_euro.loc[low_day:] >= first].index[0]
high_day = dollars_per_euro.idxmax()
```
{% endcapture %}
{% include ft-chart.html id="euro-dollar" src="/assets/data/article-charts.json" label="US dollars per euro, daily, 4 January 1999 to 31 December 2008" code=code_dollar mcp="Using the BIS daily exchange rates, how many euros did a US dollar cost on each day from 4 January 1999 to 31 December 2008, and on which days was the euro at its weakest and at its strongest against the dollar?" %}

**The euro started at $1.1790 on 4 January 1999 and was worth $0.8252 on 26 October 2000, a fall of 30.0%.** It closed below one dollar for the first time on 27 January 2000 and for the last time on 5 December 2002.

The central banks tried to stop it once the fall was well under way. On 22 September 2000 the European Central Bank bought euros together with the monetary authorities of the United States and Japan, [because of](https://www.ecb.europa.eu/press/pr/date/2000/html/pr000922.en.html){:target="_blank"} 'their shared concern about the potential implications of recent movements in the euro exchange rate for the world economy'. The euro rose from $0.8524 to $0.8890 that day and reached its low five weeks later.

The euro was back at its first-day value on 23 May 2003 and reached $1.5990 on 15 July 2008, almost twice its low. The exchange rate can't tell by itself why the euro fell so far in its first two years. The usual explanation is that money flowed to the United States, where growth and share prices were higher in 1999 and 2000, and I don't test that here.

## Prices Rose Twice as Fast in Spain as in Germany

With the exchange rates gone, the countries could differ only in what things cost at home. The European Central Bank set its first rate [at 3%](https://www.ecb.europa.eu/press/pr/date/1998/html/pr981222.en.html){:target="_blank"}, and that rate held in Dublin and Madrid as much as in Frankfurt. Consumer prices from 1998 to 2007, and in the second tab the policy rate minus each country's own inflation:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1998-01-01", end_date="2007-12-31")

countries = ["Germany", "Italy", "Spain", "Ireland"]

# consumer prices, 1998 = 100
prices = economics.get_consumer_price_index(countries=countries, period="yearly")
prices = prices / prices.iloc[0] * 100

inflation = economics.get_inflation_rate(countries=countries, period="yearly")
inflation.index = [int(str(year)) for year in inflation.index]
inflation = inflation.loc[1999:2007]

# the ECB's policy rate, averaged over the days of each year
policy_rate = economics.get_central_bank_policy_rate(period="daily")["Euro Area"].dropna()
policy_rate = policy_rate.groupby(policy_rate.index.year).mean().loc[1999:2007]

# what short-term money cost after each country's own inflation
policy_rate_minus_inflation = (-inflation).add(policy_rate, axis=0)
```
{% endcapture %}
{% include ft-chart.html id="euro-prices" src="/assets/data/article-charts.json" label="Consumer prices in Ireland, Spain, Italy and Germany, 1998 to 2007, and the ECB policy rate minus inflation" code=code_prices mcp="What was the yearly inflation rate of Germany, Italy, Spain and Ireland from 1999 to 2007, and how does each compare with the average policy rate of the European Central Bank in the same year?" %}

**From 1998 to 2007 consumer prices rose 31.9% in Spain and 14.4% in Germany.** Ireland's rose 39.0% and Italy's 22.2%. Before 1999 a difference like that would have ended in a devaluation of the peseta. Inside the euro it stayed in the price level, and Spanish goods and wages became more expensive next to German ones every year.

The single rate made the difference larger. The policy rate averaged 3.0% over the nine years from 1999 to 2007, and German inflation averaged 1.6%, which leaves a rough real interest rate of 1.4%.

In Spain inflation averaged 3.1% and in Ireland 3.4%, so the same policy rate was slightly below inflation on average and below it in five of the nine years in both countries. Money was cheapest where prices were rising fastest, and those were the countries that needed a higher rate.

## Germany's Surplus and Spain's Deficit Opened Together

A country that grows more expensive than its neighbours and can borrow cheaply buys more abroad than it sells. That shows up in the current account, which is trade in goods and services plus net income and transfers from abroad, as a share of GDP. The current accounts of Germany, Spain and Portugal from 1995 to 2007:

{% capture code_account %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2007-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["Germany", "Spain", "Portugal"])
```
{% endcapture %}
{% include ft-chart.html id="euro-current-account" src="/assets/data/article-charts.json" label="Current account balance of Germany, Spain and Portugal as a percentage of GDP, 1995 to 2007" code=code_account mcp="Using the Global Macro Database, what was the current account balance as a share of GDP of Germany, Spain and Portugal in each year from 1995 to 2007?" %}

**Spain's current account deficit went from 1.6% of GDP in 1998 to 9.4% in 2007, while Germany went from a deficit of 0.8% to a surplus of 6.6%.**

Portugal had a deficit of between 6.6% and 10.8% of GDP in every year from 1999 to 2007. A deficit of that size has to be borrowed, and inside the euro it could be borrowed in the country's own currency at almost the German rate. With the yield gap close to zero there was no price that warned anybody, so the lending went on for longer than it would have with a currency of its own. Mexico had shown what happens to a deficit of this kind [when foreign lenders stop while the exchange rate is fixed](/articles/tequila-crisis-1994). The data shows the two balances opening in the same years and does not prove that one caused the other. German wage restraint and Spanish house building both played a part, and I can't separate them with these series.

## Then and Now: The Gaps Came Back in 2011

The lending stopped after the financial crisis of 2008, and the bond market went back to pricing the countries one by one. The same yield gaps from 2007 to 2012, with the longer series from 1993 to 2025 in the second tab and the current accounts in the third:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1993-01-01", end_date="2025-12-31")

countries = ["Germany", "Italy", "Spain", "Portugal", "Greece"]

yields = economics.get_long_term_interest_rate(countries=countries, period="monthly", rounding=6)

# the gap with Germany from 1993 to 2025 (the second tab)
gap = yields.sub(yields["Germany"], axis=0)

# the first tab: the debt crisis, with each country's highest month and its level in that month
crisis = gap.loc["2007-01":"2012-12"]
highest_month = crisis.idxmax()
highest_gap = crisis.max()

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["Germany", "Spain", "Portugal"])
current_account = current_account.loc["2007":"2012"]
```
{% endcapture %}
{% include ft-chart.html id="euro-then-now" src="/assets/data/article-charts.json" label="Ten-year yield gap with Germany of Portugal, Spain and Italy, monthly, 2007 to 2012 and 1993 to 2025, and current account balances" code=code_then_now mcp="What was the monthly ten-year government bond yield of Germany, Italy, Spain, Portugal and Greece from January 1993 to December 2025, in which month between 2007 and 2012 was each country's gap with the German yield the largest, and how large was it in December 2025?" %}

**In November 2011 Italy paid 5.18 percentage points more than Germany, almost as much as in 1995.** Spain's gap reached 5.55 points in July 2012, Portugal's 12.03 points in January 2012 and that of Greece, which had joined the euro in 2001, 27.39 points in February 2012.

In 1995 the gap had paid for the risk of a devaluation. That risk was gone in 2011. What came back was the chance that a government would not pay, or that a country would leave the euro, which the market had priced at almost nothing for a decade. On 26 July 2012 Mario Draghi, the president of the European Central Bank, [said](https://www.ecb.europa.eu/press/key/date/2012/html/sp120726.en.html){:target="_blank"} that 'within our mandate, the ECB is ready to do whatever it takes to preserve the euro'. In September the bank announced that it could buy the bonds of countries in a support programme. In December 2012 the Italian gap was 3.24 points and the Spanish one 4.04.

Both came down further from there, although Italy's was back at 3.08 points in November 2018. In December 2025 it was 0.74 points, the smallest since September 2008, and Spain's was 0.46. For Italy that is almost three times the average of 0.26 points from 1999 to 2007.

The adjustment came without a devaluation. Spain's current account went from a deficit of 9.4% of GDP in 2007 to a surplus of 0.2% in 2012, in a country that could not make its exports cheaper through the exchange rate. Germany's surplus was 7.2% of GDP in that year.

In a currency union, a small yield gap says little about how alike the members are. The series that kept moving between 1999 and 2007 were the price levels and the current accounts, and those are the ones to watch when the yields have stopped telling the countries apart.


### Data and method

**Source:** the long-term interest rates of the OECD for the ten-year government bond yields of Germany, Italy, Spain, Portugal and Greece, monthly, 1993 to 2025; the Bank for International Settlements for the [US dollar exchange rate](https://data.bis.org/topics/XRU){:target="_blank"} of the euro, daily, 4 January 1999 to 31 December 2008, and for the [policy rate](https://data.bis.org/topics/CBPOL){:target="_blank"} of the European Central Bank, 1999 to 2007; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for consumer prices and inflation, 1998 to 2007, and for current account balances, 1995 to 2012.

**How the series is built:** the yields are monthly averages of daily yields on government bonds with about ten years to run. The exchange rate is the daily rate the BIS publishes, in euros per US dollar. Consumer prices and current accounts are yearly.

**What I did to it:** I subtracted the German yield from each country's yield, turned the exchange rate around to dollars per euro, set consumer prices to 100 in 1998, and averaged the policy rate over the days of each year before taking each country's inflation from it. Nothing else is adjusted.

**Limits:** monthly averages hide the worst days, so the highest gaps on single days were larger than the ones here. The policy rate minus inflation is a rough measure, because households and companies paid more than the policy rate and expected inflation is not the same as the inflation that came. The yearly figures show that prices, current accounts and yields moved in the same years, and they don't show which moved which. The dates and decisions of the central banks come from the sources cited.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Philip Lane, "[The European Sovereign Debt Crisis](https://www.aeaweb.org/articles?id=10.1257/jep.26.3.49){:target="_blank"}" (Journal of Economic Perspectives, 2012), on how the design of the euro and the imbalances before 2008 led to the crisis. European Central Bank, "[Determination of the euro conversion rates](https://www.ecb.europa.eu/press/pr/date/1998/html/pr981231_2.en.html){:target="_blank"}" (31 December 1998), for the rate of each of the eleven currencies. Mario Draghi, "[Verbatim of the remarks made at the Global Investment Conference in London](https://www.ecb.europa.eu/press/key/date/2012/html/sp120726.en.html){:target="_blank"}" (26 July 2012), for the speech that turned the yield gaps.

{% include ft-charts-script.html %}
