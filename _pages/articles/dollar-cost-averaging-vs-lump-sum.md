---
title: "Dollar-Cost Averaging or a Lump Sum? 1871 to 2025"
seo_title: "Dollar-Cost Averaging vs Lump Sum: 1871 to 2025"
date: 2028-11-21 15:00:00 +0100
last_modified_at: 2027-06-24
permalink: /articles/dollar-cost-averaging-vs-lump-sum
excerpt: "From 1871 to 2025, putting a sum into US shares at once beat spreading it over a year about two times in three. Spreading lowered the risk, but only because part of the money waited in cash."
description: "Dollar-cost averaging vs a lump sum, tested on US shares from 1871 to 2025: the lump sum won about two times in three, and a fixed mix of shares and cash carried less risk than spreading."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Spreading a purchase over a year feels safer than investing it all in one day. Most of that safety comes from holding less in shares, and there is a simpler way to do that."
key_points:
  - "Investing a sum in US shares at once was worth more after a year than spreading it over twelve monthly instalments in about two of every three starting months since 1871, and the same held in 16 markets."
  - "Spreading protects because part of the money waits in cash. Holding a fixed share of the money in cash from the first day earned about the same as spreading, with a bit less risk."
  - "A market at a record high or an expensive market was no reason to wait: the lump sum won about as often from there."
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

Is it better to spread a purchase over time, which is called dollar-cost averaging, or to invest everything at once? Finance theory says to invest at once: shares carry more risk than cash and earn more for it, so money that waits in cash misses part of that return. Spreading does lower the risk, but only because less of the money is in shares during the year. The data from 1871 to 2025 agrees with the theory.

The question comes up whenever a large amount of cash arrives at once, for example with an inheritance or when a pension portfolio is moved. The test covers only that case, one sum that is going into shares anyway. It says nothing against saving every month out of a salary, or against spreading money over different assets. I use Robert Shiller's monthly US stock market data from 1871 to 2025, with interest rates on short-term government bills as the return on cash, and the yearly returns of 16 markets from 1870 to 2020.

## The Lump Sum Won Two Times out of Three

Burton Malkiel put the case for spreading in A Random Walk Down Wall Street: equal purchases reduce the risk "by insuring that the entire portfolio of stocks will not be purchased at temporarily inflated prices". George Constantinides quoted him in [A Note on the Suboptimality of Dollar-Cost Averaging as an Investment Policy](https://doi.org/10.2307/2330513){:target="_blank"} (Journal of Financial and Quantitative Analysis, 1979) and argued that spreading is still not the best an investor can do. The test gives two investors the same cash on the same day. One buys shares with all of it, the other buys in twelve equal monthly instalments and earns interest on the cash that waits. Over a century and a half, the lump sum ended the year ahead far more often than behind:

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

**The lump sum was worth more after a year in about two of every three starting months.** When it was ahead, it was ahead by about 8% on average, and when it was behind, it was behind by slightly less. Vanguard found much the same for global shares from 1976 to 2022 in [Cost averaging: Invest now or temporarily hold your cash?](https://corporate.vanguard.com/content/dam/corp/research/pdf/cost_averaging_invest_now_or_temporarily_hold_your_cash.pdf){:target="_blank"} (2023), with a lump sum against three monthly instalments.

The two most extreme starting months were close together. Spreading helped most from August 1931, in the middle of the Great Depression, and the lump sum helped most from March 1933, the month Franklin Roosevelt took office. An investor who was right to wait in 1931 would have paid for the same habit a year and a half later.

## A Longer Plan Costs More

If the lump sum wins because shares earned more than cash, then every extra month in cash should cost money, and a longer plan should fall behind more often:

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

**The longer the money was spread out, the more often the lump sum won, and the more it won by.** Against two monthly instalments the lump sum was ahead nearly six times in ten, by small amounts. Against three years of instalments it was ahead about two times in three, by almost a fifth when it was ahead.

The extra return of shares over cash explains nearly all of this cost. In a plan of twelve monthly instalments, on average a little under half of the money is still waiting in cash, because the first instalment is invested for the whole year and the last for only one month. That part misses the extra return of shares, and this alone comes to about the gap in average return that the data shows, some 3.5 percentage points a year. The price of spreading is therefore the [equity risk premium](/articles/equity-risk-premium-history), the extra return shares earn over cash, on the part that waits.

## A Fixed Mix Did the Same With Less Risk

Spreading did lower the risk. When the lump sum lost money over the year, spreading did better almost nine times in ten. But it did so by holding less in shares, so the fair comparison is an investor who holds less in shares from the first day. That investor puts a little over half in shares and the rest in cash, which is what a twelve-month plan holds on average, and keeps it that way for the year. That fixed mix ended up in much the same place with smaller swings:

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

**The fixed mix earned about the same as spreading, with a bit less risk.** Both returned a little over 7% a year on average, and the results of the fixed mix varied less from one starting month to the next. In its worst year it lost about two fifths, where spreading lost almost half.

The smaller swings come from the timing. A spread plan starts with a twelfth of the money in shares and ends with all of it, so the result leans on the last few months of the year. The fixed mix holds the same amount in shares on average, but evenly over the year. The two ended close together, and which one came out ahead was nearly a coin flip, so I wouldn't choose between them on this alone. What the numbers show is that the protection of spreading comes from the cash it holds.

## Record Highs Were No Reason to Wait

A common reason to spread a purchase is that the market looks high, either because it stands at a record or because shares look expensive against earnings. In neither case did the lump sum become less likely to win:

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

**Starting from a record high, the lump sum won a little more often than in other months.** A common measure of whether shares are expensive is Shiller's CAPE, the price against the average earnings of the past ten years. The lump sum won about seven times in ten both in the cheapest and in the most expensive fifth of months.

Valuation did change the size of the gain. From an expensive market the lump sum gained less on average, which fits with [what CAPE says about the next ten years](/articles/cape-ratio-predictive-power), but even there it came out ahead on average. The odds moved more from one decade to the next, from about even in the 1930s to far better in the 1990s and 2010s.

## The Lump Sum Led in Every Market

One market is a thin basis for a rule. The Jordà-Schularick-Taylor Macrohistory Database has yearly returns for 16 markets up to 2020, so there the test becomes everything in the first year against a third in each of three years:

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

**In every one of the 16 markets the lump sum won more often than not, about two times in three over all of them together.** It did best in Australia and worst in Belgium, where it still won a little more than half the time, and the United States sits near the top. In [the same 16 markets](/articles/time-diversification) long losing periods were common, and the lump sum still won more often than not, because it only needs shares to do better than cash.

## A Lower Average Cost Is Not a Higher Return

The best-known argument for spreading is that equal amounts buy more shares when the price is low, so the average cost per share ends below the average price. That is true by arithmetic, and it held for every starting month in Shiller's data, yet spreading still lost two times in three. The average price is the wrong benchmark, since nobody was offered it. The lump sum paid the first price, and that was lower than the average cost more often than not. Simon Hayley works this out in [Dollar Cost Averaging: The Role of Cognitive Error](https://openaccess.city.ac.uk/id/eprint/6227/){:target="_blank"} (2015 version), where he calls it "a misleading comparison".

The second trap is the interest on the cash. The Vanguard study above leaves it at zero, which makes waiting look worse than it is. With no interest on the waiting money, the lump sum would have won about seven times in ten instead of two in three. If cash paid about as much as shares are expected to earn, most of the cost of waiting would disappear.

The third is the sample. The one-year periods that follow the starting months overlap, so the record holds far fewer independent years than it seems, and Shiller's prices are monthly averages that no one could trade at. I checked the result with only January starts, with month-end prices since 1926 and without the crash and depression of 1929 to 1933, and the lump sum kept roughly the same two-in-three lead each time.

## What This Means for a Large Cash Inflow

On this record, spreading a purchase over a year cost about 3.5 percentage points of return on average, and the lump sum came out ahead about two times in three. If the target mix of shares and cash is right, the data gives no support for getting there slowly. If getting there in one day feels like too much, that says something about the target, and holding less in shares from the start gave about the same return as spreading, with less risk.

There is a fair argument on the other side. Meir Statman, in [Dollar-Cost Averaging Is Not Rational, but It Is Normal and Can Be Wise](https://financialplanningassociation.org/article/journal/OCT18-dollar-cost-averaging-not-rational-it-normal-and-can-be-wise){:target="_blank"} (Journal of Financial Planning, 2018), points to regret and self-control: a fixed schedule gets people into the market who would otherwise stay in cash. A client who sells everything after a start like August 1931 is worse off than one who spread the purchase and stayed. For an investment committee, my reading is that a schedule can be worth its price, as long as that price is written down next to it: roughly the extra return of shares over cash on the part that waits, which for twelve monthly instalments is a little under half of a year's extra return.

Monthly saving out of a salary is a different case. That money is invested when it arrives, which makes every contribution a small lump sum. For a lump sum, the cost of spreading depends on how much more shares are expected to earn than cash, and if they were expected to earn no more, waiting would cost nothing.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: price, dividend and CAPE of the S&P Composite index. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly total returns on equity and bills for 16 countries, 1870 to 2020, used under its non-commercial licence (CC BY-NC-SA 4.0). The [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, daily US market return and one-month Treasury bill rate, July 1926 to December 2025.

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Shiller's prices are monthly averages of daily closes. The bill rate is the yearly US rate of the Macrohistory Database until June 1926, spread over the months, and Kenneth French's one-month Treasury bill after that, compounded from daily to monthly.

**What I did to it:** the monthly return is the price change plus one twelfth of the yearly dividend. The lump sum is invested in the starting month. The averaged plan invests equal parts from that month on, with bill interest on the rest, and both are valued one month after the last instalment. The fixed mix holds 54.2% in shares, the average share of a plan of twelve instalments, and is rebalanced monthly. The difference is the value of the lump sum over that of the averaged plan, minus one, which inflation doesn't change. Returns are nominal. For the 16 markets the instalments are yearly and only periods without a missing year count.

**Limits:** the periods overlap, so the shares look more precise than they are. No trading costs or taxes are taken off, and monthly averages hide moves within the month. Bill rates before 1926 are yearly and come from a different source than the later ones. The Macrohistory Database ends in 2020, so the comparison of 16 markets stops there. Those markets move together and don't all start in the same year.

**Checks:** with no interest on the waiting cash the lump sum won 71.9% of the time instead of 64.9%. Counting only plans that start in January it won 63.6%. With Kenneth French's month-end returns since 1926 it won 68.9%, against 69.1% in Shiller's data for the same months, and leaving out every start from 1929 to 1933 gives 65.9%. The average cost of the twelve instalments was below the average price in every window, by 0.5% on average, and the first price was below the average cost in 63.2% of windows.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the three datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** George Constantinides, [A Note on the Suboptimality of Dollar-Cost Averaging as an Investment Policy](https://doi.org/10.2307/2330513){:target="_blank"} (Journal of Financial and Quantitative Analysis, 1979). Simon Hayley, [Dollar Cost Averaging: The Role of Cognitive Error](https://openaccess.city.ac.uk/id/eprint/6227/){:target="_blank"} (Cass Business School, 2015 version). Meir Statman, [Dollar-Cost Averaging Is Not Rational, but It Is Normal and Can Be Wise](https://financialplanningassociation.org/article/journal/OCT18-dollar-cost-averaging-not-rational-it-normal-and-can-be-wise){:target="_blank"} (Journal of Financial Planning, 2018).

{% include ft-charts-script.html %}
