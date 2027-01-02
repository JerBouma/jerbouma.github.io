---
title: "The Lawson Boom: How Cheap Credit Ended in Negative Equity"
seo_title: "The Lawson Boom and Bust: UK House Prices from 1986 to 1995"
date: 2036-09-09 15:00:00 +0200
last_modified_at: 2036-09-09
permalink: /articles/lawson-boom-and-bust
excerpt: "UK house prices after inflation rose by about four fifths in the late 1980s. Then interest rates doubled to about 15%, prices fell for years and about a million households owed more than their homes were worth."
description: "The Lawson boom and bust in data: how easy credit and the 1988 budget pushed UK house prices up, why rates went to 15%, and how negative equity followed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "At the end of the 1980s British buyers borrowed more than ever to get onto the housing ladder. Within a few years many of them owed the bank more than their home was worth."
cover:
  image: /assets/images/articles/lawson-boom-and-bust/cover.jpg
  alt: "Dulwich Village in south London in the autumn of 1989: a quiet road with parked cars, a row of brick houses with shops on the ground floor, and trees on the left under a pale blue sky."
  credit: "Dulwich Village, 1989, Ben Brooksbank, CC BY-SA 2.0 (Wikimedia Commons, via Geograph)"
  link: "https://commons.wikimedia.org/wiki/File:Dulwich_Village,_1989_-_geograph.org.uk_-_4631122.jpg"
  position: "50% 55%"
  creator: "Ben Brooksbank"
  license: "https://creativecommons.org/licenses/by-sa/2.0/"
---

In the summer of 1988 British house buyers had a deadline. In his budget that March the Chancellor of the Exchequer, Nigel Lawson, had cut the basic rate of income tax to 25p in the pound and abolished every higher rate above 40%.[^budget] He also changed the tax relief on mortgage interest. Until then, two people who bought a home together could each claim relief on the interest of a £30,000 loan. For loans made from 1 August 1988, the £30,000 applied to the home and no longer to each borrower.[^relief] In the three months to September, house prices after inflation rose by about a tenth, the fastest rise in a single quarter from 1975 to 2025.

How did a boom that a government fed with tax cuts end with about a million households owing more than their homes were worth? The boom had started years earlier with easy credit, and the budget came close to its top. Interest rates then doubled within a year and a half, and prices fell for years: by about a tenth in money, which was enough to wipe out the deposit of many recent buyers, and by more than a quarter after inflation. It shows how a housing boom paid for with floating-rate loans ends: prices fall slowly, while the monthly payments go up at once. I follow it in the OECD's quarterly house prices for the United Kingdom and the Bank of England's policy rate, 1980 to 1998.

## Credit Came First, the Tax Cuts Came at the Top

At the start of the 1980s, getting a mortgage in Britain often meant waiting in line. Building societies did most of the lending, and the government had long kept a lid on how much the banks could lend. Those controls were lifted in 1980, and the banks moved into mortgages. Over the decade it became easier to borrow, and to borrow more against the same income. Interest rates came down from the mid-1980s, and in the spring of 1988 Lawson cut them further to keep the pound from rising against the German D-mark. It had gone from 2.96 marks at the start of the year to almost 3.2 by the middle of May.[^dm]

House prices took a few years to respond to all this, and then they did not stop:

{% capture code_boom %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2025-12-31")

real = economics.get_house_prices(countries="United Kingdom", quarterly=True, inflation_adjusted=True)["United Kingdom"]
nominal = economics.get_house_prices(countries="United Kingdom", quarterly=True)["United Kingdom"]
real.index = real.index.astype(str)
nominal.index = nominal.index.astype(str)
houses = real.loc["1980Q1":"1998Q4"]

rise_to_peak = real.loc["1989Q3"] / real.loc["1985Q1"] - 1
rise_before_budget = real.loc["1988Q1"] / real.loc["1985Q1"] - 1
largest_quarterly_rise = real.pct_change().idxmax()  # 1975 to 2025
rise_in_money_1988 = nominal.loc["1988Q4"] / nominal.loc["1987Q4"] - 1
```
{% endcapture %}
{% include ft-chart.html id="lwb-boom" src="/assets/data/article-charts.json" label="UK house prices after inflation, quarterly index with 2015 = 100, 1980 to 1998" code=code_boom mcp="What were UK house prices adjusted for inflation in each quarter from 1980 to 1998 according to the OECD?" %}

**After inflation, house prices rose by about four fifths from early 1985 to their peak in the summer of 1989, and more than half of that rise came before the budget.**

The budget added to a boom that was already well under way, and it did so close to the top. The tax cuts left people with more money to spend in an economy that was already growing fast. The change to mortgage relief told every couple, and every group of friends buying together, that they would get more tax relief if they bought before August, and the jump in prices in the summer of 1988 is what you would expect when many buyers bring their purchase forward at once. In money, house prices rose by about a third in 1988 alone.

## Interest Rates Doubled in Eighteen Months

By the summer of 1988 prices in the shops were rising faster too, and the trade deficit was growing. Lawson then had to do the opposite of what he had done in the spring. The rises came one after another:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="1996-12-31")

rate = economics.get_central_bank_policy_rate(countries="United Kingdom", period="daily")
rate = rate[rate.index.dayofweek < 5]

low_1988 = rate.loc["1988-05-17"]
high_1989 = rate.loc["1989-10-06"]

# average mortgage rate by year, Bank of England, A millennium of macroeconomic data
mortgage_rate_1990 = economics.get_millennium_of_macroeconomic_data(series="Mortgage rates").loc["1990"]
```
{% endcapture %}
{% include ft-chart.html id="lwb-rates" src="/assets/data/article-charts.json" label="Bank of England policy rate, daily, January 1985 to December 1996" code=code_rates mcp="What was the daily central bank policy rate of the United Kingdom according to the Bank for International Settlements from January 1985 to December 1996?" %}

**From its low in May 1988 to October 1989 the Bank of England's rate doubled, to about 15%, and it stayed there for a year.**

Most British mortgages had a variable rate, so every rise went straight into the monthly payment of every borrower, including the ones who had just bought at the top. The average mortgage rate was about 15% in 1990. Lawson himself did not see it through. He resigned on 26 October 1989, after a long disagreement with Margaret Thatcher and her economic adviser Alan Walters over the exchange rate. Rates only came down a step when Britain joined the European Exchange Rate Mechanism in October 1990. With the pound tied to the D-mark they came down slowly, to about 10% by the summer of 1992, and fell quickly only after Britain left the mechanism on [Black Wednesday](/articles/black-wednesday-1992) in September 1992.

## A Million Households Owed More Than Their Home Was Worth

House prices peaked in the summer of 1989 and then fell slowly, quarter after quarter, while the economy went into the recession of the early 1990s. In money the fall was small, and after inflation it was far larger:

{% capture code_equity %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

nominal = economics.get_house_prices(countries="United Kingdom", quarterly=True)["United Kingdom"]
real = economics.get_house_prices(countries="United Kingdom", quarterly=True, inflation_adjusted=True)["United Kingdom"]

houses = pd.DataFrame({"In money": nominal, "After inflation": real})
houses.index = houses.index.astype(str)
from_peak = houses / houses.loc["1989Q3"] * 100

low_in_money = from_peak.loc["1989Q3":"1999Q4", "In money"].min()
low_after_inflation = from_peak.loc["1989Q3":"1999Q4", "After inflation"].min()
end_2025 = from_peak.loc["2025Q4"]
```
{% endcapture %}
{% include ft-chart.html id="lwb-equity" src="/assets/data/article-charts.json" label="UK house prices in money and after inflation, third quarter of 1989 = 100, 1988 to 1998 and 1988 to 2025" code=code_equity mcp="What were UK house prices in each quarter from 1988 to 2025 according to the OECD, both nominal and adjusted for inflation?" %}

**In money, house prices fell by about a tenth from the peak, and after inflation by more than a quarter, a fall that took almost seven years.**

Even a fall of a tenth was enough to trap recent buyers. Someone who bought in 1988 or 1989 with a deposit of 5% or 10% soon had a home worth less than the mortgage. The Bank of England put the number of households in that position, which became known as negative equity, at about a million in 1992.[^neq] They were concentrated where prices had risen most: in the autumn of 1993 almost half a million of the 800,000 households in negative equity in England lived in London and the rest of the South East.[^region] As long as they kept up the payments, they could stay. But they could not sell without finding the difference, and with unemployment rising many could not keep up. Lenders took back about 75,000 homes in 1991 alone.[^repo]

In money, prices were back above the peak of 1989 at the end of 1996. After inflation it took until early 2000. From there the long rise of the following decades started, and in the last quarter of 2025 house prices after inflation were about twice as high as at the peak of 1989.

## Then and Now: Sweden's Floating Rates in 2022

In the early 2020s Sweden had many of the same ingredients. Its central bank, the Riksbank, had kept its rate at zero or below for years, house prices had risen for most of two decades, and many Swedish borrowers paid a variable rate. In 2022, the share of new borrowers who chose a variable rate was the largest since 2016.[^fi] House prices after inflation peaked in the first months of 2022, just before the Riksbank started to raise its rate, which reached 4% in September 2023. Counted from each peak, Swedish prices fell even faster at first:

{% capture code_sweden %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")


def from_peak(country: str, peak: str, length: int = 15) -> pd.Series:
    """House prices after inflation from the quarter of the peak, that quarter at 100."""
    houses = economics.get_house_prices(countries=country, quarterly=True, inflation_adjusted=True)[country]
    houses.index = houses.index.astype(str)
    start = list(houses.index).index(peak)
    window = houses.iloc[start : start + length + 1]
    return pd.Series((window / houses.loc[peak] * 100).values)


def rate_from_peak(country: str, peak: str, length: int = 15) -> pd.Series:
    """The quarterly average of the daily policy rate from the quarter of the peak."""
    daily = economics.get_central_bank_policy_rate(countries=country, period="daily")[country]
    daily.index = pd.PeriodIndex(daily.index, freq="D")
    rate = daily.groupby(daily.index.asfreq("Q")).mean()
    rate.index = rate.index.astype(str)
    start = list(rate.index).index(peak)
    return pd.Series(rate.iloc[start : start + length + 1].values)


houses = pd.DataFrame({"UK from 1989Q3": from_peak("United Kingdom", "1989Q3"), "Sweden from 2022Q1": from_peak("Sweden", "2022Q1")})
rates = pd.DataFrame({"UK from 1989Q3": rate_from_peak("United Kingdom", "1989Q3"), "Sweden from 2022Q1": rate_from_peak("Sweden", "2022Q1")})
```
{% endcapture %}
{% include ft-chart.html id="lwb-sweden" src="/assets/data/article-charts.json" label="House prices after inflation and policy rates by quarters from the peak, UK from the third quarter of 1989 and Sweden from the first quarter of 2022, 15 quarters" code=code_sweden mcp="What were house prices adjusted for inflation in the United Kingdom from 1989 to 1993 and in Sweden from 2022 to 2025 in each quarter according to the OECD, and what were the policy rates of the Bank of England and the Riksbank in the same quarters?" %}

**Fifteen quarters after the peak, Swedish house prices after inflation were about a fifth lower, against about a quarter lower in Britain after 1989.**

The difference lies in what the two central banks did next. The Riksbank started to cut in the spring of 2024, eight months after its last rise, and from then on Swedish prices after inflation hardly moved. In Britain the rate stayed above 10% for more than two years after the peak, first to fight inflation and then to hold the pound in the Exchange Rate Mechanism, and prices kept falling until 1996. That is my reading of the two episodes. The data shows the timing, not the cause. For anyone who follows a housing market, the series I would watch are the share of mortgages on a variable rate, house prices against incomes, and how long a central bank can afford to keep its rate high once prices start to fall.

[^budget]: [House of Commons, Budget statement of 15 March 1988: income tax, Hansard](https://api.parliament.uk/historic-hansard/commons/1988/mar/15/income-tax){:target="_blank"}
[^relief]: [House of Commons, Mortgage interest relief, written answer, Hansard, 29 July 1988](https://api.parliament.uk/historic-hansard/written-answers/1988/jul/29/mortgage-interest-relief){:target="_blank"}
[^dm]: [House of Commons, Exchange rate, Hansard, 16 June 1988](https://api.parliament.uk/historic-hansard/commons/1988/jun/16/exchange-rate){:target="_blank"}
[^neq]: [House of Commons, Mortgages (negative equity), written answer, Hansard, 28 October 1992 (from the Bank of England Quarterly Bulletin of August 1992)](https://api.parliament.uk/historic-hansard/written-answers/1992/oct/28/mortgages-negative-equity){:target="_blank"}
[^region]: [House of Commons, Negative equity, written answer, Hansard, 11 January 1994](https://api.parliament.uk/historic-hansard/written-answers/1994/jan/11/negative-equity){:target="_blank"}
[^repo]: [House of Commons, Repossessions, written answer, Hansard, 5 March 2001 (Council of Mortgage Lenders figures)](https://api.parliament.uk/historic-hansard/written-answers/2001/mar/05/repossessions){:target="_blank"}
[^fi]: [Finansinspektionen, The Swedish Mortgage Market 2023](https://fi.se/en/published/reports/swedish-mortgage-reports/the-swedish-mortgage-market-2023/){:target="_blank"}

### Data and method

**Source:** quarterly house prices for the United Kingdom and Sweden, in money and deflated by consumer prices, are the OECD's analytical house price indicators, 1980 to 2025. The daily policy rates of the Bank of England and the Riksbank are from the Bank for International Settlements. The average UK mortgage rate of 1990 is from the Bank of England's A millennium of macroeconomic data (v3.1). The budget, the mortgage relief change, negative equity and repossessions are from Hansard, and the choice of variable rates by Swedish borrowers from Finansinspektionen, as in the notes.

**How the series is built:** the OECD index of UK house prices has 2015 at 100, and the real index divides it by the consumer price index. Before 1997 the BIS policy rate for the United Kingdom follows the rate at which the Bank of England dealt in the money market, which was set a little below the base rate that banks charged: 7.38% at the low of May 1988 where base rate was 7.5%, and 14.88% from October 1989 where it was 15%.

**What I did to it:** for the fall from the peak I set both UK indices to 100 in the third quarter of 1989. For the comparison with Sweden I set each country's real index to 100 in the quarter of its peak, the third quarter of 1989 and the first quarter of 2022, and counted 15 quarters from there, the length to the end of 2025. The policy rates in that comparison are quarterly averages of the daily rates. The rate chart shows weekdays only. Real UK house prices were 30.4 in the first quarter of 1985, 42.9 in the first quarter of 1988, 54.1 at the peak and 38.8 at the low in the second quarter of 1996; in money they were about 11% below the peak at the end of 1992.

**Limits:** a national index hides big regional differences, and the negative equity figures show that London and the South East were hit hardest. The index measures prices, not how many homes changed hands. That the Riksbank's cuts made the Swedish fall milder than the British one is my reading of the timing, not something the data proves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Bank of England, "[House prices, arrears and possessions](https://www.bankofengland.co.uk/quarterly-bulletin/1992/q2/house-prices-arrears-and-possessions){:target="_blank"}" (Quarterly Bulletin, 1992), on how arrears and possessions rose in the early 1990s. Finansinspektionen, "[The Swedish Mortgage Market 2023](https://fi.se/en/published/reports/swedish-mortgage-reports/the-swedish-mortgage-market-2023/){:target="_blank"}", on how Swedish borrowers coped with the rate rises of 2022 and 2023. For the longer view of British house prices, see [UK house prices through history](/articles/uk-house-prices-history).

{% include ft-charts-script.html %}
