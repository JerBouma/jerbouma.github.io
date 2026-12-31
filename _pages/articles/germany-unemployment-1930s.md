---
title: "Germany's Unemployment in the 1930s: How It Fell So Fast"
seo_title: "German Unemployment in the 1930s: Why It Fell After 1933"
date: 2036-11-18 15:00:00 +0100
last_modified_at: 2036-11-18
permalink: /articles/germany-unemployment-1930s
excerpt: "German unemployment rose to about one worker in six in 1932 and was close to zero by 1938, far faster than in Britain. Most of the new jobs came from rearmament paid for with hidden debt, and part of the fall came from taking people off the count."
description: "German unemployment in the 1930s: how it rose to a sixth of the workforce in 1932, why it fell almost to zero by 1938, and what rearmament and hidden debt had to do with it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the winter of 1932 millions of Germans queued at the labour offices to have their cards stamped. Six years later the country was short of workers, and the reasons were not the ones its new rulers gave."
cover:
  image: /assets/images/articles/germany-unemployment-1930s/cover.jpg
  alt: "About forty men in caps, waistcoats and work clothes, some holding picks and shovels, stand on the rubble of a freshly cut rock face next to a narrow railway track, in a black and white photograph."
  credit: "Relief workers at a road cut between Gammertingen and Hettingen, about 1930, Landesarchiv Baden-Württemberg, Staatsarchiv Sigmaringen N 1/68 Nr. 923, CC BY 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Stra%C3%9Fendurchbruch_1930_zwischen_Gammertingen_und_Hettingen;_Gruppe_von_Bauarbeitern_vor_einem_Stra%C3%9Fendurchstich;_Notstandsarbeiten,_zahlreiche_Gammert_-_LABW_-_Staatsarchiv_Sigmaringen_N_1-68_Nr._923.jpeg"
  position: "50% 45%"
  creator: "Landesarchiv Baden-Württemberg, Staatsarchiv Sigmaringen"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

In February 1932 more than six million Germans were registered as unemployed.[^count] Men went to the labour office to have their card stamped, the proof that kept their benefit coming, and towns put some of them to work on roads and drains, like the men on the cover of this article. A year later, on 30 January 1933, Adolf Hitler became chancellor with the promise of work and bread. By 1938 German firms could not find enough workers.

How did German unemployment rise so far, and why did it fall so fast after 1933? By the estimate of the Global Macro Database, the share of the workforce without a job went from about 6% in 1929 to about one in six in 1932, and was close to zero six years later, a recovery far faster than Britain's. The work programmes got it going, but most of the jobs came from rearmament, paid for with debt that was kept off the books, and part of the fall came from taking people off the count. I follow it in the database's yearly series for Germany, from 1925 to 1938, with the unemployment rate run on to 2025.

## Unemployment Rose to a Sixth of the Workforce

Germany in the late 1920s lived on borrowed money. American loans paid for new factories, town halls and the reparations of the First World War, and when that lending dried up in 1928 the economy stopped growing. Unemployment was already rising before the Wall Street crash of October 1929. Heinrich Brüning, chancellor from March 1930, answered with emergency decrees that cut wages, pensions and public spending, to balance the budget and keep the mark at its value in gold ([how that played out in the banking crisis of 1931](/articles/european-banking-crisis-1931)). Every cut took more money out of an economy that was already shrinking, and the jobs went within three years:

{% capture code_unemployment %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1925-01-01", end_date="2025-12-31")

unemployment = economics.get_unemployment_rate(countries=["Germany"], gmdb_source=True)

# the monthly rate, for December 2025
monthly = economics.get_unemployment_rate(countries=["Germany"], period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="gu3-unemployment" src="/assets/data/article-charts.json" label="Unemployment rate of Germany, yearly from 1925 to 1938 and from 1925 to 2025" code=code_unemployment mcp="What was the yearly unemployment rate of Germany from 1925 to 2025 in the Global Macro Database, and in which year between 1925 and 1938 was it highest?" %}

**By 1932 about one worker in six had no job, three times the share of 1929.**

Most of the jobs were lost in industry and building, where investment had halved. Those out of work for longest lost their claim to unemployment insurance and fell back on poor relief from their town, which was running out of money itself. In the elections of July 1932 the National Socialists became the largest party.

After the Second World War unemployment did not come back to anything like the level of 1932. In December 2025 it was 3.9% of the workforce.

## Output Fell by a Quarter, and the Turn Came Before Hitler

Brüning's plan was to make German goods cheaper abroad by pushing wages and prices down. Prices did fall, but so did everything else. When prices fall, every debt gets heavier in real terms, and firms that owed money cut jobs and stopped investing rather than borrow more. The low point came in 1932, before the Nazis took power:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1925-01-01", end_date="1938-12-31")

gdp = economics.get_gross_domestic_product(countries=["Germany"], inflation_adjusted=True, gmdb_source=True)
inflation = economics.get_inflation_rate(countries=["Germany"], period="yearly")

# real GDP with 1929 at 100
gdp = gdp / gdp.loc["1929"] * 100

# a consumer price level from the yearly inflation rate, 1929 at 100
prices = (1 + inflation).cumprod()
prices = prices / prices.loc["1929"] * 100
```
{% endcapture %}
{% include ft-chart.html id="gu3-output" src="/assets/data/article-charts.json" label="Real GDP and consumer prices of Germany, yearly from 1925 to 1938, 1929 = 100" code=code_output mcp="What was the real GDP of Germany in each year from 1925 to 1938 in the Global Macro Database, with 1929 set to 100, and what was the yearly consumer price inflation of Germany in the same years?" %}

**From 1929 to 1932 German output fell by about a quarter, and prices by about a fifth.**

Brüning was dismissed in May 1932. His successors, Franz von Papen and Kurt von Schleicher, turned away from cuts: Papen handed firms tax vouchers that they could borrow against, and Schleicher named a commissioner to create work.[^papen] Neither stayed in office long enough to see the result, and Hitler took over an economy that had already touched bottom.

What he did next was keep the money flowing. Output was back at its level of 1929 by 1935 and about a quarter above it by 1937. Prices hardly moved. The trade unions were broken up in May 1933, so workers had no way left to push for higher pay while the economy grew.

## Half the Jobless Were Back in Work by 1934

Britain went into the slump with about as many people out of work as Germany and came out of it far more slowly. Germany started from the worse position and ended with almost no one out of work:

{% capture code_compare %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1929-01-01", end_date="1938-12-31")

unemployment = economics.get_unemployment_rate(countries=["Germany", "United Kingdom"], gmdb_source=True)
```
{% endcapture %}
{% include ft-chart.html id="gu3-compare" src="/assets/data/article-charts.json" label="Unemployment rate of Germany and the United Kingdom, yearly from 1929 to 1938" code=code_compare mcp="What was the yearly unemployment rate of Germany and of the United Kingdom from 1929 to 1938 in the Global Macro Database, and how far did each fall from 1932 to 1938?" %}

**Unemployment in Germany had halved by 1934, before the army and the labour service took any young men off the count.**

Not all of that was new work. Couples who married could get a loan from the state from the summer of 1933, on the condition that the wife gave up her job.[^loans] Jews and political opponents were thrown out of the civil service from April 1933 and pushed out of the professions and of business in the years after.[^civil] Both made room for others, and many of the women who left did not show up as unemployed at all.

From 1935 the count was cut in a second way. In March of that year Germany brought back conscription, and in June six months in the Reich Labour Service became compulsory for young men.[^rad] By 1936 hundreds of thousands of men who would otherwise have looked for work were in barracks and labour camps. That explains part of the fall after 1934, but not the halving that came before it.

## The New Jobs Came From Building and Rearmament

The best-known part of the recovery is the work programmes: the Reinhardt programme of June 1933, named after the state secretary at the finance ministry, paid towns and firms for repairs and building work, and the motorways, the *Reichsautobahnen*, were started the same summer. They were real, but they were small next to what came after. Military spending was already larger than civilian work creation in 1934, and it rose year after year.[^ritschl] It was paid for in good part with Mefo bills, IOUs of a shell company that the central bank under Hjalmar Schacht promised to take, so that the debt did not show up in the budget. The money went into the home market, while trade with the rest of the world shrank:

{% capture code_spending %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1925-01-01", end_date="1938-12-31")

investment = economics.get_fixed_investment_to_gdp_ratio(countries=["Germany"])
exports = economics.get_exports_to_gdp_ratio(countries=["Germany"])
```
{% endcapture %}
{% include ft-chart.html id="gu3-spending" src="/assets/data/article-charts.json" label="Fixed investment and exports of Germany as a share of GDP, yearly from 1925 to 1938" code=code_spending mcp="What were fixed investment and exports of Germany as a share of GDP in each year from 1925 to 1938 in the Global Macro Database?" %}

**By 1938 investment took about a sixth of German output, more than twice its share of 1932, while exports fell to about a twentieth.**

Germany was getting ready for war. Factories, barracks, airfields and roads went up, and the arms themselves came on top of that: Adam Tooze puts military spending at about a fifth of national income by 1938, up from about 1% in 1933.[^tooze] Exports fell because the regime wanted to depend less on other countries, and because the money for imports went to raw materials for the arms industry.

By 1938 the labour offices had little left to do. Much of the spending that emptied them, though, went into things that could only pay off in a war, and in September 1939 the war came.

## Then and Now: America Also Found Work for Everyone in a War

The United States came out of the Depression later. In 1939 about one worker in six was still out of work there, the same share as in Germany in 1932. Then the country rearmed: Congress passed the first peacetime draft in September 1940, and after Pearl Harbor in December 1941 the factories went over to war production. Lined up from 1932 in Germany and from 1939 in the United States:

{% capture code_then %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1925-01-01", end_date="1945-12-31")

unemployment = economics.get_unemployment_rate(countries=["Germany", "United States"], gmdb_source=True)
unemployment.index = unemployment.index.astype(str)

# seven years from 1932 for Germany and from 1939 for the United States, year 0 is the first
side = pd.DataFrame(
    {
        "Germany from 1932": unemployment.loc["1932":"1938", "Germany"].values,
        "United States from 1939": unemployment.loc["1939":"1945", "United States"].values,
    },
    index=range(7),
)
```
{% endcapture %}
{% include ft-chart.html id="gu3-then" src="/assets/data/article-charts.json" label="Unemployment rate of Germany from 1932 to 1938 and of the United States from 1939 to 1945, by years from the first year" code=code_then mcp="What was the yearly unemployment rate of Germany from 1932 to 1938 and of the United States from 1939 to 1945 in the Global Macro Database?" %}

**Both countries went from about one worker in six without a job to almost none in five or six years, and both did it by arming.**

The American rate starts higher than a fair count would, because the people on the New Deal's emergency work programmes are counted as unemployed in it. Even so, the shape is the same: the jobs came when the state started buying weapons and took millions of young men into uniform. What came after was very different: the United States came out of the war with its economy intact, and Germany came out of it in ruins.

For a professional, the lesson is that a jobless rate on its own says little about how well an economy is doing. A state that spends heavily enough on arms, and moves people off the count, can bring unemployment down quickly. The series I would read next to it are real wages and consumption, which show whether the work made people better off, and the debt that is kept off the budget, which shows how the spending was paid for.

[^count]: [Deutsches Historisches Museum, LeMO, Jahreschronik 1932 (entry of 15 February 1932)](https://www.dhm.de/lemo/jahreschronik/1932){:target="_blank"}
[^papen]: [Reinhard Sturm, "Zerstörung der Demokratie 1930 - 1932", Bundeszentrale für politische Bildung, 23 December 2011](https://www.bpb.de/themen/nationalsozialismus-zweiter-weltkrieg/dossier-nationalsozialismus/39537/zerstoerung-der-demokratie-1930-1932/){:target="_blank"}
[^loans]: [Deutsches Historisches Museum, LeMO, "NS-Regime: Alltagsleben"](https://www.dhm.de/lemo/kapitel/ns-regime/alltagsleben){:target="_blank"}
[^civil]: [United States Holocaust Memorial Museum, "Law for the Restoration of the Professional Civil Service", Holocaust Encyclopedia](https://encyclopedia.ushmm.org/content/en/article/law-for-the-restoration-of-the-professional-civil-service){:target="_blank"}
[^rad]: [Deutsches Historisches Museum, LeMO, "Reichsarbeitsdienst (RAD)"](https://www.dhm.de/lemo/kapitel/ns-regime/ns-organisationen/arbeitsdienst){:target="_blank"}
[^ritschl]: [Albrecht Ritschl, "Deficit spending in the Nazi recovery, 1933-1938: A critical reassessment", Journal of the Japanese and International Economies 16(4), 2002](https://doi.org/10.1006/jjie.2002.0515){:target="_blank"}
[^tooze]: [Richard Bessel, "Hitler's American dream", review of Adam Tooze, The Wages of Destruction, Times Higher Education, 13 October 2006](https://www.timeshighereducation.com/node/83153){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the yearly unemployment rate of Germany, the United Kingdom and the United States, and for Germany's real GDP, consumer price inflation, fixed investment and exports as a share of GDP, 1925 to 1945. The rate of December 2025 is Eurostat's seasonally adjusted monthly unemployment rate for Germany.

**How the series is built:** the interwar unemployment rates are estimates for the whole workforce, rebuilt by economic historians from the records of the time. In Germany the counts published at the time, about six million registered unemployed in early 1932, covered only part of the workforce and were higher. The war years 1940 to 1945 are missing for Germany.

**What I did to it:** I set German real GDP to 100 in 1929 and built a consumer price level from the yearly inflation rate, also with 1929 at 100. For the comparison with the United States I lined up seven years from 1932 for Germany and from 1939 for the United States.

**Limits:** the interwar rates of the three countries are built from different records, so small gaps between them mean little. The German rate after 1934 is lowered by conscription and the labour service, and the American rate before 1942 is raised by counting relief workers as unemployed. Germany annexed Austria in 1938, so I read the recovery of output up to 1937.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Albrecht Ritschl, "[Deficit spending in the Nazi recovery, 1933-1938: A critical reassessment](https://doi.org/10.1006/jjie.2002.0515){:target="_blank"}" (Journal of the Japanese and International Economies, 2002), on why the deficits did not drive the speed of the recovery. Adam Tooze, *The Wages of Destruction: The Making and Breaking of the Nazi Economy* (Allen Lane, 2006), on rearmament and what it cost. Michael R. Darby, "[Three-and-a-Half Million U.S. Employees Have Been Mislaid: Or, an Explanation of Unemployment, 1934-1941](https://doi.org/10.1086/260407){:target="_blank"}" (Journal of Political Economy, 1976), on counting relief workers in the American rate.

{% include ft-charts-script.html %}
