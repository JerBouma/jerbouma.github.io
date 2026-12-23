---
title: "The Latin American Debt Crisis of 1982: 15 of 18 Defaulted"
seo_title: "Latin American Debt Crisis of 1982: Causes and the Lost Decade"
date: 2032-04-06 15:00:00 +0200
last_modified_at: 2030-03-26
permalink: /articles/latin-american-debt-crisis-1982
excerpt: "In August 1982 Mexico told its bankers it could not pay, and within a year most of Latin America had stopped paying too."
description: "The Latin American debt crisis of 1982 in data: 15 of 18 governments defaulted by 1983, debt tripled to 70.5% of GDP and incomes took 12 years to recover."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Through the 1970s the large banks lent the money of the oil exporters to the governments of Latin America. In the summer of 1982 Mexico ran out of dollars."
cover:
  image: /assets/images/articles/latin-american-debt-crisis-1982/cover.jpg
  alt: "A colour photograph of four people on a balcony of the White House: President José López Portillo of Mexico and President Jimmy Carter waving, next to Carmen Romano with a bunch of red roses and Rosalynn Carter."
  credit: "José López Portillo, Jimmy Carter, Carmen Romano and Rosalynn Carter at the White House, 14 February 1977, White House staff photographers, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Lopez_Portillo_Carter_Carmen_Romano_Rosalynn_Carter.jpg"
  position: "50% 35%"
  creator: "White House staff photographers"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the late 1970s Mexico looked like a country on its way up. Its economy grew year after year, it had oil to sell, and the large international banks were happy to lend it dollars. On 12 August 1982 its finance minister, Jesús Silva Herzog, told the Federal Reserve, the US Treasury and the International Monetary Fund that Mexico could no longer pay the interest on its debt. Within a year most of Latin America was in the same position. This is the story of how those loans were made and why it took so long to settle them.

## The Banks Had Oil Money to Lend

The story starts in 1973 and 1974, when the price of oil quadrupled. The oil exporters earned far more than they could spend at home, and much of it ended up as dollar deposits at Western banks. Those banks lent the money on to developing countries, which now had to pay more for oil and other imports. Latin America borrowed heavily. Governments in the West were in favour. William Seidman, an economic adviser to President Ford, later said that the administration had told the large banks that recycling these 'petrodollars' was beneficial, "and perhaps a patriotic duty".[^fdic]

**The loans were in dollars, and their interest rate moved with the market.** It was reset about every six months to the rate at which banks lent each other dollars in London. About two-thirds of the debt of developing countries was priced that way. So when that rate went up, every loan went up with it, the old ones as well as the new. Next to that, the region kept borrowing, and its debt doubled in the four years before the crisis.

## The Price of Money Went Up

At the end of the 1970s inflation in the United States was running high, and anyone who lent dollars was paid back in dollars that bought less every year. The Federal Reserve set out to stop that and pushed short-term interest rates up hard, and in 1981 the world economy went into recession. The London rate moved closely with the US 3-month interest rate, and that rate climbed while the region's main exports started to sell for less:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

# the US 3-month interest rate, monthly average
rate = economics.get_short_term_interest_rate(countries=["United States"])
rate.index = rate.index.astype(str)
rate = rate["United States"]

# the same rate less the rise of consumer prices over the past twelve months
consumer_prices = economics.get_consumer_price_index(countries=["United States"])
consumer_prices.index = consumer_prices.index.astype(str)
after_inflation = (rate - consumer_prices["United States"].pct_change(12)).loc["1975-01":"1986-12"]
rate = rate.loc["1975-01":"1986-12"]

# crude oil, copper and coffee in dollars, average of 1980 = 100
commodities = economics.get_commodity_prices()
commodities.index = commodities.index.astype(str)
exports = commodities[["Crude oil average", "Copper", "Coffee Arabica"]]
exports = (exports / exports.loc["1980-01":"1980-12"].mean() * 100).loc["1975-01":"1986-12"]
```
{% endcapture %}
{% include ft-chart.html id="lad-rates" src="/assets/data/article-charts.json" label="US 3-month interest rate before and after inflation, monthly, 1975 to 1986, and the dollar prices of crude oil, copper and coffee, 1980 = 100" code=code_rates mcp="What was the short-term interest rate of the United States for each month from January 1975 to December 1986 according to the OECD, and what were the monthly World Bank prices of crude oil, copper and arabica coffee in those years?" %}

**Within four years a dollar loan went from almost free to expensive.** In 1977 the rate was below American inflation, so after inflation a borrower paid nothing for the money. By 1981 it was more than five points above inflation. At the same time the dollars to pay with became harder to earn, because copper, coffee and later oil were selling for less. My reading is that either of the two on its own could have been covered with new loans. Together they meant a higher bill and a lower income in the same years.

## Mexico Ran Out of Dollars

Mexico depended on oil for its exports, and the oil price had started to slip. In February 1982 the peso lost about two-fifths of its value against the dollar in little more than a week, and over the summer the central bank's dollar reserves ran out. After Silva Herzog's message of 12 August the government closed the exchange market. On 20 August he met more than a hundred of the banks at the Federal Reserve Bank of New York and asked them for time on the repayments.[^imf]

The banks took Mexico as a warning about the whole region. If Mexico could not pay, they did not want to wait and find out who else could not. New lending to Latin America stopped almost at once. Many governments had been paying the interest on their old loans with new ones, and for them that was enough to push them into default, which means missing or rescheduling a payment on their debt. Among 18 Latin American countries the defaults came quickly, while the Mexican peso kept falling:

{% capture code_defaults %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

countries = [
    "Mexico", "Guatemala", "Honduras", "El Salvador", "Nicaragua", "Costa Rica", "Panama",
    "Dominican Republic", "Argentina", "Bolivia", "Brazil", "Chile", "Colombia", "Ecuador",
    "Paraguay", "Peru", "Uruguay", "Venezuela",
]

# 1 marks a year in which a government defaulted or restructured its debt
crisis = economics.get_sovereign_debt_crisis(countries=countries)
crisis.index = crisis.index.astype(str)

default_year, settlement_year = {}, {}
for country in countries:
    marked = [int(year) for year in crisis.index if crisis.loc[year, country] == 1]
    first = [year for year in marked if 1978 <= year <= 1983]
    last = [year for year in marked if 1984 <= year <= 1996]
    if first:
        default_year[country] = first[0]
        settlement_year[country] = last[-1]

years_to_settle = {c: settlement_year[c] - default_year[c] for c in default_year}

# pesos per dollar; the BIS gives the new peso, a thousand of the pesos of 1982
exchange_rates = economics.get_exchange_rates(countries=["Mexico"], period="daily")
exchange_rates.index = exchange_rates.index.astype(str)
peso = (exchange_rates["Mexico"].dropna() * 1000).loc["1981-01-01":"1983-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="lad-defaults" src="/assets/data/article-charts.json" label="Number of governments among 18 Latin American countries that defaulted and that settled their debt per year, 1975 to 1996, and Mexican pesos per US dollar, daily, 1981 to 1983" code=code_defaults mcp="In which years between 1975 and 1996 does the Global Macro Database mark a sovereign debt crisis for Mexico, Brazil, Argentina, Chile, Peru, Venezuela, Colombia, Ecuador, Bolivia, Uruguay, Paraguay, Costa Rica, Honduras, Nicaragua, Panama, Guatemala, El Salvador and the Dominican Republic?" %}

**By the end of 1983 fifteen of the eighteen governments had defaulted.** Peru had already stopped paying in 1978, and Bolivia and Nicaragua in 1980, but most of the defaults came in 1982 and 1983, with Argentina, Brazil, Chile and Venezuela among them. Only Colombia, Guatemala and El Salvador kept paying.

## Paying Meant Doing Without

Nobody was lending any more, and yet the debts of these governments grew heavier through the 1980s. Set against GDP, the size of the economy, those debts kept climbing until 1987, also in the median country, the middle one of the 18:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

countries = [
    "Mexico", "Guatemala", "Honduras", "El Salvador", "Nicaragua", "Costa Rica", "Panama",
    "Dominican Republic", "Argentina", "Bolivia", "Brazil", "Chile", "Colombia", "Ecuador",
    "Paraguay", "Peru", "Uruguay", "Venezuela",
]

debt = economics.get_government_debt_to_gdp_ratio(countries=countries)
debt.index = debt.index.astype(str)
debt = debt.loc["1975":"1996"]

median = debt.median(axis=1)
above_half = (debt > 0.5).sum(axis=1)

# the balance of what a country earns and spends abroad, as a share of GDP
current_account = economics.get_current_account_balance_to_gdp_ratio(countries=countries)
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["1979":"1990"]
```
{% endcapture %}
{% include ft-chart.html id="lad-debt" src="/assets/data/article-charts.json" label="Government debt as a share of GDP, yearly, 1975 to 1996, median of 18 Latin American countries and Mexico, Argentina and Chile, and the current account balance as a share of GDP, 1979 to 1990" code=code_debt mcp="What was the government debt to GDP ratio of Mexico, Argentina, Chile and Brazil for each year from 1975 to 1996 according to the Global Macro Database, and what was their current account balance as a share of GDP from 1979 to 1990?" %}

**Measured against the size of their economies, the governments' debts roughly tripled between 1980 and 1987.** Little of that was new borrowing. The debt was in dollars and the economy that had to carry it was measured in pesos and other local currencies, so every devaluation made the same debt a larger share of GDP. Output fell at the same time. In several countries the government also took over the foreign debts of private banks and companies that could no longer pay, and Chile, after its banking collapse, is the clearest case in the data.

To pay the interest, a country had to earn more abroad than it spent there, and that balance is what the current account in the third tab measures. With export prices low, most of the improvement came from buying less abroad, including the machines and parts that factories at home needed. Governments cut spending on infrastructure, health and education, froze wages and laid off state employees, often as the condition for IMF loans that covered the interest but not the principal, the amount borrowed.[^fed]

## A Lost Decade

In Latin America the 1980s are remembered as the lost decade. It shows in real GDP per person, the output of an economy after inflation divided by its population. With 1980 set to 100, the median country fell back and needed more than a decade to recover:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# the 18 countries without Venezuela, whose series is too small to use after its redenominations
countries = [
    "Mexico", "Guatemala", "Honduras", "El Salvador", "Nicaragua", "Costa Rica", "Panama",
    "Dominican Republic", "Argentina", "Bolivia", "Brazil", "Chile", "Colombia", "Ecuador",
    "Paraguay", "Peru", "Uruguay",
]

income = economics.get_real_gross_domestic_product_per_capita(countries=countries)
income.index = income.index.astype(str)

indexed = income / income.loc["1980"] * 100
median_to_2025 = indexed.median(axis=1).loc["1975":"2025"]
mexico_to_2025 = indexed["Mexico"].loc["1975":"2025"]

indexed = indexed.loc["1975":"2000"]
median = indexed.median(axis=1)

lowest = median.loc["1980":].idxmin(), median.loc["1980":].min()
below_1980_in_1990 = [country for country in countries if indexed.loc["1990", country] < 100]
```
{% endcapture %}
{% include ft-chart.html id="lad-income" src="/assets/data/article-charts.json" label="Real GDP per person, yearly, 1975 to 2000, 1980 = 100, median of 17 Latin American countries, Mexico, Brazil and Argentina, and Chile, Peru and Colombia, and the median and Mexico from 1975 to 2025" code=code_income mcp="What was the real GDP per capita of Mexico, Brazil, Argentina, Chile, Peru and Colombia for each year from 1975 to 2025 according to the Global Macro Database, and in which year was each of them back above its level of 1980?" %}

**In the median country, income per person only passed its level of 1980 again in 1992.** Behind that median the countries differ a lot. Argentina and Peru were at least a fifth poorer per person in 1990 than in 1980, and Mexico took until 1997 to pass its peak of 1981. Colombia, the largest of the three countries that kept paying, hardly lost any ground. One country proves little on its own.

The recovery was slow, but it did come, and most of it came after 2000. In 2025 income per person in the median country was about 70% above its level of 1980, as the second tab shows. Mexico, where the crisis started, grew far less. In 2025 its income per person was only about a quarter above 1980.

## Why It Took So Long to Settle

For most of the 1980s the debts were rescheduled year after year instead of reduced, and the reason lay with the lenders. The eight largest American banks had lent the four largest debtors about one and a half times their own capital, so writing the loans down to what they were really worth would have left some of them insolvent.[^fdic] The loans stayed on the books at full value while the banks slowly built up reserves, and Citibank only set aside a large sum against them in 1987, five years into the crisis.

**Once the banks could take the loss, the defaults were settled within a few years.** The way out came in 1989 from the American Treasury Secretary, Nicholas Brady. His plan let countries swap their bank loans for bonds with a lower principal or a lower interest rate, and over the next five years the banks forgave about a third of what they were owed.[^fed] The settlements in the first chart run from Mexico in 1990 to Peru in 1996, and the median default took about eleven years from start to finish. Mexico's own return to the markets did not last long, and [the peso fell again in December 1994](/articles/tequila-crisis-1994).

## Then and Now: In 2022 the Currencies Could Float

Forty years later the dollar rate rose quickly again. To bring down the inflation that followed the pandemic, the Federal Reserve raised its policy rate from close to zero to more than 5% between early 2022 and the summer of 2023. Latin America came through this rise very differently:

{% capture code_2022 %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

policy_rates = economics.get_central_bank_policy_rate(countries=["United States", "Brazil", "Mexico"], period="monthly")
policy_rates.index = policy_rates.index.astype(str)
policy_rates = policy_rates.loc["2019-01":"2023-12"]

# currency per dollar, 31 December 2021 = 100
exchange_rates = economics.get_exchange_rates(countries=["Mexico", "Brazil", "Colombia"], period="daily")
exchange_rates.index = exchange_rates.index.astype(str)
currencies = exchange_rates.ffill().loc["2021-12-31":"2023-12-29"]
currencies = currencies / currencies.iloc[0] * 100

countries = [
    "Mexico", "Guatemala", "Honduras", "El Salvador", "Nicaragua", "Costa Rica", "Panama",
    "Dominican Republic", "Argentina", "Bolivia", "Brazil", "Chile", "Colombia", "Ecuador",
    "Paraguay", "Peru", "Uruguay",
]
income = economics.get_real_gross_domestic_product_per_capita(countries=countries)
income.index = income.index.astype(str)
indexed = (income / income.loc["2019"] * 100).loc["2015":"2023"]
median = indexed.median(axis=1)
```
{% endcapture %}
{% include ft-chart.html id="lad-2022" src="/assets/data/article-charts.json" label="Central bank policy rates of the United States, Brazil and Mexico, monthly, 2019 to 2023, pesos and reais per US dollar, 31 December 2021 = 100, and real GDP per person in Latin America, 2015 to 2023, 2019 = 100" code=code_2022 mcp="What were the central bank policy rates of the United States, Brazil and Mexico at the end of each month from January 2019 to December 2023 according to the BIS, and how many Mexican pesos and Brazilian reais did a US dollar cost on 31 December 2021 and on 29 December 2023?" %}

**This time no wave of defaults followed, and the Mexican peso and the Brazilian real ended 2023 stronger against the dollar than they started 2022.** The central banks of Brazil and Mexico started raising their own rates in 2021, months before the Federal Reserve did. Their currencies floated, so there was no fixed rate to defend until the reserves were gone, as Mexico had done in 1982. Income per person in the median country rose through 2022 and 2023, and the database marks only El Salvador for a default in those years.

The other part of the explanation is how the money was borrowed. That is my reading, because these series don't show it. After the Brady agreements governments borrowed mostly with bonds at a fixed rate, and more of it in their own currency. A higher dollar rate then reaches a government only when a bond has to be refinanced, whereas in 1981 it reached every loan within six months.

For anyone who has to judge whether a rise in dollar rates will end in defaults, the lesson of 1982 is to look past the level of the debt. What matters first is how much of it moves with the short-term rate and in which currency it is owed. Next to that, it matters who the lenders are. As long as the banks could not afford the loss, nothing was settled, and the people of the region paid for those years with their incomes. Two episodes forty years apart don't make a rule, and the second one ends in 2023, with the dollar rate at its high.

[^fdic]: [Federal Deposit Insurance Corporation, History of the Eighties, chapter 5: The LDC Debt Crisis](https://www.fdic.gov/bank/historical/history/191_210.pdf){:target="_blank"}
[^imf]: [James Boughton, Silent Revolution: The International Monetary Fund 1979–1989, chapter 7](https://www.imf.org/external/pubs/ft/history/2001/ch07.pdf){:target="_blank"}
[^fed]: [Federal Reserve History, Latin American Debt Crisis of the 1980s](https://www.federalreservehistory.org/essays/latin-american-debt-crisis){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} for the sovereign debt crisis years, government debt, the current account and real GDP per person of 18 Latin American countries, 1975 to 2000 and 2015 to 2023, with income per person up to 2025 in the second tab of its chart; the [Bank for International Settlements](https://data.bis.org/){:target="_blank"} for daily exchange rates and central bank policy rates; the OECD for the US 3-month interest rate and consumer prices; and the World Bank's [commodity price data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}. The amounts of debt, the banks' exposure and the Brady plan figures come from the Federal Deposit Insurance Corporation's history of the 1980s and the Federal Reserve's history of the crisis, listed under Sources.

**How the series is built:** the database marks a country with 1 in a year in which its government defaulted or restructured its debt. Its government debt is the widest series it has per country, as a share of GDP at current prices, and its real GDP per person is in each country's own currency at constant prices. The 3-month rate is a monthly average of daily rates.

**What I did to it:** I took the 18 Spanish- and Portuguese-speaking countries of the region other than Cuba. For the 15 that are marked between 1978 and 1983 I counted that year as the default and the last marked year up to 1996 as the settlement, and left out a third mark for Argentina in 1989. Debt and income are medians across countries, and income is set to 100 in 1980 and in 2019. Venezuela has no usable income series, so that median is of 17. The Mexican peso is multiplied by 1,000 to get the pesos of the time, commodity prices are set to 100 at their average of 1980, and the rate after inflation subtracts the change of US consumer prices over twelve months.

**Limits:** a default year is a judgement, and other lists date some of these a year earlier or later. My split into defaults and settlements is a reading of the marks, which the database does not label. Debt ratios of these years are reconstructed and move with the exchange rate used, and Mexico's series falls in 1982 where other sources show a rise. The US 3-month rate stands in for the London interbank rate the loans were priced on.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Carlos Díaz-Alejandro, "[Latin American Debt: I Don't Think We Are in Kansas Anymore](https://www.brookings.edu/articles/latin-american-debt-i-dont-think-we-are-in-kansas-anymore/){:target="_blank"}" (Brookings Papers on Economic Activity, 1984, No. 2). Jeffrey Sachs, "[External Debt and Macroeconomic Performance in Latin America and East Asia](https://www.brookings.edu/articles/external-debt-and-macroeconomic-performance-in-latin-america-and-east-asia/){:target="_blank"}" (Brookings Papers on Economic Activity, 1985, No. 2). James Boughton, "[Silent Revolution: The International Monetary Fund 1979–1989](https://www.imf.org/external/pubs/ft/history/2001/){:target="_blank"}" (IMF, 2001), chapter 7 on Mexico in August 1982.

{% include ft-charts-script.html %}
