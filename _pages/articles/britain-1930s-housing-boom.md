---
title: "Britain's 1930s Housing Boom: Twice the Homes, Flat Prices"
seo_title: "Britain's 1930s Housing Boom Explained"
date: 2033-10-18 15:00:00 +0200
last_modified_at: 2033-10-18
permalink: /articles/britain-1930s-housing-boom
excerpt: "After Bank Rate was cut to 2% in 1932, private builders in England and Wales more than doubled the number of homes they built in three years, while house prices hardly moved."
description: "Britain's 1930s housing boom in data: Bank Rate at 2% from 1932, mortgage debt that almost doubled, private house building that more than doubled, and flat house prices."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the depth of the slump, with one worker in seven out of a job, the fields around London, Birmingham and Manchester filled up with new semi-detached houses, bought on a mortgage by families who had always rented."
cover:
  image: /assets/images/articles/britain-1930s-housing-boom/cover.jpg
  alt: "A row of suburban houses with mock-Tudor gables, bay windows and red-tiled roofs along a quiet suburban road in north-west London under a blue sky."
  credit: "Kings Road, Rayners Lane, Des Blenkinsopp, 2017, CC BY-SA 2.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Kings_Road,_Rayners_Lane_-_geograph.org.uk_-_5586304.jpg"
  position: "50% 55%"
  creator: "Des Blenkinsopp"
  license: "https://creativecommons.org/licenses/by-sa/2.0/"
---

In the summer of 1932 Britain was in the worst slump it had known. Unemployment was at its highest of the interwar years, the country had been forced off the gold standard the autumn before, and the government was trying to save money wherever it could. On 30 June the Bank of England cut Bank Rate, its main interest rate, to 2%, and on the same day the Chancellor of the Exchequer, Neville Chamberlain, asked the holders of the largest government loan, the 5% War Loan, to accept interest of 3.5% instead.

What followed was a burst of private house building. In England and Wales, private builders finished about 130,000 homes in the year to March 1932 and almost 290,000 in the year to March 1935.[^hansard37] Why did a country in a slump build so many houses? Money for a mortgage had become cheaper and easier to get. Land on the edge of the towns was also cheap, and it could be built on with hardly any planning rules. As a result, a new house came within reach of a clerk or a skilled worker on a steady wage. I use yearly figures from the Bank of England's millennium dataset for 1920 to 1940, with Bank Rate up to 2025.

## Money Became Cheap in the Summer of 1932

Britain had raised Bank Rate in the summer of 1931 to defend the pound, and raised it to 6% on the day in September when it gave up and left the gold standard, as I describe in [why Britain left the gold standard in 1931](/articles/britain-leaves-gold-standard-1931). Once the pound was free to float, there was no longer a reason to keep money expensive. Chamberlain's swap of the War Loan was meant to lower the interest the government paid on its debt, and to make it work, rates on all safe long-term lending had to come down with it:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2025-12-31")

rates = economics.get_millennium_of_macroeconomic_data(
    series=["Bank Rate", "Consols / long-term government bond yields", "Mortgage rates"]
)
rates = rates.loc["1925":"1945"]

# Bank Rate at the end of each year, up to 2025
bank_rate = economics.get_central_bank_policy_rate(countries=["United Kingdom"], period="yearly")
bank_rate = bank_rate.loc["1925":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="h30-rates" src="/assets/data/article-charts.json" label="Bank Rate, the consol yield and the mortgage rate in Britain, yearly, 1925 to 1945, and Bank Rate 1925 to 2025" code=code_rates mcp="According to the Bank of England's millennium dataset, what were Bank Rate, the yield on consols and the mortgage rate in Britain in each year from 1925 to 1945, and what was the United Kingdom's central bank policy rate at the end of each year up to 2025?" %}

**Bank Rate stayed at 2% for almost 20 years, from June 1932 to November 1951, apart from a few weeks at the start of the Second World War.**[^hansard57] The yield on consols, government bonds with no date for repayment, fell from about 4.4% in 1931 to 2.9% in 1935. The building societies, which lent almost all mortgage money at the time, followed more slowly, because they also had to keep paying their savers enough. Their average mortgage rate went from about 5.9% to under 5% by 1936.

Bank Rate had been as low as 2% in a few quiet years of the nineteenth century, but never for this long, and it did not go lower until 2009. In December 2025 it was 3.75%.

## Building Societies Asked Less of Buyers

Cheap money only builds houses if someone lends it to buyers. In the 1930s that was the building society, a lender owned by its members that took in savings and lent them out as mortgages. The societies had already been growing fast for a decade before 1932:

{% capture code_credit %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

# Loans secured on homes, in millions of pounds of the time
mortgage_debt = economics.get_millennium_of_macroeconomic_data(series="Secured credit")
mortgage_debt = mortgage_debt.loc["1920":"1940"]
```
{% endcapture %}
{% include ft-chart.html id="h30-credit" src="/assets/data/article-charts.json" label="Mortgage debt outstanding in Britain in millions of pounds, yearly, 1920 to 1940" code=code_credit mcp="According to the Bank of England's millennium dataset, what was the amount of secured credit outstanding in Britain in each year from 1920 to 1940?" %}

**Mortgage debt almost doubled between 1931 and 1939, from about £340 million to £630 million.** That was slower growth than in the 1920s, when it had grown to almost four times its size in eight years, so cheap money did not start the lending boom. What it did was keep it going through the slump, at a lower rate. The economic historian Stephen Broadberry found that the societies paid for this mostly by lending out more of the cash they held in reserve, rather than through a rush of new savings.[^broadberry] They also asked less of borrowers, as deposits got smaller and loans ran for longer. According to Nicholas Crafts, another economic historian, this cut a buyer's weekly payments by about 15%.[^crafts]

The trick behind the smallest deposits was the builders' pool. The builder of an estate left a sum of money with the society, say £50 for every house, as extra security, and the society could then lend a buyer almost the full price. In a debate in February 1939 the Labour MP Ellen Wilkinson gave the example of a society "prepared to lend £395 on a £400 house".[^pool] If a buyer stopped paying, the pool covered the society's loss, so the society had little reason to look closely at the buyer or the house. Parliament put limits on the pool later that year.

## Houses Got Cheaper as More Were Built

All that new demand could have pushed prices up, but in pounds they hardly moved from 1931 to 1938. In the middle of the decade a terraced house in London could be bought for about £395, when average earnings were about £165 a year:[^crafts]

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

data = economics.get_millennium_of_macroeconomic_data(
    series=["House price index", "Consumer price index", "Earnings per head"]
)
data = data.loc["1920":"1940"]

# House prices after inflation and against average pay, 1931 = 100
real_prices = data["House price index"] / data["Consumer price index"]
real_prices = real_prices / real_prices.loc["1931"] * 100
prices_to_pay = data["House price index"] / data["Earnings per head"]
prices_to_pay = prices_to_pay / prices_to_pay.loc["1931"] * 100
```
{% endcapture %}
{% include ft-chart.html id="h30-prices" src="/assets/data/article-charts.json" label="House prices in Britain after inflation and against pay, yearly, 1920 to 1940, 1931 = 100" code=code_prices mcp="Using the Bank of England's millennium dataset, what were the house price index, the consumer price index and earnings per head in Britain in each year from 1920 to 1940?" %}

**By 1938 a house cost about a tenth less, measured against average pay, than in 1931.** Pay rose by about a tenth while house prices stayed where they were. Consumer prices fell in the early 1930s and went up again from 1935, which is why house prices after inflation first rose a little and then fell. The Bank of England's figures for house prices rest on an earlier index for London by Luke Samy. In a newer study of England, Samy finds that both house prices and rents fell through the boom.[^samy] That is what you would expect if builders were putting up houses faster than new buyers and tenants appeared.

Builders could keep building at that pace because land was cheap and easy to get. Farmland had lost much of its value in the agricultural depression, and new main roads, bus routes and electric railways, such as the Metropolitan line's "Metro-land" north-west of London, opened up fields within commuting distance of the cities. Crafts points to the almost complete absence of planning rules, which meant builders had no reason to sit on land and wait. The Restriction of Ribbon Development Act of 1935 was aimed at the strings of houses that went up along every main road out of town.

## The Building Helped Pull Britain Out of the Slump

House building was one of the few parts of the economy that grew fast in the early 1930s, and every house also needed bricks, timber, furniture, cookers and wiring. Unemployment shows how far the country came back:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

unemployment = economics.get_millennium_of_macroeconomic_data(series="Unemployment rate")
unemployment = unemployment.loc["1920":"1940"]
```
{% endcapture %}
{% include ft-chart.html id="h30-jobs" src="/assets/data/article-charts.json" label="Unemployment rate in Britain, yearly, 1920 to 1940" code=code_jobs mcp="According to the Bank of England's millennium dataset, what was the unemployment rate in Britain in each year from 1920 to 1940?" %}

**Unemployment halved in five years, from about 15% in 1932 to under 8% in 1937.** Crafts estimates that house building, including everything it bought, accounted for about a third of the economy's growth between 1932 and 1934. He gives most of the credit for the recovery to cheap money. Broadberry gives cheap money a smaller part. In his model it explains about half of the first rise in spending on new houses. The rest has to come from other things, such as cheap land and the incomes of those who kept their jobs.

The recovery was very uneven. The new houses went up around London, the Midlands and the South East, where new industries such as cars and electrical goods were growing. In the old coal, steel and shipbuilding towns of Wales, Scotland and the North, unemployment stayed far higher, and few of the people there could have taken on a mortgage, whatever the rate.

## Then and Now: Cheap Money in 2009 Brought No Lending Boom

In the financial crisis Bank Rate went below 2% for the first time, and on 5 March 2009 the Bank of England cut it to 0.5%.[^boe09] It stayed at that level or lower for more than nine years, and in March 2020 it went down to 0.1%, the [lowest interest rate in British history](/articles/lowest-interest-rate-in-history-uk). This time the years after the cut went very differently from the 1930s:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2016-12-31")

data = economics.get_millennium_of_macroeconomic_data(
    series=["House price index", "Earnings per head", "Secured credit", "Consumer price index"]
)
data.index = data.index.astype(str).astype(int)

prices_to_pay = data["House price index"] / data["Earnings per head"]
real_mortgage_debt = data["Secured credit"] / data["Consumer price index"]

# by years from the year before each cut, that year = 100
years = range(0, 9)
prices_path = pd.DataFrame(
    {
        "From 1931": [prices_to_pay[1931 + y] / prices_to_pay[1931] * 100 for y in years],
        "From 2008": [prices_to_pay[2008 + y] / prices_to_pay[2008] * 100 for y in years],
    }
)
debt_path = pd.DataFrame(
    {
        "From 1931": [real_mortgage_debt[1931 + y] / real_mortgage_debt[1931] * 100 for y in years],
        "From 2008": [real_mortgage_debt[2008 + y] / real_mortgage_debt[2008] * 100 for y in years],
    }
)
```
{% endcapture %}
{% include ft-chart.html id="h30-then" src="/assets/data/article-charts.json" label="House prices against pay and mortgage debt after inflation in Britain, by years from 1931 and from 2008, the year before = 100" code=code_then_now mcp="According to the Bank of England's millennium dataset, what were the house price index, earnings per head, secured credit and the consumer price index in Britain in each year from 1931 to 1939 and from 2008 to 2016?" %}

**By 1939 mortgage debt after inflation was almost 80% higher than in 1931, while in 2016 it was slightly lower than in 2008.** Banks that had lost heavily on loans in 2008 asked for large deposits again, the opposite of what the building societies did in the 1930s. House prices against pay behaved differently too. After 1931 they rose a little and then fell for good; after 2008 they fell by about a tenth in four years and then climbed back, to above their level of 2008 by 2016.

The other difference is land. Since the Town and Country Planning Act of 1947 every new estate needs permission, and green belts were drawn around the cities to stop the kind of spread the 1930s had brought. Writing in 2013, Crafts expected that cheap money would "raise house prices rather than the construction of houses" for that reason. My reading is the same, but the data here shows the paths of prices and lending, not what caused them.

A professional watching for a building boom like the 1930s would look at three things together: the mortgage rate, how much lenders are willing to lend against a small deposit, and how quickly land can be built on. In 1932 all three moved at once.

[^hansard37]: [House of Commons, written answer on houses built in England and Wales, 4 February 1937](https://api.parliament.uk/historic-hansard/written-answers/1937/feb/04/housing-statistics){:target="_blank"}
[^hansard57]: [House of Commons, written answer on Bank Rate, 14 March 1957](https://api.parliament.uk/historic-hansard/written-answers/1957/mar/14/bank-rate-reduction){:target="_blank"}
[^pool]: [House of Commons, debate on building societies, 21 February 1939](https://api.parliament.uk/historic-hansard/commons/1939/feb/21/building-societies){:target="_blank"}
[^samy]: [Luke Samy, "Measuring the interwar housing boom: House prices and rents in England, 1913-39", Economic History Review, 2026](https://ehs.org.uk/article/measuring-the-interwar-housing-boom-house-prices-and-rents-in-england-1913-39/){:target="_blank"}
[^crafts]: [Nicholas Crafts, "Liberalise planning and housebuilding can revive growth", City A.M., 27 April 2013](https://www.cityam.com/article-liberalise-planning-and-housebuilding-can-revive-growth/){:target="_blank"}
[^broadberry]: [Stephen Broadberry, "Cheap Money and the Housing Boom in Interwar Britain: An Econometric Appraisal", The Manchester School, 1987](https://econpapers.repec.org/RePEc:bla:manch2:v:55:y:1987:i:4:p:378-91){:target="_blank"}
[^boe09]: [Bank of England, Monetary Policy Committee decision of 5 March 2009](https://www.bankofengland.co.uk/news/2009/march/mpc-march-2009){:target="_blank"}

### Data and method

**Source:** the Bank of England's [A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (version 3.1) for Bank Rate, the consol yield, the mortgage rate, secured credit, the house price index, consumer prices, earnings per head and the unemployment rate, by year to 2016; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for Bank Rate at the end of each year to 2025. The numbers of houses built come from the House of Commons answer cited above, for the years to March 1936.

**How the series is built:** Bank Rate is the rate at the end of each year. The mortgage rate is an average of building society rates. Secured credit is the stock of loans secured on homes at the end of each year, in pounds of the time. The house price index follows Luke Samy's earlier index for London up to 1938; the years 1939 to 1942 are interpolated. The unemployment rate for these years is a reconstruction on a modern definition and lies below the insured unemployment rate published at the time.

**What I did to it:** I divided the house price index by the consumer price index for house prices after inflation and by earnings per head for house prices against pay, and set both to 1931 = 100. For the comparison with 2009 I divided secured credit by consumer prices and lined both episodes up by years from the year before the cut, 1931 and 2008. Nothing else is adjusted.

**Limits:** yearly data cannot show the month of a rate cut. The house price index for the 1930s rests on London, where the boom was strongest, so it says less about prices in the North and in Scotland. The counts of new houses are for England and Wales and for years to March, and they are not in the charts. How much of the boom came from cheap money, and how much from cheap land and the growth of the building societies, is a question economists have answered differently.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Stephen Broadberry, "[Cheap Money and the Housing Boom in Interwar Britain: An Econometric Appraisal](https://econpapers.repec.org/RePEc:bla:manch2:v:55:y:1987:i:4:p:378-91){:target="_blank"}" (The Manchester School, 1987), on how much of the boom came from lower rates. Luke Samy, "[Measuring the interwar housing boom: House prices and rents in England, 1913-39](https://ehs.org.uk/article/measuring-the-interwar-housing-boom-house-prices-and-rents-in-england-1913-39/){:target="_blank"}" (Economic History Review, 2026), on house prices and rents in England through the boom.

{% include ft-charts-script.html %}
