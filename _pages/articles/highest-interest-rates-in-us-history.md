---
title: "The Highest US Interest Rates in History: 15.3% in 1981"
seo_title: "The Highest US Interest Rates in History: 15.3% in 1981"
date: 2028-06-06 15:00:00 +0200
last_modified_at: 2028-06-06
permalink: /articles/highest-interest-rates-in-us-history
excerpt: "In September 1981 the 10-year Treasury yield averaged 15.32%, the highest month in data from 1871 to 2024, and a 30-year mortgage cost 18.63%. By July 2020 the yield was 0.62%."
description: "The highest interest rates in US history came in 1981: the 10-year Treasury yield averaged 15.32% and mortgages cost 18.63%. By July 2020 the yield was 0.62%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Lenders to the US government asked more in 1981 than in any other year on record. Those who lent at that rate were paid well for it over the four decades in which it came down."
key_points:
  - "In September 1981 the 10-year Treasury yield averaged 15.32%. Between 1871 and 1965 it had never been above 5.58%, and it was above 10% in 72 of 1,848 months, all between October 1979 and October 1985."
  - "A 30-year mortgage cost 18.63% in the week of 9 October 1981, which is $1,559 a month on a loan of $100,000, against $783 at the 8.70% of the first week of 1977."
  - "The yield fell to 0.62% in July 2020. When it rose to 4.80% by October 2023 a 10-year Treasury lost 25.1%, against 15.1% at worst on the way to the high of 1981."
cover:
  image: /assets/images/articles/highest-interest-rates-in-us-history/cover.jpg
  alt: "A man drives a yellow road grader over bare earth in front of unfinished wooden houses with shingle roofs and scaffolding against one wall."
  credit: "New housing development in Orange County, California, May 1975, Charles O'Rear for the Environmental Protection Agency's Documerica project, U.S. National Archives, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:NEW_HOUSING_DEVELOPMENT_ARISES_NEAR_ONE_OF_THE_FEW_REMAINING_FARM_FIELDS_IN_FAST_GROWING_ORANGE_COUNTY._SOME_84..._-_NARA_-_557479.jpg"
  position: "50% 55%"
  creator: "Charles O'Rear"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In September 1981 the yield on a 10-year US Treasury averaged 15.32%. In the monthly data that Robert Shiller keeps from 1871, the yield on long government bonds had never been above 5.58% before 1966. In the week of 9 October 1981 the average rate on a new 30-year mortgage was 18.63%.

How did the US government come to pay more than 15% to borrow for ten years, and what did the people who lent at that rate get for it? Inflation was 11.0% in September 1981, and investors expected short-term rates to stay near 10% for a decade and asked about four points more for the risk of holding a long bond. Over the following ten years prices rose 3.9% a year, so the lender of 1981 was paid for an inflation that did not come. A yield says what lenders expect and fear at the moment they lend, and what they earn depends on whether it turns out that way. I follow it in the OECD's monthly yields, Freddie Mac's mortgage survey, Shiller's data from 1871 and the term premium estimates of the Federal Reserve Bank of New York, all to December 2024.

## The 10-Year Yield Averaged 15.32% in September 1981

In January 1977 the 10-year Treasury yield was 7.21% and a new 30-year mortgage cost 8.72%. Consumer prices were rising faster each year, and on 6 October 1979 the Federal Reserve under Paul Volcker announced that it would manage the volume of bank reserves and let the federal funds rate, the overnight rate between banks, move as far as that required. The yearly average of the 10-year yield went from 9.44% in 1979 to 11.46% in 1980 and 13.91% in 1981.

Both rates more than doubled in under five years:

{% capture code_peak %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1960-01-01", end_date="2024-12-31")

# the OECD's monthly 10-year government bond yield
ten_year = economics.get_long_term_interest_rate()["United States"].dropna().astype(float)
ten_year.index = ten_year.index.astype(str)

# Freddie Mac's weekly rate on new 30-year fixed-rate mortgages, averaged per month
weekly = economics.get_mortgage_rate_30_year()["United States"].dropna().astype(float)
weekly.index = weekly.index.astype(str)
mortgage = weekly.groupby(weekly.index.str[:7]).mean()

rates = pd.DataFrame({"10-year Treasury yield": ten_year, "30-year mortgage rate": mortgage}).loc["1960-01":"2024-12"]
rates["Gap"] = rates["30-year mortgage rate"] - rates["10-year Treasury yield"]

highest = rates.agg(["max", "idxmax"])
highest_week = weekly.agg(["max", "idxmax"])
weeks_at_18 = weekly[weekly >= 0.18].index
yearly = ten_year.groupby(ten_year.index.str[:4]).mean().loc["1977":"1982"]
gap_1971_1978 = rates["Gap"].loc["1971-04":"1978-12"].mean()

# the monthly payment on a 30-year loan of $100,000 at each weekly mortgage rate
fixedincome = FixedIncome(start_date="1971-01-01", end_date="2024-12-31")

payment = fixedincome.get_loan_payment(principal=100000)
payment.index = payment.index.astype(str)
payment = payment.loc[["1977-01-07", "1981-10-09"]]
```
{% endcapture %}
{% include ft-chart.html id="r81-peak" src="/assets/data/article-charts.json" label="Monthly average 10-year Treasury yield, January 1960 to December 2024, and monthly average rate on new 30-year fixed-rate mortgages in the United States from April 1971, with the gap between them" code=code_peak mcp="What was the long-term interest rate of the United States in each month from January 1977 to December 1982 according to the OECD, in which month was it highest, and what was the 30-year mortgage rate in each week of September to November 1981?" %}

**In September 1981 the 10-year yield averaged 15.32%, and in October the mortgage rate averaged 18.45%, with 18.63% in the week of 9 October.** The mortgage rate was at 18% or more for 10 weeks, from 11 September to 13 November 1981.

For a household the rate decides what a house costs per month. A 30-year loan of $100,000 at 18.63% comes to $1,559 a month, and of the first payment $1,552.50 is interest.

At the 8.70% of the first week of 1977 the same loan cost $783 a month. Someone who could afford a given payment could borrow half as much as five years earlier.

The mortgage rate also moved away from the Treasury yield. In October 1981 it was 3.3 percentage points above the 10-year yield, against 1.3 points on average between April 1971 and December 1978. A borrower may repay a mortgage early when rates fall, so the lender of 1981 could not count on receiving 18% for long, and wanted to be paid for that.

## Between 1871 and 1965 the Record Was 5.58%

How unusual was 15.32%? Shiller's series of the long-term government bond yield has 1,848 months between January 1871 and December 2024, which makes it possible to rank the level of September 1981 against all the others and to count the months at each level.

For 95 years the yield stayed between 1.95% and 5.58%, and then it left that range:

{% capture code_history %}
```python
# pip install financetoolkit
from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

# Robert Shiller's monthly long-term government bond yield
shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
long_rate = shiller["Long Interest Rate"].dropna().astype(float).loc["1871-01":"2024-12"]

before_1966 = long_rate.loc[:"1965-12"].agg(["min", "idxmin", "max", "idxmax", "mean"])

# how unusual the level of September 1981 was in the history up to then
to_the_peak = Econometrics(data=long_rate.loc[:"1981-09"].to_frame("Long rate"))

at_the_peak = to_the_peak.get_level_significance(level=0.10)

# the months at each level over the whole period, and those above 10%
whole_period = Econometrics(data=long_rate.to_frame("Long rate"))

levels = whole_period.get_level_significance(level=0.10, bins=[0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.14])

above_10 = long_rate[long_rate > 0.10].index
above_14 = long_rate[long_rate > 0.14].index
```
{% endcapture %}
{% include ft-chart.html id="r81-history" src="/assets/data/article-charts.json" label="Long-term US government bond yield, monthly, January 1871 to December 2024, and the number of months at each level of the yield" code=code_history mcp="Using Robert Shiller's US stock market data, what was the long interest rate in each month from 1871 to 2024, how unusual was its level in September 1981 against its own history, and in how many months was it above 10 percent?" %}

**The yield was above 10% in 72 of the 1,848 months, all of them between October 1979 and October 1985.** It was above 14% in eight months, between May 1981 and June 1982. In 1,448 months, which is 78% of them, it was between 2% and 6%.

Between 1871 and 1965 the yield averaged 3.57%. Its high was the 5.58% of January 1873 and its low the 1.95% of January 1941. It passed the high of 1873 in November 1967, was above 8% for the first time in August 1974 and above 10% for the first time in October 1979, the month of Volcker's announcement.

An investor who in 1965 took those 95 years as the range of what a government bond could yield would have been wrong by a factor of almost three. The history was long, but it held nothing like the inflation of the 1970s, so it said little about what yields could do once prices rose by more than 10% a year.

## Investors Expected Short Rates Near 10% for a Decade

A 10-year yield can be split into two parts. The first is the average short-term rate that investors expect over those ten years. The second is the term premium, the extra yield they ask for holding a long bond when rates may turn out differently. Neither can be observed, so the split comes from a model. I use that of Adrian, Crump and Moench, which the Federal Reserve Bank of New York estimates for every day from June 1961.

Most of the rise was a higher expected path for short rates, and the premium on top of it rose as well:

{% capture code_parts %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="1961-01-01", end_date="2024-12-31")

# the daily split of the 10-year yield by Adrian, Crump and Moench, averaged per month
premium = fixedincome.get_term_premium(maturity_years=[10])
premium.index = premium.index.astype(str)
premium.columns = [column[0] for column in premium.columns]
premium = premium.dropna().astype(float)
parts = premium.groupby(premium.index.str[:7]).mean().loc["1961-06":"2024-12"]

split_at_the_peak = parts.loc["1981-09"]
rise_from_1977 = parts.loc["1981-09"] - parts.loc["1977-01"]
premium_1960s = parts["Term Premium"].loc["1961-06":"1969-12"].mean()
premium_1979_1985 = parts["Term Premium"].loc["1979-01":"1985-12"].mean()

# inflation in September 1981 and over the ten years after it
economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
prices = shiller["Consumer Price Index"].dropna().astype(float)

inflation_1981 = prices.loc["1981-09"] / prices.loc["1980-09"] - 1
inflation_after = (prices.loc["1991-09"] / prices.loc["1981-09"]) ** (1 / 10) - 1
```
{% endcapture %}
{% include ft-chart.html id="r81-parts" src="/assets/data/article-charts.json" label="10-year US Treasury yield split into the expected short rate and the term premium by the model of Adrian, Crump and Moench, monthly averages, June 1961 to December 2024" code=code_parts mcp="What were the daily Adrian, Crump and Moench term premium, expected short rate and fitted yield of the 10-year US Treasury in January 1977 and in September 1981, and what was the average of each over those two months?" %}

**For September 1981 the model puts the expected short rate over the next ten years at 10.3% and the term premium at 4.1%.** Between January 1977 and September 1981 the fitted yield rose by 7.35 percentage points, of which about 5.4 points were expected short rates and 1.9 points the premium.
Inflation was 11.0% in the year to September 1981, so an expected short rate of 10.3% meant that investors saw the Federal Reserve keeping rates about that high for years. It went differently. Over the ten years to September 1991 consumer prices rose 3.9% a year, and a bond bought at 15.32% paid 11.4 points more than that.

The premium has a history behind it. In the 1960s it had averaged 0.4%, and between 1979 and 1985 it averaged 3.6%. A 10-year Treasury that was sold and replaced every month had lost 2.2% a year after inflation between January 1941 and September 1981, a stretch of 40 years. I read the 4.1% as what lenders asked after being wrong about inflation for that long. That is my reading; the model gives the size of the premium, not the reason for it.

## Bonds Returned 5.6% a Year After Inflation for 39 Years

From 15.32% the yield came down for four decades. It averaged 10.6% in the 1980s, 6.7% in the 1990s, 4.5% in the 2000s and 2.4% in the 2010s, and in July 2020 it averaged 0.62%.

The way down had interruptions. The yearly average fell in 25 of the 39 years from 1982 to 2020 and rose in the other 14, among them 1994, when [higher dollar rates made it harder for Mexico to keep its foreign investors](/articles/tequila-crisis-1994).

A falling yield pays the holder of a bond twice, through the coupon fixed at the old rate and through a higher price for the bond itself. To measure both I take a 10-year Treasury bought at the yield of the month, sold a month later and replaced by a new one, with the coupons reinvested, and divide the result by the consumer price index. Shiller's real total return of the S&P Composite, with dividends reinvested, is the comparison.

After inflation the bondholder of September 1981 was level with shares again 27 years later:

{% capture code_decline %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics
from financetoolkit.fixedincome.bonds import bond_model

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
long_rate = shiller["Long Interest Rate"].dropna().astype(float).loc["1871-01":"2024-12"]
prices = shiller["Consumer Price Index"].astype(float)


def month_return(yield_at_purchase, yield_a_month_later):
    # a 10-year bond bought at par, valued a month later at the new yield, with the coupon earned
    price = bond_model.get_bond_price(100, yield_at_purchase, 10 - 1 / 12, yield_a_month_later, 2)
    accrued = bond_model.get_accrued_interest(100, yield_at_purchase, 10 - 1 / 12, 2)
    return (price + accrued) / 100 - 1


# the bond is sold after a month and replaced by a new one at par
returns = [month_return(long_rate.iloc[i - 1], long_rate.iloc[i]) for i in range(1, len(long_rate))]
bonds = pd.Series(np.cumprod([1.0, *[1 + r for r in returns]]), index=long_rate.index)

after_inflation = pd.DataFrame(
    {
        "10-year Treasuries": bonds / prices.reindex(bonds.index),
        "Shares": shiller["Real Total Return Price"].astype(float).reindex(bonds.index),
    }
)
race = after_inflation.loc["1981-09":"2020-07"]
race = race / race.iloc[0] * 100

years = (len(race) - 1) / 12
per_year = (race.iloc[-1] / 100) ** (1 / years) - 1
first_ten_years = (bonds.loc["1991-09"] / bonds.loc["1981-09"]) ** (1 / 10) - 1
bonds_last_ahead = race.index[race["10-year Treasuries"] > race["Shares"]][-1]
before_1981 = (after_inflation.loc["1981-09"] / after_inflation.loc["1941-01"]) ** (12 / 488) - 1

# the average yield per decade and the years in which the yearly average fell
decades = {f"{start}s": long_rate.loc[f"{start}-01":f"{start + 9}-12"].mean() for start in range(1950, 2020, 10)}
yearly = long_rate.groupby(long_rate.index.str[:4]).mean()
years_lower = (yearly.diff().loc["1982":"2020"] < 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="r81-decline" src="/assets/data/article-charts.json" label="Return after inflation on 10-year US Treasuries and on shares with coupons and dividends reinvested, monthly, September 1981 to July 2020, September 1981 = 100, and the average 10-year yield per decade from the 1950s to the 2010s" code=code_decline mcp="Using Robert Shiller's US stock market data, what were the long interest rate, the consumer price index and the real total return price in September 1981 and in July 2020, and what was the average long interest rate per decade from the 1950s to the 2010s?" %}

**From September 1981 to July 2020 the bond position returned 5.6% a year after inflation, against 8.7% for shares.** Every $100 grew to $843 of purchasing power in bonds and to $2,561 in shares. Over the first ten years the bonds returned 15.1% a year before inflation, close to the yield at which they were bought.

What I did not expect is that the two ended up level. In March 2009, more than 27 years after the high in yields, the bonds stood at 646 and the shares at 586. Shares had been far ahead in between, almost three times the bonds in 2000, but over a quarter of a century government bonds did as well as shares with far smaller swings along the way.

That return could only be earned once. It needed a start at 15.32% and a fall of almost 15 points, and at 0.62% there was no such fall left.

## Then and Now: From 0.62% the Same Bond Lost 25.1%

After July 2020 the yield went the other way. Inflation rose in 2021, the Federal Reserve started raising its rate in March 2022, and in October 2023 the 10-year yield averaged 4.80%. That is a rise of 4.18 percentage points in 39 months. On the way to the high of 1981 the yield had risen more, by 6.41 points between June 1979 and September 1981.

The yield rose less than it had into 1981 and the loss was larger:

{% capture code_then_now %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics
from financetoolkit.fixedincome.bonds import bond_model

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
long_rate = shiller["Long Interest Rate"].dropna().astype(float).loc["1871-01":"2024-12"]


def month_return(yield_at_purchase, yield_a_month_later):
    # a 10-year bond bought at par, valued a month later at the new yield, with the coupon earned
    price = bond_model.get_bond_price(100, yield_at_purchase, 10 - 1 / 12, yield_a_month_later, 2)
    accrued = bond_model.get_accrued_interest(100, yield_at_purchase, 10 - 1 / 12, 2)
    return (price + accrued) / 100 - 1


returns = [month_return(long_rate.iloc[i - 1], long_rate.iloc[i]) for i in range(1, len(long_rate))]
bonds = pd.Series(np.cumprod([1.0, *[1 + r for r in returns]]), index=long_rate.index)

# the loss from the earlier high, into the high of 1981 and after the low of 2020
loss = bonds / bonds.cummax() - 1
from_1979 = loss.loc["1979-06":"1982-12"]
from_2020 = loss.loc["2020-07":"2024-12"]

rise_into_1981 = long_rate.loc["1981-09"] - long_rate.loc["1979-06"]
rise_from_2020 = long_rate.loc["2023-10"] - long_rate.loc["2020-07"]
largest_before_2020 = loss.loc[:"2020-06"].agg(["min", "idxmin"])
largest_from_2020 = from_2020.agg(["min", "idxmin"])

# what a rise of one percentage point costs a 10-year bond at each of the two yields
duration = {level: bond_model.get_modified_duration(100, level, 10, level, 2) for level in (0.1532, 0.0062)}
price_fall = {level: bond_model.get_bond_price(100, level, 10, level + 0.01, 2) - 100 for level in (0.1532, 0.0062)}
years_of_coupon = {level: -price_fall[level] / (level * 100) for level in price_fall}
```
{% endcapture %}
{% include ft-chart.html id="r81-then-now" src="/assets/data/article-charts.json" label="10-year US Treasury yield, monthly, January 2019 to December 2024, and the loss on a 10-year Treasury from its earlier high with coupons reinvested, by months from June 1979 and from July 2020" code=code_then_now mcp="Using Robert Shiller's US stock market data, what was the long interest rate in each month from January 2019 to December 2024, in which months was it lowest and highest, and how does that rise compare with the rise from June 1979 to September 1981?" %}

**Between July 2020 and October 2023 the yield rose 4.18 percentage points and a 10-year Treasury lost 25.1% with its coupons included, the largest loss of that position in the data from 1871.** The largest before it was 15.1%, in March 1980.

In September 1981, with the yield at its high, the position was 14.5% below its earlier high, and by May 1982 it had made the loss good with the yield at 13.62%. In December 2024 the position of 2020 was 18.9% below its high.

The difference comes from the level at which the rise started. A 10-year bond at 15.32% has a modified duration of 5.0 years, because so much of its value arrives early as coupons. At 0.62% the duration is 9.7 years. A rise of one percentage point takes 4.9% off the price of the first bond and 9.2% off the second.

The coupon then has to earn it back. At 15.32% that takes about four months of coupon, and at 0.62% almost 15 years. This is why I would not read the level of a yield on its own. Next to it I would put the two parts the model gives, the inflation over the past year, and the coupon as a measure of how much of a rise in yields the bond can absorb.

### Data and method

**Source:** the OECD's monthly long-term interest rate for the United States, January 1960 to December 2024. Freddie Mac's weekly [rate on 30-year fixed-rate mortgages](https://www.freddiemac.com/pmms){:target="_blank"}, April 1971 to December 2024. Robert Shiller's monthly [US stock market data](https://shillerdata.com/){:target="_blank"} for the long interest rate, the consumer price index and the real total return of the S&P Composite, January 1871 to December 2024. The daily [Treasury term premia](https://www.newyorkfed.org/research/data_indicators/term-premia-tabs){:target="_blank"} of the Federal Reserve Bank of New York, June 1961 to December 2024. The announcement of 6 October 1979 is described in the Federal Reserve's history essay listed under Further reading.

**How the series is built:** the OECD's rate is the monthly average of the daily yield on Treasury securities at a constant maturity of ten years. Shiller's long rate is the same yield from 1953 and joins the government bond yields of Sidney Homer's history of interest rates before that, which are bonds of other and often longer maturities. Freddie Mac surveys lenders each week on the rate they offer on a new 30-year fixed-rate home loan. The term premium is the fitted 10-year zero-coupon yield minus the average short rate the model expects over ten years.

**What I did to it:** I averaged the weekly mortgage rate and the daily term premium estimates per month. The loan payment is the level monthly payment of a 30-year loan of $100,000 at the weekly mortgage rate. Inflation is the change of Shiller's consumer price index on a year earlier. The bond return prices a 10-year Treasury with semi-annual coupons, bought at par at the yield of one month and sold at the yield of the next, and chains those monthly returns from January 1871. Real returns divide by the consumer price index, and both lines are rebased to September 1981.

**Limits:** all yields are monthly averages, so single days were higher than 15.32% and the bond return approximates what a holder earned. Before 1953 the long rate is not a 10-year bond, so the early losses and gains are rougher than the later ones. The term premium is a model estimate, and other models give other levels. The counts of months depend on where the series starts.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics), [Fixed Income docs](/projects/financetoolkit/docs/fixedincome)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Tobias Adrian, Richard K. Crump and Emanuel Moench, "[Pricing the Term Structure with Linear Regressions](https://www.newyorkfed.org/research/staff_reports/sr340.html){:target="_blank"}" (Federal Reserve Bank of New York Staff Report 340, August 2008, revised April 2013), the model behind the split into expected short rates and a term premium. Bill Medley, "[Volcker's Announcement of Anti-Inflation Measures](https://www.federalreservehistory.org/essays/anti-inflation-measures){:target="_blank"}" (Federal Reserve History, November 2013), on the press conference of 6 October 1979 and what followed.

{% include ft-charts-script.html %}
