---
title: "Euro Convergence Trade: When Greece Borrowed Like Germany"
seo_title: "Euro Bond Yield Convergence: The Trade Before the Euro Crisis"
date: 2035-05-08 15:00:00 +0200
last_modified_at: 2035-05-08
permalink: /articles/euro-convergence-trade
excerpt: "As the euro drew near, Italian, Spanish and later Greek bond yields fell to German levels. For years lenders charged Greece barely more than Germany, until in February 2012 the gap was about 27 percentage points."
description: "The euro convergence trade explained: how Italian, Spanish and Greek bond yields fell to German levels before the euro, stayed there, and split apart from 2010."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the second half of the 1990s investors bet that southern Europe would soon borrow like Germany. They were right, and for most of the next decade they put almost no price on the difference between the two."
cover:
  image: /assets/images/articles/euro-convergence-trade/cover.jpg
  alt: "Group photograph of the European Union's heads of state and government and their foreign ministers, standing on a low platform in three rows in front of a grassy bank and bushes, with a pond in the foreground."
  credit: "European Council of Santa Maria da Feira, 19 June 2000 (cropped), Portuguese Presidency of the Council, CC BY 4.0 (European Commission Audiovisual Service, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:European_Council_of_Santa_Maria_Da_Feira,_19-20.06.2000_(P-006721_00-1).jpg"
  position: "50% 40%"
  creator: "Portuguese Presidency of the Council"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

On 19 June 2000 the leaders of the European Union met in Santa Maria da Feira, a small town south of Porto, and the Council decided there that Greece met the conditions to adopt the euro.[^feira] It would become the twelfth member on the first day of 2001. Two years earlier Greece had been left out when the first eleven were chosen, with a budget deficit and an inflation rate that were both too high.

Lenders had not waited for the decision. Why did they charge Greece, and before it Italy and Spain, almost the same interest as Germany for close to ten years? They bet that a country inside the euro could no longer devalue its currency, and that bet turned out to be right. The risk that was left, that a government would not pay its debt back, they priced at close to nothing. When that risk came back in 2010, the gaps opened again within a few years. I follow it in the OECD's ten-year government bond yields, 1993 to 2025, with bond returns from the Jordà-Schularick-Taylor Macrohistory Database and government debt from the Global Macro Database.

## The Bet Was That the Lira Would Disappear

The yield gap with Germany is the extra interest a government pays above the German one to borrow for ten years. Before the euro, that gap was mostly a payment for currency risk. Whoever lent to Italy in lire wanted to be paid for the chance that the lira would be devalued, or that Italian inflation would eat away the value of the loan. If Italy joined the euro, that chance would disappear, and its yield would have to fall towards the German one. For anyone who held Italian bonds at that moment, a falling yield meant a rising bond price.

Buying the bonds of the countries that were likely to qualify, well before anyone knew for sure which ones would, became known in the markets as the convergence trade. Italy's road to the euro under Romano Prodi is told in [the article on the euro's introduction](/articles/euro-introduction-1999). For an investor who counted in D-marks, the bet paid out handsomely:

{% capture code_return %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1993-01-01", end_date="1998-12-31")

returns = economics.get_long_run_asset_returns(asset_class="bonds", countries=["Italy", "Spain", "Germany"], accept_licence=True)
returns.index = returns.index.astype(str).astype(int)

rates = economics.get_exchange_rates(countries=["Italy", "Spain", "Germany"], period="daily")
rates.index = rates.index.to_timestamp()

# the BIS shows the lira, peseta and D-mark converted to euros: back to each currency per dollar
year_end = rates.groupby(rates.index.year).last()
year_end = year_end * {"Italy": 1936.27, "Spain": 166.386, "Germany": 1.95583}

# lire and pesetas per D-mark at the end of each year
per_mark = year_end[["Italy", "Spain"]].div(year_end["Germany"], axis=0)

# value in D-marks of 100 marks put in each country's bonds at the end of 1994
in_marks = {"Italy": [100.0], "Spain": [100.0], "Germany": [100.0]}
for year in range(1995, 1999):
    for country in in_marks:
        growth = 1 + returns.loc[year, country]
        if country != "Germany":
            growth *= per_mark.loc[year - 1, country] / per_mark.loc[year, country]
        in_marks[country].append(in_marks[country][-1] * growth)

yields = economics.get_long_term_interest_rate(countries=["Italy", "Spain", "Germany"], period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="ect-return" src="/assets/data/article-charts.json" label="What Italian, Spanish and German government bonds paid in D-marks, 1994 to 1998, and their ten-year yields, 1993 to 1998" code=code_return mcp="Using the Jordà-Schularick-Taylor database, what was the yearly total return on long-term government bonds of Italy, Spain and Germany from 1995 to 1998, how many lire, pesetas and D-marks did a US dollar buy at the end of each year from 1994 to 1998 (the BIS rates in euros times 1936.27, 166.386 and 1.95583), and what was the monthly ten-year yield of the three countries from 1993 to 1998?" %}

**100 D-marks put in Italian government bonds at the end of 1994 were worth about 240 marks four years later, against about 150 in German bonds.**

Much of that came from bond prices rising as Italian yields fell. The lira did not get in the way: it recovered against the mark in 1996, and from then on it moved very little. It was a bet on a political decision, though. Had Italy been left out in May 1998, when the eleven members were chosen, the gap would most likely have opened up again, and the same trade would have lost money.

## Greece Came Late and Caught Up Fast

Greece was not among the eleven. It had set itself a new date, and in March 1998 it brought the drachma into the Exchange Rate Mechanism, the agreement that kept European currencies close together, after lowering its value by 12.3%.[^imf] From then on the drachma had a fixed rate to aim at, and lenders started to treat Greece as a country on its way into the euro:

{% capture code_greece %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1997-06-01", end_date="2002-12-31")

yields = economics.get_long_term_interest_rate(countries=["Greece", "Italy", "Germany"], period="monthly")

# the gap with Germany, in percentage points
gap = yields[["Greece", "Italy"]].sub(yields["Germany"], axis=0)
```
{% endcapture %}
{% include ft-chart.html id="ect-greece" src="/assets/data/article-charts.json" label="Ten-year yield gap of Greece and Italy with Germany, monthly, June 1997 to December 2002" code=code_greece mcp="What was the monthly long-term interest rate of Greece, Italy and Germany from June 1997 to December 2002, and how large was the gap of Greece and Italy with Germany in each month?" %}

**When Greece joined on 1 January 2001, lenders asked about half a percentage point more than for Germany, against about six points three years earlier.**

The way down was not smooth. In the autumn of 1998, when Russia stopped paying its debts and investors sold anything that looked risky, the Greek gap widened again for a few months. After that it kept falling, and by the time of the decision in Feira most of the work was done. A drachma that would soon be swapped for euros at a fixed rate could no longer be devalued, so the main reason to ask Greece for more than Germany was gone.

## Lenders Barely Told the Countries Apart

Inside the euro, two kinds of risk were left in the gap: the risk that a government would not pay its debt back in full, and the risk that its bonds would be harder to sell than German ones. Both were priced at almost nothing. The European Central Bank lent to banks against the bonds of every member government on the same terms, which in the words of two economists at the time conveyed the message that it viewed the debt of all of them as equivalent.[^buiter]

Even bad news hardly moved the price. In November 2004 Eurostat, the EU's statistics office, found that Greece's deficit for 1999, the year on which its entry had been judged, was 3.4% of GDP rather than 1.8%, and so above the 3% limit.[^eurostat] The Greek gap stayed at about a fifth of a point. Two years later the governments with the largest debts paid little more than the ones with the smallest:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2006-01-01", end_date="2011-12-31")

countries = ["Italy", "Spain", "Greece", "Portugal", "Ireland", "France", "Netherlands", "Belgium", "Austria", "Finland"]

debt = economics.get_government_debt_to_gdp_ratio(countries=countries)

yields = economics.get_long_term_interest_rate(countries=countries + ["Germany"], period="monthly")

# the average gap with Germany in each year, in percentage points
gap = yields[countries].sub(yields["Germany"], axis=0)
average_gap = gap.groupby(gap.index.year).mean()
```
{% endcapture %}
{% include ft-chart.html id="ect-debt" src="/assets/data/article-charts.json" label="Government debt as a share of GDP and the ten-year yield gap with Germany of ten euro countries, 2006 and 2011" code=code_debt mcp="What was the government debt to GDP ratio of Italy, Spain, Greece, Portugal, Ireland, France, the Netherlands, Belgium, Austria and Finland in 2006 and 2011, and the average gap of their monthly long-term interest rate with Germany in each of those years?" %}

**In 2006 Greece, with debt larger than its whole economy, paid on average about 0.3 percentage points more than Germany. In 2011 it paid 13 points more.**

A lender is supposed to charge more when the risk of not being paid back is higher, and in 2006 the market did, but only just. Greece and Italy, the two countries with the most debt, had the largest gaps, and those gaps were still a third of a point at most. The second year shows the same countries once lenders had started to look at the debt again. My reading is that investors had learned in the 1990s that joining the euro closed the gap, and took that to mean the gap would stay closed. The prices alone can't show what investors were thinking, so that part is an inference.

## The Gaps Came Back in Under Three Years

The turn came in October 2009, when the new Greek government said the deficit for that year would be about 12.5% of GDP, not the 3.7% reported before.[^edp] Greece needed a rescue the next spring ([the Greek debt crisis](/articles/greek-debt-crisis-2010)), Ireland and Portugal followed, and by 2011 lenders were worried about Spain and Italy as well. Gaps that had taken most of the 1990s to close opened again in less than three years:

{% capture code_gap %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1993-01-01", end_date="2025-12-31")

yields = economics.get_long_term_interest_rate(countries=["Italy", "Spain", "Greece", "Germany"], period="monthly")

# the gap with Germany, in percentage points
gap = yields[["Italy", "Spain", "Greece"]].sub(yields["Germany"], axis=0)

crisis = gap.loc["1993":"2012"]
```
{% endcapture %}
{% include ft-chart.html id="ect-gap" src="/assets/data/article-charts.json" label="Ten-year yield gap of Italy, Spain and Greece with Germany, monthly, 1993 to 2012 and 1993 to 2025" code=code_gap mcp="What was the monthly long-term interest rate of Germany, Italy, Spain and Greece from January 1993 to December 2025, in which month was the gap of each with Germany the largest, and how large was it in December 2025?" %}

**In February 2012 Greece paid about 27 percentage points more than Germany to borrow for ten years.**

That was the month before Greece's private lenders swapped their bonds for new ones worth far less ([Greece's defaults](/articles/greece-sovereign-defaults)). Italy and Spain never came near that, but their gaps went back to where they had been in the middle of the 1990s, when the lira and the peseta still existed. This time the fear was of not being paid back, or of a country leaving the euro, and it took the promise of the European Central Bank in July 2012 ([whatever it takes](/articles/whatever-it-takes-draghi)) to bring the gaps down.

The gaps did not go back to the levels of 2006. In December 2025 Greece paid about 0.6 points more than Germany, a little less than Italy and France, and Spain about half a point.

## Then and Now: Croatia's Gap Fell to a Third of a Point

Croatia went the same way two decades later. The kuna entered the Exchange Rate Mechanism in July 2020,[^ecb] and on 1 January 2023 Croatia became the twentieth member of the euro.[^croatia] Its gap with Germany took the same road as Greece's, with a detour:

{% capture code_croatia %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

yields = economics.get_long_term_interest_rate(countries=["Croatia", "Italy", "Germany"], period="monthly")

# the gap with Germany, in percentage points
gap = yields[["Croatia", "Italy"]].sub(yields["Germany"], axis=0)

debt = economics.get_government_debt_to_gdp_ratio(countries=["Croatia", "Italy"])
```
{% endcapture %}
{% include ft-chart.html id="ect-croatia" src="/assets/data/article-charts.json" label="Ten-year yield gap of Croatia and Italy with Germany, monthly, January 2015 to December 2025" code=code_croatia mcp="What was the monthly long-term interest rate of Croatia, Italy and Germany from January 2015 to December 2025, and the gap of Croatia and Italy with Germany in July 2016, December 2019, July 2022 and December 2025? What was the government debt to GDP ratio of Croatia and Italy in 2025?" %}

**In December 2025 Croatia paid about a third of a point more than Germany, less than half of Italy's gap.**

Most of the fall came before the kuna entered the mechanism, from almost four points in 2016 to under one by the end of 2019. In 2022, when interest rates rose across Europe, the gap widened again to about two points by the summer, around the time the decision on Croatia's entry was taken. It narrowed in the last months of that year, stayed above a point through 2023, and came down further in 2024 and 2025.

By December 2025 the gaps were small again, and so was the price lenders put on debt. In 2025 Croatia's government debt was a little over half of its GDP and Italy's more than 130%, and in December Italy paid about 0.4 points more than Croatia. In 2006 Greece, with almost three times Spain's debt, paid about 0.3 points more than Spain. For a country that is about to join, or has just joined, I would watch the yield gap next to the debt ratio. When a government with a lot of debt borrows at almost the price of one with little, the gap mostly tells you that the currency risk has gone, and very little about whether the debt will be paid.

[^feira]: [Council Decision 2000/427/EC of 19 June 2000 on the adoption by Greece of the single currency on 1 January 2001, EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32000D0427){:target="_blank"}
[^imf]: [International Monetary Fund, Public Information Notice 98/56 on Greece, August 1998](https://www.imf.org/external/np/sec/pn/1998/pn9856.htm){:target="_blank"}
[^buiter]: [Willem Buiter and Anne Sibert, How the Eurosystem's Treatment of Collateral in its Open Market Operations Weakens Fiscal Discipline in the Eurozone (and what to do about it), CEPR Discussion Paper 5387, 2005](https://econpapers.repec.org/RePEc:cpr:ceprdp:5387){:target="_blank"}
[^eurostat]: [Eurostat, Report on the Revision of the Greek Government Deficit and Debt Figures, 22 November 2004 (SEC(2004) 1539)](https://edz.bib.uni-mannheim.de/edz/pdf/sek/2004/sek-2004-1539-en.pdf){:target="_blank"}
[^edp]: [European Commission, Report on Greek Government Deficit and Debt Statistics, 8 January 2010 (COM(2010) 1)](https://ec.europa.eu/eurostat/documents/4187653/6404656/COM_2010_report_greek/c8523cfa-d3c1-4954-8ea1-64bb11e59b3a){:target="_blank"}
[^ecb]: [European Central Bank, Communiqué on Croatia, 10 July 2020](https://www.ecb.europa.eu/press/pr/date/2020/html/ecb.pr200710_1~88c0f764e7.en.html){:target="_blank"}
[^croatia]: [Council Decision (EU) 2022/1211 of 12 July 2022 on the adoption by Croatia of the euro on 1 January 2023, EUR-Lex](https://eur-lex.europa.eu/eli/dec/2022/1211/oj/eng){:target="_blank"}

### Data and method

**Source:** the OECD's long-term interest rates for the ten-year government bond yields of Germany, Italy, Spain, Greece, Croatia and seven other euro countries, monthly, 1993 to 2025; the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (licensed CC BY-NC-SA 4.0) for the yearly total return on long-term government bonds of Italy, Spain and Germany, 1995 to 1998; the Bank for International Settlements for daily exchange rates against the US dollar, 1994 to 1998; and the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for general government debt as a share of GDP, 2006, 2011 and 2025.

**How the series is built:** the yields are monthly averages of the yields on government bonds with about ten years to run. The Greek series starts in June 1997 and the Croatian one in December 2005. The bond returns add the coupon to the change in the price of a long government bond over each year, in the country's own currency. The BIS shows the lira, the peseta and the D-mark converted to euros at their fixed rates of 1999.

**What I did to it:** I subtracted the German yield from each country's yield to get the gap in percentage points. For the bond returns in D-marks, I divided the lira and peseta rates by the mark rate on the last trading day of each year and added the change of that rate to each year's return, starting from 100 at the end of 1994. For the debt chart I averaged the monthly gaps over each calendar year. Greece has no yield for July 2015, when its banks were closed, and the gap is left empty that month.

**Limits:** the bond returns are for a representative long bond, not exactly the ten-year bond in the yield chart, and they leave out the cost of borrowing the money to buy them, which many investors in the trade paid. Monthly averages hide the worst single days. The debt ratios are the figures as revised later, so in 2006 investors had lower Greek numbers in front of them than the ones plotted. The reasons given for the moves are those of the sources and my own reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Michael Ehrmann, Marcel Fratzscher, Refet Gürkaynak and Eric Swanson, "[Convergence and Anchoring of Yield Curves in the Euro Area](https://econpapers.repec.org/RePEc:tpr:restat:v:93:y:2011:i:1:p:350-364){:target="_blank"}" (Review of Economics and Statistics, 2011), on how euro area yields came together before and after 1999. Willem Buiter and Anne Sibert, "[How the Eurosystem's Treatment of Collateral in its Open Market Operations Weakens Fiscal Discipline in the Eurozone](https://econpapers.repec.org/RePEc:cpr:ceprdp:5387){:target="_blank"}" (CEPR, 2005), written while the gaps were at their smallest.

{% include ft-charts-script.html %}
