---
title: "The Real Return on Cash Since 1871: 2% a Year"
seo_title: "Real Return on Cash: Treasury Bills After Inflation Since 1871"
date: 2028-09-28 15:00:00 +0200
last_modified_at: 2028-09-28
permalink: /articles/real-return-on-cash
excerpt: "From 1871 to 2025 US Treasury bills returned about 2% a year after inflation, enough to turn $1 into about $20 of buying power. But from 1940 to 1952 cash lost 40% of its buying power, and it took until 1984 to win it back."
description: "The real return on cash tested on US Treasury bills from 1871 to 2025 and 16 countries: about 2% a year after inflation, with long stretches below zero."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Irving Fisher argued that interest rates rise with inflation, so that money lent for a few months keeps its value. I checked how well Treasury bills kept that promise over 155 years."
key_points:
  - "From 1871 to 2025 US Treasury bills returned about 2% a year after inflation, and since 1926 about 1% a year."
  - "The bill rate followed inflation about one for one only from the 1950s on; before that cash lost 40% of its buying power from 1940 to 1952 and won it back only in 1984."
  - "The US was one of the lucky countries: in the typical one of 16 countries cash earned about 1% a year after inflation, and after half a point of yearly costs the US return falls to 1.5%."
cover:
  image: /assets/images/articles/real-return-on-cash/cover.jpg
  alt: "A black and white photograph of an older man with round glasses, a grey moustache and a pointed white beard, in a light tweed suit, standing in front of a tall window."
  credit: "Prof. Irving Fisher of Yale, photograph by Bain News Service, about 1927, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Prof._Irving_Fisher_of_Yale_-_photo._by_Bain_News_Service,_New_York._LCCN90711701.jpg"
  position: "50% 35%"
  creator: "Bain News Service"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

A dollar kept in US Treasury bills from the start of 1871, rolled over every time a bill came due, bought about 20 times as much at the end of 2025 as it did at the start. That is a return of about 2% a year after inflation, for the asset most textbooks call risk-free. The road there was far from smooth: from 1940 to 1952 the same money lost 40% of its buying power, and it took until 1984 to win it back.

Does cash keep up with inflation? Over the long run it did, by about 2 points a year in the United States and about 1 point in the typical rich country. Irving Fisher's theory of interest says it should, because lenders ask a higher rate when they expect prices to rise. That held well in the decades after 1950, when Eugene Fama tested it, and badly in the wars before. The test covers the return on short government bills after inflation. It does not question that bills are the safest asset in money terms over a few months, and over the whole period they swung far less than shares. I use the Jordà-Schularick-Taylor Macrohistory Database for 16 countries from 1871 to 2020, with the US extended to 2025.

## Cash Earned About 2% a Year Above Inflation

A Treasury bill is a loan to the US government for a few months, usually three. It pays a known amount of dollars when it comes due, which is why it counts as risk-free. What it doesn't fix is what those dollars buy. The real return is the interest earned minus the rise in consumer prices, and it is the number a saver lives on.

The buying power of a dollar kept in bills grew about twentyfold over 155 years, most of it before the First World War:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly return on US Treasury bills after inflation, 1871 to 2020
bills = economics.get_long_run_asset_returns(asset_class="bills", countries="United States", real=True, accept_licence=True, rounding=None)
bills = bills["United States"].astype(float).dropna()
bills.index = [int(str(year)[:4]) for year in bills.index]

# 2021 to 2025: the 3-month Treasury bill yield, after the yearly average of consumer prices
fixedincome = FixedIncome(start_date="2020-01-01", end_date="2025-12-31")

bill_yield = fixedincome.get_treasury_rates(maturities="3M")["3 Month"]
bill_yield.index = pd.to_datetime(bill_yield.index.astype(str))
bill_yield = bill_yield.resample("ME").mean()
bill_return = (1 + bill_yield / 12).groupby(bill_yield.index.year).prod() - 1

prices = Economics(start_date="2019-01-01", end_date="2025-12-31")

cpi = prices.get_consumer_price_index(countries="United States", period="monthly")["United States"].astype(float).interpolate()
cpi.index = pd.PeriodIndex(cpi.index.astype(str), freq="M")
inflation = cpi.groupby(cpi.index.year).mean().pct_change()

bills = pd.concat([bills, ((1 + bill_return) / (1 + inflation) - 1).loc[2021:2025]])

buying_power = (1 + bills).cumprod()
return_per_year = buying_power.iloc[-1] ** (1 / len(bills)) - 1
years_with_a_loss = (bills < 0).mean()

# after yearly costs of a quarter, half and a full point
after_costs = {cost: (1 + bills - cost).prod() ** (1 / len(bills)) - 1 for cost in [0.0025, 0.005, 0.01]}
buying_power_after_costs = {cost: (1 + bills - cost).prod() for cost in [0.0025, 0.005, 0.01]}
```
{% endcapture %}
{% include ft-chart.html id="rrc-growth" src="/assets/data/article-charts.json" label="Buying power of a dollar kept in US Treasury bills, after inflation, 1871 to 2025" code=code_growth mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what was the yearly real return on bills in the United States from 1871 to 2020, how much buying power does 1 dollar rolled over in bills give at the end, and in what share of years was the real return below zero?" %}

**Over 155 years US Treasury bills returned about 2% a year after inflation.** The textbook part holds up: cash swung far less than anything else a saver could own. The typical year landed about 5 points from the average for bills, against about 9 points for long government bonds and 18 for shares. Cash also earned far less, and in about one year in four it lost buying power.

The average hides a split. Before 1914 the return was about 5% a year, because the dollar was tied to gold and prices drifted down while bills paid about 4%. A saver got the interest and then some. From 1926, where many return histories start, to 2025 the real return was about 1% a year, half of the long-run figure.

## The Real Return Swung From Plus 5% to Minus 4% a Decade

Split into decades, the real return on cash depended on one thing more than any other: whether inflation took the interest rate by surprise. The interest rate and inflation of each decade, and what was left after one took the other away:

{% capture code_decades %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly return on US Treasury bills before and after inflation, 1871 to 2020
real = economics.get_long_run_asset_returns(asset_class="bills", countries="United States", real=True, accept_licence=True, rounding=None)
nominal = economics.get_long_run_asset_returns(asset_class="bills", countries="United States", accept_licence=True, rounding=None)
real, nominal = real["United States"].astype(float).dropna(), nominal["United States"].astype(float).dropna()
real.index = [int(str(year)[:4]) for year in real.index]
nominal.index = [int(str(year)[:4]) for year in nominal.index]

# 2021 to 2025: the 3-month Treasury bill yield and the yearly average of consumer prices
fixedincome = FixedIncome(start_date="2020-01-01", end_date="2025-12-31")

bill_yield = fixedincome.get_treasury_rates(maturities="3M")["3 Month"]
bill_yield.index = pd.to_datetime(bill_yield.index.astype(str))
bill_yield = bill_yield.resample("ME").mean()
bill_return = (1 + bill_yield / 12).groupby(bill_yield.index.year).prod() - 1

prices = Economics(start_date="2019-01-01", end_date="2025-12-31")

cpi = prices.get_consumer_price_index(countries="United States", period="monthly")["United States"].astype(float).interpolate()
cpi.index = pd.PeriodIndex(cpi.index.astype(str), freq="M")
inflation = cpi.groupby(cpi.index.year).mean().pct_change()

real = pd.concat([real, ((1 + bill_return) / (1 + inflation) - 1).loc[2021:2025]])
nominal = pd.concat([nominal, bill_return.loc[2021:2025]]).loc[real.index]
inflation = (1 + nominal) / (1 + real) - 1


def compounded(returns):
    return (1 + returns).prod() ** (1 / len(returns)) - 1


decades = pd.DataFrame({
    start: {
        "After inflation": compounded(real.loc[start : start + 9]),
        "Interest rate": compounded(nominal.loc[start : start + 9]),
        "Inflation": compounded(inflation.loc[start : start + 9]),
    }
    for start in range(1870, 2030, 10)
}).T
```
{% endcapture %}
{% include ft-chart.html id="rrc-decades" src="/assets/data/article-charts.json" label="Return per year on US Treasury bills after inflation, and the interest rate and inflation, by decade, 1871 to 2025" code=code_decades mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what were the yearly nominal and real returns on bills in the United States from 1871 to 2020, and what compounded return per year does each give per decade?" %}

**The 1940s were the worst decade for cash, at about minus 4% a year after inflation.** The rate itself was about 1%, while prices rose by about 5% a year during and just after the Second World War. The 1910s, with the First World War, and the 2010s were the other decades in which cash lost buying power. In the 2010s it lost in nine of the ten years, with rates near zero after the 2008 financial crisis and inflation around 2%.

The best decades were not the ones with the highest rates. In the 1970s bills paid about 7% a year and inflation took almost all of it. In the 1880s and 1890s they paid about 4% while prices fell, and in the 1980s, when the Federal Reserve under Paul Volcker held rates well above inflation, about 10% against 5% inflation. What a saver kept was the gap between the two.

## Cash Took 44 Years to Win Back Its Buying Power

The decade averages understate how long the bad stretches lasted. A saver who kept money in bills from 1940 lost about 40% of its buying power by 1952 and only had it back in 1984:

{% capture code_drawdown %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

bills = economics.get_long_run_asset_returns(asset_class="bills", countries="United States", real=True, accept_licence=True, rounding=None)
bills = bills["United States"].astype(float).dropna()
bills.index = [int(str(year)[:4]) for year in bills.index]

# 2021 to 2025: the 3-month Treasury bill yield, after the yearly average of consumer prices
fixedincome = FixedIncome(start_date="2020-01-01", end_date="2025-12-31")

bill_yield = fixedincome.get_treasury_rates(maturities="3M")["3 Month"]
bill_yield.index = pd.to_datetime(bill_yield.index.astype(str))
bill_yield = bill_yield.resample("ME").mean()
bill_return = (1 + bill_yield / 12).groupby(bill_yield.index.year).prod() - 1

prices = Economics(start_date="2019-01-01", end_date="2025-12-31")

cpi = prices.get_consumer_price_index(countries="United States", period="monthly")["United States"].astype(float).interpolate()
cpi.index = pd.PeriodIndex(cpi.index.astype(str), freq="M")
inflation = cpi.groupby(cpi.index.year).mean().pct_change()

bills = pd.concat([bills, ((1 + bill_return) / (1 + inflation) - 1).loc[2021:2025]])

# buying power against its highest earlier level
buying_power = pd.concat([pd.Series({1870: 1.0}), (1 + bills).cumprod()])
loss_from_high = buying_power / buying_power.cummax() - 1
```
{% endcapture %}
{% include ft-chart.html id="rrc-drawdown" src="/assets/data/article-charts.json" label="Loss of buying power of US Treasury bills from its previous high, 1870 to 2025" code=code_drawdown mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what was the yearly real return on bills in the United States from 1871 to 2020, and what was the largest fall in the buying power of 1 dollar rolled over in bills from an earlier high, with the years of the high, the low and the recovery?" %}

**From 1940 to 1952 cash lost about 40% of its buying power, and the loss was made back only in 1984.** The low rates were a policy choice. In 1942 the Federal Reserve agreed with the Treasury to hold the bill rate at 3/8 of a percent so that the war could be paid for cheaply, and it kept rates low until the Fed-Treasury Accord of 1951, which the article on [the end of the yield cap](/articles/fed-treasury-accord-1951) tells. Inflation did the rest. Economists call this financial repression: Carmen Reinhart and Belen Sbrancia found that real interest rates in the advanced economies were negative half of the time from 1945 to 1980, which is how governments brought their war debts down.[^rs]

It happened again after 2008, on a smaller scale. From 2009 to 2022 bills lost about a fifth of their buying power, first with rates at zero and then when inflation rose in 2021 and 2022, as the economy reopened after the pandemic. At the end of 2025 they were still about 16% short of their earlier high, despite three years of positive real returns.

## The Rate Followed Inflation Only After the 1950s

Fisher set out the idea in 1896 and again in his Theory of Interest in 1930: when lenders expect prices to rise, they ask a higher rate, so the interest rate moves with expected inflation and the real rate stays about the same.[^fisher] In 1975 Fama tested it on US Treasury bills from 1953 to 1971. He found that the bill rate moved with the inflation that followed, close to one for one, and that the expected real return on bills was about constant over those years.[^fama]

Whether the theory worked depended on the era:

{% capture code_fisher %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

real = economics.get_long_run_asset_returns(asset_class="bills", countries="United States", real=True, accept_licence=True, rounding=None)
nominal = economics.get_long_run_asset_returns(asset_class="bills", countries="United States", accept_licence=True, rounding=None)
real, nominal = real["United States"].astype(float).dropna(), nominal["United States"].astype(float).dropna()
real.index = [int(str(year)[:4]) for year in real.index]
nominal.index = [int(str(year)[:4]) for year in nominal.index]

# 2021 to 2025: the 3-month Treasury bill yield and the yearly average of consumer prices
fixedincome = FixedIncome(start_date="2020-01-01", end_date="2025-12-31")

bill_yield = fixedincome.get_treasury_rates(maturities="3M")["3 Month"]
bill_yield.index = pd.to_datetime(bill_yield.index.astype(str))
bill_yield = bill_yield.resample("ME").mean()
bill_return = (1 + bill_yield / 12).groupby(bill_yield.index.year).prod() - 1

prices = Economics(start_date="2019-01-01", end_date="2025-12-31")

cpi = prices.get_consumer_price_index(countries="United States", period="monthly")["United States"].astype(float).interpolate()
cpi.index = pd.PeriodIndex(cpi.index.astype(str), freq="M")
inflation = cpi.groupby(cpi.index.year).mean().pct_change()

real = pd.concat([real, ((1 + bill_return) / (1 + inflation) - 1).loc[2021:2025]])
nominal = pd.concat([nominal, bill_return.loc[2021:2025]]).loc[real.index]
inflation = (1 + nominal) / (1 + real) - 1

# how far the bill rate moved with inflation (Fisher predicts one for one), and how much the real return swung
eras = {"1871 to 1913": (1871, 1913), "1914 to 1952": (1914, 1952), "1953 to 1971": (1953, 1971), "1976 to 2025": (1976, 2025)}
fisher = pd.DataFrame({
    era: {
        "Rate per point of inflation": np.polyfit(inflation.loc[start:end], nominal.loc[start:end], 1)[0],
        "Swing of the real return": real.loc[start:end].std(),
        "Years with a loss": (real.loc[start:end] < 0).mean(),
    }
    for era, (start, end) in eras.items()
}).T
```
{% endcapture %}
{% include ft-chart.html id="rrc-fisher" src="/assets/data/article-charts.json" label="Yearly return on US Treasury bills before inflation and the yearly rate of inflation, 1871 to 2025" code=code_fisher mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what were the yearly nominal and real returns on bills in the United States from 1871 to 2020, and the inflation rate they imply, and how closely did the nominal return move with inflation from 1871 to 1913, 1914 to 1952 and 1953 to 1971?" %}

**In Fama's years the bill rate moved about one for one with inflation, and before 1914 it did not move with inflation at all.** Under the gold standard prices rose and fell from year to year, but nobody expected those swings to last, and the bill rate stayed at about 4%. Through the two world wars and the Depression, from 1914 to 1952, the rate ignored inflation too, and cash lost buying power in more than four years in ten. From 1953 to 1971 the real return hardly moved, which is what Fisher predicted and Fama found.

After the publication the link held, but less neatly. From 1976 to 2025 the bill rate still rose and fell with inflation, about one for one, but the real return swung more than twice as much as in Fama's years and was below zero in about a third of them. Rates lagged behind inflation in the late 1970s, ran ahead of it in the 1980s and stayed below it for most of the 2010s. Fisher's rule says where the bill rate tends to go over time. It doesn't protect a saver in any given year.

## The US Was One of the Lucky Countries

The first trap is to take the US as the rule. Across the 16 countries of the database, cash in the typical one returned about 1% a year after inflation from 1871 to 2020. The US was second best, behind Denmark:

{% capture code_countries %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly return on bills after inflation in sixteen countries, 1871 to 2020
bills = economics.get_long_run_asset_returns(asset_class="bills", real=True, accept_licence=True, rounding=None).astype(float)


def compounded(returns):
    returns = returns.dropna()
    return (1 + returns).prod() ** (1 / len(returns)) - 1


def worst_loss(returns):
    buying_power = (1 + returns.dropna()).cumprod()
    return (buying_power / buying_power.cummax() - 1).min()


return_per_year = bills.apply(compounded).sort_values(ascending=False)
worst_loss_of_buying_power = bills.apply(worst_loss).sort_values(ascending=False)
typical_country = return_per_year.median()
```
{% endcapture %}
{% include ft-chart.html id="rrc-countries" src="/assets/data/article-charts.json" label="Return per year on short-term government bills after inflation, and the worst loss of buying power, in 16 countries, 1871 to 2020" code=code_countries mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what compounded real return per year did bills earn in each of the sixteen countries from 1871 to 2020, and what was the largest fall in the buying power of money rolled over in bills in each country?" %}

**In six of the 16 countries cash lost buying power over 150 years, and in the typical country its worst fall from an earlier high was about three quarters.** Germany and Japan lost almost everything at some point, through war and hyperinflation, and France, Finland, Italy and Portugal came out below zero too. The database even leaves out the worst years, such as Germany's hyperinflation of 1923, so those losses were larger still. The US had the smallest worst fall of all 16, the 40% after 1940.

The second trap is costs. The bill return is what the government paid. A saver holding cash through a bank account or a money market fund paid fees on top. With half a point a year of fees taken off, the US return drops from about 2% to 1.5% a year, and the twentyfold rise in buying power becomes ninefold. With a full point it is about 1% a year. Bank deposits have often paid less than bills, so for many savers the real return on cash was lower than these figures.

The third is tax, which falls on the interest before inflation. In a year with a 5% bill rate and 4% inflation, a saver who pays a third of the interest in tax ends up with a loss after inflation. The database is before tax, so the figures here are the most cash could have earned.

## What This Means for a Cash Allocation

The textbook view that bills are the safe asset holds in money terms, and over the long run in real terms too: they swung far less than bonds or shares, and in the US they beat inflation by about 2 points a year over 155 years. What the data adds is that the real return on cash is not fixed. It was about 1% a year since the 1920s and in the typical rich country, it was negative for whole decades when governments held rates below inflation, and Fisher's rule that rates follow inflation worked well only once inflation was expected.

For a long-run assumption I would put the real return on cash at about 0% to 1% a year after costs, not the 2% of the full US history, which owes much to falling prices before 1914. For a liability or a spending plan held in cash, the risk to watch is a stretch of years in which the bill rate sits below inflation, as in the 1940s and the 2010s: the gap between the policy rate and inflation shows it early. Over horizons of a decade or more, cash is a store of value only as long as rates are allowed to keep up with prices. The [bond term premium since 1960](/articles/bond-term-premium-history) and the [equity risk premium since 1871](/articles/equity-risk-premium-history) show what lending longer or owning shares paid on top of it.

[^fisher]: [Irving Fisher, Appreciation and Interest, Publications of the American Economic Association, 1896](https://archive.org/details/appreciationinte00fish){:target="_blank"}; [Irving Fisher, The Theory of Interest, Macmillan, 1930](https://archive.org/details/bwb_T5-AFM-139){:target="_blank"}
[^fama]: [Eugene F. Fama, Short-Term Interest Rates as Predictors of Inflation, American Economic Review 65(3), 1975, pages 269 to 282](https://ideas.repec.org/a/aea/aecrev/v65y1975i3p269-82.html){:target="_blank"}
[^rs]: [Carmen M. Reinhart and M. Belen Sbrancia, The Liquidation of Government Debt, Economic Policy 30(82), 2015](https://doi.org/10.1093/epolic/eiv003){:target="_blank"}

### Data and method

**Source:** the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly returns on short-term government bills, before and after inflation, for 16 countries from 1871 to 2020, the last year it covers, used under its non-commercial licence (CC BY-NC-SA 4.0). For the US from 2021 to 2025, the US Treasury's daily 3-month bill yield and the consumer price index of the Bureau of Labor Statistics, data to 31 December 2025.

**How the series is built:** the database's bill return is the yearly interest on short government bills, or on another short-term money market rate where there were no bills, such as commercial paper in the US before Treasury bills were first sold in December 1929. Returns after inflation are deflated with the yearly average of each country's consumer prices, in its own currency. The database leaves out years with no working bill market, such as Germany in 1923 and 1945 to 1949.

**What I did to it:** for 2021 to 2025 I averaged the daily 3-month bill yield per month, compounded the months over the year and took out the rise in the yearly average of consumer prices, the way the database builds its returns. October 2025, when no consumer price index was published, is filled in between September and November. Returns are compounded over the years each country has, and the typical country is the median of the 16. The link between the bill rate and inflation is a simple yearly regression of the bill return on the same year's inflation per era, with a slope of 0.93 from 1953 to 1971, about zero or below before 1953 and 1.13 from 1976 to 2025; that is a rough check on Fisher's prediction, not Fama's monthly test. The costs are taken off every year's return.

**Limits:** these are returns on government bills before tax and before the costs of holding them, which no saver earned exactly. Before 1930 the US series is a mix of short-term rates that carried some credit risk. Inflation is measured with consumer price indices that were built in different ways over 155 years.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Macrohistory Database, the Treasury's yield curve and consumer prices directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Eugene Fama, [Short-Term Interest Rates as Predictors of Inflation](https://ideas.repec.org/a/aea/aecrev/v65y1975i3p269-82.html){:target="_blank"} (American Economic Review, 1975), the test of Fisher's idea on Treasury bills. Carmen Reinhart and Belen Sbrancia, [The Liquidation of Government Debt](https://doi.org/10.1093/epolic/eiv003){:target="_blank"} (Economic Policy, 2015), on negative real rates after the Second World War. Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan Taylor, [The Rate of Return on Everything, 1870-2015](https://doi.org/10.1093/qje/qjz012){:target="_blank"} (Quarterly Journal of Economics, 2019), the paper behind the data.

{% include ft-charts-script.html %}
