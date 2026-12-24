---
title: "The Gold Bloc: France Held On to Gold and Lost the 1930s"
seo_title: "France and the Gold Bloc in the 1930s: What It Cost"
date: 2035-01-16 15:00:00 +0100
last_modified_at: 2035-01-16
permalink: /articles/gold-bloc-france-1930s
excerpt: "France kept the franc on gold for five years after Britain let the pound go. In 1935 French output was a sixth below its level of 1929, while Britain's was above it."
description: "France and the gold bloc in the 1930s: a franc two thirds dearer, prices down a quarter and output a sixth below 1929 until France devalued in 1936."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "When Britain and then the United States gave up gold, France stayed, with the largest gold reserve in Europe and the memory of a franc that had nearly collapsed. Its economy paid for that choice for the rest of the decade."
cover:
  image: /assets/images/articles/gold-bloc-france-1930s/cover.jpg
  alt: "Black-and-white photograph of two workers in aprons pushing small carts loaded with gold bars through the steel doors of an underground vault, watched by three men in suits."
  credit: "Gold bars in the vaults of the Banque de France, August 1936, Agence Meurisse, Bibliothèque nationale de France, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:R%C3%A9organisation_de_la_Banque_de_France_-_vue_int%C3%A9rieure_les_bureaux,_les_caves,_les_coffres-forts_-_btv1b9046204m.jpg"
  position: "50% 40%"
  creator: "Agence de presse Meurisse"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 25 September 1936 the governments of the United States, Britain and France put out the same statement at the same time. Most of it was about peace and stable exchange rates, but one sentence carried the news: the French government had decided "to propose to its Parliament the readjustment of its currency".[^tripartite] A week later the franc was devalued. France was the last large country to let go of gold, five years after Britain and three after the United States.

Why did France hold on so long, and what did it cost? A large gold reserve and the memory of a franc that had nearly collapsed kept it there, and the cost was high. While the countries that left gold early were growing again by the middle of the decade, French output stayed below its level of 1929 to the end of the decade. It is one of the clearest cases of what a fixed exchange rate asks of a country when its neighbours let theirs go. I follow France from 1926 to 1938 in the yearly series of the Global Macro Database, next to Britain.

## Gold Poured Into Paris, and the Franc Grew Dear

France had good reasons to trust gold. In the first half of the 1920s the franc lost most of its value, and in 1926 prices rose by almost a third in a single year. Raymond Poincaré, who became prime minister that summer, balanced the budget and fixed the franc at about a fifth of its value before the First World War. That rate was low, so French goods were cheap abroad and money came in. The Banque de France turned much of it into gold, and between 1927 and 1932 France's share of the world's gold reserves rose from 7% to 27%.[^irwin]

That gold made France feel safe, and it meant there was no run on the franc that forced its hand, as there had been on the pound. When Britain left gold in September 1931 and the United States in 1933, France stayed, and in July 1933 it formed a gold bloc with Belgium, the Netherlands, Switzerland, Italy and Poland. Each time another country let its currency fall, the franc became dearer against it:

{% capture code_franc %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="1940-12-31")

# each currency per US dollar
rates = economics.get_exchange_rates(period="yearly")
rates.index = rates.index.astype(str)

franc = 1 / rates["France"]
franc_in_pounds = rates["United Kingdom"] / rates["France"]

# 1929 = 100: a rise means a dearer franc
franc = (franc / franc.loc["1929"] * 100).loc["1926":"1938"]
franc_in_pounds = (franc_in_pounds / franc_in_pounds.loc["1929"] * 100).loc["1926":"1938"]

exports = economics.get_exports(countries=["France", "United Kingdom"])
exports.index = exports.index.astype(str)
exports = exports.loc["1926":"1938"]
exports = exports / exports.loc["1929"] * 100
```
{% endcapture %}
{% include ft-chart.html id="gbf-franc" src="/assets/data/article-charts.json" label="The value of the French franc in US dollars and in pounds, and the exports of France and the United Kingdom, yearly from 1926 to 1938, 1929 = 100" code=code_franc mcp="In the Global Macro Database, what were the yearly exchange rates of France and the United Kingdom against the US dollar and the exports of France and the United Kingdom from 1926 to 1938, and how much did the value of the franc in dollars and in pounds and both countries' exports change from 1929 to 1935?" %}

**By 1935 the franc bought about two thirds more dollars and pounds than in 1929.**

For French firms that sold abroad this was a heavy blow. Their prices in francs now looked expensive in London and New York, at a time when world trade was shrinking anyway. Measured in francs, French exports in 1935 were less than a third of what they had been in 1929. British exports, in pounds, fell far less and were growing again by then.

## Prices Had to Fall Instead

A country that keeps its exchange rate while its trading partners devalue has one other way to become cheaper: its own prices and wages have to come down. That is a slow and painful way to get there, and France went down it for four years:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="1940-12-31")

countries = ["France", "United Kingdom"]

prices = economics.get_consumer_price_index(countries=countries, period="yearly")
prices.index = prices.index.astype(str)
prices = prices.loc["1926":"1938"]
prices = prices / prices.loc["1929"] * 100

# a simple real rate: the short-term rate minus inflation of the same year
short_rate = economics.get_short_term_interest_rate(countries=countries, period="yearly")
inflation = economics.get_inflation_rate(countries=countries, period="yearly")
real_rate = (short_rate - inflation).loc["1926":"1938"]
```
{% endcapture %}
{% include ft-chart.html id="gbf-prices" src="/assets/data/article-charts.json" label="Consumer prices in France and the United Kingdom, yearly from 1926 to 1938, 1929 = 100, and the short-term interest rate minus inflation" code=code_prices mcp="In the Global Macro Database, what were the consumer price index, the short-term interest rate and consumer price inflation of France and the United Kingdom in each year from 1926 to 1938, with consumer prices set to 100 in 1929, and what was the short-term rate minus inflation in each country in 1935?" %}

**French consumer prices fell by about a quarter between 1929 and 1935, more than twice as much as Britain's.**

Falling prices sound good for shoppers, but they made every debt heavier. A French firm that borrowed in 1935 paid a modest rate on paper, yet with prices falling by 8% that year, the cost after inflation came to about 12%. In Britain, where prices had stopped falling and the Bank of England kept its rate at 2%, the same loan cost about 1%. At that cost few French firms had a reason to borrow and invest.

When prices did not fall fast enough, the government pushed. Pierre Laval, prime minister from June 1935, cut public spending by decree that summer, including the pay of civil servants and the pensions of war veterans. It was meant to prove that France could stay on gold. It made many people angry, and in the elections of the following spring the parties that had supported him lost to the left.

## Output Stayed Below Its Level of 1929

The countries that devalued could cut their interest rates and let prices settle, and their economies picked up. France had to wait for its prices to come down first, and in the meantime the economy shrank:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(inflation_adjusted=True)
gdp.index = gdp.index.astype(str)

# real GDP with the last year before the depression at 100
output = gdp[["France", "United Kingdom", "Belgium"]].loc["1926":"1938"]
output = output / output.loc["1929"] * 100

unemployment = economics.get_unemployment_rate(countries=["France", "United Kingdom"], period="yearly", gmdb_source=True)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1926":"1938"]

# where it stands: real GDP from 1929 to the latest complete year
long_run = gdp[["France", "United Kingdom"]].loc["1929":"2025"]
long_run = long_run / long_run.loc["1929"] * 100
```
{% endcapture %}
{% include ft-chart.html id="gbf-output" src="/assets/data/article-charts.json" label="Real GDP of France, the United Kingdom and Belgium, yearly from 1926 to 1938, 1929 = 100, the unemployment rate of France and the United Kingdom, and real GDP of France and the United Kingdom from 1929 to 2025" code=code_output mcp="In the Global Macro Database, what was the inflation-adjusted gross domestic product of France, the United Kingdom and Belgium in each year from 1926 to 1938 with 1929 set to 100, what were the unemployment rates of France and the United Kingdom over the same years, and how did the real GDP of France and the United Kingdom compare with 1929 in 2025?" %}

**In 1935 French output was a sixth below its level of 1929, while Britain's was 7% above it.**

The comparison with Belgium is the closest to an experiment that this decade offers. It was a member of the gold bloc as well, until its banks got into trouble in March 1935 and it devalued its currency by more than a quarter. Within a year Belgian output was back at its level of 1929, while France, a neighbour with a similar economy, stayed far below its own. Barry Eichengreen and Jeffrey Sachs found the same order across Europe in a paper of 1985: the earlier a country left gold, the sooner it recovered.[^es] French unemployment, as far as estimates of that time can show it, stayed between 14% and 15% from 1932 to 1935.

France got back to its output of 1929 only in 1949, after the Second World War had pushed it down far further. The decades after made up for it. In 2025 French output was almost ten times its level of 1929, against eight and a half times for Britain.

## The Devaluation of 1936 Came Late

The elections of May 1936 brought the Popular Front to power, a coalition of the left under Léon Blum. Within weeks a wave of strikes and factory occupations ended in the Matignon agreements, which raised wages by 7% to 15%, and laws passed in the same month brought a 40-hour week and two weeks of paid holiday. Blum had promised not to devalue, but with wages rising and gold leaving the Banque de France, he had little choice. The tripartite statement of September gave him cover: Britain and the United States agreed not to answer with devaluations of their own. Switzerland and the Netherlands left gold within days, and the gold bloc was gone.

The devaluation did not bring the recovery that Britain had seen after 1931, because prices rose almost at once:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="1940-12-31")

inflation = economics.get_inflation_rate(countries=["France", "United Kingdom"], period="yearly")
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1920":"1939"]
```
{% endcapture %}
{% include ft-chart.html id="gbf-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in France and the United Kingdom, yearly from 1920 to 1939" code=code_inflation mcp="In the Global Macro Database, what was the yearly consumer price inflation of France and the United Kingdom in each year from 1920 to 1939, and in which years did French prices fall?" %}

**In 1937 French consumer prices rose by about a quarter, the most since the franc crisis of 1926.**

Higher wages and a shorter working week raised costs at the same time as the cheaper franc, so French goods hardly became cheaper abroad. The franc had to be devalued again in 1937 and in 1938, and by 1938 it bought about a quarter fewer dollars than in 1929, after two thirds more in 1935. Output in 1938 was no higher than in the year of the devaluation. My reading is that France spent the advantage of the devaluation on the wage rises of the same year. The data shows the timing, and it cannot separate the two.

## Then and Now: Greece Kept the Euro and Iceland Let the Krona Fall

The same choice came back in 2008, inside Europe. [Iceland's three large banks failed in a week](/articles/iceland-financial-crisis-2008) that October, and the krona fell so far that it bought half as many dollars in 2009 as in 2007. Greece, deep in debt, had the euro and no currency of its own to let go. Like France in the 1930s, it could only become cheaper by cutting wages and prices, and the governments of the years after did that under the terms of their rescue loans:

{% capture code_greece %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(inflation_adjusted=True)
gdp.index = gdp.index.astype(str).str[:4].astype(int)


def from_year(series, start, length=9):
    """Real GDP by years from the start year, the start year at 100."""
    part = series.loc[start : start + length - 1]
    part = part / part.loc[start] * 100
    part.index = range(len(part))
    return part


euro_and_krona = pd.DataFrame({"Greece": from_year(gdp["Greece"], 2007), "Iceland": from_year(gdp["Iceland"], 2007)})
gold_and_pound = pd.DataFrame({"France": from_year(gdp["France"], 1929), "United Kingdom": from_year(gdp["United Kingdom"], 1929)})

unemployment = economics.get_unemployment_rate(countries=["Greece", "Iceland"], period="yearly", gmdb_source=True)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["2006":"2015"]
```
{% endcapture %}
{% include ft-chart.html id="gbf-greece" src="/assets/data/article-charts.json" label="Real GDP of Greece and Iceland by years from 2007 and of France and the United Kingdom by years from 1929, year 0 = 100, and the unemployment rate of Greece and Iceland from 2006 to 2015" code=code_greece mcp="In the Global Macro Database, what was the inflation-adjusted gross domestic product of Greece and Iceland in each year from 2007 to 2015 with 2007 set to 100, and of France and the United Kingdom from 1929 to 1937 with 1929 set to 100, and what were the unemployment rates of Greece and Iceland from 2006 to 2015?" %}

**Eight years on, Iceland's output was above its level of 2007, while Greece's was a quarter below it.**

It looks much like France and Britain in the eight years after 1929. Iceland had the harder start, with failed banks whose assets were almost nine times its GDP, yet unemployment there peaked at about 8%, against more than a quarter of the Greek labour force in 2013. Greece did get its wages and prices down, as France did, and it took years of lost output to get there.

For a country with a fixed rate, the figures to watch are the ones that broke France: its prices against those of the countries it competes with, and its interest rate after inflation when prices fall. When the first keeps moving the wrong way and the second keeps rising, the exchange rate is being defended with output and jobs. Because of its gold, nobody could force France off the gold standard, and that is what let it wait until 1936.

[^tripartite]: [Statement by the Secretary of the Treasury (Morgenthau), 25 September 1936, Foreign Relations of the United States, 1936, volume I](https://history.state.gov/historicaldocuments/frus1936v01/d459){:target="_blank"}
[^irwin]: [Douglas A. Irwin, "Did France Cause the Great Depression?", NBER Working Paper 16350, 2010](https://www.nber.org/papers/w16350){:target="_blank"}
[^es]: [Barry Eichengreen and Jeffrey Sachs, "Exchange Rates and Economic Recovery in the 1930s", The Journal of Economic History, 1985](https://doi.org/10.1017/S0022050700035178){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for yearly exchange rates against the US dollar, exports, consumer prices, inflation, short-term interest rates, real GDP and unemployment rates by country: France, the United Kingdom and Belgium from 1920 to 1939, France and the United Kingdom to 2025, and Greece and Iceland from 2006 to 2015. The wording of the tripartite statement is from the State Department's Foreign Relations of the United States, and France's share of world gold reserves from Douglas Irwin's paper of 2010.

**How the series is built:** every series is yearly, and the exchange rates and interest rates are averages over the year. The database gives each currency per US dollar and puts the francs and other currencies that later joined the euro in euros at their fixed conversion rates, which leaves ratios between years unchanged. Real GDP and unemployment before 1940 are reconstructions by historians, made in different ways in each country.

**What I did to it:** I took one over francs per dollar for the franc in dollars and divided pounds per dollar by francs per dollar for the franc in pounds, and set both, consumer prices, exports and real GDP to 100 in 1929, the last year before the depression. The real interest rate is the short-term interest rate of a year minus consumer price inflation of the same year. For Then and Now I set real GDP to 100 in the last year before each slump, 2007 and 1929, and counted the years from there.

**Limits:** yearly averages blur the months around each devaluation, so the franc of October 1936 shows up partly in 1936 and mostly in 1937. Exports are in each country's own currency at current prices, so their fall includes falling export prices. The real rate uses inflation of the same year, where a borrower cares about the next one. The comparison with Britain, Belgium and Iceland shows the order of the recoveries, and it cannot prove the exchange rate caused them: banks, budgets, tariffs and, in 1936, wages differed as well.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Douglas A. Irwin, "[Did France Cause the Great Depression?](https://www.nber.org/papers/w16350){:target="_blank"}" (NBER Working Paper 16350, 2010), on how the Banque de France held on to its gold. Barry Eichengreen and Jeffrey Sachs, "[Exchange Rates and Economic Recovery in the 1930s](https://doi.org/10.1017/S0022050700035178){:target="_blank"}" (The Journal of Economic History, 1985, vol. 45, no. 4), which compares European countries by when they devalued. For the other side of the story, [why Britain left the gold standard in 1931](/articles/britain-leaves-gold-standard-1931), and how [Churchill put the pound back on gold in 1925](/articles/churchill-gold-standard-1925).

{% include ft-charts-script.html %}
