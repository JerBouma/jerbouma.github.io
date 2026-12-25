---
title: "European Monetary System: Twenty Years Before the Euro"
seo_title: "European Monetary System History: 1979 to 1999 in Data"
date: 2035-07-03 15:00:00 +0200
last_modified_at: 2035-07-03
permalink: /articles/european-monetary-system-1979
excerpt: "In March 1979 eight countries tied their currencies to each other. In its first eight years the system changed its rates eleven times and the franc lost about a third against the D-mark, and then it held for twelve years until the euro."
description: "European Monetary System history in data: eleven realignments from 1979 to 1987, the franc's fall against the D-mark and how French and Italian inflation came down."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "After the dollar's fall of the late 1970s, a German chancellor and a French president wanted Europe's currencies to stop moving against each other. It took France a change of course and years of high interest rates to make it last."
cover:
  image: /assets/images/articles/european-monetary-system-1979/cover.jpg
  alt: "A black-and-white photograph of President Valéry Giscard d'Estaing of France and Chancellor Helmut Schmidt of West Germany seated side by side at a conference table, Schmidt turning to speak to Giscard, with a photographer behind them."
  credit: "Valéry Giscard d'Estaing and Helmut Schmidt at a meeting of the heads of government of the European Community in The Hague, 29 November 1976, photo by Hans Peters for Anefo, CC0 (Nationaal Archief, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Giscard_d%27Estaing_Helmut_Schmidt_1976_(cropped).jpg"
  position: "50% 30%"
  creator: "Hans Peters (Anefo)"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 13 March 1979 eight countries of the European Community tied their currencies to each other. Each had a central rate against the others and could move at most 2.25% either side of it, and the Italian lira 6%. When a currency reached the edge of its band, the central banks on both sides had to buy and sell to hold it there. Britain joined the European Monetary System as a whole but stayed out of this exchange rate mechanism.[^boe] The plan came from Helmut Schmidt and Valéry Giscard d'Estaing, who had watched the [dollar fall in 1977 and 1978](/articles/dollar-crisis-1978) and the D-mark rise against every European currency with it.

Did the pegs hold? In its first eight years the members changed their central rates eleven times, and six of those changes moved the franc down against the D-mark. After the last one, in January 1987, the franc hardly moved for twelve years, and French inflation came down to German levels. The system mattered because a fixed rate is in the end a promise about prices, and the countries that kept it had to bring their inflation into line with Germany's. I follow it with daily exchange rates from the Bank for International Settlements, interest rates from the OECD and yearly inflation from the Global Macro Database, from 1979 to 1998.

## Eleven Realignments in Eight Years

The rules allowed a way out. A country that could not hold its rate could ask the others for a new one, and all members had to agree on it, usually over a weekend when the markets were closed. This was called a realignment. The first came in September 1979, half a year after the start, when the D-mark was revalued. Then came two years of rising oil prices after the [Iranian revolution](/articles/oil-crisis-1979), with inflation in France and Italy far above Germany's, and the realignments came quickly: the lira was devalued in 1981, the franc in October 1981 and again in June 1982.[^bde] Each time the franc was devalued, the D-mark was revalued at the same time, so the franc's fall against the D-mark was larger than either change on its own:

{% capture code_currencies %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1979-01-01", end_date="1998-12-31")

dollar = economics.get_exchange_rates(countries=["Germany", "France", "Italy", "United Kingdom"], period="daily")
dollar.index = pd.PeriodIndex(dollar.index).to_timestamp()

# the value of each currency in D-marks, 13 March 1979 = 100
in_marks = pd.DataFrame({country: dollar["Germany"] / dollar[country] for country in ["France", "Italy", "United Kingdom"]})
in_marks = in_marks.loc["1979-03-13":"1998-12-31"]
in_marks = in_marks / in_marks.loc["1979-03-13"] * 100
weekly = in_marks.resample("W-FRI").last()
```
{% endcapture %}
{% include ft-chart.html id="ems-currencies" src="/assets/data/article-charts.json" label="The value of the French franc, the Italian lira and the pound sterling in D-marks, weekly from March 1979 to December 1998, 13 March 1979 = 100" code=code_currencies mcp="Using the daily BIS exchange rates against the US dollar, how many D-marks did a French franc, an Italian lira and a pound sterling buy on 13 March 1979, in January 1987 and on 31 December 1998?" %}

**By January 1987 the franc bought about a third fewer D-marks than in March 1979, and it hardly moved after that.**

The realignment of January 1987 was the last one of the 1980s. In the same eight years the pound, which floated outside the mechanism, lost a little less against the D-mark than the franc did, so the system did not stop the franc from falling. Inside it the fall came in a few agreed steps, and from 1987 the rate held. The Dutch guilder, which followed the D-mark closely from the start, ended the twenty years almost where it began. The lira lost more than half over the twenty years, and about a quarter of that loss came after it left the mechanism in September 1992 and floated for four years.

## France Chose the Franc in March 1983

When François Mitterrand became president in May 1981, his government raised wages, pensions and public spending to fight unemployment, at a time when Germany and the United States were doing the opposite. In 1982 French inflation was still above 11%, more than twice Germany's, and the franc was devalued twice in less than a year. In March 1983 the franc came under pressure for a third time. Part of the government wanted to leave the system and let the franc float. Mitterrand chose to stay. At a meeting in Brussels the Germans agreed to devalue the franc by only 2.5%, and in return they revalued the D-mark by 5.5%. Two days later the government announced new austerity measures to cut demand at home.[^fulla] Historians now point out that the first austerity measures had already come in June 1982, so March 1983 confirmed a turn more than it started one.[^fulla] It settled that France would keep its exchange rate and fit its policy to it:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1978-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries=["Germany", "France", "Italy"], period="yearly")
inflation.index = inflation.index.astype(str)

to_1998 = inflation.loc["1978":"1998"]
to_2025 = inflation.loc["1978":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="ems-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Germany, France and Italy, yearly, 1978 to 1998 and 1978 to 2025" code=code_inflation mcp="According to the Global Macro Database, what was the yearly consumer price inflation of Germany, France and Italy in each year from 1978 to 2025?" %}

**French inflation fell from more than 13% in 1980 and 1981 to about 3% by the late 1980s.**

Italy followed more slowly, from more than 20% in 1980 to about 6% by the end of the decade. A word of caution is due here. Inflation came down in Britain and the United States in the same years without any European peg, so the EMS was not the only reason. My reading is that it gave the French and Italian governments a fixed point to hold on to, and a cost they could see in the markets when they did not.

By 1998, the last year before the euro, inflation in the three countries was within about a point and a half of each other. In 2025 consumer prices rose 2.3% in Germany, 0.9% in France and 1.6% in Italy.

## Lenders Charged for the Doubt

A fixed rate is only as good as the market's belief in it. If lenders think the franc may be devalued, they ask a higher interest rate in francs than in D-marks to make up for the loss they expect. That gap is the price of the doubt. Economists Francesco Giavazzi and Marco Pagano saw the system in 1988 as a way for France and Italy to tie their own hands. By promising to hold the rate against the D-mark, their central banks borrowed some of the Bundesbank's reputation for low inflation. The gap shows how slowly lenders came to believe it:

{% capture code_rates %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1979-01-01", end_date="1998-12-31")

rates = economics.get_short_term_interest_rate(countries=["Germany", "France", "Italy"], period="monthly")
rates.index = rates.index.astype(str)

# the three-month rate minus Germany's
gap = pd.DataFrame({"France": rates["France"] - rates["Germany"], "Italy": rates["Italy"] - rates["Germany"]})
gap = gap.loc["1979-03":"1998-12"]
```
{% endcapture %}
{% include ft-chart.html id="ems-rates" src="/assets/data/article-charts.json" label="The three-month interest rate of France and of Italy minus Germany's, monthly from March 1979 to December 1998, in percentage points" code=code_rates mcp="According to the OECD, what was the monthly short-term interest rate of Germany, France and Italy from March 1979 to December 1998, and how far were the French and Italian rates above the German rate on average in 1983 and in 1998?" %}

**In 1983 French three-month rates were almost 7 points above Germany's, and by 1998 the gap was gone.**

The doubt did not go away in a straight line. After [German reunification](/articles/german-reunification-bundesbank) the Bundesbank raised its rates to hold down inflation at home, and every other member had to follow to keep its peg, in the middle of a recession. In September 1992 the pound and the lira left the mechanism, on the day that became known in Britain as [Black Wednesday](/articles/black-wednesday-1992). A year later, in August 1993, the members widened the bands to 15% either side, which left little of the fixed rates on paper.[^emi] The franc stayed close to its old central rate all the same, and on 31 December 1998 the currencies of eleven countries were [fixed for good](/articles/euro-introduction-1999) as the euro.

## Then and Now: Denmark Held Its Peg in 2015

Denmark was one of the eight founding members, and it kept its own currency when the euro started. It has tied the krone first to the D-mark and then to the euro since 1982, with a central rate of 7.46 kroner per euro.[^dn] In January 2015 the peg came under pressure from the other side: money flowed in. On 15 January the Swiss National Bank gave up its [minimum rate for the Swiss franc](/articles/swiss-franc-unpeg-2015), and a week later the European Central Bank announced that it would buy government bonds on a large scale. Investors bet that Denmark would let the krone rise as well. Danmarks Nationalbank cut its deposit rate four times in three weeks, to -0.75%, and bought foreign currency for kroner, more than 100 billion kroner in January alone:[^dn]

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2025-12-31")

dollar = economics.get_exchange_rates(countries=["Denmark", "Euro Area"], period="daily")
policy = economics.get_central_bank_policy_rate(countries=["Denmark", "Switzerland"], period="daily")
dollar.index = pd.PeriodIndex(dollar.index).to_timestamp()
policy.index = pd.PeriodIndex(policy.index).to_timestamp()

# kroner per euro, and the policy rates of Denmark and Switzerland
krone = (dollar["Denmark"] / dollar["Euro Area"]).dropna()
krone_2015 = krone.loc["2014-10-01":"2015-12-31"]
policy_2015 = policy.ffill().loc["2014-10-01":"2015-12-31"]
krone_monthly = krone.groupby(krone.index.strftime("%Y-%m")).mean()
```
{% endcapture %}
{% include ft-chart.html id="ems-krone" src="/assets/data/article-charts.json" label="Danish kroner per euro and the policy rates of Denmark and Switzerland, daily from October 2014 to December 2015, and kroner per euro by month from 1999 to 2025" code=code_then_now mcp="Using the daily BIS exchange rates, how many Danish kroner did a euro cost from October 2014 to December 2015 and on average in each month from 1999 to 2025, and what were the policy rates of Denmark and Switzerland from October 2014 to December 2015?" %}

**Through the pressure of 2015 the krone stayed within half a percent of its central rate.**

The pressure was the opposite of what France faced in the 1980s. A country defending a weak currency runs out of reserves, while a country defending a strong one can create as much of its own currency as it needs to sell, which is why Denmark could hold out. In both cases the peg had a cost. To hold it, Denmark had to give up setting its interest rate to suit the Danish economy, as France had in the 1980s. In December 2025 a euro cost 7.47 kroner on average. For any peg, the series that showed the strain in the EMS are the ones to watch: the interest rate gap with the anchor currency, the central bank's reserves, and whether inflation stays in line with the anchor's.

[^boe]: [Bank of England, "Intervention arrangements in the European Monetary System", Quarterly Bulletin, 1979](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1979/intervention-arrangements-in-the-european-monetary-system.pdf){:target="_blank"}
[^bde]: [Banco de España, "Exchange rate realignments, European Monetary System", from Commission of the European Communities data](https://www.bde.es/f/webbde/COM/eurosist/uem/ficheros/en/exchange_rate_realignments.pdf){:target="_blank"}
[^fulla]: [Mathieu Fulla, "The Neoliberal Turn that Never Was: Breaking with the Standard Narrative of Mitterrand's tournant de la rigueur", Contemporary European History, 2023](https://www.cambridge.org/core/journals/contemporary-european-history/article/neoliberal-turn-that-never-was-breaking-with-the-standard-narrative-of-mitterrands-tournant-de-la-rigueur/3778A0634A1F77EBC344DDB6D08227CC){:target="_blank"}
[^emi]: [European Monetary Institute, Annual Report 1994](https://www.ecb.europa.eu/pub/pdf/annrep/ar1994en.pdf){:target="_blank"}
[^dn]: [Danmarks Nationalbank, "Interest rate reduction", press release of 5 February 2015](https://www.nationalbanken.dk/en/news-and-knowledge/press/archive/2015/interest-rate-reduction-05-02-2015){:target="_blank"}

### Data and method

**Source:** daily exchange rates against the US dollar and daily central bank policy rates from the Bank for International Settlements; monthly three-month interest rates from the OECD; yearly consumer price inflation from the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025). The exchange rates and interest rates run from March 1979 to December 1998, the inflation from 1978 to 2025 and the Danish series from 1999 to 2025.

**How the series is built:** the BIS gives the currencies that became the euro in euros per dollar, converted at the fixed rates of 31 December 1998, which changes their units but not their rates against each other. The OECD's three-month rate is an interbank, money market or Treasury bill rate depending on the country, averaged over the month. The Danish policy rate is the rate on certificates of deposit.

**What I did to it:** the value of each currency in D-marks is its dollar rate divided by the D-mark's dollar rate, set to 100 on 13 March 1979 and taken at the end of each week. The interest rate gaps are the French and Italian rates minus the German rate. The krone per euro is the krone's dollar rate divided by the euro's, daily for 2014 and 2015 and averaged by month for 1999 to 2025.

**Limits:** France and Italy kept capital controls until about 1990, which held their interest rates below what an open market would have asked, so the gaps of the early 1980s understate the doubt. The dates and sizes of the realignments, the French decisions of 1983 and the Danish interventions come from the sources and not from the data, and my reading of why inflation fell is not something the data can prove.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the BIS, OECD and Global Macro Database series directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Francesco Giavazzi and Marco Pagano, "[The advantage of tying one's hands: EMS discipline and central bank credibility](https://doi.org/10.1016/0014-2921(88)90065-7){:target="_blank"}" (European Economic Review, 1988), the paper behind the idea that the system let France and Italy borrow the Bundesbank's reputation. Barry Eichengreen and Charles Wyplosz, "[The Unstable EMS](https://www.brookings.edu/articles/the-unstable-ems/){:target="_blank"}" (Brookings Papers on Economic Activity, 1993), on why the mechanism came under attack in 1992 and 1993.

{% include ft-charts-script.html %}
