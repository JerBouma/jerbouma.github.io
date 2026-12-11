---
title: "The Latin American Debt Crisis of 1982: 15 of 18 Defaulted"
seo_title: "Latin American Debt Crisis of 1982: Causes and the Lost Decade"
date: 2030-03-26 15:00:00 +0100
last_modified_at: 2030-03-26
permalink: /articles/latin-american-debt-crisis-1982
excerpt: "After Mexico said on 12 August 1982 that it could not pay, 15 of 18 Latin American governments were in default by 1983. Income per person in the median country took until 1992 to pass its level of 1980."
description: "The Latin American debt crisis of 1982 in data: 15 of 18 governments defaulted by 1983, debt tripled to 70.5% of GDP and incomes took 12 years to recover."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Latin America borrowed dollars from banks at a floating rate through the 1970s. When that rate doubled and export prices fell, one government after another stopped paying, and it took more than a decade to settle the bill."
key_points:
  - "Mexico told its creditors on 12 August 1982 that it could not service a debt of $80 billion, and 15 of 18 Latin American governments defaulted between 1978 and 1983, ten of them in 1982 and 1983."
  - "The US 3-month interest rate averaged 15.9% in 1981 against 5.6% in 1977, and the median government debt of the 18 countries rose to 70.5% of GDP in 1987 from 23.2% in 1980."
  - "Real GDP per person in the median country was 9.4% below its level of 1980 in 1985 and passed it in 1992, and the median default took 11 years to settle."
cover:
  image: /assets/images/articles/latin-american-debt-crisis-1982/cover.jpg
  alt: "A colour photograph of four people on a balcony of the White House: President José López Portillo of Mexico and President Jimmy Carter waving, next to Carmen Romano with a bunch of red roses and Rosalynn Carter."
  credit: "José López Portillo, Jimmy Carter, Carmen Romano and Rosalynn Carter at the White House, 14 February 1977, White House staff photographers, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Lopez_Portillo_Carter_Carmen_Romano_Rosalynn_Carter.jpg"
  position: "50% 35%"
  creator: "White House staff photographers"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 12 August 1982 Mexico's finance minister, Jesús Silva Herzog, told the Federal Reserve, the US Treasury and the International Monetary Fund that his country could not pay. The payments due four days later were on [a debt of $80 billion](https://www.fdic.gov/bank/historical/history/191_210.pdf){:target="_blank"}. Mexico was not the first government in the region to stop paying, and many followed. Of 18 Latin American countries, 15 defaulted between 1978 and 1983, ten of them in 1982 and 1983.

What caused the Latin American debt crisis, and what did it cost? The loans were in dollars and at a floating rate, and that rate doubled at the moment the prices of the region's exports fell. The cost was a decade: real GDP per person in the median country passed its level of 1980 again in 1992. A default like this is a matter of who carries the loss, and for most of the 1980s the debtors carried all of it, because the banks that had lent the money could not afford to write it off. I follow the episode from 1975 to 2000 with the Global Macro Database, the exchange rates of the Bank for International Settlements and the commodity prices of the World Bank, and set it next to the rise of dollar interest rates in 2022 and 2023.

## Fifteen of 18 Governments Defaulted by 1983

A default is a missed or rescheduled payment on a government's debt. The count per year for 18 Latin American countries, with the year in which each default was settled, and the Mexican peso in the second tab:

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

**Fifteen of the 18 governments defaulted between 1978 and 1983.** Peru was the first in 1978, Bolivia and Nicaragua followed in 1980, and ten came in 1982 and 1983, with Argentina, Brazil, Chile and Venezuela among them. Only Colombia, Guatemala and El Salvador kept paying.

Mexico is the date people remember because of its size and because of what its banks' creditors learned that month. The peso went from 26.8 to 46.5 per dollar within nine days in February 1982. On 12 August Silva Herzog closed the exchange market, and on 20 August he stood in front of [115 commercial banks at the Federal Reserve Bank of New York](https://www.imf.org/external/pubs/ft/history/2001/ch07.pdf){:target="_blank"} and asked for 90 days without repayments of principal. At the end of 1982 a dollar cost 149 pesos, 5.7 times as much as a year before.

The banks then looked at their other loans in the region and stopped lending. The Federal Deposit Insurance Corporation counted 27 countries with $239 billion of debt that had rescheduled or were doing so by October 1983, and 16 of them were in Latin America and the Caribbean. A country that needed new loans to pay the interest on the old ones could not get them, and so the defaults followed each other within months.

## The Dollar Interest Rate Doubled and Export Prices Fell

The region owed $159 billion at the start of 1979 and $327 billion at the end of 1982, according to the same history. The typical loan came from a group of banks and carried a rate that was reset every six months on the London interbank rate for dollars, and about two-thirds of the debt of developing countries was priced that way. So the borrower carried the interest rate risk. The US 3-month rate before and after inflation, and three export prices in the second tab:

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

**The US 3-month rate averaged 15.9% in 1981, against 5.6% in 1977.** It reached 18.7% in December 1980, after the Federal Reserve had set out to end the American inflation of the 1970s.

The rate after inflation says more about why the borrowing looked sensible when it was done. In 1977 the dollar rate was 0.9 percentage points below American inflation, so a dollar loan cost less than nothing in the money it was repaid in. In 1981 the rate was 5.6 points above inflation, and it stayed near 6 points through 1984. Every loan in the book was repriced to that within six months, old ones included.

The dollars to pay with came from exports, and those were worth less. Copper cost 32% less on average in 1982 than in 1980, and coffee 11% less. Oil, on which Mexico and Venezuela depended, was 11.5% below its level of 1980 in 1982 and 61% below it in 1986. My reading is that either shock alone could have been refinanced. Together they meant a higher bill and a lower income in the same year, and the banks saw both.

## Government Debt Tripled After the Defaults

The debt got heavier after the defaults. Government debt as a share of GDP for the median of the 18 countries, with three of them and the current account in the other tabs:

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

**The median government debt of the 18 countries rose to 70.5% of GDP in 1987, from 23.2% in 1980.** Four of them had a debt above half of GDP in 1982, and 14 did in 1987.

Little of that rise was new borrowing, because nobody was lending. The debt was in dollars and the economy that had to carry it was measured in pesos, so every devaluation made the same debt a larger share of GDP. Output fell as well. And in several countries the government took over the foreign debts of its private banks and companies. Chile is the clearest case in the data: its government owed 11.0% of GDP in 1981 and 79.2% in 1986, after a banking collapse in which the state ended up with debts it had not made.

The current account shows what paying cost. Mexico ran a deficit of 4.7% of GDP in 1981 and a surplus of 3.7% in 1983, a turn of more than 8 percentage points in two years. Brazil went from a deficit of 6.0% in 1982 to balance in 1984. With exports worth less, most of that turn came from buying less abroad, and a country that imports fewer machines and parts produces less at home.

## Income per Person Took 12 Years to Recover

The 1980s are called the lost decade in Latin America, and the income figures show how literal that is. Real GDP per person, which is output after inflation divided by the population, with 1980 set to 100:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

# the 18 countries without Venezuela, whose series is too small to use after its redenominations
countries = [
    "Mexico", "Guatemala", "Honduras", "El Salvador", "Nicaragua", "Costa Rica", "Panama",
    "Dominican Republic", "Argentina", "Bolivia", "Brazil", "Chile", "Colombia", "Ecuador",
    "Paraguay", "Peru", "Uruguay",
]

income = economics.get_real_gross_domestic_product_per_capita(countries=countries)
income.index = income.index.astype(str)

indexed = (income / income.loc["1980"] * 100).loc["1975":"2000"]
median = indexed.median(axis=1)

lowest = median.loc["1980":].idxmin(), median.loc["1980":].min()
below_1980_in_1990 = [country for country in countries if indexed.loc["1990", country] < 100]
```
{% endcapture %}
{% include ft-chart.html id="lad-income" src="/assets/data/article-charts.json" label="Real GDP per person, yearly, 1975 to 2000, 1980 = 100, median of 17 Latin American countries, Mexico, Brazil and Argentina, and Chile, Peru and Colombia" code=code_income mcp="What was the real GDP per capita of Mexico, Brazil, Argentina, Chile, Peru and Colombia for each year from 1975 to 2000 according to the Global Macro Database, and in which year was each of them back above its level of 1980?" %}

**Real GDP per person in the median country was 9.4% below its level of 1980 in 1985, and passed that level in 1992.** In 1990, 12 of the 17 countries with a series were poorer per person than ten years before.

The countries differ a lot behind that median. Mexico's income per person peaked in 1981 and was next above that peak in 1997, 16 years later. Argentina stood 21% below 1980 in 1990 and Peru 29% below. Chile had the deepest fall of the large countries, 18% between 1981 and 1983, and was back in 1989. Colombia, which did not default, was never more than 1.7% below 1980 and was 13.5% above it in 1990. One country proves little, but Jeffrey Sachs made the same comparison at the time with East Asia, where [only the Philippines had to reschedule](https://www.brookings.edu/articles/external-debt-and-macroeconomic-performance-in-latin-america-and-east-asia/){:target="_blank"}.

Why did it take so long? The debts were rescheduled year after year instead of reduced, and the reason was on the other side of the loans. The four largest debtors owed the eight largest American banks about $37 billion, which was 147% of those banks' capital and reserves. A write-off of the size that was needed would have left some of them insolvent. So the loans stayed in the books at full value while the banks built reserves, and Citibank was the first in 1987 with [a provision of $3.3 billion](https://www.federalreservehistory.org/essays/latin-american-debt-crisis){:target="_blank"}.

The settlement came with the plan of the American Treasury Secretary Nicholas Brady in 1989, which let countries exchange the loans for bonds with a lower principal or a lower rate. Between 1989 and 1994 private lenders forgave about $61 billion, close to a third of the loans of the 18 countries that took part. In the first chart the settlements run from Mexico in 1990 to Peru in 1996. **The median default took 11 years to settle**, with Chile the fastest at seven and Peru the slowest at 18. Mexico's own return to the markets was short, and [the peso fell again in December 1994](/articles/tequila-crisis-1994).

## Then and Now: Dollar Rates Rose 5.25 Points From 2022 Without a Wave of Defaults

The Federal Reserve raised its policy rate by 5.25 percentage points between March 2022 and July 2023, from a range of 0% to 0.25%. Policy rates, currencies and income per person in Latin America through those years:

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

**At the end of 2023 a dollar cost 17.1% fewer Mexican pesos and 12.9% fewer Brazilian reais than at the end of 2021.** Income per person in the median country rose 4.1% between 2021 and 2023, and in none of the 17 countries was it lower in 2023 than in 2021. Of the 18 governments, the database marks only El Salvador in those three years.

The chart shows part of the reason. Brazil's central bank started raising its rate in March 2021 and Mexico's in June 2021, twelve and nine months before the Federal Reserve, and Brazil was at 13.75% by August 2022. In 1982 Mexico defended a fixed peso until its reserves were gone. Forty years later the currencies floated, so there was no fixed rate to defend. A dollar did cost 27% more Colombian pesos in early November 2022 than at the end of 2021, and 4% less by the end of 2023.

The other part is in how the money was borrowed, and that is my reading, because these series don't show it. The Brady agreements turned bank loans into bonds, and after them governments borrowed mostly with bonds at a fixed rate, and more of it in their own currency. A higher dollar rate then reaches a government only when a bond has to be refinanced, where in 1981 it reached every loan within six months.

For someone who has to judge whether a rise in dollar rates will end in defaults, the episode of 1982 gives three things to look at before the level of debt. The first is how much of the debt reprices with the short rate and in which currency it is owed. The second is the current account, because a deficit of 5% of GDP has to be financed again every year by somebody. The third is the lenders. As long as the banks could not afford the loss, nothing was settled, and the debtors paid for those years in income. Two episodes forty years apart don't make a rule, and the second ends in December 2023, with the dollar rate at its high.

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} for the sovereign debt crisis years, government debt, the current account and real GDP per person of 18 Latin American countries, 1975 to 2000 and 2015 to 2023; the [Bank for International Settlements](https://data.bis.org/){:target="_blank"} for daily exchange rates and central bank policy rates; the OECD for the US 3-month interest rate and consumer prices; and the World Bank's [commodity price data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}. The amounts of debt, the banks' exposure and the Brady plan figures come from the Federal Deposit Insurance Corporation's history of the 1980s, linked in the text.

**How the series is built:** the database marks a country with 1 in a year in which its government defaulted or restructured its debt. Its government debt is the widest series it has per country, as a share of GDP at current prices, and its real GDP per person is in each country's own currency at constant prices. The 3-month rate is a monthly average of daily rates.

**What I did to it:** I took the 18 Spanish- and Portuguese-speaking countries of the region other than Cuba. For the 15 that are marked between 1978 and 1983 I counted that year as the default and the last marked year up to 1996 as the settlement, and left out a third mark for Argentina in 1989. Debt and income are medians across countries, and income is set to 100 in 1980 and in 2019. Venezuela has no usable income series, so that median is of 17. The Mexican peso is multiplied by 1,000 to get the pesos of the time, commodity prices are set to 100 at their average of 1980, and the rate after inflation subtracts the change of US consumer prices over twelve months.

**Limits:** a default year is a judgement, and other lists date some of these a year earlier or later. My split into defaults and settlements is a reading of the marks, which the database does not label. Debt ratios of these years are reconstructed and move with the exchange rate used, and Mexico's series falls in 1982 where other sources show a rise. The US 3-month rate stands in for the London interbank rate the loans were priced on.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Carlos Díaz-Alejandro, "[Latin American Debt: I Don't Think We Are in Kansas Anymore](https://www.brookings.edu/articles/latin-american-debt-i-dont-think-we-are-in-kansas-anymore/){:target="_blank"}" (Brookings Papers on Economic Activity, 1984, No. 2). Jeffrey Sachs, "[External Debt and Macroeconomic Performance in Latin America and East Asia](https://www.brookings.edu/articles/external-debt-and-macroeconomic-performance-in-latin-america-and-east-asia/){:target="_blank"}" (Brookings Papers on Economic Activity, 1985, No. 2). James Boughton, "[Silent Revolution: The International Monetary Fund 1979–1989](https://www.imf.org/external/pubs/ft/history/2001/){:target="_blank"}" (IMF, 2001), chapter 7 on Mexico in August 1982.

{% include ft-charts-script.html %}
