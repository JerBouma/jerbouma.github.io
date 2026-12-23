---
title: "The Highest US Interest Rates in History: 15.3% in 1981"
seo_title: "The Highest US Interest Rates in History: 15.3% in 1981"
date: 2031-09-30 15:00:00 +0200
last_modified_at: 2029-11-20
permalink: /articles/highest-interest-rates-in-us-history
excerpt: "In 1981 the US government paid more to borrow than at any time on record. How it came to that, and what it meant for the people who lent to it."
description: "The highest interest rates in US history came in 1981: the 10-year Treasury yield averaged 15.32% and mortgages cost 18.63%. By July 2020 the yield was 0.62%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "By the end of the 1970s Americans had lived through a decade of rising prices. Then the Federal Reserve set out to stop it, whatever that did to interest rates."
cover:
  image: /assets/images/articles/highest-interest-rates-in-us-history/cover.jpg
  alt: "A man drives a yellow road grader over bare earth in front of unfinished wooden houses with shingle roofs and scaffolding against one wall."
  credit: "New housing development in Orange County, California, May 1975, Charles O'Rear for the Environmental Protection Agency's Documerica project, U.S. National Archives, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:NEW_HOUSING_DEVELOPMENT_ARISES_NEAR_ONE_OF_THE_FEW_REMAINING_FARM_FIELDS_IN_FAST_GROWING_ORANGE_COUNTY._SOME_84..._-_NARA_-_557479.jpg"
  position: "50% 55%"
  creator: "Charles O'Rear"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the autumn of 1981 an American family that wanted to buy a house was quoted more than 18% on a 30-year mortgage. The government itself paid more than 15% to borrow for ten years. How did the United States get there, and what did the people who lent at those rates get out of it?

## The Fed Let Rates Go Where They Had To

The inflation of the 1970s had several sources. The Federal Reserve had allowed the supply of money to grow too fast for years, and two oil shocks made it worse: the Arab oil embargo of 1973, which quadrupled the price of crude, and the Iranian revolution of 1979, which tripled it again.[^inflation] Each time prices jumped, people came to expect the next jump, and lenders asked for higher interest to make up for it.

Paul Volcker became chairman of the Fed in August 1979. On a Saturday evening in October, after an unscheduled meeting, he called a rare press conference and announced a change of method. From then on the Fed would manage the amount of reserves, the money banks hold at the Fed, instead of steering the federal funds rate from day to day. That is the overnight rate at which banks lend to each other.[^volcker] In plain terms, the Fed would let short-term rates rise as far as it took to bring inflation down. Long-term rates followed them up.

The 10-year Treasury yield and the 30-year mortgage rate from 1960:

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

**Within five years the cost of long-term borrowing had doubled, for the government and for home buyers alike.**

For a household the rate decides what a house costs each month. In early 1977 a 30-year loan of $100,000 cost under $800 a month. At the peak in October 1981 the same loan cost more than $1,550, so a family that could afford a given payment could borrow about half as much as five years before. Mortgage lenders also asked more on top of the Treasury yield than they used to. A borrower can repay early when rates fall, so a lender could not count on earning that high rate for long.

The economy paid for it. A recession started in the summer of 1981 and lasted well into the next year, and by late 1982 almost one in nine Americans who wanted a job was without one.[^recession] Farmers protested at the Fed's headquarters in Washington, and car dealers sent coffins containing the keys of cars they could not sell.[^volcker]

## Nothing in a Century of Data Came Close

How unusual was a yield of 15%? Robert Shiller's monthly series of the long-term government bond yield starts in 1871, which makes it possible to put the early 1980s next to more than a century of earlier history.

The yield over the whole period, and the number of months it spent at each level:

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

**The years from late 1979 to 1985 are the only ones in the data in which the yield was above 10%.**

For almost a century, until the mid-1960s, the yield moved in a narrow band and never rose above 6%. It broke out of that band in the late 1960s, as inflation began to pick up, and it rose above 10% in the month of Volcker's announcement. It came back below 10% in 1985, and in the data up to 2025 it never returned there.

Someone in 1965 who took those hundred years as a guide to what a government bond could yield would have been wrong by a factor of almost three. The history was long, but it held nothing like the inflation of the 1970s, so it said little about what yields could do once prices rose by more than 10% a year.

## Lenders Expected the Squeeze to Last

A 10-year yield is made of two parts. The first is the average short-term rate that investors expect over those ten years. The second, the term premium, is the extra they ask for tying their money up for so long when rates may turn out differently. Neither part can be observed, so the split comes from a model. I use the model of Tobias Adrian, Richard Crump and Emanuel Moench, which the Federal Reserve Bank of New York estimates for every day from 1961.

Most of the rise came from investors expecting higher short-term rates, and the premium on top grew as well:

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

**At the peak, investors expected short-term rates to average around 10% for a whole decade, and asked about four percentage points on top of that.**

Inflation was 11% in the year to September 1981, so expecting the Fed to keep rates that high for years was not strange. Lenders also had a history to go on. Anyone who had held government bonds since the early 1940s had lost money after inflation over those four decades. I read the extra four points as what lenders asked after being wrong about inflation for that long. That is my reading; the model gives the size of the premium, not the reason for it.

In the summer of 1982 the data showed that the recession had bottomed out, and the Fed eased its grip.[^recession] Inflation came down much faster than lenders had feared, and over the ten years after 1981 consumer prices rose by about 4% a year.

## Four Decades of Falling Yields Paid Bondholders Well

From that peak the yield came down for almost four decades, with interruptions such as 1994, when [higher dollar rates made it harder for Mexico to keep its foreign investors](/articles/tequila-crisis-1994). A falling yield pays a bondholder in two ways, through the coupon fixed at the old, high rate and through a higher price for the bond itself.

To measure both, I buy a 10-year Treasury at the month's yield, sell it a month later and replace it with a new one, reinvesting the coupons. Dividing by consumer prices gives the return after inflation. Shares, with dividends reinvested, are the comparison:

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

**From the peak of 1981 to the low of 2020 government bonds returned almost 6% a year after inflation, against almost 9% for shares.**

Over long periods shares usually earn more than bonds, because their owners carry more risk, and they did so here as well. The bonds did come close, though. Shares were far ahead around 2000, but in early 2009, after the financial crisis had pulled share prices down, the bondholder of 1981 had caught up with them and was briefly ahead, with far smaller swings along the way.

That return could only be earned once. It needed a start above 15% and a fall of almost 15 points, and in the summer of 2020, during the first months of the pandemic, the yield was below 1%. No such fall was left.

## Then and Now: From Below 1% the Same Bond Lost a Quarter

After 2020 the yield went the other way. Prices began to rise quickly again in 2021, and in March 2022 the Fed began to raise its rate.[^fomc2022] By the autumn of 2023 the 10-year yield was close to 5%.

The yield since 2019, and the loss on the same 10-year bond after each low:

{% capture code_then_now %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics
from financetoolkit.fixedincome.bonds import bond_model

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
long_rate = shiller["Long Interest Rate"].dropna().astype(float).loc["1871-01":"2025-12"]

# the yield since 2019, to December 2024 (first tab) and to December 2025 (second tab)
to_2024 = long_rate.loc["2019-01":"2024-12"]
to_2025 = long_rate.loc["2019-01":"2025-12"]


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
loss_december_2025 = loss.loc["2025-12"]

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
{% include ft-chart.html id="r81-then-now" src="/assets/data/article-charts.json" label="10-year US Treasury yield, monthly, January 2019 to December 2024 and to December 2025, and the loss on a 10-year Treasury from its earlier high with coupons reinvested, by months from June 1979 and from July 2020" code=code_then_now mcp="Using Robert Shiller's US stock market data, what was the long interest rate in each month from January 2019 to December 2025, in which months was it lowest and highest, and how does that rise compare with the rise from June 1979 to September 1981?" %}

**The rise after 2020 was smaller than the one into 1981, yet it cost the bondholder far more: the largest loss on that bond in the data since 1871.**

The difference comes from where the rise started. A bond with a large coupon pays a big part of its value back early, so a rise in rates hurts its price less, and the coupon soon makes up the damage. At a yield of 15% about four months of coupon made up for the price fall from a rise of one percentage point. Below 1% it took almost 15 years. The bondholder who started in 1979 was back at the earlier high by the spring of 1982.

The one who started in the summer of 2020 had a much longer road back. In December 2025, more than five years later, that investment was still about 14% below its high, with the yield at 4.1%.

This is why I would not read the level of a yield on its own. Next to it I would look at the two parts the model gives, at inflation over the past year, and at the coupon, which shows how much of a rise in rates the bond can absorb.

[^inflation]: [Federal Reserve History, The Great Inflation](https://www.federalreservehistory.org/essays/great-inflation){:target="_blank"}
[^volcker]: [Federal Reserve History, Volcker's Announcement of Anti-Inflation Measures](https://www.federalreservehistory.org/essays/anti-inflation-measures){:target="_blank"}
[^recession]: [Federal Reserve History, The Recession of 1981-82](https://www.federalreservehistory.org/essays/recession-of-1981-82){:target="_blank"}
[^fomc2022]: [Federal Reserve, statement of 16 March 2022](https://www.federalreserve.gov/newsevents/pressreleases/monetary20220316a.htm){:target="_blank"}

### Data and method

**Source:** the OECD's monthly long-term interest rate for the United States, January 1960 to December 2024. Freddie Mac's weekly [rate on 30-year fixed-rate mortgages](https://www.freddiemac.com/pmms){:target="_blank"}, April 1971 to December 2024. Robert Shiller's monthly [US stock market data](https://shillerdata.com/){:target="_blank"} for the long interest rate, the consumer price index and the real total return of the S&P Composite, January 1871 to December 2024, and the long interest rate up to December 2025 for the second tab of the last chart. The daily [Treasury term premia](https://www.newyorkfed.org/research/data_indicators/term-premia-tabs){:target="_blank"} of the Federal Reserve Bank of New York, June 1961 to December 2024. The announcement of 6 October 1979 is described in the Federal Reserve's history essay listed under Further reading.

**How the series is built:** the OECD's rate is the monthly average of the daily yield on Treasury securities at a constant maturity of ten years. Shiller's long rate is the same yield from 1953 and joins the government bond yields of Sidney Homer's history of interest rates before that, which are bonds of other and often longer maturities. Freddie Mac surveys lenders each week on the rate they offer on a new 30-year fixed-rate home loan. The term premium is the fitted 10-year zero-coupon yield minus the average short rate the model expects over ten years.

**What I did to it:** I averaged the weekly mortgage rate and the daily term premium estimates per month. The loan payment is the level monthly payment of a 30-year loan of $100,000 at the weekly mortgage rate. Inflation is the change of Shiller's consumer price index on a year earlier. The bond return prices a 10-year Treasury with semi-annual coupons, bought at par at the yield of one month and sold at the yield of the next, and chains those monthly returns from January 1871. Real returns divide by the consumer price index, and both lines are rebased to September 1981.

**Limits:** all yields are monthly averages, so single days were higher than 15.32% and the bond return approximates what a holder earned. Before 1953 the long rate is not a 10-year bond, so the early losses and gains are rougher than the later ones. The term premium is a model estimate, and other models give other levels. The counts of months depend on where the series starts.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics), [Fixed Income docs](/projects/financetoolkit/docs/fixedincome)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Tobias Adrian, Richard K. Crump and Emanuel Moench, "[Pricing the Term Structure with Linear Regressions](https://www.newyorkfed.org/research/staff_reports/sr340.html){:target="_blank"}" (Federal Reserve Bank of New York Staff Report 340, August 2008, revised April 2013), the model behind the split into expected short rates and a term premium. Bill Medley, "[Volcker's Announcement of Anti-Inflation Measures](https://www.federalreservehistory.org/essays/anti-inflation-measures){:target="_blank"}" (Federal Reserve History, November 2013), on the press conference of 6 October 1979 and what followed.

{% include ft-charts-script.html %}
