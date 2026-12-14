---
title: "Dollar-Cost Averaging or a Lump Sum? 1871 to 2025"
seo_title: "Dollar-Cost Averaging vs Lump Sum: 1871 to 2025"
date: 2027-06-24 15:00:00 +0200
last_modified_at: 2027-06-24
permalink: /articles/dollar-cost-averaging-vs-lump-sum
excerpt: "From 1871 to 2025, a lump sum in US shares beat twelve monthly instalments in 64.9% of starting months. It led by 7.9% on average when ahead and trailed by 7.0% when behind."
description: "Dollar-cost averaging vs a lump sum, tested on US shares from 1871 to 2025: the lump sum won 64.9% of the time, and a fixed mix carried less risk."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Spreading a purchase over a year feels safer than investing it all in one day. Most of that safety comes from holding less in shares, and there is a simpler way to do that."
key_points:
  - "A lump sum in US shares was worth more than twelve monthly instalments after a year in 64.9% of 1,848 starting months between 1871 and 2024. It led by 7.9% on average in those months and trailed by 7.0% in the others."
  - "A fixed mix with 54% in shares from the first month earned about the same as averaging (7.4% against 7.5% a year) with a smaller standard deviation (10.1% against 11.0%) and a smaller worst loss (39.4% against 44.9%)."
  - "Averaging did protect in the long bear markets: from August 1931 the lump sum ended the year 43.0% behind, and when the lump sum lost money over the year, averaging did better in 86.8% of cases."
cover:
  image: /assets/images/articles/dollar-cost-averaging-vs-lump-sum/cover.jpg
  alt: "Pastel of a farmer in a blue jacket and hat walking over a ploughed field and scattering seed by the handful, with a horse-drawn harrow on the horizon behind him."
  credit: "The Sower, Jean-François Millet, about 1865, public domain (Walters Art Museum, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Jean-Fran%C3%A7ois_Millet_-_The_Sower_-_Walters_37905.jpg"
  position: "50% 25%"
  creator: "Jean-François Millet"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Someone who put a lump sum into US shares in August 1931 had 40% less a year later. Spread over twelve monthly instalments, the same money was up 5%.

Is it better to spread a purchase, which is called dollar-cost averaging, or to invest everything at once? From 1871 to 2025 the lump sum was worth more after a year in 64.9% of starting months. That is what finance theory predicts: shares carry more risk than cash and earn more for it, so money that waits in cash misses part of that return. Spreading does lower the risk, because less of the money is in shares during the year.

The question comes up whenever a large amount of cash arrives at once, from an inheritance to the transition of a pension portfolio. The test covers only that case, one sum that is going into shares anyway. It says nothing against saving every month out of a salary, or against spreading money over different assets. I use Robert Shiller's monthly US stock market data from January 1871 to December 2025, with bill rates from the Jordà-Schularick-Taylor Macrohistory Database and Kenneth French, and the yearly returns of 16 markets from 1870 to 2020.

## The Lump Sum Won Two Times out of Three

The case for averaging was put in one sentence by Burton Malkiel in A Random Walk Down Wall Street, quoted by George Constantinides in [A Note on the Suboptimality of Dollar-Cost Averaging as an Investment Policy](https://doi.org/10.2307/2330513){:target="_blank"} (Journal of Financial and Quantitative Analysis, 1979): equal periodic purchases reduce the risk "by insuring that the entire portfolio of stocks will not be purchased at temporarily inflated prices". Constantinides argued that the policy is suboptimal all the same. The test here gives both investors the same amount of cash on the same day. One buys shares with all of it, the other buys in twelve equal monthly instalments and earns the bill rate on the rest. How much more or less the lump sum was worth after a year, for every starting month:

{% capture code_gap %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# monthly return of US shares with dividends
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)
stocks = (shiller["Price"] + shiller["Dividend"] / 12) / shiller["Price"].shift(1) - 1

# bill rate: the Macrohistory Database (non-commercial licence) until June 1926, then Kenneth French
yearly = economics.get_long_run_asset_returns(asset_class="bills", accept_licence=True).astype(float)["United States"]
yearly.index = [str(year)[:4] for year in yearly.index]
french = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"]).loc[:"2025-12-31"].astype(float)
monthly = (1 + french["RF"]).groupby(french.index.astype(str).str[:7]).prod() - 1
bills = pd.Series({m: (1 + yearly[m[:4]]) ** (1 / 12) - 1 if m < "1926-07" else monthly[m] for m in shiller.index})

share = np.cumprod(np.r_[1, 1 + stocks.to_numpy()[1:]])
cash = np.cumprod(np.r_[1, 1 + bills.to_numpy()[1:]])


def plans(n):
    """End value of $1 at once and of $1 in n monthly instalments, from every month."""
    i = np.arange(len(share) - n)
    lump = share[i + n] / share[i]
    averaged = sum(cash[i + k] / cash[i] * share[i + n] / share[i + k] for k in range(n)) / n
    return pd.DataFrame({"lump": lump, "averaged": averaged}, index=shiller.index[: len(i)])


year = plans(12)
gap = year["lump"] / year["averaged"] - 1
lump_sum_ahead = (gap > 0).mean()
when_ahead, when_behind = gap[gap > 0].mean(), gap[gap < 0].mean()
```
{% endcapture %}
{% include ft-chart.html id="dca-gap" src="/assets/data/article-charts.json" label="Difference in value after a year between a lump sum in US shares and twelve monthly instalments, by starting month, 1871 to 2024" code=code_gap mcp="Using Robert Shiller's US stock market data, what were the price and the dividend of the S&P Composite index in each month from August 1931 to August 1932?" %}

**The lump sum was worth more in 64.9% of the 1,848 starting months, by 7.9% on average when it was ahead, and it was 7.0% behind on average when it wasn't.** The median difference was 2.9% in favour of the lump sum. Vanguard found about the same for global shares from 1976 to 2022 in [Cost averaging: Invest now or temporarily hold your cash?](https://corporate.vanguard.com/content/dam/corp/research/pdf/cost_averaging_invest_now_or_temporarily_hold_your_cash.pdf){:target="_blank"} (2023), where the lump sum beat three monthly instalments 68% of the time.

The largest differences on both sides sit close together. Averaging gained most for a start in August 1931, when the lump sum ended 43.0% behind. The lump sum gained most from March 1933, 19 months later, when it ended 53.3% ahead. An investor who was right to wait in 1931 would have paid for the same habit in 1933.

## A Longer Plan Costs More

If the reason is that shares earned more than bills, then every extra month in cash should cost money. That can be checked by changing the number of instalments, from two months to three years:

{% capture code_length %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# monthly return of US shares with dividends
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)
stocks = (shiller["Price"] + shiller["Dividend"] / 12) / shiller["Price"].shift(1) - 1

# bill rate: the Macrohistory Database (non-commercial licence) until June 1926, then Kenneth French
yearly = economics.get_long_run_asset_returns(asset_class="bills", accept_licence=True).astype(float)["United States"]
yearly.index = [str(year)[:4] for year in yearly.index]
french = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"]).loc[:"2025-12-31"].astype(float)
monthly = (1 + french["RF"]).groupby(french.index.astype(str).str[:7]).prod() - 1
bills = pd.Series({m: (1 + yearly[m[:4]]) ** (1 / 12) - 1 if m < "1926-07" else monthly[m] for m in shiller.index})

share = np.cumprod(np.r_[1, 1 + stocks.to_numpy()[1:]])
cash = np.cumprod(np.r_[1, 1 + bills.to_numpy()[1:]])


def plans(n):
    """End value of $1 at once and of $1 in n monthly instalments, from every month."""
    i = np.arange(len(share) - n)
    lump = share[i + n] / share[i]
    averaged = sum(cash[i + k] / cash[i] * share[i + n] / share[i + k] for k in range(n)) / n
    return pd.DataFrame({"lump": lump, "averaged": averaged}, index=shiller.index[: len(i)])


lengths = {}
for n in (2, 3, 6, 9, 12, 18, 24, 30, 36):
    result = plans(n)
    gap = result["lump"] / result["averaged"] - 1
    lengths[n] = {"Lump sum ahead": (gap > 0).mean(), "When ahead": gap[gap > 0].mean(), "When behind": gap[gap < 0].mean()}
lengths = pd.DataFrame(lengths).T
```
{% endcapture %}
{% include ft-chart.html id="dca-length" src="/assets/data/article-charts.json" label="Share of starting months in which a lump sum beat averaging, and the average difference, for plans of 2 to 36 monthly instalments, 1871 to 2025" code=code_length mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what were the yearly returns on equity and on bills in the United States from 1990 to 2020?" %}

**The lump sum won 58.7% of the time against two instalments and 67.6% against 36.** The size of the difference grew faster than the odds. Against two instalments the lump sum led by 1.4% when it was ahead. Against 36 it led by 18.1%, and it fell 11.0% short when it was behind.

The average return explains nearly all of it. Over the year, US shares returned 7.4 percentage points more than bills. A plan of twelve instalments has on average 54.2% of the money in shares, because the first instalment is invested for twelve months and the last for one. The other 45.8% misses the premium, and 45.8% of 7.4 is 3.4 points, against a measured gap in average return of 3.5. The price of averaging is therefore the [equity risk premium](/articles/equity-risk-premium-history) on the part that waits, and any view on that premium gives the expected cost of the plan directly.

## A Fixed Mix Did the Same With Less Risk

Averaging did lower the risk. The lump sum ended the year with a loss in 27.4% of starting months and averaging in 22.6%, and in the months where the lump sum lost money, averaging did better 86.8% of the time. But it lowered the risk by holding less in shares, so the fair comparison is an investor who holds less in shares from day one. That investor puts 54% in shares and 46% in bills and keeps it there for the year:

{% capture code_risk %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# monthly return of US shares with dividends
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)
stocks = (shiller["Price"] + shiller["Dividend"] / 12) / shiller["Price"].shift(1) - 1

# bill rate: the Macrohistory Database (non-commercial licence) until June 1926, then Kenneth French
yearly = economics.get_long_run_asset_returns(asset_class="bills", accept_licence=True).astype(float)["United States"]
yearly.index = [str(year)[:4] for year in yearly.index]
french = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"]).loc[:"2025-12-31"].astype(float)
monthly = (1 + french["RF"]).groupby(french.index.astype(str).str[:7]).prod() - 1
bills = pd.Series({m: (1 + yearly[m[:4]]) ** (1 / 12) - 1 if m < "1926-07" else monthly[m] for m in shiller.index})

share = np.cumprod(np.r_[1, 1 + stocks.to_numpy()[1:]])
cash = np.cumprod(np.r_[1, 1 + bills.to_numpy()[1:]])


def plans(n):
    """End value of $1 at once and of $1 in n monthly instalments, from every month."""
    i = np.arange(len(share) - n)
    lump = share[i + n] / share[i]
    averaged = sum(cash[i + k] / cash[i] * share[i + n] / share[i + k] for k in range(n)) / n
    return pd.DataFrame({"lump": lump, "averaged": averaged}, index=shiller.index[: len(i)])


year = plans(12)

# a fixed mix with the same average amount in shares, brought back to its weights every month
weight = 13 / 24
mixed = weight * stocks.to_numpy() + (1 - weight) * bills.to_numpy()
year["mix"] = [np.prod(1 + mixed[i + 1 : i + 13]) for i in range(len(year))]

returns = year - 1
risk = pd.DataFrame({
    "Average return": returns.mean(), "Standard deviation": returns.std(),
    "Worst 5% starts below": returns.quantile(0.05), "Worst start": returns.min(),
})

# return above bills per unit of risk, and how often the fixed mix ended ahead of averaging
excess = year.sub(cash[12:] / cash[:-12], axis=0)
sharpe = excess.mean() / excess.std()
mix_ahead = (year["mix"] > year["averaged"]).mean()
```
{% endcapture %}
{% include ft-chart.html id="dca-risk" src="/assets/data/article-charts.json" label="Average return, standard deviation, worst 5 percent and worst start over one year of a lump sum, twelve instalments and a fixed mix of 54 percent shares, 1871 to 2025" code=code_risk mcp="Using Robert Shiller's US stock market data, what were the price and the dividend of the S&P Composite index in each month from June 1931 to June 1932?" %}

**The fixed mix returned 7.4% a year against 7.5% for averaging, with a standard deviation of 10.1% against 11.0%.** Its worst year was a loss of 39.4%, where averaging lost 44.9%. Measured as return above bills for the risk taken, averaging came last of the three and the lump sum first, although the three were close.

The reason is in the timing. An averaged plan starts with a twelfth of the money in shares and ends with all of it, so the result leans on the last few months of the year. The fixed mix carries the same average exposure and spreads it evenly over the months. These gaps are small: the fixed mix ended ahead of averaging in 51.7% of starting months, which is close to a coin flip, so I wouldn't choose between the two on this alone. What the numbers do show is that, on average, the protection of averaging comes from the cash it holds.

## Record Highs Were No Reason to Wait

A common reason to spread a purchase is that the market looks high. The share of starting months won by the lump sum, by how far the index stood below its record, by valuation and by decade:

{% capture code_start %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# monthly return of US shares with dividends
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)
stocks = (shiller["Price"] + shiller["Dividend"] / 12) / shiller["Price"].shift(1) - 1

# bill rate: the Macrohistory Database (non-commercial licence) until June 1926, then Kenneth French
yearly = economics.get_long_run_asset_returns(asset_class="bills", accept_licence=True).astype(float)["United States"]
yearly.index = [str(year)[:4] for year in yearly.index]
french = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"]).loc[:"2025-12-31"].astype(float)
monthly = (1 + french["RF"]).groupby(french.index.astype(str).str[:7]).prod() - 1
bills = pd.Series({m: (1 + yearly[m[:4]]) ** (1 / 12) - 1 if m < "1926-07" else monthly[m] for m in shiller.index})

share = np.cumprod(np.r_[1, 1 + stocks.to_numpy()[1:]])
cash = np.cumprod(np.r_[1, 1 + bills.to_numpy()[1:]])


def plans(n):
    """End value of $1 at once and of $1 in n monthly instalments, from every month."""
    i = np.arange(len(share) - n)
    lump = share[i + n] / share[i]
    averaged = sum(cash[i + k] / cash[i] * share[i + n] / share[i + k] for k in range(n)) / n
    return pd.DataFrame({"lump": lump, "averaged": averaged}, index=shiller.index[: len(i)])


year = plans(12)
ahead = (year["lump"] > year["averaged"]).astype(float)

# by distance from the highest earlier level
level = (1 + stocks.fillna(0)).cumprod()
below = (level / level.cummax() - 1).reindex(ahead.index)
place = np.select([below >= 0, below > -0.1, below > -0.2], ["At a record", "Up to 10% below", "10% to 20% below"], "Over 20% below")
by_level = ahead.groupby(place).mean()

# by valuation, in five groups of the same size, and by decade
cape = shiller["CAPE"].reindex(ahead.index).dropna()
by_cape = ahead.reindex(cape.index).groupby(pd.qcut(cape, 5)).mean()
by_decade = ahead.groupby(ahead.index.str[:3] + "0s").mean()
```
{% endcapture %}
{% include ft-chart.html id="dca-start" src="/assets/data/article-charts.json" label="Share of starting months in which the lump sum beat twelve instalments by distance from the record high, by CAPE and by decade, 1871 to 2024" code=code_start mcp="Using Robert Shiller's US stock market data, what were the CAPE and the price of the S&P Composite index in September 1929, August 1987, March 2000, May 2008 and March 2020?" %}

**From a record high the lump sum won 68.6% of the time, more than the 64.9% over all months.** Starting more than 20% below the record gave nearly the same odds, 67.6%. Valuation didn't give a clear order either. In the cheapest fifth of months, with Shiller's cyclically adjusted P/E (CAPE) up to 11.3, the lump sum won 73.1% of the time, and in the most expensive fifth, above 22.6, it won 69.1%. The weakest group was the one in the middle, at 51.4%.

The size of the gain did fall with valuation: 5.6% on average from the cheapest fifth and 2.2% from the most expensive. That fits with [what CAPE says about the next ten years](/articles/cape-ratio-predictive-power), but even there the average was above zero. The period made a difference as well. The lump sum won 61.2% of the time for starts before Constantinides' paper came out in June 1979 and 73.8% after it. In the 1930s the two were level.

## The Lump Sum Led in All 16 Markets

One market is a thin basis for a rule, so I ran the same test on others. The Macrohistory Database has yearly returns on shares and bills for 16 markets, up to 2020. With yearly data the plan becomes three yearly instalments against everything in the first year:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly returns of shares and bills in 16 countries, used under the database's non-commercial licence
equity = 1 + economics.get_long_run_asset_returns(asset_class="equity", accept_licence=True).astype(float)
bills = 1 + economics.get_long_run_asset_returns(asset_class="bills", accept_licence=True).astype(float)

# everything at the start of year one, or a third at the start of each of three years
second, third = equity.shift(-1), equity.shift(-2)
lump = equity * second * third
averaged = (lump + bills * second * third + bills * bills.shift(-1) * third) / 3
gap = lump / averaged - 1

markets = ((gap > 0).sum() / gap.notna().sum()).sort_values(ascending=False)
pooled = (gap.stack().dropna() > 0).mean()
```
{% endcapture %}
{% include ft-chart.html id="dca-markets" src="/assets/data/article-charts.json" label="Share of starting years in which a lump sum beat three yearly instalments in 16 stock markets, 1870 to 2020" code=code_markets mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what were the yearly returns on equity and on bills in Portugal, Belgium and Australia from 1970 to 1980?" %}

**Across 2,165 starting years in 16 markets the lump sum won 63.6% of the time, and in every market more than half.** The range runs from 54.9% in Belgium to 73.1% in Australia, with the United States fourth at 66.0%. The worst case was Portugal, where a lump sum at the start of 1976 was worth 56.7% less after three years than the averaged plan. In [the same 16 markets](/articles/time-diversification) long losing periods were common, and the lump sum still won more often than not, because it only needs shares to do better than bills.

## A Lower Average Cost Is Not a Higher Return

The best-known argument for averaging is that equal amounts buy more shares when the price is low, so the average cost ends below the average price. That is true by arithmetic. In Shiller's data it held in every twelve-month window, by 0.5% on average, and averaging still lost 64.9% of the time. The average price is the wrong benchmark, since nobody was offered it. The lump sum paid the first price, which was below the average cost in 63.2% of windows. Simon Hayley works this out in [Dollar Cost Averaging: The Role of Cognitive Error](https://openaccess.city.ac.uk/id/eprint/6227/){:target="_blank"} (2015 version), where he calls it "a misleading comparison".

The second trap is the cash. The comparison depends on what the waiting money earns, and the Vanguard study above leaves that at zero. Without interest the lump sum would have won 71.9% of the time instead of 64.9%. In both cases shares have the better odds, but a bill rate close to the expected return on shares would remove most of the cost of waiting.

The third is the sample. The 1,848 periods overlap and hold only 154 separate years. Counting only plans that start in January, the lump sum won 63.6% of the time. Shiller's prices are also averages over the month, which no one can trade at. With Kenneth French's returns from month-end to month-end since 1926 the figure is 68.9%, against 69.1% in Shiller's data for the same months. Leaving out every start from 1929 to 1933 moves the headline to 65.9%. The odds hold up in each of these checks.

## What This Means for a Large Cash Inflow

On this record, spreading a purchase over a year cost 3.5 percentage points of return on average, and the lump sum came out ahead in about two of three cases. If the target allocation is right, the data gives no support for getting there slowly. If going there in one day feels like too much, that says something about the target, and a lower fixed share in shares gave about the same return as averaging with less risk.

There is a fair argument on the other side. Meir Statman, in [Dollar-Cost Averaging Is Not Rational, but It Is Normal and Can Be Wise](https://financialplanningassociation.org/article/journal/OCT18-dollar-cost-averaging-not-rational-it-normal-and-can-be-wise){:target="_blank"} (Journal of Financial Planning, 2018), points to regret and self-control: a fixed schedule gets people into the market who would otherwise stay in cash. A client who sells everything after a start like August 1931 is worse off than one who averaged in and stayed. For an investment committee, my reading is that a schedule can be worth its price, as long as the price is written down next to it. It is roughly the expected premium over bills times the average share that waits: 46% of a year's premium for twelve monthly instalments, and 33% of a quarter's premium for three.

Monthly saving out of a salary is a different case. That money is invested when it arrives, which makes every contribution a small lump sum. The numbers to watch are the expected premium of shares over bills, the length of the plan and the interest on the cash. A premium near zero would make waiting free, and a negative one would turn the result around.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: price, dividend and CAPE of the S&P Composite index. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly total returns on equity and bills for 16 countries, 1870 to 2020, used under its non-commercial licence (CC BY-NC-SA 4.0). The [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, daily US market return and one-month Treasury bill rate, July 1926 to December 2025.

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Shiller's prices are monthly averages of daily closes. The bill rate is the yearly US rate of the Macrohistory Database until June 1926, spread over the months, and Kenneth French's one-month Treasury bill after that, compounded from daily to monthly.

**What I did to it:** the monthly return is the price change plus one twelfth of the yearly dividend. The lump sum is invested in the starting month. The averaged plan invests equal parts from that month on, with bill interest on the rest, and both are valued one month after the last instalment. The fixed mix holds 54.2% in shares, the average share of a plan of twelve instalments, and is rebalanced monthly. The difference is the value of the lump sum over that of the averaged plan, minus one, which inflation doesn't change. Returns are nominal. For the 16 markets the instalments are yearly and only periods without a missing year count.

**Limits:** the periods overlap, so the shares look more precise than they are. No trading costs or taxes are taken off, and monthly averages hide moves within the month. Bill rates before 1926 are yearly and come from a different source than the later ones. The Macrohistory Database ends in 2020, so the comparison of 16 markets stops there. Those markets move together and don't all start in the same year.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the three datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** George Constantinides, [A Note on the Suboptimality of Dollar-Cost Averaging as an Investment Policy](https://doi.org/10.2307/2330513){:target="_blank"} (Journal of Financial and Quantitative Analysis, 1979). Simon Hayley, [Dollar Cost Averaging: The Role of Cognitive Error](https://openaccess.city.ac.uk/id/eprint/6227/){:target="_blank"} (Cass Business School, 2015 version). Meir Statman, [Dollar-Cost Averaging Is Not Rational, but It Is Normal and Can Be Wise](https://financialplanningassociation.org/article/journal/OCT18-dollar-cost-averaging-not-rational-it-normal-and-can-be-wise){:target="_blank"} (Journal of Financial Planning, 2018).

{% include ft-charts-script.html %}
