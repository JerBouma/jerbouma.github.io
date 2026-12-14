---
title: "The Euro's Introduction in 1999: Eleven Currencies, One Rate"
seo_title: "Euro Introduction 1999: Economic Effects on Yields and Prices"
date: 2027-01-05 15:00:00 +0100
last_modified_at: 2027-01-05
permalink: /articles/euro-introduction-1999
excerpt: "On 1 January 1999 eleven European countries gave up their own money for the euro. For years it seemed to suit all of them, until lenders began to tell the countries apart again."
description: "The euro's introduction in 1999 and its economic effects: Italy's yield gap with Germany fell from 6.32 points to 0.13 and the euro lost 30% against the dollar."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "At the end of the 1990s eleven countries with very different pasts agreed to share one currency and one interest rate. The bond market believed in it before anybody had paid with a euro."
cover:
  image: /assets/images/articles/euro-introduction-1999/cover.jpg
  alt: "Two glass office towers seen from the street against a cloudy sky: the Eurotower in Frankfurt, where the European Central Bank had its seat when the euro was introduced."
  credit: "The Eurotower in Frankfurt, the seat of the European Central Bank when the euro was introduced, October 2017, Szilas, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Eurotower,_Frankfurt,_2017-10-13-3.jpg"
  position: "50% 40%"
  creator: "Szilas"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Bankers and traders all over Europe [worked through the New Year weekend](https://www.csmonitor.com/1999/0106/p5s1.html){:target="_blank"} of 1999. Bonds and bank balances in marks, francs, lire and pesetas had to be turned into a currency that had not existed a week before. The rates at which that happened had been [fixed for good](https://www.ecb.europa.eu/press/pr/date/1998/html/pr981231_2.en.html){:target="_blank"} on the last day of December, and when the markets opened on Monday morning, eleven countries shared the euro.

It had taken ten years to get there. In 1989 a committee led by Jacques Delors, the president of the European Commission, [drew up a plan in three steps](https://www.ecb.europa.eu/ecb/history-arts-culture/history/emu/html/index.en.html){:target="_blank"}, and in February 1992 the governments signed a treaty about it in the Dutch city of Maastricht. The countries that joined gave up more than their banknotes. A country with its own currency can set its own interest rate, and it can let its currency fall when it has become too expensive for its customers abroad. What happens to countries as different as Germany, Italy and Spain when they can no longer do either?

## Italy Had a Lot to Prove

For a long time many people [did not expect](https://www.business-standard.com/article/specials/lira-lines-up-for-the-start-197061901061_1.html){:target="_blank"} Italy to be there on the first day. In September 1992, seven months after the signing in Maastricht, the lira had been [forced out of the Exchange Rate Mechanism](https://www.irishtimes.com/business/italy-s-fiscal-stamina-is-the-emu-issue-1.41360){:target="_blank"}, the agreement that kept European currencies close to each other in value, and it kept losing value until the spring of 1995. Whoever lent money to the Italian government in lire wanted to be paid for the risk that those lire would be worth less later on.

The treaty asked for low inflation, a small budget deficit, a limited public debt and a long-term interest rate close to that of the members with the lowest inflation. Italy was a long way off, with a deficit more than twice as large as allowed. What Italy, Spain and Germany paid to borrow for ten years, with the gap between them in the second tab:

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

**In April 1995 Italy paid over six percentage points more than Germany, and by the end of 1998 that gap had almost disappeared.**

A good part of that story is about Romano Prodi, who became prime minister in 1996 with the promise to take Italy into Europe. That September he had a [stormy meeting](https://www.irishtimes.com/business/italy-s-fiscal-stamina-is-the-emu-issue-1.41360){:target="_blank"} in Valencia with his Spanish colleague José María Aznar, and it convinced him that Italy had to join at the start. He went back to Rome and pushed a much tougher budget through parliament, including a one-off income tax that became known as the 'eurotax'. In November the lira was back in the Exchange Rate Mechanism.

Investors drew their own conclusion. If the lira was going to disappear, it could no longer be devalued, and there was less and less reason to ask for extra interest. That also helped Italy to qualify, because a government with a large debt [saves a lot of money](https://www.pbs.org/wgbh/commandingheights/lo/countries/it/it_money.html){:target="_blank"} when its interest rate falls. Yields came down in Germany as well in these years, but most of what Italy gained came from the gap. When the European leaders [chose the eleven members](https://www.ecb.europa.eu/ecb/history-arts-culture/history/emu/html/index.en.html){:target="_blank"} in May 1998, the bond market had already made up its mind.

## A Warm Welcome, Then a Long Slide

On the first trading day share prices jumped across the continent, and '[Euro-phoria](https://www.csmonitor.com/1999/0106/p5s1.html){:target="_blank"}' was the word on the front pages the next morning. Commentators were already worried about what a rival to the dollar would do to the friendship with the United States. In the currency market itself it was [a quiet day](https://www.rferl.org/a/1090266.html){:target="_blank"}, with dealers who preferred to wait and see. What a euro was worth in dollars over its first ten years:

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

**In less than two years the euro lost 30% of its value against the dollar.**

The usual explanation is that the money went to the United States, where the economy grew faster and the internet boom was pushing up share prices. I don't test that here, and the exchange rate alone can't tell. By September 2000 the European Central Bank was worried enough to buy euros together with the United States and Japan, because of their '[shared concern](https://www.ecb.europa.eu/press/pr/date/2000/html/pr000922.en.html){:target="_blank"}' about what the weak euro could do to the world economy. It helped only briefly, and the euro reached its lowest point five weeks later.

Most people had still not held a euro at that point, since it only existed on paper, in bank accounts and on the financial markets. The notes and coins came in January 2002, by then in twelve countries because Greece had joined. The changeover itself [went quickly](https://www.ecb.europa.eu/euro/changeover/2002/html/index.en.html){:target="_blank"}, and within a week more than half of all cash payments were made in euros. The exchange rate recovered as well. By the spring of 2003 the euro was back where it had started, and it kept rising until the summer of 2008.

## One Interest Rate for Madrid, Dublin and Frankfurt

Within the euro area another problem was building up. From the first day the European Central Bank set [one interest rate](https://www.ecb.europa.eu/press/pr/date/1998/html/pr981222.en.html){:target="_blank"} for everybody, while the countries were in a very different state. Germany was called '[the sick man of Europe](https://www.aeaweb.org/articles?id=10.1257/jep.28.1.167){:target="_blank"}', with little growth and rising unemployment. Spain was building, and at the peak it started [more new homes](https://carnegieendowment.org/research/2010/05/can-spain-overcome-the-aegean-flu){:target="_blank"} in a year than Germany, France, Italy and the United Kingdom together. What happened to prices in the shops, and in the second tab what the central bank's rate was worth after each country's own inflation:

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

**From 1998 to 2007 prices rose by almost a third in Spain, more than twice as much as in Germany.**

A central bank normally raises its rate when an economy runs too hot and lowers it when an economy is struggling. This one had to look at the euro area as a whole, so its rate was rather high for Germany and far too low for Spain and Ireland. In about half of these years it was below inflation in both countries, which means that short-term money cost next to nothing once you take the rising prices into account. Money was cheapest exactly where prices were already rising the fastest.

In the old days the peseta would probably have been devalued at some point, and Spanish goods would have been cheap again for foreigners. Inside the euro that way out was closed. Spanish wages and prices simply became higher and higher next to German ones.

## The Money for the Boom Came From Abroad

A country that spends more than it earns has to borrow the difference from others. That is what the current account shows, the balance of what a country earns from and pays to the rest of the world. For Germany, Spain and Portugal, as a share of the size of the economy:

{% capture code_account %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2007-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["Germany", "Spain", "Portugal"])
```
{% endcapture %}
{% include ft-chart.html id="euro-current-account" src="/assets/data/article-charts.json" label="Current account balance of Germany, Spain and Portugal as a percentage of GDP, 1995 to 2007" code=code_account mcp="Using the Global Macro Database, what was the current account balance as a share of GDP of Germany, Spain and Portugal in each year from 1995 to 2007?" %}

**In 2007 alone Spain borrowed more than 9% of its GDP from abroad.**

Germany went in the opposite direction. It earned far more from other countries than it paid to them, and a country with such a surplus lends the difference out. Portugal had a large deficit year after year. In Spain wages [rose faster](https://carnegieendowment.org/research/2010/05/can-spain-overcome-the-aegean-flu){:target="_blank"} than the output of its workers, while in Germany the two kept roughly the same pace. German wage restraint and Spanish house building both played a part in this, and with these figures I can't say how much each of them did.

Other countries have been in this position before. Mexico lived on foreign money while its exchange rate was held in place, until the lenders [lost their patience in 1994](/articles/tequila-crisis-1994). Investors usually ask for a higher interest rate when a country borrows this much, and that serves as a warning. In the euro area the warning did not come, because lenders treated Spanish, Portuguese and Italian bonds as nearly the same thing as German ones.

## Then and Now: Lenders Told the Countries Apart Again

That ended in October 2009, a year after the financial crisis had made lenders nervous everywhere. A new government in Greece looked at the books and found that the budget deficit was [more than three times as large](https://www.esm.europa.eu/publications/safeguarding-euro/runaway-train-greece-sounds-alarm){:target="_blank"} as its predecessor had reported. George Papaconstantinou, the finance minister, later called it 'a runaway train'. Greece needed a rescue in the spring of 2010, Ireland and Portugal had to ask for help after that, and investors began to wonder who would be next. The extra interest that Portugal, Spain and Italy paid in those years, with the longer history in the second tab and the current accounts in the third:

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

**By November 2011 the gap between Italy and Germany was as wide as it had been in the days of the lira.**

That month Silvio Berlusconi [resigned as prime minister](https://www.aljazeera.com/news/2011/11/13/berlusconi-quits-as-pm-of-debt-ridden-italy){:target="_blank"}, and hundreds of people gathered in Rome to show that they approved. In the 1990s lenders had feared a cheaper lira. Now they feared that a government would not pay them back, or that a country would leave the euro altogether.

The turn came in the summer of 2012, when Mario Draghi, the president of the European Central Bank, told an audience of investors in London that the bank was ready '[to do whatever it takes to preserve the euro](https://www.ecb.europa.eu/press/key/date/2012/html/sp120726.en.html){:target="_blank"}'. In September the bank said that it could buy the bonds of countries in trouble [without a limit set in advance](https://www.ecb.europa.eu/press/pr/date/2012/html/pr120906_1.en.html){:target="_blank"}, provided they accepted strict conditions. The gaps became smaller after that, with another scare for Italy in 2018. In December 2025 Italy paid about 0.7 percentage points more than Germany, which is little, although it is more than in the calm years before the crisis.

Spain had to become cheaper without a peseta to devalue. By 2012 it no longer borrowed from abroad, but this came with a recession, and at the end of that year [one in four](https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/mineco/paginas/2013/240113EPA.aspx){:target="_blank"} Spaniards who wanted to work had no job. When countries share a currency, similar interest rates say very little about how similar their economies are. I would look at their prices and at what they borrow from each other, because that is where the differences went.


### Data and method

**Source:** the long-term interest rates of the OECD for the ten-year government bond yields of Germany, Italy, Spain, Portugal and Greece, monthly, 1993 to 2025; the Bank for International Settlements for the [US dollar exchange rate](https://data.bis.org/topics/XRU){:target="_blank"} of the euro, daily, 4 January 1999 to 31 December 2008, and for the [policy rate](https://data.bis.org/topics/CBPOL){:target="_blank"} of the European Central Bank, 1999 to 2007; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for consumer prices and inflation, 1998 to 2007, and for current account balances, 1995 to 2012.

**How the series is built:** the yields are monthly averages of daily yields on government bonds with about ten years to run. The exchange rate is the daily rate the BIS publishes, in euros per US dollar. Consumer prices and current accounts are yearly.

**What I did to it:** I subtracted the German yield from each country's yield, turned the exchange rate around to dollars per euro, set consumer prices to 100 in 1998, and averaged the policy rate over the days of each year before taking each country's inflation from it. Nothing else is adjusted.

**Limits:** monthly averages hide the worst days, so the highest gaps on single days were larger than the ones here. The policy rate minus inflation is a rough measure, because households and companies paid more than the policy rate and expected inflation is not the same as the inflation that came. The yearly figures show that prices, current accounts and yields moved in the same years, and they don't show which moved which. The dates and decisions of the central banks come from the sources cited.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Philip Lane, "[The European Sovereign Debt Crisis](https://www.aeaweb.org/articles?id=10.1257/jep.26.3.49){:target="_blank"}" (Journal of Economic Perspectives, 2012), on how the design of the euro and the imbalances before 2008 led to the crisis. European Central Bank, "[Determination of the euro conversion rates](https://www.ecb.europa.eu/press/pr/date/1998/html/pr981231_2.en.html){:target="_blank"}" (31 December 1998), for the rate of each of the eleven currencies. Mario Draghi, "[Verbatim of the remarks made at the Global Investment Conference in London](https://www.ecb.europa.eu/press/key/date/2012/html/sp120726.en.html){:target="_blank"}" (26 July 2012), for the speech that turned the yield gaps.

{% include ft-charts-script.html %}
