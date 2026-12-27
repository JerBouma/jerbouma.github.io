---
title: "The Velocity of Money Tested: Steady for Decades, Then Not"
seo_title: "Velocity of Money Tested: US, UK and 21 Countries, 1844 to 2025"
date: 2035-10-02 15:00:00 +0200
last_modified_at: 2035-10-02
permalink: /articles/velocity-of-money
excerpt: "For three decades a dollar of US money was spent about 1.7 times a year. Then the pace rose and fell with interest rates, and in almost every country with a long record, money is now spent more slowly than in the 1960s."
description: "The velocity of money tested on US data since 1959, Britain since 1844 and 21 countries: steady for three decades in the United States, then moving with interest rates, and falling almost everywhere."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "The quantity theory says prices follow money as long as people spend it at a steady pace. I checked how steady that pace has been in the United States, in Britain since 1844 and in 21 other countries."
key_points:
  - "For three decades, from 1960 to 1991, a dollar of US money was spent about 1.7 times a year. In 2021 it was spent only 1.1 times."
  - "The pace moved with interest rates. After 2008, with rates near zero, money grew much faster than spending."
  - "In 20 of 21 countries with a long record, money was spent more slowly at the end than in the late 1960s."
cover:
  image: /assets/images/articles/velocity-of-money/cover.jpg
  alt: "Painting of a crowded covered market hall with arches and a stone pillar, where a bearded man in a white turban and robe walks past seated traders, a veiled woman in green holds out her hand and a woman sits on the ground selling embroidery next to a basket of oranges."
  credit: "Amadeo Preziosi, The Grand Bazaar, second half of the 19th century, public domain (Google Art Project, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Amadeo_Preziosi_-_The_Grand_Bazaar_-_Google_Art_Project.jpg"
  position: "50% 40%"
  creator: "Amadeo Preziosi"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1960 to 1991 the average dollar of US money was spent about 1.7 times a year on what the economy produced. In 2021 it was spent only 1.1 times.

That number is the velocity of money. The quantity theory needs it to be steady: only then does more money mean more spending and, beyond what the economy can produce, higher prices. In the United States it was steady for three decades and then moved a lot, mostly together with interest rates. In Britain it never settled for long, and in almost every country with a long record it fell. None of this overturns the quantity theory: where money grows very fast, prices follow it, as the [test of the quantity theory in 110 countries](/articles/quantity-theory-of-money-test) found. It does show why the link is loose where money grows slowly. I use the Global Macro Database for US money and spending from 1959 to 2024, the OECD's US three-month interest rate, the Bank of England's millennium dataset for Britain from 1844 to 2016 and the same database for 21 countries.

## For Three Decades, US Money Was Spent at a Steady Pace

Irving Fisher wrote the idea down as an equation in 1911: the money in an economy times the number of times it is spent in a year equals everything bought times its prices.[^fisher] That number of times is the velocity. It is measured as nominal GDP, the value of the year's output at its own prices, divided by the money stock. Milton Friedman argued in 1956 that people's demand for money depends in a stable way on their income and on interest rates, which would make velocity predictable.

For the United States I use M2, which counts cash, checking and savings deposits and retail money market funds. For three decades it behaved as Friedman said:

{% capture code_us %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

money = economics.get_money_supply(countries="United States", measure="M2", rounding=30)
gdp = economics.get_gross_domestic_product(countries="United States", rounding=30)
money.index = money.index.year
gdp.index = gdp.index.year

# the database dates the M2 of each December to the year after: move it back a year
money = money.shift(-1)

# velocity: nominal GDP over the money stock
velocity = (gdp["United States"] / money["United States"]).loc[1959:2024]
```
{% endcapture %}
{% include ft-chart.html id="vom-us" src="/assets/data/article-charts.json" label="Velocity of money in the United States, 1959 to 2024" code=code_us mcp="What was the velocity of the US M2 money supply, nominal GDP over M2, each year from 1959 to 2025 according to the Global Macro Database, given that the database dates each December level of M2 to the year after?" %}

**Between 1960 and 1991 a dollar of M2 was spent about 1.7 times a year, year after year.** That steadiness is what made the money supply look like a lever for inflation. In October 1979, with inflation in double digits, the Federal Reserve under Paul Volcker began to target the growth of money, and inflation came down in the years that followed.

Then velocity broke out. It rose to about 2.1 in the late 1990s, sank after the financial crisis of 2008 and fell to 1.1 in 2020, when the pandemic shut down much of the economy. By then the Fed had long stopped setting growth ranges for money: it dropped them in 2000, once the legal requirement had expired.[^mpr]

## Velocity Moved With Interest Rates

Holding money has a cost: the interest you could have earned on a bond or a bill instead. When rates are high, people and firms keep less of it idle and spend each dollar faster. So velocity should rise and fall with the three-month interest rate:

{% capture code_rate %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

money = economics.get_money_supply(countries="United States", measure="M2", rounding=30)
gdp = economics.get_gross_domestic_product(countries="United States", rounding=30)
rate = economics.get_short_term_interest_rate(countries="United States")
money.index = money.index.year
gdp.index = gdp.index.year
money = money.shift(-1)

data = pd.DataFrame({
    "Velocity": gdp["United States"] / money["United States"],
    "Three-month rate": rate["United States"].groupby(rate.index.year).mean(),
}).loc[1964:2024]

# how closely the yearly changes of the two moved together
changes = data.diff().dropna()
correlation = changes["Velocity"].corr(changes["Three-month rate"])
before = changes.loc[:1990].corr().iloc[0, 1]
after = changes.loc[1991:].corr().iloc[0, 1]
```
{% endcapture %}
{% include ft-chart.html id="vom-rate" src="/assets/data/article-charts.json" label="Velocity of money and the three-month interest rate in the United States, 1964 to 2024" code=code_rate mcp="What was the velocity of the US M2 money supply each year from 1964 to 2025, and the US short-term interest rate over the same years? How closely did their yearly changes move together?" %}

**From one year to the next, velocity and the three-month rate mostly moved in the same direction, far too often to be chance.**

Velocity was high in 1981, when the three-month rate averaged 16%, and it fell every year from 2009 to 2015, when the rate was close to zero. When the Fed raised rates in 2022 and 2023, velocity rose by about a quarter in three years. The level did not come back, though: after 2008 velocity sat lower at the same interest rate than it had before. Interest rates explain much of the movement from year to year, but not why the level drifted down.

## When Velocity Fell, More Money Did Not Mean More Spending

Because spending is money times velocity, the growth of spending is about the growth of money plus the change in velocity. For three decades velocity hardly changed, so money and spending grew at almost the same pace. After that the two came apart:

{% capture code_decomp %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

money = economics.get_money_supply(countries="United States", measure="M2", rounding=30)
gdp = economics.get_gross_domestic_product(countries="United States", rounding=30)
money.index = money.index.year
gdp.index = gdp.index.year
money = money.shift(-1)

data = pd.DataFrame({"M2": money["United States"], "Nominal GDP": gdp["United States"]})
data["Velocity"] = data["Nominal GDP"] / data["M2"]

# average growth a year in each period
periods = [(1960, 1970), (1970, 1980), (1980, 1990), (1990, 2000), (2000, 2008), (2008, 2019), (2019, 2021), (2021, 2024)]
growth = pd.DataFrame({
    f"{first} to {last}": (data.loc[last] / data.loc[first]) ** (1 / (last - first)) - 1
    for first, last in periods
}).T
```
{% endcapture %}
{% include ft-chart.html id="vom-decomp" src="/assets/data/article-charts.json" label="Growth of money, spending and velocity in the United States, 1960 to 2024" code=code_decomp mcp="What was the average yearly growth of the US M2 money supply and of US nominal GDP in each decade from 1960 to 2024, from the Global Macro Database, and how much did the velocity of M2 change in each?" %}

**From 2008 to 2019 money grew by almost 6% a year and spending by only 3.5%, because velocity fell.** In the decade after the financial crisis the Fed bought bonds on a large scale and rates were near zero for most of it, and the extra money stayed in deposits instead of being spent.

The pandemic did the same in a much shorter time, and then reversed it. In 2020 and 2021 money grew far faster than spending. From 2021 to 2024 money hardly grew at all, while spending rose by almost a quarter. Much of the money created in 2020 was spent later, and that later spending came together with the highest inflation in four decades.

## In Britain, Velocity Never Settled for Long

Britain gives a much longer record: the Bank of England's millennium dataset has its broad money and nominal GDP from 1844 to 2016. Velocity there was steady for four decades before the First World War, but not after it:

{% capture code_uk %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="2025-12-31")

uk = economics.get_millennium_of_macroeconomic_data(
    series=["Broad Money", "Nominal UK GDP at market prices (£mn)", "Bank Rate (%, calendar year average)"], rounding=30
)
uk.index = uk.index.year
uk = uk.loc[1844:2016]
uk["Velocity"] = uk["Nominal UK GDP at market prices (£mn)"] / uk["Broad Money"]

# the velocity of M2 in every country of the Global Macro Database, 1965 to 2025
countries = Economics(start_date="1960-01-01", end_date="2025-12-31")
velocity = countries.get_money_supply(measure="M2", method="velocity", rounding=30)
velocity.index = velocity.index.year

changes = {}
for country in velocity.columns:
    series = velocity[country].loc[1965:2025].dropna()
    series = series[series > 0]
    if series.empty or series.index[0] > 1965 or series.index[-1] < 2020:
        continue
    # keep unbroken series: every year present, no yearly jump of more than 30% (a new definition)
    if len(series) != series.index[-1] - series.index[0] + 1 or (np.log(series).diff().abs() > np.log(1.3)).any():
        continue
    changes[country] = series.iloc[-5:].mean() / series.loc[1965:1969].mean() - 1
changes = pd.Series(changes).sort_values()
```
{% endcapture %}
{% include ft-chart.html id="vom-uk" src="/assets/data/article-charts.json" label="Velocity of money in Britain since 1844 and in 21 countries since 1965" code=code_uk mcp="What were the broad money, the nominal GDP and Bank Rate of the United Kingdom each year from 1844 to 2016, from the Bank of England's millennium of macroeconomic data? And what was the velocity of M2 of Canada, Australia, Germany, Italy and South Africa each year from 1965 to 2025?" %}

**In Britain velocity fell by almost half by 1946, climbed back by 1980 and then fell again, to about 1 by 2016.** The low came after two world wars and the cheap money of the 1930s and 1940s, when Bank Rate sat at 2% for most of two decades. Velocity climbed back as inflation and interest rates rose, until Bank Rate averaged 16% in 1980. Within each of these eras it moved with Bank Rate, as in the United States, but over the whole span its level kept shifting.

In other countries velocity mostly fell. Of the 21 countries with an unbroken M2 record since 1965, 20 spent their money more slowly at the end than in the late 1960s, the typical one at well under half the pace. Ireland is the only exception. My reading is that as countries got richer and their banks grew, people kept more of their savings in deposits that count as money, but the data shows the fall, not its cause.

## Where Velocity Misleads

The first trap is the definition of money. From May 2020 the Federal Reserve counted savings deposits in M1, the narrow measure of cash and checking deposits.[^h6] M1 more than tripled on paper, and its velocity collapsed:

{% capture code_m1 %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

money = economics.get_money_supply(countries="United States", rounding=30)
gdp = economics.get_gross_domestic_product(countries="United States", rounding=30)
money.index = money.index.year
gdp.index = gdp.index.year

velocity = pd.DataFrame({
    # M1 is a yearly average in the database; M2 is the December level dated a year late
    "Velocity of M1": gdp["United States"] / money[("M1", "United States")],
    "Velocity of M2": gdp["United States"] / money[("M2", "United States")].shift(-1),
}).loc[1959:2024]
```
{% endcapture %}
{% include ft-chart.html id="vom-m1" src="/assets/data/article-charts.json" label="Velocity of M1 and M2 in the United States, 1959 to 2024" code=code_m1 mcp="What was the velocity of the US M1 and M2 money supply, nominal GDP over each, every year from 1959 to 2025, from the Global Macro Database?" %}

Spending did not change that month: the same deposits were simply counted in a different measure. Any long series of velocity has breaks like this, which is why the 21-country check leaves out every series with a jump of more than 30% in a year. Before reading a sudden move in velocity as a change in behaviour, check whether the definition of money changed.

The second trap is that velocity is calculated as spending divided by money, so "velocity fell" only restates that money grew faster than spending. It explains nothing on its own, and it becomes useful only when something else predicts it, as interest rates do above.

The third trap is the period chosen. Within the years before 1991, or within the years after, the level of velocity followed the level of the interest rate closely. Over the full six decades it did not, because velocity drifted down after 2008. A model of velocity fitted to one era would have missed the next.

## What This Means for a Money-Based Forecast

The textbook claim holds where it is strongest: over long periods, and where money grows far faster than the economy, prices follow money. The velocity it assumes, though, has never been a constant. In the United States it was steady for three decades and then moved with interest rates, in Britain it shifted from one era to the next, and in almost every country with a long record it fell.

For a forecast that starts from money, that means money growth tells you about spending only together with a view on velocity. The three-month rate is the best single guide to its yearly moves: when rates rise sharply, as in 2022, money growth understates what happens to spending, and when they sit near zero it overstates it.

[^fisher]: [Irving Fisher, The Purchasing Power of Money, Macmillan, 1911 (second edition 1922), Chapter II](https://www.econlib.org/library/YPDBooks/Fisher/fshPPM.html?chapter_num=6#book-reader){:target="_blank"}
[^mpr]: [Federal Reserve, Monetary Policy Report to the Congress, 20 July 2000, Section 1](https://www.federalreserve.gov/boarddocs/hh/2000/july/ReportSection1.htm){:target="_blank"}
[^h6]: [Federal Reserve, FAQs on the H.6 statistical release changes announced on 17 December 2020](https://www.federalreserve.gov/releases/h6/h6_technical_qa.htm){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen) for the yearly M1 and M2 money supply and nominal GDP of the United States and the other countries, to 2025; the OECD for the US short-term (three-month) interest rate, monthly from 1964 to December 2025; the Bank of England's [A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (v3.1) for Britain's broad money, nominal GDP and Bank Rate, which ends in 2016. The US M2 ends in December 2024.

**How the series is built:** velocity is nominal GDP divided by the money stock. The database dates the US M2 of each December to the year after: its value for 2021 is the level of December 2020 in the Federal Reserve's H.6 release. The US M1 is a yearly average. Britain's broad money is the Bank of England's historical series of broad money in pounds, and its Bank Rate is the average of the calendar year.

**What I did to it:** I moved the US M2 back one year to the December it belongs to, so US velocity runs from 1959 to 2024. The interest rate is the average of each year's twelve months. The correlation of the yearly changes of velocity and the rate is 0.63 from 1965 to 2024 (t-value 6.1), 0.81 to 1990 and 0.57 from 1991; in levels it is 0.79 to 1990, 0.62 from 1991 and 0.32 over the whole period. Growth rates by period are compounded averages a year. The 21 countries are all those in the Global Macro Database with M2 velocity in every year from 1965 to at least 2020 and no yearly change of more than 30%; their change compares the average of the last five years with data with the average of 1965 to 1969. Seven of them end in 2020 and nine in 2025.

**Limits:** velocity is a ratio of two series measured in different ways, a stock of money at one moment and a flow of spending over a year, so its level depends on the date of the money stock. Correlations show that velocity and interest rates moved together, not that one drove the other. The 30% rule removes clear breaks but not small changes of definition, such as the move to the euro in 1999. The British data ends in 2016.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which gives the money supply and its velocity, nominal GDP, interest rates and the Bank of England's millennium dataset in its [economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Irving Fisher, [The Purchasing Power of Money](https://www.econlib.org/library/YPDBooks/Fisher/fshPPM.html){:target="_blank"} (1911), where the equation of exchange comes from. The Federal Reserve's [Monetary Policy Report of July 2000](https://www.federalreserve.gov/boarddocs/hh/2000/july/ReportSection1.htm){:target="_blank"}, written as the Fed stopped setting ranges for money growth. For what money growth meant for inflation across 110 countries, see [the quantity theory of money tested](/articles/quantity-theory-of-money-test), and for interest rates and inflation, [the Fisher effect tested](/articles/fisher-effect-test).

{% include ft-charts-script.html %}
