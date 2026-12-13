---
title: "The Bond Term Premium Since 1960: 1.3 Points a Year"
seo_title: "Bond Term Premium History: Treasuries vs Bills Since 1960"
date: 2027-09-02 15:00:00 +0200
last_modified_at: 2027-09-02
permalink: /articles/bond-term-premium-history
excerpt: "From 1960 to 2025 10-year US Treasuries returned 5.9% a year and Treasury bills 4.6%. That is the reward that theory promises for lending long, although an investor who started in January 1963 waited almost 29 years for it."
description: "Bond term premium history from 1960 to 2025: 10-year Treasuries earned 1.3 points a year more than bills, but buyers of 1963 waited almost 29 years for it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Lending for ten years should pay more than lending for three months, because more can go wrong. In the United States it did, but investors who started in the 1960s waited decades for the reward."
key_points:
  - "From 1960 to 2025 10-year US Treasuries returned 5.9% a year against 4.6% for Treasury bills, and their yield was 4.7% at the start and 4.1% at the end."
  - "From January 1963 bonds needed almost 29 years to get ahead of bills again. Until September 1981 they earned 2.6 points a year less, and from then until July 2020 4.6 points more."
  - "Long government bonds beat bills in all sixteen countries with data from 1870 to 2020, by 1.4 points a year in the middle one, but in only three of them between 1960 and 1981."
cover:
  image: /assets/images/articles/bond-term-premium-history/cover.jpg
  alt: "Painting of travellers in a dark railway waiting room: two women in black on a bench, a man asleep at a table, a policeman, and a small dog standing on a bench beside a basket."
  credit: "Third-Class Waiting-Room II, Carl d'Unker, 1865, Nationalmuseum, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Third-Class_Waiting-Room_II_(Carl_d%27Unker)_-_Nationalmuseum_-_18028.tif"
  position: "50% 60%"
  creator: "Carl d'Unker"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between January 1960 and December 2025 10-year US Treasuries returned 5.9% a year. Treasury bills, which are repaid after three months and then bought again, returned 4.6%.

Do long bonds pay more than rolling over short ones? Finance theory says that they should, because a bond of ten years can lose a lot of its value along the way and a bill can't. The data agrees, with 1.3 points a year over 66 years and a positive result in all sixteen countries that I can check. This reward is called the term premium, and it is part of every mortgage rate, every discount rate and every choice between cash and bonds.

The theory doesn't say when the reward arrives. An investor who went from bills to bonds in January 1963 was only ahead in December 1991. I use the monthly 10-year Treasury yield and 3-month bill rate of the Federal Reserve from December 1959 to December 2025, two estimates of the premium by its economists, and the Jordà-Schularick-Taylor Macrohistory Database, which ends in 2020.

## Long Bonds Earned 1.3 Points a Year More

John Hicks gave the reason in [Value and Capital](https://archive.org/details/in.ernet.dli.2015.224787){:target="_blank"} in 1939. "If no extra return is offered for long lending, most people (and institutions) would prefer to lend short", he wrote, while many borrowers want their money for long. So borrowers have to offer better terms to bring lenders over. One dollar in each from December 1959, and in the second tab the value of the bonds divided by that of the bills:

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

**One dollar became $44 in 10-year bonds and $19 in bills.** The yield was 4.7% when this period started and 4.1% when it ended, so the result doesn't depend on a large change in interest rates between the two dates. That makes these 66 years a rather fair test.

The second tab shows how uneven it was. By September 1981 the bonds had fallen 48% behind the bills, counted from January 1963. Nobody lost half of their dollars in that time, and over the whole wait until December 1991 both returned a bit more than 7% a year. The extra risk of the bonds just wasn't paid for during those years. From the high of July 2020 to the end of 2025 they fell behind by 27% again.

## The Price of the Bond Decided Each Era

The return on a bond has two parts. There is the yield at which you buy it, which is usually above the bill rate, and there is the change in its price when yields move. The extra return over bills, split into these two:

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

**Over the whole period the change in price adds up to about zero, and the yield above the bill rate gives the full 1.3 points.** In the shorter eras it is the other way around. Between 1960 and September 1981 the yield rose to 15.3%, and falling prices took away 3.1 points a year, far more than the 0.7 that the bonds paid extra. When the yield then went down to 0.6% in July 2020, prices added 2.6 points a year on top of the income.

I picked September 1981 and July 2020 because they are the highest and the lowest month, which nobody knew at the time. The split is still useful for a return assumption. The income part can be read from the yield curve on the day you buy. The price part is a bet on where yields go, and over 66 years that bet paid nothing.

## Most Buyers Before 1979 Were Better Off in Bills

An investor who keeps a bond until it is repaid doesn't have to care about its price in between. The comparison is then between the yield on the day of purchase and what bills paid over the next ten years:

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

**In 68% of the months the bond was the better choice, by 1.6 points a year on average over all of them.** But those months aren't spread evenly. Of the 237 months from December 1959 to August 1979, a purchase paid off in only 26. After that it paid off in every month until the end of 2015 except one.

Two purchases show the mechanism. In December 1976 the bond yielded 6.9%, well above the 4.5% on bills. Inflation then went up, the Federal Reserve raised its rate, and bills returned 9.4% a year over the next decade. In June 1984 the bond yielded 13.6%, as lenders had learned from those years and asked for protection. Inflation stayed low and bills returned 6.2%.

I don't think that buyers in the 1960s and 1970s accepted a negative premium on purpose. Inflation surprised them, and in the 1980s it surprised buyers in the other direction. The returns alone can't show what people expected, so this is my reading. Inflation also has a large say in [whether bonds protect a portfolio of shares](/articles/stock-bond-correlation).

## A Steep Yield Curve Went With Higher Returns

Could an investor see a good decade coming? If the difference between long and short rates were only a forecast of higher short rates, it would say nothing about the extra return on bonds. John Campbell and Robert Shiller [tested this in a paper from 1991](https://www.nber.org/papers/w3153){:target="_blank"} and found the opposite of what that forecast needs: when the difference was large, long yields tended to fall afterwards. The return of bonds over bills in the 12 months after a flat and a steep curve:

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

**After months in which the 10-year yield was more than 2 points above the bill rate, bonds earned 5.6 points more than bills over the next year.** After months with an inverted curve they earned 2.6 points less. The link between the two is too strong to be only chance, and it held up after the paper came out: from 1992 the steepest group still earned 5.4 points extra.

The other groups are less convincing. Since 1992 an inverted curve was followed by a small gain, and a slope of 1 to 2 points by a small loss. The slope explains 12% of the differences between one year and the next, which leaves most of them open. The good years after a steep curve also fall largely in the four decades in which yields went down, and one such period is a small sample however many months it has.

## Two Models Disagree by 0.6 Points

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

**The New York Fed's estimate went from 5.2% in May 1984 to -1.4% in July 2020, and was 0.7% in December 2025.** A negative premium means that investors accepted less than they expected from bills, for example because bonds had been gaining value whenever shares fell. The Board's estimate was 0.6% in that last month. On average the two are 0.6 points apart, and in October 2008 one said 3.4% and the other 1.2%. Economists at the Board traced most of the difference to [the surveys of forecasters that only their model uses](https://www.federalreserve.gov/econres/notes/feds-notes/robustness-of-long-maturity-term-premium-estimates-20170403.html){:target="_blank"}.

The second tab has the estimate next to what buyers later earned. The averages are close, with 1.8% against 1.6% a year for purchases from 1961 to 2015. For a single date the estimate was of less help. In December 1976 it was 2.2%, and the bond went on to earn 2.5 points a year less than bills.

## All Sixteen Countries Had a Premium by 2020

The United States is one country, and 66 years of it aren't quite enough to exclude that the 1.3 points are a matter of luck. The longest comparison I have is yearly and covers sixteen countries from 1870:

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

**Long government bonds returned more than bills in all sixteen, by 1.4 points a year in the middle one.** The United States is near the bottom with 0.45 points, and Finland is at the top with 2.3. These countries shared the same wars and the same inflation, so they don't count as sixteen separate tests. Still, luck in one country can't explain a premium that all of them had.

The second tab has 1960 to 1981. Only Finland, Switzerland and Germany had a positive result in those years, and two of the three are known for their low inflation. In the third tab, from 1982 to 2020, all sixteen are positive, with 4.0 points in the middle.

## The Starting Year Decides the Size

A premium measured from the 1980s is the first trap. From January 1982 to December 2020 the American bonds earned 4.2 points a year more than bills, more than three times the 1.3 of the whole period. From 1960 to 1990 it was 0.1. Much of the bond data that professionals use starts in the 1970s or later, and leaves out the years in which the premium wasn't paid.

The second is to take the slope of the curve for the premium. They were the same on average over 66 years, but on any given day the slope also holds a forecast of short rates. In December 1976 it was 2.4 points, and over the next ten years that turned into a loss of 2.5 points a year. The [bond market of 1994](/articles/bond-market-crash-1994) is a faster example of the same thing.

The third is to call bills the safe choice for everybody. They are for money that you need next quarter. For a pension fund that has to pay a fixed amount in ten years, the bond of ten years is the safe one, and rolling bills leaves open what the fund will earn. An investor like that may hold long bonds for a lower premium, or for none.

## What This Means for a Return Assumption

I would start from the yield and leave the price out. The history supports a premium of 1 to 1.5 points a year for 10-year Treasuries over bills, and that is close to what the yield curve paid on average over the same years. The 4 points of the years after 1981 needed a yield that fell from 15.3% to 0.6%, and that can't be an assumption for a period that starts at 4.1%.

The size of the risk belongs next to it. The extra return has a volatility of 6.6% a year, five times the premium, and it was negative in 32 of the 66 calendar years. A plan that only works when bonds beat bills within ten years would have failed for nearly everyone who bought in the 1960s and 1970s.

The series to watch are the slope of the curve and inflation. A slope of more than 2 points was the best sign of a good year for bonds, and it was 0.5 points at the end of 2025. Inflation is the one that would break the pattern. Bonds fell behind for long in two periods, from 1963 and from 2020, and inflation went up in both.

### Data and method

**Source:** the 10-year Treasury constant maturity yield and the 3-month Treasury bill rate of the Federal Reserve Board's H.15 release, via FRED, monthly averages to December 2025. The 10-year term premium of the Federal Reserve Bank of New York (model of Adrian, Crump and Moench, from June 1961) and of the Federal Reserve Board (model of Kim and Wright, from January 1990), month ends to December 2025. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly returns on government bonds and bills for sixteen countries, 1870 to 2020, used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the bond is a 10-year Treasury bought at par at the yield of the month, held for one month and sold at the next month's yield with 119 months left. The bill rate is converted from its discount basis to a bond-equivalent yield and compounds every month. The two models are fitted to the prices of Treasuries, and the Board's also uses surveys of forecasters.

**What I did to it:** returns per year are compounded. The split into yield and price uses logs, so that the parts add up, and its total can differ by a tenth from the compounded return. The comparison over ten years takes the yield at purchase as the return on the bond. The slope is the 10-year yield minus the bill rate, and the 12 months after it are compounded for both. For the countries I used only the years with a return for both, between 115 and 151 per country.

**Limits:** the bond return is an approximation of an index of real bonds, without costs or taxes. It leaves out the small gain from a bond that moves down a rising curve, which makes the premium slightly too low. Monthly averages make the swings smaller than month-end prices would. The average monthly difference since 1960 is 1.8 standard errors above zero, just under the 2 that is usually asked for. For the slope of the curve I allowed for overlapping periods, and the t-value is 4.2 for the whole period and 2.4 from 1992.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly, including both [term premium estimates](/projects/financetoolkit/docs/fixedincome). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** John Campbell and Robert Shiller, [Yield Spreads and Interest Rate Movements: A Bird's Eye View](https://www.nber.org/papers/w3153){:target="_blank"} (Review of Economic Studies, 1991). John Cochrane and Monika Piazzesi, [Bond Risk Premia](https://www.aeaweb.org/articles?id=10.1257/0002828053828581){:target="_blank"} (American Economic Review, 2005), who predict the extra return on bonds from forward rates. Canlin Li, Andrew Meldrum and Marius Rodriguez, [Robustness of Long-Maturity Term Premium Estimates](https://www.federalreserve.gov/econres/notes/feds-notes/robustness-of-long-maturity-term-premium-estimates-20170403.html){:target="_blank"} (Federal Reserve Board, 2017), on why the two models differ.

{% include ft-charts-script.html %}
