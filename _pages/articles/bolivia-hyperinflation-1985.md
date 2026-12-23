---
title: "Bolivia's Hyperinflation of 1985: 11,700% and How It Ended"
seo_title: "Bolivia's Hyperinflation of 1985 and Decree 21060 in Data"
date: 2029-05-22 15:00:00 +0200
last_modified_at: 2028-04-25
permalink: /articles/bolivia-hyperinflation-1985
excerpt: "In 1985 prices in Bolivia rose so fast that people spent their pay the day they got it. One decree stopped it within weeks, and the country paid for that with years of lost income."
description: "Bolivia's hyperinflation of 1985 in data: prices rose 11,703% in a year, Decree 21060 cut the deficit from 22.7% to 2.4% of GDP and inflation was 14.4% by 1987."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Bolivia had only just returned to democracy when its money stopped being worth anything. This is the story of how a new president ended that, and of what came after."
cover:
  image: /assets/images/articles/bolivia-hyperinflation-1985/cover.jpg
  alt: "Rusting buildings and conveyor towers of an old mine stand on a grey hill of rubble and tailings on the Bolivian high plateau, under a sky with white clouds."
  credit: "The old Siglo XX tin mine at Llallagua, Bolivia, 2025, photo by HighVoltage 5576, CC BY-SA 4.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Mina_Siglo_XX_buildings.jpg"
  position: "50% 40%"
  creator: "HighVoltage 5576"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In the first half of 1985 money in Bolivia lost its value so fast that people spent their pay the day they got it, or changed it into dollars on the street. Wages, rents and taxes had to be set again every few weeks. The government collected almost no taxes and paid its bills with pesos that the central bank printed for it.

In August a new president signed one decree that ended the printing. How does inflation of this size stop so quickly? The cost of the cure took years to show, and part of it came from the market for tin, far outside Bolivia. I follow prices, money, the budget and output in the Global Macro Database from 1970 onwards, and the price of tin in the World Bank's commodity price data.

## The Foreign Loans Stopped and the Printing Began

For most of the 1970s Bolivia had ordinary inflation. Military governments ruled for most of the decade, and the country borrowed heavily abroad. At the start of the 1980s the loans dried up, as they did across Latin America once Mexico could no longer pay its debts in 1982. In the same year the military stepped down, and the new civilian government of Hernán Siles Zuazo was left with the same bills, far less money and unions that staged hundreds of strikes to make pay keep up with prices.[^loc] Each year after that was worse than the one before:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")

# per year: the change in the average price level on the year before
since_1975 = economics.get_inflation_rate(period="yearly")["Bolivia"].astype(float)
since_1975.index = since_1975.index.astype(str)
since_1975 = since_1975.loc["1975":"2025"]
inflation = since_1975.loc["1975":"1995"]

# the price level, with 1980 at 100
level = (1 + inflation).cumprod()
level = level / level.loc["1980"] * 100

times_1985 = 1 + inflation.loc["1985"]
per_month_1985 = times_1985 ** (1 / 12) - 1
times_1980_to_1986 = level.loc["1986"] / level.loc["1980"]
after = inflation.loc["1987":"1995"].mean()
first_below_10 = inflation.loc["1987":][inflation.loc["1987":] < 0.10].index[0]

# where it stands: 2025, and the last year with higher inflation
in_2025 = since_1975.loc["2025"]
last_higher = since_1975.loc[:"2024"][since_1975.loc[:"2024"] > in_2025].index[-1]
```
{% endcapture %}
{% include ft-chart.html id="bol-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Bolivia per year and the consumer price level with 1980 at 100, both on a log scale, 1975 to 1995, and inflation per year from 1975 to 2025" code=code_inflation mcp="What was the yearly inflation rate of Bolivia in each year from 1975 to 2025 according to the Global Macro Database, in which year after 1987 was it below 10 percent for the first time, and what was it in 2025?" %}

**By 1985 prices rose by close to half every month, which is what economists call hyperinflation.**

The average price level of 1985 was more than a hundred times that of 1984. The peso never recovered from it, and on the first day of 1987 the government replaced it with a new currency, the boliviano, worth a million old pesos.

## The Central Bank Paid the Bills

The pesos came from the central bank. It created base money (notes and coins, plus what banks keep on deposit at the central bank) and lent it to the government to cover whatever the budget lacked. The more it printed, the faster prices rose:

{% capture code_money %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1979-01-01", end_date="1990-12-31")

# base money at the end of each year, and the average price level of the year
money = economics.get_money_supply()["M0"]["Bolivia"].astype(float)
inflation = economics.get_inflation_rate(period="yearly")["Bolivia"].astype(float)
money.index = money.index.astype(str)
inflation.index = inflation.index.astype(str)

level = (1 + inflation).cumprod()
index = pd.DataFrame({"Base money": money / money.loc["1980"], "Consumer prices": level / level.loc["1980"]}) * 100
index = index.loc["1980":"1990"]

money_growth = money.pct_change().loc["1981":"1990"]
times_as_much = index.loc["1985"] / 100
```
{% endcapture %}
{% include ft-chart.html id="bol-money" src="/assets/data/article-charts.json" label="Base money and consumer prices in Bolivia with 1980 at 100 and the change of both per year, on a log scale, 1980 to 1990" code=code_money mcp="What was the M0 money supply of Bolivia at the end of each year from 1980 to 1990 according to the Global Macro Database, and how much did it grow in each of those years?" %}

**In 1985 prices ran ahead of the money, because nobody wanted to hold pesos any longer.**

Someone who expects money to lose half its value within a month spends it at once, and that pushes prices up even faster than the printing alone would. In 1985 base money grew about sixtyfold, and prices rose further still.

Once prices held still, the same thing worked the other way round. From 1987 base money kept growing faster than prices, because people were willing to keep their money in their pockets again. So in the first years after inflation is stopped, fast money growth is less of a warning about inflation than it was before.

## One Decree Closed the Budget

Why did the government need so much new money? Partly because inflation ate its taxes. A tax that is assessed in one month and paid a few months later is worth a fraction of its value by the time it arrives, known as the Olivera-Tanzi effect after the economists Julio Olivera and Vito Tanzi. In 1984 the government took in barely an eighth of what it spent:

{% capture code_budget %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="1995-12-31")

deficit = economics.get_government_deficit_to_gdp_ratio()["Bolivia"]
taxes = economics.get_government_tax_revenue_to_gdp_ratio()["Bolivia"]
spending = economics.get_government_expenditure_to_gdp_ratio()["Bolivia"]
revenue = economics.get_government_revenue_to_gdp_ratio()["Bolivia"]

# the deficit as a positive number, all as a share of GDP
budget = pd.DataFrame({"Deficit": -deficit, "Tax revenue": taxes, "Spending": spending, "Revenue": revenue}).astype(float)
budget.index = budget.index.astype(str)

taxes_before = budget["Tax revenue"].loc["1975":"1978"].mean()
around_the_decree = budget.loc["1984":"1987"]
```
{% endcapture %}
{% include ft-chart.html id="bol-budget" src="/assets/data/article-charts.json" label="Government deficit and tax revenue of Bolivia as a share of GDP, 1975 to 1995, and government spending and revenue, 1982 to 1995" code=code_budget mcp="What were the government deficit, government tax revenue, government revenue and government expenditure of Bolivia as a share of GDP in each year from 1982 to 1990 according to the Global Macro Database?" %}

The less the taxes brought in, the more the central bank had to print, and the more it printed, the less the next taxes were worth. After an election in the middle of 1985, Víctor Paz Estenssoro became president in August. He had held the office before, in 1952, when his government nationalised the big tin mines. Three weeks after taking office he signed Supreme Decree 21060.[^decree] It let the peso float at a single rate, ended most price controls, froze the pay of public employees until the end of the year and let the state oil company raise the price of petrol, which it did several times over. From then on the Treasury was to spend what came in and no more.

**By 1986 the deficit was down from more than a fifth of GDP to a few percent.**

Jeffrey Sachs, an economist who advised the government, wrote that prices stopped rising within weeks of the decree.[^sachs] His explanation is that by 1985 most prices in Bolivia were in effect set in dollars and converted into pesos at the street rate of the day. So when the peso stopped falling, prices stopped rising. The yearly figures can't show those weeks, but they show what came after. Prices that had risen by almost half every month now rose by about a sixth a year, and by 1993 inflation was below 10%.

## Two Months Later the Price of Tin Collapsed

Income per person had been falling since the late 1970s, and the decree did not stop that. The government cut its spending, and then the market for the country's main export broke down:

{% capture code_economy %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2006-12-31")

gdp_per_person = economics.get_real_gross_domestic_product_per_capita()["Bolivia"].astype(float)
gdp_per_person.index = gdp_per_person.index.astype(str)

level = gdp_per_person / gdp_per_person.loc["1977"] * 100
growth = gdp_per_person.pct_change()

years_of_decline = (growth.loc["1978":"1986"] < 0).sum()
fall = level.loc["1986"] / 100 - 1
growth_after = growth.loc["1987":"1995"].mean()
back_above_1977 = level.loc["1978":][level.loc["1978":] > 100].index[0]

# tin in US dollars per tonne, per month
tin = economics.get_commodity_prices()["Tin"].astype(float)
tin.index = tin.index.astype(str)
tin = tin.loc["1980-01":"1990-12"]
tin_fall = tin.loc["1986-06"] / tin.loc["1985-10"] - 1
```
{% endcapture %}
{% include ft-chart.html id="bol-economy" src="/assets/data/article-charts.json" label="Real GDP per person in Bolivia with 1977 at 100, 1970 to 2006, its change per year, 1976 to 1995, and the monthly price of tin in US dollars per tonne, 1980 to 1990" code=code_economy mcp="What was the real GDP per capita of Bolivia in each year from 1977 to 1995 according to the Global Macro Database and how much did it change per year, and what was the monthly price of tin from the World Bank in October 1985 and June 1986?" %}

**Income per person fell nine years in a row, and in 1986 it was about a quarter below its level of 1977.**

Next to natural gas, tin was Bolivia's main export. Its price had been held up by the International Tin Council, a group of producing and consuming countries that bought tin whenever the price sagged. In October 1985 the council announced that it could no longer pay its debts to banks and metal brokers.[^tin] By the middle of 1986 tin sold for less than half its old price. The state mining company cut its workforce from about 27,000 to under 7,000 within a year and shut its mines for months to decide which were worth keeping, and some never reopened.[^mining] The year after the decree was one of the worst for income in the whole series, and growth after that was slow. Income per person got back to the level of 1977 only in 2006.

My reading is that the fall of 1986 belongs to tin at least as much as to the budget cuts, and the data can't split the two. The data does show that prices stayed under control through a shock that could easily have been a reason to start printing again.

## Then and Now: Peru Took Longer, and Bolivia Slipped Back

Peru went down the same road five years later. Its inflation was in the thousands of percent in 1990, when the new government of Alberto Fujimori freed prices and cut subsidies in one day, in what Peruvians call the Fujishock. Both countries cut their deficits, but the price of the cure was very different:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2000-12-31")

inflation = economics.get_inflation_rate(period="yearly")[["Bolivia", "Peru"]].astype(float)
gdp_per_person = economics.get_real_gross_domestic_product_per_capita()[["Bolivia", "Peru"]].astype(float)
inflation.index = inflation.index.astype(str)
gdp_per_person.index = gdp_per_person.index.astype(str)


def around(series: pd.Series, year: str, before: int, after: int) -> pd.Series:
    """The series from some years before a year to some years after it, by years since that year."""
    position = series.index.get_loc(year)
    part = series.iloc[position - before : position + after + 1]
    return pd.Series(part.to_numpy(), index=range(-before, after + 1))


# inflation by years since the year of the programme
by_year = pd.DataFrame({"Bolivia, from 1985": around(inflation["Bolivia"], "1985", 2, 7), "Peru, from 1990": around(inflation["Peru"], "1990", 2, 7)})

# real GDP per person, with the year of the programme at 100
bolivia = around(gdp_per_person["Bolivia"], "1985", 5, 10)
peru = around(gdp_per_person["Peru"], "1990", 5, 10)
output = pd.DataFrame({"Bolivia, from 1985": bolivia / bolivia.loc[0] * 100, "Peru, from 1990": peru / peru.loc[0] * 100})
peru_fall = gdp_per_person["Peru"].loc["1990"] / gdp_per_person["Peru"].loc["1987"] - 1

# Peru per month: the change in the consumer price index on the month before
prices = economics.get_consumer_price_index(period="monthly")["Peru"].astype(float)
prices.index = prices.index.astype(str)
monthly = prices.pct_change().loc["1990-01":"1992-12"]
before = monthly.loc["1990-01":"1990-07"].mean()
august_1990 = monthly.loc["1990-08"]
year_after = monthly.loc["1990-09":"1991-08"].mean()

peru_deficit = -economics.get_government_deficit_to_gdp_ratio()["Peru"].astype(float)
```
{% endcapture %}
{% include ft-chart.html id="bol-then-now" src="/assets/data/article-charts.json" label="Consumer price inflation in Bolivia by years since 1985 and in Peru by years since 1990, real GDP per person with the year of each programme at 100, and consumer price inflation in Peru per month from January 1990 to December 1992" code=code_then_now mcp="What was the yearly inflation rate of Peru in each year from 1988 to 1997 and of Bolivia in each year from 1983 to 1992 according to the Global Macro Database, and how much did the monthly consumer price index of Peru rise in August 1990 and per month on average from September 1990 to August 1991?" %}

**Two years after its programme Bolivia had inflation of about 14%, and Peru still had more than 70%.**

Why prices took longer to settle in Peru, the data doesn't say. My reading is that Bolivia had the dollar as an anchor that every shopkeeper already used, and Peru had to bring inflation down with tight money alone, month after month. For income it was the other way round: after its programme Peru did better. It had lost almost a third of its income per person in the three years before, but in the ten years after it grew faster than Bolivia.

Bolivia kept its inflation mostly in single figures for three decades after that, and from 2011 it fixed the boliviano to the dollar. When the money from natural gas exports fell away, the government again covered its deficits by borrowing from the central bank, drew down its dollar reserves, and by 2025 the country was short of dollars and of fuel.[^obs] In 2025 prices rose 19.5%, the most since 1991.

For anyone who follows a country with very high inflation, the price index is the last place where a change shows. The things to watch are the deficit and who pays for it, the growth of base money, and tax revenue as a share of GDP, because that share falls as inflation takes off and is quick to recover once it stops. A fixed exchange rate only holds as long as the budget behind it does. Bolivia's decree worked because the deficit shrank and the peso stopped falling at the same time, and it kept working because the government didn't go back to the central bank when tin fell.

[^loc]: [Library of Congress, Bolivia: A Country Study (1989), Organized Labor](http://countrystudies.us/bolivia/84.htm){:target="_blank"}
[^decree]: [Supreme Decree 21060 of 29 August 1985, full text (Lexivox)](https://www.lexivox.org/norms/BO-DS-21060.html){:target="_blank"}
[^sachs]: [Jeffrey Sachs, "The Bolivian Hyperinflation and Stabilization" (NBER Working Paper 2073, 1986)](https://econpapers.repec.org/paper/nbrnberwo/2073.htm){:target="_blank"}
[^tin]: [Michael Prest, "The Collapse of the International Tin Agreement" (IDS Bulletin, 1986)](https://www.ids.ac.uk/publications/the-collapse-of-the-international-tin-agreement){:target="_blank"}
[^mining]: [Library of Congress, Bolivia: A Country Study (1989), Mining](http://countrystudies.us/bolivia/62.htm){:target="_blank"}
[^obs]: [Carlos Gustavo Machicado Salas, "From crisis to stability: what next for Bolivia's economy?" (Economics Observatory, 16 October 2025)](https://www.economicsobservatory.com/from-crisis-to-stability-what-next-for-bolivias-economy){:target="_blank"}


### Data and method

**Source:** yearly inflation, base money (M0), the government deficit, tax revenue, revenue and spending as a share of GDP and real GDP per person of Bolivia and Peru come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1970 to 2006, and yearly inflation of Bolivia up to 2025. The monthly price of tin, 1980 to 1990, comes from the World Bank's [commodity price data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}. The monthly consumer price index of Peru, 1990 to 1992, comes from the Bank for International Settlements.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before. Base money is measured at the end of the year, in bolivianos for the whole period, also for the years of the peso. Real GDP per person is GDP at constant prices divided by the population.

**What I did to it:** the price level is the yearly inflation rates multiplied together, with 1980 set to 100, and base money is set to 100 in the same year. The monthly rate for 1985 is the twelfth root of the yearly rise. The deficit is shown as a positive number. Spending and revenue are shown from 1982, because the figures before that year are on a wider definition of government. For the comparison with Peru the years are counted from 1985 and 1990, and output per person is set to 100 in those years.

**Limits:** the data has no monthly prices and no usable exchange rate for Bolivia in these years, so how fast prices stopped after the decree comes from the literature and can't be seen in the charts. Ratios to GDP are rough in a year with inflation of several thousand percent. The contents of the decree, the events at the International Tin Council and the state mining company, and the date and contents of Peru's programme come from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the three sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jeffrey Sachs, "[The Bolivian Hyperinflation and Stabilization](https://econpapers.repec.org/paper/nbrnberwo/2073.htm){:target="_blank"}" (NBER Working Paper 2073, 1986), the account of the adviser to the government, with the monthly course of prices and the reasons the programme worked so fast. Juan Antonio Morales and Jeffrey Sachs, "[Bolivia's Economic Crisis](https://econpapers.repec.org/paper/nbrnberwo/2620.htm){:target="_blank"}" (NBER Working Paper 2620, 1988), the longer study, from the weak budget of the decades before to the debt, the hyperinflation and the years after the decree.

{% include ft-charts-script.html %}
