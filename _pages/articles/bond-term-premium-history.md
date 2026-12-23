---
title: "The Bond Term Premium Since 1960: 1.3 Points a Year"
seo_title: "Bond Term Premium History: Treasuries vs Bills Since 1960"
date: 2029-06-19 15:00:00 +0200
last_modified_at: 2027-09-02
permalink: /articles/bond-term-premium-history
excerpt: "Since 1960 10-year US Treasuries have paid about 1.3 points a year more than Treasury bills, the reward theory promises for lending long. An investor who switched from bills to bonds in the early 1960s still waited almost 30 years for it."
description: "Bond term premium history since 1960: 10-year Treasuries paid about 1.3 points a year more than bills, but buyers of the early 1960s waited almost 30 years for it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Lending for ten years should pay more than lending for three months, because more can go wrong. In the United States it did, but investors who started in the 1960s waited decades for the reward."
key_points:
  - "Since 1960 10-year US Treasuries returned about 1.3 points a year more than Treasury bills. The 10-year yield ended close to where it started, which makes the 1.3 points a fair measure of the reward for lending long."
  - "The reward came very unevenly. An investor who switched from bills to bonds in the early 1960s only got ahead almost 30 years later, after inflation and interest rates had come down."
  - "Long government bonds beat bills in all sixteen countries with data from 1870, but in only three of them between 1960 and 1981."
cover:
  image: /assets/images/articles/bond-term-premium-history/cover.jpg
  alt: "Painting of travellers in a dark railway waiting room: two women in black on a bench, a man asleep at a table, a policeman, and a small dog standing on a bench beside a basket."
  credit: "Third-Class Waiting-Room II, Carl d'Unker, 1865, Nationalmuseum, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Third-Class_Waiting-Room_II_(Carl_d%27Unker)_-_Nationalmuseum_-_18028.tif"
  position: "50% 60%"
  creator: "Carl d'Unker"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between January 1960 and December 2025, 10-year US Treasuries returned 5.9% a year. Treasury bills, which are repaid after three months and then replaced by new ones, returned 4.6%.

Do long bonds pay more than rolling over short ones? Finance theory says that they should, because a bond of ten years can lose a lot of its value along the way and a bill can't. The data agrees, with about 1.3 points a year more for the bonds and a premium in all sixteen countries that I can check. This reward is called the term premium, and it is part of every mortgage rate, every discount rate and every choice between cash and bonds.

The theory doesn't say when the reward arrives. An investor who went from bills to bonds in the early 1960s was only ahead almost 30 years later. I use the Federal Reserve's monthly 10-year Treasury yield and 3-month bill rate from 1959 to 2025, two estimates of the premium by its economists, and the Jordà-Schularick-Taylor Macrohistory Database for the other countries.

## Long Bonds Earned More Than Bills, After a Long Wait

John Hicks gave the reason in [Value and Capital](https://archive.org/details/in.ernet.dli.2015.224787){:target="_blank"} in 1939. "If no extra return is offered for long lending, most people (and institutions) would prefer to lend short", he wrote, while many borrowers want their money for long. So borrowers have to offer better terms to bring lenders over. Over these 66 years they did, though not at an even pace:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

# the yields before 1990 need a free FRED API key, as the FRED_API_KEY environment
# variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1953-04-01", end_date="2025-12-31")

# 10-year Treasury yield and 3-month bill rate, monthly averages
rates = economics.get_yield_curve_recession_probability(rounding=8).astype(float)
rates.index = rates.index.astype(str)
ten_year, three_month = rates["10-Year Yield"], rates["3-Month Yield"]

# a 10-year bond bought at par, held for a month and sold at the new yield with 119 months left
before = ten_year.shift(1)
remaining = (1 + ten_year / 12) ** -119
bond = (before / ten_year) * (1 - remaining) + remaining + before / 12 - 1
bill = three_month.shift(1) / 12

# one dollar of December 1959 in each
bonds = (1 + bond.loc["1960-01":]).cumprod()
bills = (1 + bill.loc["1960-01":]).cumprod()
ratio = bonds / bills

per_year = pd.Series({"Bonds": bonds.iloc[-1], "Bills": bills.iloc[-1]}) ** (12 / len(bonds)) - 1

# the high of 1963, the low of 1981 and the first month above the old high
high = ratio.loc[:"1981-09"].idxmax()
low = ratio.loc["1981-09"] / ratio[high] - 1
later = ratio.loc["1981-09":]
back = later[later > ratio[high]].index[0]

# the return of both between those months, and the fall from the high of July 2020
during = ((bonds[back] / bonds[high]) ** (12 / 347) - 1, (bills[back] / bills[high]) ** (12 / 347) - 1)
since_2020 = ratio.iloc[-1] / ratio.max() - 1
```
{% endcapture %}
{% include ft-chart.html id="tp-growth" src="/assets/data/article-charts.json" label="Value of one dollar in 10-year Treasuries and in Treasury bills, December 1959 to December 2025" code=code_growth mcp="What were the US 10-year Treasury yield and the 3-month Treasury bill yield in December of every year from 1959 to 2025?" %}

**One dollar became $44 in 10-year bonds and $19 in bills.** The 10-year yield was between 4% and 5% both at the start and at the end, so the result doesn't come from a large change in interest rates, which makes it a rather fair test.

The road there was very uneven. Counted from January 1963, the bonds fell further and further behind the bills until 1981, when the 10-year yield peaked above 15%, and they only caught up in December 1991. Nobody lost money over that wait, as both returned a bit more than 7% a year. The extra risk of the bonds just wasn't rewarded in those years. Since the summer of 2020 the bonds have fallen well behind again.

## The Price of the Bond Decided Each Era

The return on a bond has two parts. There is the yield at which you buy it, which is usually above the bill rate, and there is the change in its price when yields move: when yields rise, the price of an existing bond falls. Over the long run the first part did all the work:

{% capture code_eras %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

# the yields before 1990 need a free FRED API key, as the FRED_API_KEY environment
# variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1953-04-01", end_date="2025-12-31")

# 10-year Treasury yield and 3-month bill rate, monthly averages
rates = economics.get_yield_curve_recession_probability(rounding=8).astype(float)
rates.index = rates.index.astype(str)
ten_year, three_month = rates["10-Year Yield"], rates["3-Month Yield"]

# a 10-year bond bought at par, held for a month and sold at the new yield with 119 months left
before = ten_year.shift(1)
remaining = (1 + ten_year / 12) ** -119
bond = (before / ten_year) * (1 - remaining) + remaining + before / 12 - 1
bill = three_month.shift(1) / 12

eras = {
    "1960 to Sep 1981": ("1960-01", "1981-09"),
    "Oct 1981 to Jul 2020": ("1981-10", "2020-07"),
    "Aug 2020 to 2025": ("2020-08", "2025-12"),
    "1960 to 2025": ("1960-01", "2025-12"),
}

# logs per year, so that the yield above the bill rate and the change in price add up
income = 12 * (np.log1p(before / 12) - np.log1p(bill))
price = 12 * (np.log1p(bond) - np.log1p(before / 12))
parts = pd.DataFrame({
    name: {"Yield above the bill rate": income.loc[start:end].mean(), "Change in price": price.loc[start:end].mean()}
    for name, (start, end) in eras.items()
}).T
```
{% endcapture %}
{% include ft-chart.html id="tp-eras" src="/assets/data/article-charts.json" label="Extra return of 10-year Treasuries over bills split into yield and change in price, 1960 to 2025" code=code_eras mcp="What were the US 10-year Treasury yield, the 3-month bill yield and the spread between them in December 1959, September 1981, July 2020 and December 2025?" %}

**Over the whole period the changes in price cancelled out, and the yield above the bill rate gave the full 1.3 points.** Within shorter eras the price decided everything. From 1960 to 1981 yields rose, and falling prices cost the bonds more than four times what they paid extra in yield. When yields then went down until 2020, rising prices added more than the income did.

Nobody knew those turning points at the time, but the split still helps when you have to assume a future return. The income part can be read on the day you buy, and the price part is a bet on where yields go that paid nothing over 66 years.

## Most Buyers Before 1979 Were Better Off in Bills

An investor who keeps a bond until it is repaid doesn't have to care about its price in between. What counts is whether the yield on the day of purchase beat what bills went on to pay over the next ten years:

{% capture code_held %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

# the yields before 1990 need a free FRED API key, as the FRED_API_KEY environment
# variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1953-04-01", end_date="2025-12-31")

# 10-year Treasury yield and 3-month bill rate, monthly averages
rates = economics.get_yield_curve_recession_probability(rounding=8).astype(float)
rates.index = rates.index.astype(str)
ten_year, three_month = rates["10-Year Yield"], rates["3-Month Yield"]

# the average yearly rate on bills over the 120 months after each purchase
bill = three_month.shift(1) / 12
purchases = [month for month in ten_year.index if "1959-12" <= month <= "2015-12"]
position = {month: i for i, month in enumerate(bill.index)}
rolled = pd.Series({
    month: 12 * ((1 + bill.iloc[position[month] + 1 : position[month] + 121]).prod() ** (1 / 120) - 1)
    for month in purchases
})

held = pd.DataFrame({"Yield at purchase": ten_year.loc[purchases], "Bills, next ten years": rolled})
difference = held["Yield at purchase"] - held["Bills, next ten years"]

average, share_won = difference.mean(), (difference > 0).mean()
before_1979 = (difference.loc[:"1979-08"] > 0).sum(), len(difference.loc[:"1979-08"])
```
{% endcapture %}
{% include ft-chart.html id="tp-held" src="/assets/data/article-charts.json" label="Yield of the 10-year Treasury at purchase and the return on bills over the next ten years, purchases from December 1959 to December 2015" code=code_held mcp="What was the US 10-year Treasury yield in December 1976 and in June 1984, and what was the 3-month Treasury bill yield in every December of the ten years after each?" %}

**A bond held to the end beat ten years of bills about two times in three.** The misses are bunched together, however. Before the autumn of 1979 only about one in ten monthly purchases paid off, and after that almost every one did, up to the last in December 2015.

One purchase shows why. In December 1976 the bond yielded almost 7%, well above bills. Inflation then went up, the Federal Reserve raised its rate, and bills returned more than 9% a year over the next decade. Lenders learned from it: in the mid-1980s they asked for far higher yields, and then inflation stayed low.

My reading is that inflation surprised the buyers of the 1960s and 1970s, and surprised those of the 1980s the other way. The returns alone can't show what people expected. Inflation also has a large say in [whether bonds protect a portfolio of shares](/articles/stock-bond-correlation).

## A Steep Yield Curve Went With Higher Returns

Could an investor see a good year coming? The yield curve is the line from short to long interest rates. It is steep when the 10-year yield is well above the bill rate, and inverted when it is below it. John Campbell and Robert Shiller [tested in a paper from 1991](https://ideas.repec.org/a/oup/restud/v58y1991i3p495-514..html){:target="_blank"} whether a large gap simply means that short rates are about to rise. They found that when the gap was large, long yields tended to fall afterwards, which is good for a bond. The same happened in these years:

{% capture code_curve %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

# the yields before 1990 need a free FRED API key, as the FRED_API_KEY environment
# variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1953-04-01", end_date="2025-12-31")

# 10-year Treasury yield and 3-month bill rate, monthly averages
rates = economics.get_yield_curve_recession_probability(rounding=8).astype(float)
rates.index = rates.index.astype(str)
ten_year, three_month = rates["10-Year Yield"], rates["3-Month Yield"]

# a 10-year bond bought at par, held for a month and sold at the new yield with 119 months left
before = ten_year.shift(1)
remaining = (1 + ten_year / 12) ** -119
bond = (before / ten_year) * (1 - remaining) + remaining + before / 12 - 1
bill = three_month.shift(1) / 12

# the slope of the curve, and the return of bonds minus bills over the 12 months after it
position = {month: i for i, month in enumerate(bond.index)}
starts = [month for month in bond.index if "1959-12" <= month <= "2024-12"]
following = pd.Series({
    month: (1 + bond.iloc[position[month] + 1 : position[month] + 13]).prod()
    - (1 + bill.iloc[position[month] + 1 : position[month] + 13]).prod()
    for month in starts
})
slope = (ten_year - three_month).loc[starts]
group = pd.cut(slope, [-1, 0, 0.01, 0.02, 1], labels=["Below 0", "0 to 1 point", "1 to 2 points", "Above 2 points"])

# the whole period, and before and after the paper of 1991
periods = {"1960 to 2025": ("1959-12", "2024-12"), "To 1991": ("1959-12", "1990-12"), "From 1992": ("1991-12", "2024-12")}
by_slope = pd.DataFrame({
    label: following.loc[start:end].groupby(group.loc[start:end], observed=False).mean()
    for label, (start, end) in periods.items()
})
```
{% endcapture %}
{% include ft-chart.html id="tp-curve" src="/assets/data/article-charts.json" label="Return of 10-year Treasuries over bills in the next 12 months by slope of the yield curve, 1960 to 2025" code=code_curve mcp="What was the US term spread, the 10-year Treasury yield minus the 3-month bill yield, in December of every year from 1959 to 2024, and in which years was it above 2 percentage points?" %}

**When the 10-year yield was more than 2 points above the bill rate, bonds beat bills by more than 5 points over the next year.** After an inverted curve they earned less than bills over the whole period, though not from 1992 on. The link between the slope and the return is too strong to be chance, and it still held after the paper came out.

It is a weak guide all the same. The slope explains only a small part of why one year went better than the next, and most of the good years after a steep curve fall in the four decades in which yields went down, which is one period however many months it has.

## Model Estimates Help on Average, Not on a Given Date

Economists also estimate the premium directly. They split the 10-year yield into the short rate that is expected over the next ten years and a remainder, which is the premium. The New York Fed publishes [one such estimate from 1961](https://www.newyorkfed.org/research/staff_reports/sr340.html){:target="_blank"}, and the Federal Reserve Board [another one from 1990](https://www.federalreserve.gov/pubs/feds/2005/200533/200533abs.html){:target="_blank"}:

{% capture code_models %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, FixedIncome

# the yields before 1990 need a free FRED API key, as the FRED_API_KEY environment
# variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1953-04-01", end_date="2025-12-31")

# 10-year Treasury yield and 3-month bill rate, monthly averages
rates = economics.get_yield_curve_recession_probability(rounding=8).astype(float)
rates.index = rates.index.astype(str)
ten_year, three_month = rates["10-Year Yield"], rates["3-Month Yield"]

fixedincome = FixedIncome(start_date="1961-06-01", end_date="2025-12-31")

# the estimates of the New York Fed (from 1961) and of the Federal Reserve Board (from 1990)
new_york = fixedincome.get_term_premium(method="acm", period="monthly", maturity_years=[10], rounding=8)
board = fixedincome.get_term_premium(method="kim_wright", period="monthly", maturity_years=[10], rounding=8)
estimates = pd.DataFrame({
    "New York Fed": new_york["Term Premium"]["10Y"].astype(float),
    "Federal Reserve Board": board["Term Premium"]["10Y"].astype(float),
})
estimates.index = estimates.index.astype(str)
disagreement = (estimates["New York Fed"] - estimates["Federal Reserve Board"]).abs().mean()

# what a buyer later earned over ten years of bills
bill = three_month.shift(1) / 12
position = {month: i for i, month in enumerate(bill.index)}
earned = pd.Series({
    month: ten_year[month] - 12 * ((1 + bill.iloc[position[month] + 1 : position[month] + 121]).prod() ** (1 / 120) - 1)
    for month in estimates.index if month <= "2015-12"
})
outcome = pd.DataFrame({"New York Fed": estimates["New York Fed"], "Earned over ten years": earned}).dropna()
averages, r_squared = outcome.mean(), outcome.corr().iloc[0, 1] ** 2
```
{% endcapture %}
{% include ft-chart.html id="tp-models" src="/assets/data/article-charts.json" label="Two model estimates of the 10-year term premium, June 1961 to December 2025" code=code_models mcp="What was the 10-year US Treasury term premium in December of every year from 1961 to 2025 in the Adrian-Crump-Moench model, and from 1990 in the Kim-Wright model?" %}

**The New York Fed's estimate fell from about 5% in 1984 to below zero in 2020.** A negative premium means that investors accepted less than they expected from bills, for example because bonds had been gaining value whenever shares fell. The two models often disagree, and economists at the Board traced most of the difference to [the surveys of forecasters that only their model uses](https://www.federalreserve.gov/econres/notes/feds-notes/robustness-of-long-maturity-term-premium-estimates-20170403.html){:target="_blank"}.

Compared with what buyers later earned, the estimate did well on average and poorly for a single date. In December 1976 it put the premium at about 2%, and the bond went on to earn less than bills.

## All Sixteen Countries Had a Premium by 2020

The United States is one country, and 66 years of it aren't quite enough to rule out that its premium was luck. The longest comparison I have uses yearly data for sixteen countries from 1870:

{% capture code_countries %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly returns of the Jordà-Schularick-Taylor database, for non-commercial use
bonds = economics.get_long_run_asset_returns(asset_class="bonds", accept_licence=True, rounding=8).astype(float)
bills = economics.get_long_run_asset_returns(asset_class="bills", accept_licence=True, rounding=8).astype(float)
bonds.index, bills.index = bonds.index.astype(str), bills.index.astype(str)

# only the years in which a country has both
known = bonds.notna() & bills.notna()
bonds, bills = bonds.where(known), bills.where(known)


def per_year(returns):
    return (1 + returns).prod() ** (1 / returns.count()) - 1


gap = pd.DataFrame({
    f"{start} to {end}": per_year(bonds.loc[start:end]) - per_year(bills.loc[start:end])
    for start, end in [("1870", "2020"), ("1960", "1981"), ("1982", "2020")]
}).sort_values("1870 to 2020", ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="tp-countries" src="/assets/data/article-charts.json" label="Return of long government bonds minus bills in sixteen countries, 1870 to 2020" code=code_countries mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what were the yearly returns on government bonds and on bills in the United States, Germany and the United Kingdom from 1960 to 2020?" %}

**Long government bonds returned more than bills in all sixteen, by about 1.4 points a year in the middle-ranking country.** The United States is near the bottom, with less than half a point. These countries shared the same wars and the same inflation, so they don't count as sixteen separate tests. Still, luck in one country can't explain a premium that all of them had.

The years that hurt American buyers hurt the others as well. Between 1960 and 1981 only Finland, Switzerland and Germany had a positive result, the last two known for their low inflation. From 1982 to 2020 all sixteen had one.

## The Starting Year Decides the Size

The first trap is to measure the premium from the 1980s. From 1982 to 2020, while yields kept falling, American bonds earned more than three times the premium since 1960. Much of the bond data that professionals use starts in the 1970s or later, and leaves out the years in which the premium wasn't paid.

The second is to mistake the slope of the curve for the premium. The two were about the same on average over 66 years, but on any given day the slope also holds a forecast of short rates. In December 1976 the curve was steep, and over the next ten years the bond still lost to bills. The [bond market of 1994](/articles/bond-market-crash-1994) is a faster example of the same thing.

The third is to call bills the safe choice for everybody. For a pension fund that has to pay a fixed amount in ten years, the 10-year bond is the safe one, and rolling bills leaves open what it will earn. An investor like that may be willing to hold long bonds for a lower premium, or for none.

## What This Means for a Return Assumption

I would start from the yield and leave changes in the price out. The history supports a premium of 1 to 1.5 points a year for 10-year Treasuries over bills, close to what the yield curve paid on average over the same years. The far larger premium after 1981 needed a yield that fell from above 15% to below 1%. From the 4.1% of December 2025 there isn't room for such a fall.

The risk belongs next to it. Bonds did worse than bills in almost half of the calendar years, and a plan that only works when bonds beat bills within ten years would have failed for nearly everyone who bought in the 1960s and 1970s.

The series to watch are the slope of the curve and inflation. A steep curve, with the 10-year yield more than 2 points above bills, was the best sign of a good year for bonds, and at the end of 2025 the gap was only half a point. Inflation is the one that would break the pattern. Bonds fell behind for a long time in two periods, from 1963 and from 2020, and inflation went up in both.

### Data and method

**Source:** the 10-year Treasury constant maturity yield and the 3-month Treasury bill rate of the Federal Reserve Board's H.15 release, via FRED, monthly averages to December 2025. The 10-year term premium of the Federal Reserve Bank of New York (model of Adrian, Crump and Moench, from June 1961) and of the Federal Reserve Board (model of Kim and Wright, from January 1990), month ends to December 2025. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly returns on government bonds and bills for sixteen countries, 1870 to 2020, used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the bond is a 10-year Treasury bought at par at the yield of the month, held for one month and sold at the next month's yield with 119 months left. The bill rate is converted from its discount basis to a bond-equivalent yield and compounds every month. The two models are fitted to the prices of Treasuries, and the Board's also uses surveys of forecasters.

**What I did to it:** returns per year are compounded. The split into yield and price uses logs, so that the parts add up, and its total can differ by up to 0.3 points from the compounded return. The comparison over ten years takes the yield at purchase as the return on the bond. The slope is the 10-year yield minus the bill rate, and the 12 months after it are compounded for both. For the countries I used only the years with a return for both, between 115 and 151 per country.

**Limits:** the bond return is an approximation of an index of real bonds, without costs or taxes. It leaves out the small gain from a bond that moves down a rising curve, which makes the premium slightly too low. Monthly averages make the swings smaller than month-end prices would.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly, including both [term premium estimates](/projects/financetoolkit/docs/fixedincome). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** John Campbell and Robert Shiller, [Yield Spreads and Interest Rate Movements: A Bird's Eye View](https://www.nber.org/papers/w3153){:target="_blank"} (Review of Economic Studies, 1991). John Cochrane and Monika Piazzesi, [Bond Risk Premia](https://www.aeaweb.org/articles?id=10.1257/0002828053828581){:target="_blank"} (American Economic Review, 2005), who predict the extra return on bonds from forward rates. Canlin Li, Andrew Meldrum and Marius Rodriguez, [Robustness of Long-Maturity Term Premium Estimates](https://www.federalreserve.gov/econres/notes/feds-notes/robustness-of-long-maturity-term-premium-estimates-20170403.html){:target="_blank"} (Federal Reserve Board, 2017), on why the two models differ.

{% include ft-charts-script.html %}
