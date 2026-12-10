---
title: "Bolivia's Hyperinflation of 1985: 11,700% and How It Ended"
seo_title: "Bolivia's Hyperinflation of 1985 and Decree 21060 in Data"
date: 2027-08-24 15:00:00 +0200
last_modified_at: 2026-12-10
permalink: /articles/bolivia-hyperinflation-1985
excerpt: "Consumer prices in Bolivia rose 11,703% in 1985 and 14.4% in 1987. One decree on 29 August 1985 stopped the central bank from paying for the budget, and the deficit went from 22.7% of GDP to 2.4% in two years."
description: "Bolivia's hyperinflation of 1985 in data: prices rose 11,703% in a year, Decree 21060 cut the deficit from 22.7% to 2.4% of GDP and inflation was 14.4% by 1987."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A government that collected almost no taxes paid its bills with new money, until prices rose by half every month. It took one decree to stop that, and the country paid for it with years of lost income."
key_points:
  - "Consumer prices in Bolivia rose 11,702.8% in 1985, which is the same as 48.8% a month for twelve months, and 14.4% in 1987."
  - "The government deficit fell from 22.7% of GDP in 1984 to 2.4% in 1986, and tax revenue went from 2.5% of GDP to 10.4%. Base money had grown 5,915% in 1985."
  - "Real GDP per person fell every year from 1978 to 1986, by 26.9% in total, and passed its level of 1977 again in 2006."
cover:
  image: /assets/images/articles/bolivia-hyperinflation-1985/cover.jpg
  alt: "Rusting buildings and conveyor towers of an old mine stand on a grey hill of rubble and tailings on the Bolivian high plateau, under a sky with white clouds."
  credit: "The old Siglo XX tin mine at Llallagua, Bolivia, 2025, photo by HighVoltage 5576, CC BY-SA 4.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Mina_Siglo_XX_buildings.jpg"
  position: "50% 40%"
  creator: "HighVoltage 5576"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In 1985 consumer prices in Bolivia rose 11,702.8%, which means that the average price level of that year was 118 times that of 1984. In 1987 prices rose 14.4%.

How does inflation of that size stop within two years? In Bolivia it stopped with Supreme Decree 21060 of 29 August 1985, which ended the practice of paying for the budget with new money from the central bank. The government deficit went from 22.7% of GDP in 1984 to 2.4% in 1986. It matters because a hyperinflation nearly always starts in the budget, and the Bolivian case shows both the way in and the way out in a few years of data. It also shows what the way out cost, because income per person kept falling after prices had stopped. I follow prices, money, the budget and output with the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} from 1970 to 2006, and the price of tin with the World Bank's commodity price data.

## Prices Rose 11,703% in One Year

Bolivia had ordinary inflation for most of the 1970s, 14.2% a year on average from 1970 to 1979. It borrowed abroad in those years, and when the foreign loans dried up at the start of the 1980s the government had less to spend and the same bills to pay. Each year after that was worse than the one before. Inflation per year on a log scale, with the price level on the second tab:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="1995-12-31")

# per year: the change in the average price level on the year before
inflation = economics.get_inflation_rate(period="yearly")["Bolivia"].astype(float)
inflation.index = inflation.index.astype(str)

# the price level, with 1980 at 100
level = (1 + inflation).cumprod()
level = level / level.loc["1980"] * 100

seventies = inflation.loc["1970":"1979"].mean()
times_1985 = 1 + inflation.loc["1985"]
per_month_1985 = times_1985 ** (1 / 12) - 1
times_1980_to_1986 = level.loc["1986"] / level.loc["1980"]
after = inflation.loc["1987":"1995"].mean()
first_below_10 = inflation.loc["1987":][inflation.loc["1987":] < 0.10].index[0]
```
{% endcapture %}
{% include ft-chart.html id="bol-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Bolivia per year and the consumer price level with 1980 at 100, both on a log scale, 1975 to 1995" code=code_inflation mcp="What was the yearly inflation rate of Bolivia in each year from 1975 to 1995 according to the Global Macro Database, and in which year after 1987 was it below 10 percent for the first time?" %}

**Prices rose 126.5% in 1982, 273.4% in 1983, 1,289.5% in 1984 and 11,702.8% in 1985.**

The last figure is the same as a rise of 48.8% a month, twelve months in a row. Economists use the definition of Phillip Cagan, who called it a hyperinflation when prices rise more than 50% in a month, so the average month of 1985 sat just under that line and the worst months were far above it.

The price level of 1986 was about 68,500 times that of 1980. Something that cost one peso in 1980 cost 68,500 pesos six years later, and wages, rents and taxes had to be set again every few weeks to keep up. On 1 January 1987 the peso was replaced by the boliviano, at one boliviano for 1,000,000 pesos.

## Base Money Grew 5,915% in 1985

Prices rise like this only when the amount of money does. Base money is the money a central bank creates itself, the notes and coins plus what banks hold with it. The Bolivian government had its deficit covered by the central bank, which paid with new pesos. Base money and consumer prices, both with 1980 at 100, with the change per year on the second tab:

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

**Base money grew 1,617% in 1984 and 5,915% in 1985.** At the end of 1985 there were about 14,700 times as many pesos as at the end of 1980, and prices were about 18,300 times as high. Prices went up even more than money did. People who expect their money to lose half its value in a month spend it the day they get it, or change it into dollars, and that pushes prices up further than the printing alone would.

The same mechanism works in the other direction once prices are stable, and the second tab shows it. Base money still grew 90.9% in 1986 and 35.1% in 1987, while inflation came down to 14.4%. People were willing to hold pesos again, so the country could take in more money without higher prices. Money growth in the first years after a stabilisation therefore says less about the inflation to come than it did before, because part of it is people who trust the currency again.

## The Decree Cut the Deficit From 22.7% of GDP to 2.4%

Why did the government need so much new money? Partly because inflation ate its taxes. A tax that is assessed in one month and paid a few months later is worth a fraction of what it was by the time it arrives, an effect named after the economists Julio Olivera and Vito Tanzi. The deficit per year, with tax revenue on the second tab and spending and revenue on the third:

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

Tax revenue was 10.0% of GDP on average from 1975 to 1978 and 2.5% in 1984. In that year the government spent 26.0% of GDP and took in 3.3%, so close to nine tenths of what it spent had to come from somewhere else. With no foreign lender left, that was the central bank. More money meant higher prices and higher prices meant lower real taxes, which made the next gap larger.

Víctor Paz Estenssoro became president on 6 August 1985 and signed Decree 21060 three weeks later. It let the peso float at one rate for everyone, raised the price of petrol from the state oil company several times over, froze the wages of public employees, and ended most price controls and import restrictions. The Treasury was to spend what came in and no more. **The deficit went from 22.7% of GDP in 1984 to 8.8% in 1985 and 2.4% in 1986.** Tax revenue was back at 10.4% of GDP in 1986, helped by the petrol price and by taxes that kept their value once prices held still.

The account of Jeffrey Sachs, who advised the government, is that prices stopped rising within weeks of the decree. His explanation is that by 1985 most prices in Bolivia were in effect set in dollars and converted at the street rate of the day, so that prices stopped when the peso did. The yearly data can't show those weeks, but it shows what came after. Inflation was 14.4% in 1987, averaged 13.7% a year from 1987 to 1995 and came under 10% for the first time in 1993, at 8.5%.

## Output per Person Fell for Nine Years

Income per person had been falling since the late 1970s, and it kept falling after the decree. Real GDP per person with its highest year before the crisis at 100, with the change per year on the second tab and the price of tin on the third:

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

**Real GDP per person fell in each of the nine years from 1978 to 1986, and in 1986 it was 26.9% below 1977.** The year after the decree was one of the worst of them, with a fall of 4.6%. Growth came back in 1987 and was slow, 1.7% a year on average from 1987 to 1995. The level of 1977 was passed again in 2006.

The decree is one reason for the bad year, and tin is another. Tin was the country's main export next to natural gas, and the price was held up by the buying of the International Tin Council. In October 1985, two months after the decree, the council ran out of money. A tonne of tin cost $12,391 on average in October 1985 and $5,378 in June 1986, a fall of 56.6%. The state mining company closed mines and dismissed most of its miners. My reading is that the fall of 1986 belongs to the tin price at least as much as to the budget cuts, and the data can't split the two. It does show that the stabilisation held through a shock that would have been an easy reason to start printing again.

## Then and Now: Peru Needed Five Years for What Bolivia Did in Two

Peru went the same way five years later. Its inflation was 3,407.8% in 1989 and 7,356.8% in 1990, and on 8 August 1990 the new government of Alberto Fujimori freed prices and cut subsidies in one day, in what Peruvians call the Fujishock. The two countries by years since the year of the programme, with output per person on the second tab and Peru's inflation per month on the third:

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

**Two years after its programme Bolivia had inflation of 14.4% and Peru 73.5%, and Peru only got to 11.1% in 1995, five years after the shock.**

The month of the shock itself is in the monthly figures. Prices in Peru had risen 38.4% a month on average from January to July 1990 and rose 397.0% in August, when the subsidies went. In the twelve months after that the average was 10.6% a month, which is a long way from hyperinflation and still about 235% a year.

The budget moved in the same direction in both countries. Peru's deficit went from 8.0% of GDP in 1990 to 2.0% in 1991. Why prices then took longer to settle than in Bolivia, the data doesn't say. My reading is that Bolivia had the dollar as an anchor that every shopkeeper already used, and Peru had to bring inflation down with tight money alone, month after month.

In output the picture is the reverse. Peru had lost 29.5% of its real GDP per person between 1987 and 1990, and ten years after the shock it stood 21.4% above the level of 1990. Bolivia was 11.1% above its level of 1985 after ten years.

For anyone who looks at a country with very high inflation, the price index is the last place where a change shows. The series to watch are the deficit and who pays for it, the growth of base money, and tax revenue as a share of GDP, because that share falls on the way in and comes back first on the way out. An exchange rate that holds helps, and without the budget behind it a fixed rate only moves the problem a few years ahead, as it did in [Mexico in December 1994](/articles/tequila-crisis-1994). Bolivia's decree worked because the budget and the peso stopped at the same time, and it kept working because the government didn't go back to the central bank when tin fell.


### Data and method

**Source:** yearly inflation, base money (M0), the government deficit, tax revenue, revenue and spending as a share of GDP and real GDP per person of Bolivia and Peru come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1970 to 2006. The monthly price of tin, 1980 to 1990, comes from the World Bank's [commodity price data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}. The monthly consumer price index of Peru, 1990 to 1992, comes from the Bank for International Settlements.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before. Base money is measured at the end of the year, in bolivianos for the whole period, also for the years of the peso. Real GDP per person is GDP at constant prices divided by the population.

**What I did to it:** the price level is the yearly inflation rates multiplied together, with 1980 set to 100, and base money is set to 100 in the same year. The monthly rate for 1985 is the twelfth root of the yearly rise. The deficit is shown as a positive number. Spending and revenue are shown from 1982, because the figures before that year are on a wider definition of government. For the comparison with Peru the years are counted from 1985 and 1990, and output per person is set to 100 in those years.

**Limits:** the data has no monthly prices and no usable exchange rate for Bolivia in these years, so how fast prices stopped after the decree comes from the literature and can't be seen in the charts. Ratios to GDP are rough in a year with inflation of several thousand percent. The contents of the decree, the events at the International Tin Council and the state mining company, and the date and contents of Peru's programme come from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the three sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jeffrey Sachs, "[The Bolivian Hyperinflation and Stabilization](https://econpapers.repec.org/paper/nbrnberwo/2073.htm){:target="_blank"}" (NBER Working Paper 2073, 1986), the account of the adviser to the government, with the monthly course of prices and the reasons the programme worked so fast. Juan Antonio Morales and Jeffrey Sachs, "[Bolivia's Economic Crisis](https://econpapers.repec.org/paper/nbrnberwo/2620.htm){:target="_blank"}" (NBER Working Paper 2620, 1988), the longer study, from the weak budget of the decades before to the debt, the hyperinflation and the years after the decree.

{% include ft-charts-script.html %}
