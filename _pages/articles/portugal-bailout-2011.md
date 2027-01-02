---
title: "Portugal's 2011 Bailout: Why the Yield Kept Rising After It"
seo_title: "Portugal Bailout 2011: What Happened and How It Ended"
date: 2038-02-23 15:00:00 +0100
last_modified_at: 2038-02-23
permalink: /articles/portugal-bailout-2011
excerpt: "Portugal asked for a €78 billion rescue in April 2011, when investors asked about 9% to lend to it for ten years. The yield kept rising for nine more months, to almost 14%, before the country worked its way out and left the programme in May 2014."
description: "Portugal's 2011 bailout explained: why it asked for €78 billion, why its 10-year yield rose to almost 14% after the rescue, what the cuts cost and how it got out in 2014."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Portugal had borrowed from abroad for a decade while its economy barely grew. When the euro crisis reached Lisbon, a rescue was meant to end the pressure, and at first it did the opposite."
cover:
  image: /assets/images/articles/portugal-bailout-2011/cover.jpg
  alt: "The white stone front of the São Bento Palace in Lisbon, where the Portuguese parliament sits, under dark storm clouds, with the Portuguese flag on the roof, tram rails in the street and a few people walking past."
  credit: "Assembleia da República, Lisbon, September 2011, Joaomartinho63, CC BY-SA 3.0 (Wikimedia Commons, cropped and resized)"
  link: "https://commons.wikimedia.org/wiki/File:Assembleia_da_Republica.jpg"
  position: "50% 30%"
  creator: "Joaomartinho63"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

On the evening of 6 April 2011 José Sócrates went on television and said that Portugal would ask the European Union for financial help. He was only a caretaker prime minister by then. Two weeks earlier parliament had voted down his fourth package of budget cuts since early 2010, and he had resigned the same night. Two days before the speech, Portugal's largest banks had warned the government that they would stop buying its debt unless it asked for a rescue.[^banks] A month later the country agreed a programme of €78 billion with the other euro countries and the International Monetary Fund (IMF).[^ec]

Did the rescue calm the market? In the month of the request investors asked about 9% a year to hold Portuguese ten-year bonds, and the yield kept rising for nine more months, to almost 14% in January 2012, before it turned. It matters because a rescue loan replaces the market for a few years, but it doesn't tell investors what happens when the loan runs out, and that question decides the price of the old bonds. I follow it in the OECD's government bond yields, Eurostat's unemployment rates and the Global Macro Database, from 1995 to 2025.

## A Decade of Borrowing From Abroad

The problem was older than the crisis. When Portugal prepared to join the euro in the late 1990s, its interest rates fell to German levels, and households, companies and the government borrowed more. Much of that money came from abroad. A country's current account shows what it earns from the rest of the world minus what it pays out, and a deficit has to be covered by borrowing from foreigners or selling them assets. Portugal ran one every year of the euro's first decade:

{% capture code_current %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2014-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["Portugal", "Germany", "Spain"])

# the average Portuguese deficit in the euro's first decade
average_2000s = current_account.loc["2000":"2010", "Portugal"].mean()
```
{% endcapture %}
{% include ft-chart.html id="pt11-current" src="/assets/data/article-charts.json" label="Current account balance of Portugal and Germany as a share of GDP, yearly, 1995 to 2014" code=code_current mcp="According to the Global Macro Database, what was the current account balance as a share of GDP of Portugal and Germany in each year from 1995 to 2014, and what was Portugal's average from 2000 to 2010?" %}

**From 2000 to 2010 Portugal spent about a tenth of its income more than it earned, year after year.**

Fast growth would have made that easier to carry, but after inflation the economy grew by well under 1% a year in the decade to 2010. Cheap clothing and shoes from China and Eastern Europe competed with some of Portugal's oldest industries, and wages rose faster than what workers produced. Olivier Blanchard, then at MIT, described the case as early as 2007: a boom built on euro entry, followed by a slump that a country without its own currency could only get out of slowly.

When the financial crisis of 2008 hit, the foreign lenders who had financed those deficits became careful. Greece needed a rescue in May 2010 ([the Greek crisis](/articles/greek-debt-crisis-2010)) and Ireland in November. Investors asked which country would be next, and Portugal's foreign debts made it the obvious answer.

## The Yield Kept Rising After the Rescue

The yield on a government bond is the return an investor gets for holding it, and it rises when investors want more for the risk of not being paid back in full. Through the winter of 2010 and 2011 Portugal's ten-year yield climbed step by step, and the rescue did not stop it:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2009-01-01", end_date="2025-12-31")

yields = economics.get_long_term_interest_rate(countries=["Portugal", "Ireland", "Germany"], period="monthly", rounding=6)

# the month with the highest Portuguese yield, and the gap with Germany
peak_month = yields["Portugal"].idxmax()
gap = yields["Portugal"] - yields["Germany"]
yields_to_2014 = yields.loc["2009-01":"2014-12"]
```
{% endcapture %}
{% include ft-chart.html id="pt11-yields" src="/assets/data/article-charts.json" label="Ten-year government bond yields of Portugal, Ireland and Germany, monthly, 2009 to 2014, and of Portugal and Germany, 2009 to 2025" code=code_yields mcp="According to the OECD, what was the monthly ten-year government bond yield of Portugal, Ireland and Germany from January 2009 to December 2025, and in which month was the Portuguese yield the highest?" %}

**In January 2012 investors asked almost 14% a year to hold Portuguese ten-year bonds, twelve percentage points more than for German ones.**

The government was no longer selling such bonds by then, because the rescue loans paid for what it needed, so the yield was the price of the old bonds that investors traded among themselves. That price rose for two reasons, in my reading. In July 2011 the euro countries agreed that private holders of Greek bonds would take a loss, and investors started to wonder whether holders of Portuguese bonds would be asked to do the same when the rescue ran out. In the same month Moody's cut Portugal's rating to junk, the grade that many pension funds and insurers are not allowed to hold.[^moodys] Ireland, which had been rescued half a year earlier, saw its yield fall from that summer as its exports picked up, while Portugal's kept rising until the end of the year.

It came down with the rest of southern Europe after Mario Draghi's promise in the summer of 2012 that the European Central Bank would do "whatever it takes" to keep the euro together ([the speech](/articles/whatever-it-takes-draghi)). In December 2025 Portugal's ten-year yield was about 3.1%, about a third of a percentage point above Germany's and lower than the yields of Spain, France and Italy.

## Almost One Worker in Five Had No Job

The loans came with conditions, set by the European Commission, the ECB and the IMF, whom the Portuguese called the troika. The government had to bring its deficit down quickly, cut pay in the public sector and pensions, raise taxes and make it easier for companies to hire and fire. Pedro Passos Coelho, whose centre-right party won the election of June 2011, went further than the programme asked, because he wanted to show investors that Portugal was not Greece. The cuts landed on an economy that was already shrinking:

{% capture code_cost %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2016-12-31")

unemployment = economics.get_unemployment_rate(countries=["Portugal", "Euro Area"], period="monthly")
highest_month = unemployment["Portugal"].idxmax()

# real GDP with 2000 = 100
real_gdp = economics.get_gross_domestic_product(countries=["Portugal", "Spain", "Germany"], inflation_adjusted=True)
real_gdp = real_gdp / real_gdp.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="pt11-cost" src="/assets/data/article-charts.json" label="Unemployment rate of Portugal and the euro area, monthly, 2008 to 2016, and real GDP of Portugal, Spain and Germany with 2000 = 100, 2000 to 2016" code=code_cost mcp="What was the monthly unemployment rate of Portugal and the euro area from January 2008 to December 2016, and what was the real GDP of Portugal, Spain and Germany in each year from 2000 to 2016?" %}

**At its worst, in January 2013, about 18% of Portugal's labour force had no job.**

By 2013 the Portuguese economy was, after inflation, about as large as it had been in 2000, so more than a decade of growth had been lost. Many young Portuguese left for jobs in Angola, Brazil, Britain and Germany. Resistance grew in the second year. In July 2012 the Constitutional Court ruled that taking away the holiday and Christmas pay of civil servants and pensioners, two of the fourteen monthly payments a year that Portuguese workers receive, treated them unfairly compared with people who worked for private companies, though it let the cut stand for that year.[^court] In September hundreds of thousands of people marched in more than 40 cities under the slogan "Que se lixe a troika", roughly "to hell with the troika", against a plan to move part of the social security contributions from employers to workers.[^protest] The government dropped the plan within weeks.

## Out of the Programme With a Larger Debt

The economy found its floor in 2013. Exports grew, and because imports fell with spending at home, the current account turned into a small surplus that year. Portugal no longer needed to borrow from abroad. In January 2013 the government sold five-year bonds to investors again. The recovery still nearly broke in July 2013, when the finance minister, Vítor Gaspar, resigned and the leader of the smaller coalition party called his own resignation "irrevocable" the next day, before staying on as deputy prime minister. The debt had kept growing throughout:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries=["Portugal", "Germany"])
debt_to_2016 = debt.loc["2000":"2016"]
```
{% endcapture %}
{% include ft-chart.html id="pt11-debt" src="/assets/data/article-charts.json" label="Government debt of Portugal and Germany as a share of GDP, yearly, 2000 to 2016 and 2000 to 2025" code=code_debt mcp="According to the Global Macro Database, what was the government debt to GDP ratio of Portugal and Germany in each year from 2000 to 2025?" %}

**Portugal's government debt rose from about 100% of GDP in 2010 to about 130% in 2014, the year it left the programme.**

That rise was partly what the programme was for. It lent the government money so that it didn't have to cut the deficit to zero at once, and the debt is measured against an economy that had become smaller. On 4 May 2014 Passos Coelho announced that Portugal would leave the programme without a precautionary credit line from its lenders, as Ireland had done half a year earlier, and the programme ended that month.[^exit] The yield was below 4% by then. The debt came down slowly after that, and in 2025 it was about 90% of GDP, the lowest since 2009 and about two thirds of the height of 2020.

## Then and Now: In 2020 the Debt Was Higher and the Yield Hardly Moved

In the spring of 2020 the pandemic closed much of Europe, and Portugal's debt rose to about 134% of GDP, higher than at any point of the bailout years. In March the ECB announced a programme of €750 billion to buy government and company bonds, and it spread its purchases over the countries roughly by the size of their economies, so Portuguese bonds were included from the start.[^pepp] Measured from the last December before each episode, the gap with Germany began at almost the same level:

{% capture code_2020 %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2009-01-01", end_date="2022-12-31")

yields = economics.get_long_term_interest_rate(countries=["Portugal", "Germany"], period="monthly", rounding=6)
gap = yields["Portugal"] - yields["Germany"]

# 36 months from December 2009 and from December 2019
from_2009 = gap.loc["2009-12":"2012-12"].reset_index(drop=True)
from_2019 = gap.loc["2019-12":"2022-12"].reset_index(drop=True)
```
{% endcapture %}
{% include ft-chart.html id="pt11-2020" src="/assets/data/article-charts.json" label="Portuguese ten-year yield minus the German yield by months from December 2009 and from December 2019" code=code_2020 mcp="According to the OECD, how much higher was the monthly ten-year government bond yield of Portugal than that of Germany from December 2009 to December 2012 and from December 2019 to December 2022?" %}

**In 2020 Portugal's gap with Germany peaked at about one and a half percentage points, against twelve points in the crisis.**

Both times the gap started at about three quarters of a point. In 2010 it rose for two years, and in 2020 it rose for a few weeks and was back below one point by the summer. I think the main difference was what investors were afraid of. The shock hit every country at once, so Portugal's debt was not the story of one country's mistakes, and the central bank bought bonds from the first month instead of waiting for governments to prove themselves. Next to that, Portugal no longer borrowed from abroad, because its current account was close to balance. The size of the debt mattered all the same, because the ECB's support was never unconditional, and the debt ratio fell by about a third in the five years after 2020. For a country in Portugal's position, the series I would watch are the current account, the gap with Germany and whether the gaps of other countries move with it.

[^banks]: [RTÉ, Trichet pressed Portuguese banks, 8 April 2011](https://www.rte.ie/news/business/2011/0408/299631-euro-business){:target="_blank"}
[^ec]: [European Commission, Financial assistance to Portugal](https://economy-finance.ec.europa.eu/eu-financial-assistance/euro-area-countries/financial-assistance-portugal_en){:target="_blank"}
[^moodys]: [RTÉ, Moody's downgrades Portugal's debt, 5 July 2011](https://www.rte.ie/news/business/2011/0705/303300-portugal-business){:target="_blank"}
[^court]: [Tribunal Constitucional, Comunicado de 5 de julho de 2012, on Acórdão 353/2012](https://www.tribunalconstitucional.pt/tc/imprensa0200-bd1859.html){:target="_blank"}
[^protest]: [Global Voices, Portugal: Massive Protest Against Troika Sparks Momentum, 17 September 2012](https://globalvoices.org/2012/09/17/portugal-15spt-troika-austerity-queselixeatroika/){:target="_blank"}
[^exit]: [RTÉ, Portugal to exit bailout without credit line, 4 May 2014](https://www.rte.ie/news/2014/0504/615280-portugal){:target="_blank"}
[^pepp]: [European Central Bank, ECB announces €750 billion Pandemic Emergency Purchase Programme (PEPP), 18 March 2020](https://www.ecb.europa.eu/press/pr/date/2020/html/ecb.pr200318_1~3949d6f266.en.html){:target="_blank"}

### Data and method

**Source:** the 10-year government bond yields of Portugal, Ireland, Germany, Spain, France and Italy are the OECD's monthly long-term interest rates, 2009 to 2025. The current account, real GDP and government debt are from the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025), yearly from 1995 to 2025, and unemployment is Eurostat's harmonised monthly rate. The amounts and dates of the programme come from the European Commission and the sources listed above.

**How the series is built:** the yields are monthly averages of daily yields in the secondary market, so single days went higher than the chart shows. The current account and government debt are shares of nominal GDP; debt is the gross debt of all levels of government. The 2025 debt ratio is the database's estimate, made before the final accounts for that year.

**What I did to it:** the gap is the Portuguese yield minus the German one, in percentage points. Real GDP is set to 100 in 2000. For the comparison with 2020 I set the two episodes side by side by months from December 2009 and December 2019 and kept 36 months of each.

**Limits:** the data shows when yields rose and fell, not why. How much of the rise after the rescue came from the Greek losses and how much from the downgrades can't be told apart in monthly yields, and the explanations in the text are my reading of the events. Yearly GDP hides the quarter in which the economy turned.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the OECD, Eurostat and Global Macro Database series directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Olivier Blanchard, "[Adjustment within the euro. The difficult case of Portugal](https://doi.org/10.1007/s10258-006-0015-4){:target="_blank"}" (Portuguese Economic Journal, 2007), written four years before the rescue, on why a boom inside the euro ends in a long slump. International Monetary Fund, "[Portugal: Ex-Post Evaluation of Exceptional Access Under the 2011 Extended Arrangement](https://www.imf.org/en/publications/cr/issues/2016/12/31/portugal-ex-post-evaluation-of-exceptional-access-under-the-2011-extended-arrangement-press-44284){:target="_blank"}" (IMF Country Report 16/302, 2016), the fund's own review of the programme.

{% include ft-charts-script.html %}
