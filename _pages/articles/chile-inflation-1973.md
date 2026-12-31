---
title: "Chile's 1970s Inflation: Eight Years to Get Below 10%"
seo_title: "Chile Inflation 1973: Causes and How It Ended"
date: 2037-06-02 15:00:00 +0200
last_modified_at: 2037-06-02
permalink: /articles/chile-inflation-1973
excerpt: "Seven months after the coup of September 1973, consumer prices in Chile were more than eight times as high as a year before. The budget was closed by 1975, but inflation only fell below 10% in December 1981."
description: "Chile's inflation of the 1970s in data: why prices rose more than 500% after the 1973 coup, why it took eight years to bring them down, and how the 1990s compare."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Allende's government fixed the prices of thousands of goods and paid its bills with new money. The generals who overthrew him freed the prices and closed the budget, and still needed eight years."
cover:
  image: /assets/images/articles/chile-inflation-1973/cover.jpg
  alt: "A black and white newspaper photo of President Salvador Allende raising a drinking horn on a curved stand, next to an army general and two naval officers in white caps, with a crowd behind them."
  credit: "Salvador Allende at the military parade in Santiago, 1971, Biblioteca del Congreso Nacional de Chile, CC BY 3.0 CL (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Allende_en_Parada_Militar.JPG"
  position: "50% 35%"
  creator: "Biblioteca del Congreso Nacional de Chile"
  license: "https://creativecommons.org/licenses/by/3.0/cl/deed.en"
---

In Santiago in 1972 and 1973 people spent hours in line in front of shops and supermarkets. The government of Salvador Allende set maximum prices for more than three thousand goods, and inspectors closed stores, confiscated goods and fined owners who charged more, some of whom went to jail. What could not be found in the shops was sold on a black market that grew month by month.[^edw]

How did Chile's inflation pass 500% after the military coup of September 1973, and why did it take eight years to bring down? The government had paid for its deficits with new money, and the price controls only hid what that did to prices. When the generals freed prices in October 1973, the rise showed at once. They closed the budget by 1975 at the cost of a deep recession, but wages and the exchange rate kept following past inflation, and it was December 1981 before prices rose less than 10% in a year. It matters because once inflation is built into wages and contracts, it keeps going long after its cause is gone. I follow money, prices and output in the Global Macro Database from 1965 to 1985, with monthly consumer prices from the Bank for International Settlements.

## The Government Paid Its Bills With New Money

Allende won the presidential election of September 1970 with 37% of the vote and took office in November. His government nationalised the banks and most of industry and raised spending far beyond what taxes brought in. Its economists expected factories to have plenty of spare capacity, so that more demand would raise output and not prices. In November 1971 Chile stopped paying its foreign debt, which closed off borrowing abroad, and the central bank covered the gap. By 1973 the budget deficit had reached about 23% of GDP, up from half a percent in 1970.[^cs] For a while, prices did not seem to notice:

{% capture code_money %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1980-12-31")

# per year: the growth of the money supply (cash and current accounts) and of consumer prices
money = economics.get_money_supply(countries="Chile", measure="M1", growth=True)
inflation = economics.get_inflation_rate(period="yearly")["Chile"]
```
{% endcapture %}
{% include ft-chart.html id="cl7-money" src="/assets/data/article-charts.json" label="Growth of the money supply and of consumer prices in Chile per year, 1965 to 1980, on a log scale" code=code_money mcp="According to the Global Macro Database, by how much did Chile's M1 money supply and its consumer prices grow in each year from 1965 to 1980?" %}

**In 1971 the money supply doubled, and consumer prices rose only about a fifth.**

The price controls kept the official index down. Shops sold out at the official price, and the rest of the money went to the black market and into queues. In 1972 the controls could no longer hold, and by December the official index was more than two and a half times as high as a year before. Wage rises that were meant to keep up with prices were paid for with more new money, and by 1973 wages and salaries bought about a third less than at their peak in 1971.[^edw]

## Freed Prices Showed What Had Been Building Up

On 11 September 1973 the armed forces under General Augusto Pinochet overthrew Allende, who died in the presidential palace during the attack. The new government lifted most price controls and began to merge the six exchange rates of the Allende years into one.[^cs] What had been held back came out within weeks:

{% capture code_monthly %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1985-12-31")

# the change in consumer prices on the same month a year earlier
twelve_month = economics.get_inflation_rate(period="monthly")["Chile"]

first_below_ten = twelve_month.loc["1974":][twelve_month.loc["1974":] < 0.10].index[0]
```
{% endcapture %}
{% include ft-chart.html id="cl7-monthly" src="/assets/data/article-charts.json" label="Twelve-month consumer price inflation in Chile, monthly, 1965 to 1985, on a log scale" code=code_monthly mcp="What was the twelve-month consumer price inflation rate of Chile in each month from January 1965 to December 1985 according to the Bank for International Settlements, and in which month was it highest?" %}

**In April 1974 consumer prices were more than eight times as high as a year before.**

Part of that jump was old inflation coming into view. Under the controls the official index had recorded prices that few people actually paid, and once shops could charge what goods cost, the index caught up. That makes the rise after the coup look sharper than it was, and the inflation of 1972 and 1973 look milder than it was.

## The 1975 Shock Closed the Budget and Cost a Seventh of Output

The new government cut subsidies, raised taxes, laid off public employees and sold back companies that the state had taken over. Then, at the end of 1974, the price of copper, Chile's main export, fell by about half in real terms while oil became four times as expensive.[^cs] In March 1975 the American economist Milton Friedman visited Chile and gave talks in Santiago.[^em] In April the finance minister, Jorge Cauas, announced a programme of further spending cuts that became known as the shock treatment. That year the deficit was down to less than half a percent of GDP, and output fell further than in any other year since 1965:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1985-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries="Chile")["Chile"]

# real GDP per person with 1970 = 100
per_person.index = per_person.index.astype(str)
level = per_person / per_person.loc["1970"] * 100
```
{% endcapture %}
{% include ft-chart.html id="cl7-output" src="/assets/data/article-charts.json" label="Real GDP per person in Chile with 1970 = 100, yearly, 1965 to 1985" code=code_output mcp="According to the Global Macro Database, what was the real GDP per capita of Chile in each year from 1965 to 1985, and by how much did it change in each year?" %}

**In 1975 output per person fell by about a seventh, and prices still rose more than fourfold over the year.**

The budget was no longer the problem, yet inflation came down only slowly. By law, wages were raised in line with the inflation of the months before, and the central bank devalued the peso in step with past prices too.[^cs] Each year's inflation was carried into the next year's wages and the next year's exchange rate. Output only got back to its level of 1971 in 1980.

## Wages and the Peso Kept Inflation Going Until 1981

To break that loop, the government stopped letting the exchange rate follow past prices. From January 1978 it announced in advance how fast the peso would fall against the dollar, at a rate below inflation, and in June 1979 it fixed the peso at 39 to the dollar.[^cs] Wages were still raised in line with past inflation, so they rose faster than the prices of goods that competed with imports, and the peso grew more and more expensive.

Inflation did come down. The twelve-month rate fell below 10% in December 1981, more than eight years after the coup. It did not stay there: the fixed peso and a boom in foreign borrowing ended in the [banking crisis of 1982](/articles/chile-banking-crisis-1982), the peso was devalued in June of that year, wage indexation was abolished with it, and a year later inflation was back above 30%.

## Then and Now: The Second Disinflation Came With Growth

Chile brought inflation down a second time in the 1990s, from a much lower level and in a different way. A law of October 1989 made the central bank independent of the government, and from 1991 it announced each year a target for inflation, a little lower than the last. In 1999 it let the peso float and set a permanent target of 3% a year, with a range of 2% to 4%.[^cs] Counted from the year each disinflation started, 1974 and 1990, the second went far better for output:

{% capture code_1990s %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1974-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(period="yearly")["Chile"]
per_person = economics.get_real_gross_domestic_product_per_capita(countries="Chile")["Chile"]
inflation.index = inflation.index.astype(str)
per_person.index = per_person.index.astype(str)

# ten years from the start of each disinflation, output per person with the first year = 100
inflation_from_1974 = inflation.loc["1974":"1984"].reset_index(drop=True)
inflation_from_1990 = inflation.loc["1990":"2000"].reset_index(drop=True)
output_from_1974 = (per_person.loc["1974":"1984"] / per_person.loc["1974"] * 100).reset_index(drop=True)
output_from_1990 = (per_person.loc["1990":"2000"] / per_person.loc["1990"] * 100).reset_index(drop=True)

# the twelve-month rate, monthly, 1990 to 2025
twelve_month = economics.get_inflation_rate(period="monthly")["Chile"].loc["1990-01":"2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="cl7-1990s" src="/assets/data/article-charts.json" label="Consumer price inflation and real GDP per person in Chile by years from 1974 and from 1990, and twelve-month inflation, monthly, 1990 to 2025" code=code_1990s mcp="According to the Global Macro Database, what were Chile's yearly consumer price inflation and real GDP per capita from 1974 to 1984 and from 1990 to 2000, and according to the Bank for International Settlements, what was Chile's twelve-month inflation rate in each month from January 1990 to December 2025?" %}

**Ten years after 1990 output per person was almost two thirds higher, while ten years after 1974 it was about where it had started.**

The two episodes are not equal: the 1990s started from inflation of about a quarter a year, not several hundred percent, and the budget was in surplus. But the ending was steadier. Inflation reached the target range by the end of the decade and has mostly stayed near it, apart from bursts in 2008 and after the pandemic, when it peaked at about 14% in August 2022. In December 2025 consumer prices were 3.5% higher than a year before, inside the central bank's range.

For a country that is trying to bring a long inflation down, the series I would watch are the share of the budget paid for by the central bank, how wages are set, and the exchange rate. In the 1970s Chile closed the budget within two years, while wages kept following past inflation until 1982.

[^edw]: [Sebastian Edwards, "Inflation and the Corruption of Currency in Latin America: Chile, 1970–1973" (Journal of Policy History, 36(4), October 2024)](https://www.cambridge.org/core/journals/journal-of-policy-history/article/inflation-and-the-corruption-of-currency-in-latin-america-chile-19701973/4A1C4951B23274E12345A16557FCAD7C){:target="_blank"}
[^cs]: [Rodrigo Caputo and Diego Saravia, "The Monetary and Fiscal History of Chile, 1960–2016" (Becker Friedman Institute, University of Chicago, working paper, January 2019)](https://bfi.uchicago.edu/wp-content/uploads/The-Case-of-Chile.pdf){:target="_blank"}
[^em]: [Sebastian Edwards and Leonidas Montes, "Milton Friedman in Chile: Shock Therapy, Economic Freedom, and Exchange Rates" (Journal of the History of Economic Thought, 42(1), March 2020)](https://www.cambridge.org/core/journals/journal-of-the-history-of-economic-thought/article/abs/milton-friedman-in-chile-shock-therapy-economic-freedom-and-exchange-rates/D58D1A94977A748FA9A9F154EB002E37){:target="_blank"}

### Data and method

**Source:** yearly consumer price inflation, the growth of the M1 money supply and real GDP per person of Chile come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1965 to 1985 and the years 1974 to 1984 and 1990 to 2000. The monthly twelve-month inflation rate, January 1965 to December 2025, comes from the Bank for International Settlements. The budget deficits in the text, 23% of GDP in 1973 and less than half a percent in 1975, are from Caputo and Saravia (2019).

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before, and the twelve-month rate compares each month's price level with the same month a year earlier. M1 is cash plus current account deposits. Real GDP per person is GDP at constant prices divided by the population. The currency change of 1975, when one peso replaced 1,000 escudos, does not affect the rates.

**What I did to it:** money growth and inflation are shown on a log scale, so that 20% to 40% and 200% to 400% look the same size. Real GDP per person is set to 100 in 1970, and in the comparison of the two disinflations to 100 in the first year, 1974 and 1990, with ten years after each. All inflation figures in the text are twelve-month rates, except in that comparison, which uses yearly averages.

**Limits:** under the price controls of 1971 to 1973 the official price index understates what households paid, so inflation in those years was higher than the data shows, and the jump after October 1973 partly catches up with it. The Global Macro Database gives a much smaller deficit for 1973 than Caputo and Saravia, who rebuild the public accounts, so I use their figure in the text. The data shows when prices and output moved, not why: the role of indexation and of the exchange rate is the reading of the economic literature and mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database and the BIS series directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Felipe Larraín and Patricio Meller, "[The Socialist-Populist Chilean Experience, 1970-1973](https://ideas.repec.org/h/nbr/nberch/8301.html){:target="_blank"}" (in Rudiger Dornbusch and Sebastian Edwards, eds., The Macroeconomics of Populism in Latin America, University of Chicago Press, 1991), on the Allende years from the inside of the economy. Rodrigo Caputo and Félix Ordóñez, "[The failure of shock therapy during the Chilean military dictatorship (1974–1979)](https://ideas.repec.org/a/ecr/col070/81706.html){:target="_blank"}" (CEPAL Review 144, 2024), which argues that the deficit cut of 1974 was too small and too little trusted to stop inflation quickly.

{% include ft-charts-script.html %}
