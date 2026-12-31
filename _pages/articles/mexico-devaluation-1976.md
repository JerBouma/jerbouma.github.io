---
title: "Mexico's 1976 Devaluation: The End of 12.50 Pesos"
seo_title: "Mexico 1976 Devaluation: Why the Peso Peg of 1954 Broke"
date: 2037-06-30 15:00:00 +0200
last_modified_at: 2037-06-30
permalink: /articles/mexico-devaluation-1976
excerpt: "For 22 years a dollar cost 12.50 pesos. In the autumn of 1976 Mexico let the peso go twice, and by November it had lost more than half its value."
description: "Mexico's 1976 devaluation: why the peso peg of 12.50 per dollar, held since 1954, broke on 31 August 1976, how the peso lost half its value and what came after."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For more than two decades Mexico's currency was as steady as the dollar itself. In the last months of a presidency that had spent freely, it fell apart."
cover:
  image: /assets/images/articles/mexico-devaluation-1976/cover.jpg
  alt: "A black and white photograph of President Gerald Ford and President Luis Echeverría of Mexico in profile, side by side, with a crowd and a small American flag behind them."
  credit: "Gerald Ford and Luis Echeverría at the border in Nogales, 21 October 1974, David Hume Kennerly, public domain (Gerald R. Ford Library, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:President_Gerald_Ford_meets_with_Mexican_President_Luis_Echeverria.jpg"
  position: "50% 40%"
  creator: "David Hume Kennerly"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 31 August 1976 the Mexican government stopped selling dollars at 12.50 pesos. That price had held since April 1954, through four presidents and through the end of the gold-backed dollar in 1971, and a whole generation had never known another one. The next morning a dollar cost 20.50 pesos. Three months later, in the last days of President Luis Echeverría, it cost 26.50.

Why did a rate that survived 22 years break so quickly? Mexico's prices had started to rise far faster than American ones while the government spent and borrowed heavily, and once Mexicans began to doubt the peso they moved their money into dollars faster than the central bank could supply them. The story is told with the Bank for International Settlements' daily exchange rates from 1954 and the Global Macro Database for prices and public finances.

## Twenty-Two Years at 12.50 Pesos

After the devaluation of 1954 Mexico had a long stretch of calm that its economists called 'stabilizing development'. The economy grew quickly, the budget stayed close to balance and the central bank kept a tight hand on credit. A fixed exchange rate only works if prices at home rise about as fast as those of the country you are fixed to, and for most of the 1960s they did:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1954-01-01", end_date="1976-12-31")

inflation = economics.get_inflation_rate(period="yearly")[["Mexico", "United States"]]

# the average rates before and after 1973
calm = inflation.loc["1959":"1972"].mean()
late = inflation.loc["1973":"1976"].mean()
```
{% endcapture %}
{% include ft-chart.html id="m76-prices" src="/assets/data/article-charts.json" label="Consumer price inflation in Mexico and the United States, 1955 to 1976" code=code_prices mcp="Using the Global Macro Database, what was the yearly inflation rate of Mexico and the United States from 1955 to 1976, and what were the averages from 1959 to 1972 and from 1973 to 1976?" %}

**For more than a decade Mexican prices rose barely faster than American ones, which is what a fixed rate needs.**

That changed after 1972. In 1973, the year the OPEC oil embargo quadrupled the price of oil, prices in the United States rose quickly too, but in Mexico they rose about twice as fast for four years in a row. Every year of that made Mexican goods more expensive for foreigners and imports cheaper for Mexicans, while the peso stayed where it was.

## Echeverría Spent More Than Mexico Earned

Echeverría took office in December 1970 and wanted growth to reach more people, a programme his government called 'shared development'. It built roads, schools and housing, raised wages, set up new state companies and subsidised food and fuel. The Banco de México's own history of the period puts the deficit of the whole public sector, state companies included, at about 2% of GDP in 1970 and almost 10% in 1975.[^banxico] The money came from loans abroad and from the central bank itself:

{% capture code_spending %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1980-12-31")

spending = economics.get_government_expenditure_to_gdp_ratio(countries=["Mexico"])
debt = economics.get_government_debt_to_gdp_ratio(countries=["Mexico"])

# total reserves in billions of US dollars
reserves = economics.get_foreign_exchange_reserves(countries=["Mexico"]) / 1000
```
{% endcapture %}
{% include ft-chart.html id="m76-spending" src="/assets/data/article-charts.json" label="Government spending and debt of Mexico as a share of GDP, and its total reserves, 1965 to 1980" code=code_spending mcp="Using the Global Macro Database and the World Bank, what were the government expenditure and government debt of Mexico as a share of GDP, and its total reserves in US dollars, in each year from 1965 to 1980?" %}

**In five years government spending went from about a sixth of the economy to about a quarter.**

Echeverría assured the country more than once that there would be no devaluation.[^nsa] Mexicans with savings took their own precautions. Banks in Mexico let their customers hold accounts in dollars, and the share of deposits held that way rose from about a sixth in 1970 to about two-fifths in 1976, according to the same history. Others sent their money across the border. The central bank kept selling dollars at the old price to everyone who asked, and by the summer of 1976 it was running out of them.

## The Peso Floated Twice

The float of 31 August came with a promise that the peso would soon settle at a new, fixed level. Mexico asked the IMF for help, its first programme with the Fund in almost two decades, and accepted a three-year plan to bring its deficit down.[^nsa] In mid-September the central bank named a new rate of about 19.90 pesos, and for a few weeks it held:

{% capture code_peso %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1954-01-01", end_date="2025-12-31")

# BIS rates are in new pesos; one new peso replaced 1,000 old pesos in 1993
peso = economics.get_exchange_rates(period="daily", rounding=8)["Mexico"].dropna() * 1000
peso.index = peso.index.astype(str)

autumn_1976 = peso.loc["1976-06-01":"1977-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="m76-peso" src="/assets/data/article-charts.json" label="Mexican pesos per US dollar, daily 1976 to 1977 and monthly 1954 to 2025" code=code_peso mcp="Using the BIS daily exchange rates, how many Mexican pesos did a US dollar cost on each day from 1 August 1976 to 31 December 1977, in the old pesos of before 1993 (the new peso rate times 1,000), and on which day in 1976 was the peso at its weakest?" %}

**By late November a dollar cost more than twice as many pesos as in August.**

The calm lasted only a few weeks. The government granted large wage rises to make up for the devaluation, and money kept leaving. On 26 October the central bank said it would stop intervening in the market, and the peso fell again at once.[^banxico] In November a rumour went round that the army would take power on the 20th, which Echeverría had to deny in public, and two days before that date his government seized around 100,000 hectares of farmland in Sonora for landless peasants. For many business owners it was one more reason to get out of pesos.

The worst ended with the change of president. José López Portillo took office on 1 December 1976 and asked in his first speech for national reconciliation. Within a week the peso was back at about 20, and from early 1977 it stayed close to 22.70 for almost two years. Mexico has never had a fixed rate that long again. A dollar cost almost 18 pesos in December 2025, which in the old pesos of 1976 is about 18,000, roughly 1,400 times the 12.50 that once looked permanent.

## Prices Caught Up, Then Oil Brought the Lenders Back

A devaluation helps a country sell abroad only for as long as its prices don't eat it up. The fall of the peso made every imported good dearer at once, and inflation went up to about a third a year in the summer of 1977. Even so, Mexico came out of it a good deal cheaper for foreigners than before. A real exchange rate measures that: it weighs the peso against the currencies of the countries Mexico trades with and corrects for the difference in inflation, so a higher value means Mexican goods are more expensive abroad:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1985-12-31")

inflation = economics.get_inflation_rate(period="monthly")["Mexico"]

real_rate = economics.get_real_effective_exchange_rate(countries=["Mexico"])
real_rate = real_rate / real_rate.loc["1970"].iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="m76-after" src="/assets/data/article-charts.json" label="Twelve-month inflation and the real effective exchange rate of Mexico, 1965 to 1985" code=code_after mcp="Using the BIS consumer prices and the Global Macro Database, what was the twelve-month inflation rate of Mexico in each month from 1970 to 1985, and what was its real effective exchange rate in each year from 1965 to 1985?" %}

**Within five years the peso was as expensive in real terms as it had been before the float.**

Oil undid the gain. Large discoveries in the south of the country, announced from 1976 on, gave Mexico access to almost unlimited foreign credit.[^country] López Portillo's government borrowed and spent on a scale beyond Echeverría's, prices kept rising faster than abroad, and the peso was again only allowed to slip slowly against the dollar. When the oil price fell in 1981 the same story repeated itself on a larger scale: a devaluation in February 1982 and, that August, the [debt crisis](/articles/latin-american-debt-crisis-1982) that spread through Latin America. In my reading 1976 was a warning, but the oil made it look as if Mexico no longer had to listen to it.

## Then and Now: Kazakhstan's Tenge Took the Same Road

Almost forty years later another oil exporter let its currency go. Kazakhstan had kept the tenge in a band against the dollar and had already lowered it once, in February 2014. In the year after that the oil price halved and the rouble of Russia, its largest neighbour, collapsed. On 20 August 2015 the government gave up and let the tenge float. "This is not a devaluation," the central bank's governor said, "this is a transition to a freely floating rate."[^astana] Its path afterwards was close to that of the peso:

{% capture code_tenge %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1976-01-01", end_date="2017-12-31")

rates = economics.get_exchange_rates(period="daily", rounding=8)
rates.index = rates.index.astype(str)

# 500 trading days from the last day of the old rate, that day = 100
peso = rates["Mexico"].dropna().loc["1976-08-31":].iloc[:501]
peso = (peso / peso.iloc[0] * 100).reset_index(drop=True)
tenge = rates["Kazakhstan"].dropna().loc["2015-08-19":].iloc[:501]
tenge = (tenge / tenge.iloc[0] * 100).reset_index(drop=True)

inflation = economics.get_inflation_rate(period="yearly")[["Mexico", "Kazakhstan"]]
```
{% endcapture %}
{% include ft-chart.html id="m76-tenge" src="/assets/data/article-charts.json" label="The Mexican peso from 1976 and the Kazakh tenge from 2015 in the 500 trading days after their floats" code=code_tenge mcp="Using the BIS daily exchange rates, how did the Kazakh tenge per US dollar move from 19 August 2015 to August 2017, on which day was it weakest, and how does that compare with the Mexican peso from 31 August 1976 to August 1978?" %}

**At their worst both currencies had lost about half their value, and two years later a dollar still cost about four-fifths more in either of them.**

Kazakhstan floated because oil and the rouble fell, while Mexico had broken the peso with its own spending. The ending was also kinder. Inflation in Kazakhstan rose to about 15% in the year after the float, about half of Mexico's in 1977, and it came down again the next year. Kazakhstan moved to an inflation target on the day of the float, while Mexico's government kept spending, and I think that explains most of the difference.

For a country that holds its currency at a fixed price I would watch three things that Mexico showed in 1976. The first is the real exchange rate, which shows how far prices at home have run ahead of the rate. Next to that, the share of savings that people at home already keep in dollars, because they are the first to leave. And finally the reserves the central bank has left against what it may have to pay out, as the [Tequila crisis](/articles/tequila-crisis-1994) would show again in 1994.

[^banxico]: [Banco de México, Historia del Banco de México, volume XIV, chapter 14 (in Spanish)](https://www.banxico.org.mx/elib/hbm/14/14.html){:target="_blank"}
[^nsa]: [National Security Archive, Electronic Briefing Book 115, on the peso crisis of 1976](https://nsarchive2.gwu.edu/NSAEBB/NSAEBB115/index.htm){:target="_blank"}
[^country]: [Library of Congress, Mexico: A Country Study, Macroeconomic Management](https://countrystudies.us/mexico/66.htm){:target="_blank"}
[^astana]: [The Astana Times, Kazakh government switches to inflation targeting, 20 August 2015](https://astanatimes.com/2015/08/kazakh-government-switches-to-inflation-targeting-as-tenge-drops-26-percent-against-dollar/){:target="_blank"}

### Data and method

**Source:** the Bank for International Settlements' daily US dollar exchange rates for the peso, April 1954 to December 2025, and the tenge, 2015 to 2017, and its consumer prices for monthly inflation in Mexico, 1970 to 1985; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for yearly inflation, government spending and debt, and the real effective exchange rate; the World Bank's World Development Indicators for total reserves, from the IMF's International Financial Statistics.

**How the series is built:** the exchange rate is pesos or tenge per US dollar on each trading day. Inflation is the change in consumer prices on the same month a year earlier (monthly) or in the average price level on the year before (yearly). Spending and debt are those of the central government as a share of GDP. Reserves are the stock at the end of each year in current dollars, gold included.

**What I did to it:** the BIS quotes the peso in new pesos for the whole period, so I multiplied every rate by 1,000 to show the old pesos of 1976. For the long tab I kept the last rate of each month. I rebased the real effective exchange rate to 1970 = 100 and set both currencies to 100 on the last trading day of the old rate. Nothing else is adjusted.

**Limits:** the government figures leave out the state companies, whose deficits were a large part of the total, so the size of the public deficit comes from the Banco de México's history and not from the chart. The yearly data can't show the weeks in which the reserves ran out. The events come from the sources cited.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Carlos Bazdresch and Santiago Levy, "[Populism and Economic Policy in Mexico, 1970-1982](https://www.nber.org/books-and-chapters/macroeconomics-populism-latin-america/populism-and-economic-policy-mexico-1970-1982){:target="_blank"}", in Rudiger Dornbusch and Sebastian Edwards (eds.), The Macroeconomics of Populism in Latin America (University of Chicago Press, 1991), on the spending of both presidencies and why it ended in devaluation. Edward Buffie, "[The Lopez Portillo Administration](https://www.nber.org/chapters/c8958.pdf){:target="_blank"}", in Jeffrey Sachs (ed.), Developing Country Debt and Economic Performance, Volume 2 (University of Chicago Press, 1990), on how the oil discoveries opened the way to foreign borrowing. The Banco de México's [own history of the period](https://www.banxico.org.mx/elib/hbm/14/14.html){:target="_blank"} (in Spanish), for the months of 1976 seen from inside the central bank.

{% include ft-charts-script.html %}
