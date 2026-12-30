---
title: "Italy's 2011 Bond Crisis: How Yields Passed 7%"
seo_title: "Italy Bond Crisis 2011: Why Yields Rose Above 7%"
date: 2037-04-07 15:00:00 +0200
last_modified_at: 2037-04-07
permalink: /articles/italy-bond-crisis-2011
excerpt: "In November 2011 Italy paid about 7% to borrow for ten years, five points more than Germany. A new government and cheap loans from the ECB brought the yield down for a few months, but it only stayed down after the summer of 2012."
description: "Italy's 2011 bond crisis explained: why the 10-year yield rose above 7% in November, what Monti and the ECB did to bring it down, and how 2018 compares."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the summer of 2011 the euro crisis reached the third-largest economy of the currency. By November Italy had a new prime minister, and the question was whether a change of government would be enough."
cover:
  image: /assets/images/articles/italy-bond-crisis-2011/cover.jpg
  alt: "The pale stone front of Palazzo Chigi in Rome at dusk, with lit windows, the Italian and European flags above the main door and people walking across the square in front."
  credit: "Facciata di Palazzo Chigi, the seat of Italy's prime minister, Rome, March 2009, Arepo, public domain (Wikimedia Commons, resized)"
  link: "https://commons.wikimedia.org/wiki/File:PalazzoChigi.jpeg"
  position: "50% 55%"
  creator: "Arepo"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the evening of 8 November 2011 a vote in the Italian parliament showed that Silvio Berlusconi no longer had a majority. He told the president that he would resign as soon as parliament had passed the budget law. The next morning LCH Clearnet, the largest clearing house in Europe, asked for more collateral from banks that borrowed against Italian government bonds, a step that had come shortly before Ireland and Portugal asked for rescue loans. By the end of the day Italy's ten-year yield was well above 7%.[^ft]

How did Italy's borrowing costs rise above 7%, and what brought them down? Investors stopped trusting that a country with a large debt and a decade of almost no growth would get its finances in order, and in November Italy paid about five percentage points more than Germany to borrow for ten years. A new government and cheap three-year loans from the European Central Bank (ECB) brought the yield down to about 5% by the spring of 2012, but it climbed back within months and only stayed down after the ECB promised to stand behind the euro that summer. It matters because a government that borrows in a currency it can't print can see its yield rise on fear alone, and the higher rate then makes the fear more justified. I follow it in the OECD's government bond yields, the ECB's policy rate as published by the Bank for International Settlements and the Global Macro Database, from 1995 to 2025.

## Italy Paid Five Points More Than Germany

The price a government pays to borrow is the yield on its bonds. Within the euro the clearest way to read it is the gap with Germany, whose bonds investors treat as the safest in the currency. In the first years of the euro Italy paid only about a quarter of a percentage point more. After the Greek crisis began, in 2010, the gap widened to about one and a half points. Then, in the summer of 2011, Italy's yield and Germany's went in opposite directions:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2025-12-31")

yields = economics.get_long_term_interest_rate(countries=["Germany", "Italy"], period="monthly", rounding=6)

# the gap with Germany in percentage points, and the month in which it was widest
gap = yields["Italy"] - yields["Germany"]
widest_month = gap.idxmax()
yields_to_2014 = yields.loc["2008-01":"2014-12"]
```
{% endcapture %}
{% include ft-chart.html id="ibc-yields" src="/assets/data/article-charts.json" label="Ten-year government bond yields of Italy and Germany, monthly, 2008 to 2014 and 2008 to 2025" code=code_yields mcp="According to the OECD, what was the monthly ten-year government bond yield of Italy and Germany from January 2008 to December 2025, and in which month was the gap between the Italian and the German yield the widest?" %}

**In November 2011 Italy paid about 7% to borrow for ten years, and Germany less than 2%.**

The turn came in July. Berlusconi's government was arguing in public over its own package of budget cuts, while the euro countries were working out a second rescue for Greece. On 21 July they agreed that private holders of Greek bonds would take a loss, the first time since the euro started that owning the bonds of a member country could cost money. Investors who sold Italian bonds bought German ones, so in the same currency one government's cost of borrowing rose while the other's fell.

The gap closed again in the years after the crisis. In December 2025 Italy paid about 3.5% to borrow for ten years, less than a point more than Germany and about the same as France.

## The Debt Was Old, the Growth Was Missing

Italy had lived with a large debt for a long time. At about 119% of GDP in 2011, it was the same share of the economy as in 1995, when Italy was preparing to join the euro, and unlike Greece its government took in more than it spent before paying interest. The weak spot was the economy that had to carry the debt. Over the first decade of the euro Italy hardly grew:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2011-12-31")

real_gdp = economics.get_gross_domestic_product(countries=["Italy", "Germany", "France"], inflation_adjusted=True)
debt = economics.get_government_debt_to_gdp_ratio(countries=["Italy", "Germany"])

# real GDP with 2000 = 100
real_gdp = real_gdp.loc["2000":"2011"]
real_gdp = real_gdp / real_gdp.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="ibc-growth" src="/assets/data/article-charts.json" label="Real GDP of Italy, Germany and France with 2000 = 100, 2000 to 2011, and government debt of Italy and Germany as a share of GDP, 1995 to 2011" code=code_growth mcp="According to the Global Macro Database, what was the real GDP of Italy, Germany and France in each year from 2000 to 2011, and what was the government debt to GDP ratio of Italy and Germany in each year from 1995 to 2011?" %}

**By 2011 Italy's economy was only about 4% larger than in 2000 after inflation, while Germany's had grown by about 13%.**

A debt is carried by the income of the country that owes it. When the economy grows, the same debt becomes a smaller share of it over time, and when it doesn't, every year of interest adds to the burden. Italy's debt had fallen from about 119% of GDP in 1995 to about 104% in 2007, and the financial crisis undid that fall in two years. With no growth there was no room for error. A higher yield would only reach the budget slowly, as old bonds came due and were replaced by new ones at the higher rate. Even so, a country that rolls over a large debt every year can't live with 7% for long.

There was a second reason for the worry. Much of the debt was held by Italian banks, so every fall in the price of government bonds weakened the banks, and weaker banks made investors wonder whether the government would have to support them as well. That loop between banks and government had just broken Ireland. The data shows the timing, and the reasons are my reading of what investors and officials said at the time.

## The ECB Bought Bonds and Asked for Reforms

In the spring and summer of 2011 the ECB, led by Jean-Claude Trichet, raised its interest rate twice because oil prices had pushed up inflation. In early August Trichet and Mario Draghi, then the governor of the Bank of Italy, wrote to Berlusconi with a list of reforms they expected: to pensions, the labour market and the date for balancing the budget. The letter was meant to stay private, but it was published in an Italian newspaper that autumn. On 7 August the ECB said it welcomed the measures that Italy and Spain had announced and that it would "actively implement" its programme of buying government bonds.[^smp] The purchases held the yield down only for a short while:

{% capture code_ecb %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2013-12-31")

italy = economics.get_long_term_interest_rate(countries="Italy", period="monthly", rounding=6)
policy_rate = economics.get_central_bank_policy_rate(countries="Euro Area", period="daily")

# the policy rate at the end of each month, next to the monthly average yield
policy_rate = policy_rate.groupby(policy_rate.index.astype(str).str[:7]).last()
```
{% endcapture %}
{% include ft-chart.html id="ibc-ecb" src="/assets/data/article-charts.json" label="Italian ten-year government bond yield and the ECB policy rate, monthly, 2010 to 2013" code=code_ecb mcp="What was the monthly ten-year government bond yield of Italy from January 2010 to December 2013 according to the OECD, and on which days did the policy rate of the Euro Area change in that period according to the BIS?" %}

**The ECB raised its rate twice in 2011 while the yield Italy paid rose by more than two percentage points.**

The bank attached conditions because it did not want its purchases to take away the pressure that pushed governments to reform, so it bought bonds while it waited for Rome to act. When the government in Rome hesitated and softened its measures, the yield went back up, and by November it was higher than before the purchases began. Draghi took over from Trichet on 1 November, and in his first two months the bank cut its rate back to where it had been at the start of the year.

## A New Government Bought Time, at a Cost

Berlusconi resigned on 12 November, once the budget law had passed. Four days later Mario Monti, an economist and former European commissioner, was sworn in at the head of a government of experts, most of them professors, bankers and senior civil servants.[^governo] Within three weeks his government raised the retirement age, brought back a tax on people's own homes and tightened the budget further. On 8 December the ECB announced that it would lend banks money for three years, far longer than usual.[^ltro] Banks borrowed about a trillion euros in two rounds, in December and February, and Italian and Spanish banks used part of it to buy bonds of their own governments.

Together that brought Italy's yield down to about 5% by March 2012, but only for a few weeks. In the spring the worry moved to Spain and its banks, and by July Italy paid about 6% again. The yield only came down for good after Draghi's promise in London that summer ([whatever it takes](/articles/whatever-it-takes-draghi)). Meanwhile the budget cuts landed on an economy that was already weak:

{% capture code_cost %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2007-01-01", end_date="2025-12-31")

unemployment = economics.get_unemployment_rate(countries=["Italy", "Germany"], period="monthly")
unemployment = unemployment.loc["2008-01":"2016-12"]

# real GDP with 2007 = 100
real_gdp = economics.get_gross_domestic_product(countries=["Italy", "Germany"], inflation_adjusted=True)
real_gdp = real_gdp / real_gdp.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="ibc-cost" src="/assets/data/article-charts.json" label="Unemployment rate of Italy and Germany, monthly, 2008 to 2016, and real GDP with 2007 = 100, 2007 to 2025" code=code_cost mcp="What was the monthly unemployment rate of Italy and Germany from January 2008 to December 2016, and what was the real GDP of Italy and Germany in each year from 2007 to 2025?" %}

**Unemployment in Italy rose from about 8% of the labour force in mid-2011 to 13% in late 2014.**

Italy went into its second recession since 2008, while unemployment in Germany kept falling. Monti's government lasted until the spring of 2013, and its cuts were unpopular by then. I think this is the hardest part of such a crisis, because the measures that calm the bond market in the short run make the economy smaller, and the economy is what carries the debt. Italy's output after inflation only got back above its 2007 level in 2023.

## Then and Now: In 2018 Italy's Gap Rose on Its Own

In June 2018 a new government took office in Rome, formed by two parties that had campaigned against the budget rules of the euro. That autumn it planned a deficit of 2.4% of GDP for 2019, far more than the previous government had promised. On 23 October the European Commission, for the first time, rejected the draft budget of a euro country and asked for a new one, because it found a "particularly serious non-compliance" with what the countries had agreed.[^commission] In December Rome lowered its deficit target to about 2% and the Commission did not open a procedure. Measured from the last calm month before each rise, the gap with Germany moved much as in 2011, only less far:

{% capture code_2018 %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2011-01-01", end_date="2020-12-31")

yields = economics.get_long_term_interest_rate(countries=["Germany", "Italy", "Spain"], period="monthly", rounding=6)
gap = yields[["Italy", "Spain"]].sub(yields["Germany"], axis=0)

# 24 months from the last calm month: May 2011 and April 2018
from_2011 = gap["Italy"].loc["2011-05":"2013-05"].reset_index(drop=True)
from_2018 = gap["Italy"].loc["2018-04":"2020-04"].reset_index(drop=True)
gaps_2018 = gap.loc["2017-01":"2019-12"]
```
{% endcapture %}
{% include ft-chart.html id="ibc-2018" src="/assets/data/article-charts.json" label="Italian ten-year yield minus the German yield by months from May 2011 and from April 2018, and the gaps of Italy and Spain with Germany, monthly, 2017 to 2019" code=code_2018 mcp="According to the OECD, how much higher was the monthly ten-year government bond yield of Italy and of Spain than that of Germany from May 2011 to May 2013 and from January 2017 to December 2019?" %}

**In 2018 Italy's gap with Germany rose to about three percentage points, while Spain's rose by only about half a point.**

In 2011 the fear was about the euro itself, so Spain's gap with Germany widened together with Italy's, by about two points between May and November. In 2018 investors saw a quarrel between one government and Brussels, and the ECB had shown in 2012 that it would act if a run spread. Italy's gap narrowed after the deal in December and fell further when that government broke up in the summer of 2019. For a country in Italy's position, the series I would watch are the gap with Germany, whether the gaps of other countries move with it, and the growth of the economy in euros against the interest rate on the debt. In 2018 only Italy's gap moved, which is what kept it a dispute about one country's budget.

[^ft]: [The Irish Times, Contagion fears as Italian bond sell-off sparks fall, 10 November 2011](https://www.irishtimes.com/news/contagion-fears-as-italian-bond-sell-off-sparks-fall-1.9568){:target="_blank"}
[^smp]: [European Central Bank, Statement by the President of the ECB, 7 August 2011](https://www.ecb.europa.eu/press/pr/date/2011/html/pr110807.en.html){:target="_blank"}
[^governo]: [Governo Italiano, I governi nelle legislature: Governo Monti, from 16 November 2011 to 27 April 2013](https://www.governo.it/it/i-governi-dal-1943-ad-oggi/i-governi-nelle-legislature/192){:target="_blank"}
[^ltro]: [European Central Bank, ECB announces measures to support bank lending and money market activity, 8 December 2011](https://www.ecb.europa.eu/press/pr/date/2011/html/pr111208_1.en.html){:target="_blank"}
[^commission]: [European Commission, Opinion of 21 November 2018 on the revised Draft Budgetary Plan of Italy, C(2018) 8028, referring to its Opinion of 23 October 2018](https://www.parlament.gv.at/dokument/XXVI/EU/43950/imfname_10858651.pdf){:target="_blank"}

### Data and method

**Source:** the 10-year government bond yields of Italy, Germany, Spain and France are the OECD's monthly long-term interest rates, 2008 to 2025. The ECB policy rate is from the central bank policy rates of the Bank for International Settlements, daily. Real GDP and government debt are from the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025), yearly, and unemployment is Eurostat's harmonised monthly rate.

**How the series is built:** the yields are monthly averages of daily yields, so single days went higher than the chart shows. The policy rate is the ECB's main refinancing rate in 2010 to 2013, dated from the day each change took effect. Government debt is the gross debt of all levels of government as a share of nominal GDP.

**What I did to it:** the gap is the Italian or Spanish yield minus the German one, in percentage points. The policy rate is the rate at the end of each month. Real GDP is set to 100 in 2000 and in 2007. For the comparison with 2018 I set the two episodes side by side by months from the last calm month, May 2011 and April 2018, and kept 24 months of each.

**Limits:** the data shows when yields rose and fell, not why. How much of the fall in the spring of 2012 came from the new government and how much from the ECB's loans can't be told apart in monthly yields, and the explanations in the text are my reading of the events.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the OECD, BIS, Eurostat and Global Macro Database series directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Fabian Eser and Bernd Schwaab, "[Evaluating the impact of unconventional monetary policy measures: Empirical evidence from the ECB's Securities Markets Programme](https://doi.org/10.1016/j.jfineco.2015.06.003){:target="_blank"}" (Journal of Financial Economics, 2016), on what the bond purchases of 2010 to 2012 did to yields. Arvind Krishnamurthy, Stefan Nagel and Annette Vissing-Jorgensen, "[ECB Policies Involving Government Bond Purchases: Impact and Channels](https://www.nber.org/papers/w23985){:target="_blank"}" (Review of Finance, 2018), which splits the effect of the purchases, the three-year loans and the 2012 promise on Italian and Spanish yields.

{% include ft-charts-script.html %}
