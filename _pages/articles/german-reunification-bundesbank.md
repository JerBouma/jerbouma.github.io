---
title: "German Reunification and the Bundesbank's 9.7% Rate"
seo_title: "German Reunification Economic Effects: The Bundesbank in Data"
date: 2034-02-28 15:00:00 +0100
last_modified_at: 2034-02-28
permalink: /articles/german-reunification-bundesbank
excerpt: "East Germany got the D-mark at one to one in July 1990, its industry halved within months and the west paid the bill with borrowed money. The Bundesbank held its rate near 10% until 1992, and France and the Netherlands paid even more after inflation."
description: "German reunification in data: the 1990 currency union at one to one, a swing to a current account deficit, inflation of 5% and a Bundesbank rate of 9.7% in 1992."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the summer of 1990 East Germans swapped their marks for D-marks at a rate that West Germany's central bank had warned against. What followed was a test of how far a central bank would go to protect its currency, and of who else had to pay for it."
cover:
  image: /assets/images/articles/german-reunification-bundesbank/cover.jpg
  alt: "Colour photograph from January 1990 of a Trabant with pieces of concrete laid out on its bonnet, parked in low sunlight in front of the graffiti-covered Berlin Wall near Potsdamer Platz, with a man in a light jacket standing beside it."
  credit: "Selling pieces of the Berlin Wall near Potsdamer Platz, January 1990, Rieste, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Mauerspecht1.jpg"
  position: "50% 60%"
  creator: "Rieste"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

At midnight on 30 June 1990 a branch of Deutsche Bank on Alexanderplatz in East Berlin opened its doors, and about 10,000 people came to celebrate.[^ghdi] From that night the D-mark was the only legal money in East Germany. The Bundesbank had flown and driven some 440 million banknotes across the border, and the next morning people queued outside banks, town halls and schools for their first notes.[^bbk] Three months later, on 3 October, the two German states became one.

What did it cost to give 16 million people the West's currency overnight, and who paid for it? Eastern industry lost half its output within months, the West paid the bill with borrowed money, and inflation rose to 5%. The Bundesbank kept its rate close to 10% until the summer of 1992, and the countries whose currencies were tied to the D-mark had to follow it at a time when their own prices were rising far more slowly. It shows what happens when the central bank of an anchor currency sets its rate for problems at home. This is that story in the daily policy rates of the Bank for International Settlements and the yearly figures of the Global Macro Database, from 1985 to 1997.

## One Mark for One Mark

Chancellor Helmut Kohl offered East Germany a monetary union on 6 February 1990, three months after the Berlin Wall had opened.[^bbk] Most of the argument that followed was about the rate. Under the terms the two governments agreed in May, wages, salaries, pensions and rents were converted at one East German mark for one D-mark, and so were savings up to 4,000 marks for most adults. Everything else went at two to one. On the official rate an East German mark had been worth a third of a D-mark, and on the black market a fifth or less.[^frbsf]

Savers did very well out of that. The factories did not, because they now paid the old wages in D-marks while their goods had to compete with western ones. In July 1990, the first month of the union, eastern industrial output fell by about a third, and by December production of goods was less than half its level of 1989.[^akerlof] The Bundesbank's president, Karl Otto Pöhl, had argued for a different course and resented that Kohl had made the offer without him. He resigned early, in 1991.[^pohl] The D-mark he had looked after came out of a currency reform of its own, the [one of 1948](/articles/german-currency-reform-1948), and the Bundesbank had spent decades building its reputation for keeping prices stable.

## The West Paid, and Germany Borrowed From Abroad

The east now needed money for pensions, unemployment pay, roads and phone lines, and almost all of it came from the west. At the same time East Germans spent their new D-marks on western cars and goods, which gave western firms a boom: the West German economy grew by about 5% in both 1990 and 1991. Germany had for years earned more abroad than it spent, and lent the difference to the rest of the world. Unity turned that around within two years:

{% capture code_bill %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio()
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["1985":"1997", "Germany"]

debt = economics.get_government_debt_to_gdp_ratio()
debt.index = debt.index.astype(str)
debt = debt.loc["1985":"1997", "Germany"]
```
{% endcapture %}
{% include ft-chart.html id="gru-bill" src="/assets/data/article-charts.json" label="Germany's current account balance and government debt as a share of GDP, yearly from 1985 to 1997" code=code_bill mcp="What were Germany's current account balance as a share of GDP and its government debt to GDP ratio in each year from 1985 to 1997 according to the Global Macro Database?" %}

**Germany went from a surplus of almost 5% of GDP in 1989 to a deficit in 1991, and it stayed in deficit for the rest of the decade.**

The current account is what a country earns abroad minus what it spends there, and a deficit means it borrows the difference. Next to that, the state borrowed at home. Government debt rose from about 40% of GDP in 1990 to almost 60% by 1997, a figure that includes the debts of the Treuhand, the agency that sold or closed the eastern state firms.

## Inflation Rose to 5%

A western economy that was already running at full speed now had millions of new customers and a government that spent more than it took in. Prices followed:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(period="yearly")
inflation.index = inflation.index.astype(str)

to_1997 = inflation.loc["1985":"1997", "Germany"]
to_2025 = inflation.loc["1985":"2025", "Germany"]
```
{% endcapture %}
{% include ft-chart.html id="gru-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Germany per year, 1985 to 1997 and 1985 to 2025" code=code_inflation mcp="What was the yearly inflation rate of Germany from 1985 to 2025 according to the Global Macro Database, in which year between 1985 and 1997 was it highest, and what was it in 2025?" %}

**German inflation went from about 1% in 1988 to 5.1% in 1992, the highest in ten years.**

For most countries 5% would not have been alarming. For the Bundesbank it was, because the law that set it up made protecting the value of the D-mark its task. Wage rises in the west and the east added to the pressure, and so did tax increases to pay for unity. Inflation came down only slowly, and it took until 1995 to get back under 2%.

For comparison, the only years since with higher German inflation came after the energy shock of 2022, when it reached almost 9%. In 2025 it was 2.3%.

## The Bundesbank Kept Its Rate Near 10%

The Bundesbank had started raising its rate in 1988, when the West German economy was growing fast, and it kept going after the union:

{% capture code_rate %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

policy_rate = economics.get_central_bank_policy_rate(period="daily")
policy_rate.index = policy_rate.index.astype(str)
bundesbank = policy_rate.loc["1988-01-01":"1994-12-31", "Germany"].dropna()
```
{% endcapture %}
{% include ft-chart.html id="gru-rate" src="/assets/data/article-charts.json" label="The Bundesbank's policy rate on business days from 1988 to 1994" code=code_rate mcp="What was the central bank policy rate of Germany in the daily BIS data from 1 January 1988 to 31 December 1994, what was it on 29 June 1990, and on which day was it highest?" %}

**The rate was already 7.8% on the eve of the currency union, and it peaked at 9.7% in July 1992.**

So most of the rise came before the union. The Bundesbank raised its rates in the boom of 1988 and 1989, and again after the Wall opened, when markets expected unity to be expensive. What the union did was keep them there. Instead of cutting when the world economy slowed in 1991, the Bundesbank pushed on, and on 16 July 1992 it raised its discount rate to 8.75%, the rate at which it lent to banks against bills, because money in Germany was growing far faster than its target.[^boe] My reading is that unity kept rates high for two more years. The data shows the timing, not the cause, and the boom of 1989 would have needed higher rates as well.

## Its Neighbours Paid Even More

Most of Western Europe had tied its currencies to the D-mark in the Exchange Rate Mechanism, and the Bundesbank, as the anchor, set its rate for Germany alone. A country that wanted to keep its currency in the band had to keep its own rate at least as high:

{% capture code_europe %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

policy_rate = economics.get_central_bank_policy_rate(period="daily")
policy_rate.index = policy_rate.index.astype("datetime64[ns]")
countries = ["Germany", "France", "Netherlands"]

month_end = policy_rate.loc["1988-01-01":"1994-12-31", countries].resample("ME").last()

inflation = economics.get_inflation_rate(period="yearly")
inflation.index = inflation.index.astype(str)

yearly_rate = policy_rate.loc["1988-01-01":"1996-12-31", countries].resample("YE").mean()
yearly_rate.index = yearly_rate.index.year.astype(str)
rate_after_inflation = yearly_rate - inflation.loc["1988":"1996", countries]

growth = economics.get_gross_domestic_product(inflation_adjusted=True, growth=True)
growth.index = growth.index.astype(str)
growth = growth.loc["1988":"1996", ["Germany", "France", "Italy"]]
```
{% endcapture %}
{% include ft-chart.html id="gru-europe" src="/assets/data/article-charts.json" label="Policy rates of Germany, France and the Netherlands at the end of each month from 1988 to 1994, the yearly policy rate minus inflation from 1988 to 1996 and real GDP growth of Germany, France and Italy from 1988 to 1996" code=code_europe mcp="What were the central bank policy rates of Germany, France and the Netherlands in the daily BIS data from 1988 to 1996, what was each country's yearly average rate minus its yearly inflation rate from the Global Macro Database, and what was real GDP growth of Germany, France and Italy in each of those years?" %}

**In 1992 the French policy rate was 7.1 percentage points above French inflation, against 4.3 points in Germany.**

That is the policy rate after inflation, the cost of money once rising prices are taken out. France and the Netherlands had their own prices under control, at less than 3% a year in 1992, and they still had to match a rate set to fight 5% in Germany. Britain left the mechanism on [Black Wednesday in September 1992](/articles/black-wednesday-1992), and Italy left with it. France and the Netherlands held on. In 1993 Germany, France and Italy all went into recession, and French unemployment climbed above one in ten of the labour force. Only after the Bundesbank started cutting in the autumn of 1992 could its neighbours cut too. My reading is that this lesson, a rate set in Frankfurt for Germany alone, is part of why the plan for a [single European currency](/articles/euro-introduction-1999) gave one central bank the job of setting a rate for all of its members.

## Then and Now: Hong Kong Followed the Fed in 2022

Hong Kong has tied its dollar to the American dollar since 1983, and it keeps its currency in a narrow band of 7.75 to 7.85 per dollar. Under that system its central bank, the Hong Kong Monetary Authority, sets its Base Rate by a fixed formula that follows the Federal Reserve.[^hkma] When the Fed started raising rates in March 2022 to fight American inflation of 8%, Hong Kong had to raise its own, while its prices were rising by about 2% a year:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

policy_rate = economics.get_central_bank_policy_rate(period="daily")
policy_rate.index = policy_rate.index.astype("datetime64[ns]")
countries = ["Hong Kong", "United States"]

daily = policy_rate.loc["2021-01-01":"2025-12-31", countries].dropna()

inflation = economics.get_inflation_rate(period="yearly")
inflation.index = inflation.index.astype(str)

yearly_rate = policy_rate.loc["2019-01-01":"2025-12-31", countries].resample("YE").mean()
yearly_rate.index = yearly_rate.index.year.astype(str)
rate_after_inflation = yearly_rate - inflation.loc["2019":"2025", countries]

growth = economics.get_gross_domestic_product(inflation_adjusted=True, growth=True)
growth.index = growth.index.astype(str)
growth = growth.loc["2019":"2025", countries]
```
{% endcapture %}
{% include ft-chart.html id="gru-hong-kong" src="/assets/data/article-charts.json" label="Policy rates of Hong Kong and the United States on business days from 2021 to 2025, the yearly policy rate minus inflation and real GDP growth from 2019 to 2025" code=code_then_now mcp="What were the central bank policy rates of Hong Kong and the United States in the daily BIS data from 2021 to 2025, what was each country's yearly average rate minus its yearly inflation rate from the Global Macro Database from 2019 to 2025, and what was their real GDP growth in those years?" %}

**Hong Kong's rate went from 0.5% to 5.75% in 16 months, and in 2023 it was more than 3 percentage points above Hong Kong's inflation, against less than 1 point in the United States.**

Like France in 1992, Hong Kong paid more for its money after inflation than the country whose central bank set the rate. Its economy shrank by almost 4% in 2022, a year of strict pandemic rules, and grew again from 2023, so the rates were not the only thing that hit it. The peg held, as the French franc did in 1993. At the end of 2025 the Base Rate was 4%, after the Fed's cuts.

For a professional, the series to watch in such a system are the policy rate of the pegged country minus its own inflation, next to the same figure for the anchor. When the gap stays wide while the pegged economy is weak, as in France in 1992 and Hong Kong in 2023, the peg costs output. Britain was forced out of its peg in 1992, while France held on and paid that cost, as Hong Kong did after 2022.

[^ghdi]: [German History in Documents and Images, "The Economic and Currency Union Takes Effect (July 1, 1990)", from the Tagesschau of 1 July 1990](https://germanhistorydocs.org/en/a-new-germany-1990-2023/the-economic-and-currency-union-takes-effect-july-1-1990.pdf){:target="_blank"}
[^bbk]: [Deutsche Bundesbank, "German monetary union: historical background" (2015)](https://www.bundesbank.de/en/tasks/topics/german-monetary-union-historical-background-666890){:target="_blank"}
[^frbsf]: [Federal Reserve Bank of San Francisco, "German Economic Unification", Weekly Letter, 29 June 1990](https://frbsf.org/publications/economics/letter/1990/el90-26.pdf){:target="_blank"}
[^akerlof]: [George Akerlof, Andrew Rose, Janet Yellen and Helga Hessenius, "East Germany in from the Cold: The Economic Aftermath of Currency Union", Brookings Papers on Economic Activity (1991)](https://www.brookings.edu/bpea-articles/east-germany-in-from-the-cold-the-economic-aftermath-of-currency-union/){:target="_blank"}
[^pohl]: [Der Tagesspiegel, "Der langjährige Bundesbank-Chef ist tot" (2014)](https://www.tagesspiegel.de/wirtschaft/der-langjahrige-bundesbank-chef-ist-tot-6905794.html){:target="_blank"}
[^boe]: [Bank of England, "The international environment", Quarterly Bulletin 1992 Q3](https://www.bankofengland.co.uk/quarterly-bulletin/1992/q3/the-international-environment-1992-q3){:target="_blank"}
[^hkma]: [Hong Kong Monetary Authority, "The HKMA's Response to the US Fed's Rate Hike", 17 March 2022](https://www.hkma.gov.hk/eng/news-and-media/press-releases/2022/03/20220317-4/){:target="_blank"}

### Data and method

**Source:** daily central bank policy rates from the [Bank for International Settlements](https://data.bis.org/){:target="_blank"}, 1988 to 1996 for Germany, France and the Netherlands and 2019 to 2025 for Hong Kong and the United States. Yearly inflation, real GDP, the current account balance and government debt as a share of GDP from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1985 to 2025.

**How the series is built:** the German policy rate is the Bundesbank's rate on its repurchase operations, the French one the lower of the Banque de France's two official rates, the Dutch one the rate on De Nederlandsche Bank's special advances, the Hong Kong one the Base Rate and the American one the middle of the Federal Reserve's target range. The German series of the Global Macro Database cover West Germany up to 1990 and the whole country from the early 1990s. Yearly inflation compares the average price level of a year with the year before.

**What I did to it:** the daily rates are shown on business days, and at the end of each month for the comparison of the three European countries. The rate after inflation is the average of a year's daily policy rates minus that year's inflation. Government debt and the current account are shown as published.

**Limits:** yearly figures hide what happened within a year, and the break from West Germany to the whole country falls in the middle of the period, so growth and debt around 1991 are not fully comparable. The rate after inflation uses inflation over the past year, while a borrower cares about the next one. The terms of the conversion, the fall in eastern output, the discount rate of July 1992 and the Hong Kong formula come from the sources, not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** George Akerlof, Andrew Rose, Janet Yellen and Helga Hessenius, "[East Germany in from the Cold: The Economic Aftermath of Currency Union](https://www.brookings.edu/bpea-articles/east-germany-in-from-the-cold-the-economic-aftermath-of-currency-union/){:target="_blank"}" (Brookings Papers on Economic Activity, 1991), on why the conversion at one to one hit eastern industry so hard. Barry Eichengreen and Charles Wyplosz, "[The Unstable EMS](https://www.brookings.edu/articles/the-unstable-ems/){:target="_blank"}" (Brookings Papers on Economic Activity, 1993), on how German rates after unity strained the Exchange Rate Mechanism.

{% include ft-charts-script.html %}
