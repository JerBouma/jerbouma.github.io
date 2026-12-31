---
title: "Implied Correlation Tested: Options Priced It Too High"
seo_title: "Implied Correlation Tested: Did Options Overprice It? 2007 to 2025"
date: 2037-09-01 15:00:00 +0200
last_modified_at: 2037-09-01
permalink: /articles/implied-correlation
excerpt: "From 2007 to 2025 S&P 500 options priced the largest shares to move together about 5 points more, on a scale of 0 to 100, than they then did. The gap was much smaller after 2016."
description: "Cboe's S&P 500 implied correlation index tested, 2007 to 2025: it rose when shares fell, options priced it too high, and a high reading said little about later returns."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Implied correlation measures how closely options expect the largest US shares to move together. When they move as one, spreading money over them helps least. I tested whether options priced it too high and what a high or low reading said about what came next."
key_points:
  - "From 2007 to 2025 options priced the 50 largest S&P 500 shares to move together about 5 points more, on a scale of 0 to 100, than they did over the next three months, on about three days in four."
  - "The gap was about 9 points from 2009 to 2016 and about 3 from 2017 to 2025, small enough after 2016 that it could be chance."
  - "A high reading came before somewhat better S&P 500 returns, but so did a high VIX, the index of how much options expect the market to swing, and the difference could simply be chance."
cover:
  image: /assets/images/articles/implied-correlation/cover.jpg
  alt: "Two rowing crews on the Charles River in Cambridge, Massachusetts, in silhouette against water lit by a low sun, with a coach's launch behind them and two people sitting on the stone bank in front."
  credit: "Rowing crews on the Charles River, Harvard University area, Cambridge, April 1973, photo by Ernst Halberstadt for the US Environmental Protection Agency's Documerica project, public domain (U.S. National Archives, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:ROWING_CREWS_ON_THE_CHARLES_RIVER,_HARVARD_UNIVERSITY_AREA_CAMBRIDGE_-_NARA_-_550054.jpg"
  position: "50% 30%"
  creator: "Ernst Halberstadt"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 3 July 2024 a measure of how closely the largest US shares were expected to move together fell to its lowest level since its data starts in 2007. The measure is Cboe's S&P 500 implied correlation index, which reads that expectation from option prices. It runs from 0, when options expect each of the 50 largest shares in the S&P 500 to go its own way over the next three months, to 100, when they expect all of them to move as one.

Did options price that correctly? On average they priced it too high, by about 5 points on that scale from 2007 to 2025. This is in line with the textbook. Spreading money over many shares lowers risk, it lowers it less when shares move together, and investors are willing to pay for protection against that. Most of the gap came from 2009 to 2016, and after that it was small enough that it could be chance. The test compares the index with how closely the largest shares then actually moved and with later returns. It does not test the trading strategies built on it.

## Implied Correlation Peaked in the Euro Crisis, Not in 2008

The idea goes back to Harry Markowitz's [Portfolio Selection](https://doi.org/10.2307/2975974){:target="_blank"} of 1952: the risk of a portfolio depends on how risky each holding is and on how closely the holdings move together. Correlation measures that second part, from 1 when two shares always move in step to 0 when they are unrelated. Option prices show what the market expects of it. If options expect the S&P 500 as a whole to swing almost as much as its largest members, they expect those members to move together, and if they expect the index to be much calmer than its members, they expect the shares to offset each other. Cboe turns that into one number for the 50 largest members, times 100. It rose in every crisis of these years, though not most in the one people remember best:

{% capture code_level %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^COR3M"], api_key=API_KEY, start_date="2006-12-01", end_date="2025-12-31", benchmark_ticker=None)
implied = toolkit.get_historical_data()["Close"].dropna()
implied.index = pd.to_datetime(implied.index.astype(str))

# the last trading day of each week
last_days = implied.index.to_series().groupby(pd.Grouper(freq="W-FRI")).max().dropna()
weekly = implied.loc[last_days.values]
summary = {"average": implied.mean(), "highest": implied.idxmax(), "highest in 2008": implied.loc["2008"].idxmax(), "lowest": implied.idxmin()}
```
{% endcapture %}
{% include ft-chart.html id="imc-level" src="/assets/data/article-charts.json" label="Cboe's S&P 500 three-month implied correlation index, weekly, 2007 to 2025" code=code_level mcp="Using Cboe's S&P 500 three-month implied correlation index ^COR3M from FinancialModelingPrep, from January 2007 to 31 December 2025, what was its average close, and on which days did it reach its highest close, its highest close in 2008 and its lowest close?" %}

**The index reached 75 in the autumn of 2008 and 91 in December 2011.**

In March 2020, when the pandemic closed down economies, it touched 90 for a single day. My reading of why 2008 stayed lower is that the panic started in the banks, and for months bank shares fell far more than the rest, while in 2011, when markets worried that the euro would break up, almost every large share rose and fell on the same headlines. The record low of July 2024 came in a market led by a handful of technology companies, whose shares often went their own way. The data shows the levels, not the reasons.

## It Rose When Shares Fell

A rise in correlation hurts most when the market falls, because that is when an investor needs the holdings to offset each other. So I sorted the months from 2007 to 2025 into five equal groups by how the S&P 500 did, and the index rose in exactly the bad ones:

{% capture code_falls %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^COR3M", "^SP500TR", "^VIX"], api_key=API_KEY, start_date="2006-12-01", end_date="2025-12-31", benchmark_ticker=None)
prices = toolkit.get_historical_data()
data = pd.DataFrame({"implied": prices["Close"]["^COR3M"], "sp500": prices["Adj Close"]["^SP500TR"], "vix": prices["Close"]["^VIX"]}).dropna()
data.index = pd.to_datetime(data.index.astype(str))

month_end = data.resample("ME").last()
monthly = pd.DataFrame({"return": month_end["sp500"].pct_change(), "change": month_end["implied"].diff()}).dropna()

fifths = ["Worst fifth", "Second", "Middle", "Fourth", "Best fifth"]
by_return = monthly.groupby(pd.qcut(monthly["return"], 5, labels=fifths), observed=True)["change"].mean()
down_months = monthly[monthly["return"] < -0.05]["change"].mean()
vix_share = data["implied"].corr(data["vix"]) ** 2
```
{% endcapture %}
{% include ft-chart.html id="imc-falls" src="/assets/data/article-charts.json" label="Average monthly change in implied correlation, months in fifths by the S&P 500's return" code=code_falls mcp="Using Cboe's implied correlation index ^COR3M and the S&P 500 total return index ^SP500TR from FinancialModelingPrep, month-end closes from January 2007 to 31 December 2025, group the months in fifths by the S&P 500's return. What was the average change of ^COR3M in points in each fifth?" %}

**In the fifth of months when the S&P 500 did worst, the index rose about 8 points on average, and in the best months it fell.**

This is the pattern behind the saying that correlations go to one in a crisis, and [the test of diversification in a crash](/articles/diversification-in-a-crash) found the same across countries. Implied correlation also moves with the VIX, the better-known index of how much options expect the S&P 500 to swing, but it measures something narrower. A high VIX can come from risky single shares or from shares moving together, and implied correlation tells which of the two the options price.

## Options Priced More Correlation Than Came

If investors pay to be protected against shares moving as one, options should price more correlation than later arrives, in the same way that the VIX on average sits above the swings that follow, as [the test of the variance risk premium](/articles/variance-risk-premium) showed. Joost Driessen, Pascal Maenhout and Grigory Vilkov made this case in [The Price of Correlation Risk](https://doi.org/10.1111/j.1540-6261.2009.01467.x){:target="_blank"} (Journal of Finance, 2009): index options were expensive next to the options on their members, and the difference paid for correlation risk. To test it, I rebuilt the index's basket of the 50 largest S&P 500 shares for every year and measured, with the index's own formula, how closely they actually moved together over the three months after each day. The index was higher in most years:

{% capture code_gap %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit
from financetoolkit.options import get_implied_correlation

API_KEY = "FINANCIAL_MODELING_PREP_KEY"


def daily(frame):
    frame.index = pd.to_datetime(frame.index.astype(str))
    return frame.sort_index()


discovery = Discovery(api_key=API_KEY)
members = {year: discovery.get_index_constituents("S&P 500", date=f"{year}-12-31") for year in range(2006, 2025)}
tickers = sorted(set().union(*[set(m.index) for m in members.values()]))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2006-12-01", end_date="2025-12-31", benchmark_ticker=None)
prices = toolkit.get_historical_data()
close, returns = daily(prices["Close"]), np.log(daily(prices["Adj Close"])).diff()

accounts = Toolkit(tickers, api_key=API_KEY, start_date="2000-01-01", end_date="2025-12-31")
statements = accounts.get_income_statement()
shares = statements.xs("Weighted Average Shares Diluted", level=1)
shares = shares.where(shares > 0, statements.xs("Weighted Average Shares", level=1))

# the 50 largest members by market value on 31 December, one share class per company, held the next year
baskets = {}
for year, m in members.items():
    listed = [t for t in m.index if t in shares.index and t in close.columns]
    latest = shares.loc[listed, [p for p in shares.columns if p.year <= year]].ffill(axis=1).iloc[:, -1]
    value = (close.loc[:f"{year}-12-31", listed].iloc[-1] * latest).dropna()
    value = value[value > 0]
    table = pd.DataFrame({"value": value, "cik": m.loc[value.index, "CIK"].fillna(value.index.to_series())})
    top = table.sort_values("value", ascending=False).drop_duplicates("cik").head(50)
    baskets[year + 1] = (list(top.index), latest[top.index])

index = Toolkit(["^COR3M", "^GSPC"], api_key=API_KEY, start_date="2006-12-01", end_date="2025-12-31", benchmark_ticker=None)
index_close = daily(index.get_historical_data()["Close"])
implied = index_close["^COR3M"]
sp500 = np.log(index_close["^GSPC"]).diff().reindex(returns.index)

# the realised correlation of the next 63 trading days, with Cboe's formula on realised volatilities
realised = {}
for i, day in enumerate(returns.index):
    if day.year not in baskets or i + 63 >= len(returns):
        continue
    basket, basket_shares = baskets[day.year]
    ahead = returns.iloc[i + 1:i + 64][basket]
    weights = (close.loc[day, basket] * basket_shares).dropna()
    covered = ahead[weights.index].notna().mean() >= 0.95
    weights = weights[covered[covered].index] / weights[covered[covered].index].sum()
    ahead = ahead[weights.index].fillna(0)
    index_volatility = sp500.iloc[i + 1:i + 64].std() * np.sqrt(252)
    realised[day] = get_implied_correlation(index_volatility, ahead.std() * np.sqrt(252), weights) * 100

pair = pd.DataFrame({"implied": implied, "realised": pd.Series(realised)}).dropna()
gap = pair["implied"] - pair["realised"]
gap_by_year = gap.resample("YE").mean()
first_of_quarter = pair.groupby(pair.index.to_period("Q")).head(1)
quarter_gap = first_of_quarter["implied"] - first_of_quarter["realised"]
periods = {"2009 to 2016": quarter_gap.loc["2009":"2016"], "2017 to 2025": quarter_gap.loc["2017":"2025"]}
```
{% endcapture %}
{% include ft-chart.html id="imc-gap" src="/assets/data/article-charts.json" label="Implied correlation against the realised correlation of the 50 largest S&P 500 shares over the next three months" code=code_gap mcp="Using Cboe's implied correlation index ^COR3M, and the options tool's get_implied_correlation fed with realised volatilities, what was the average correlation of the 50 largest S&P 500 members by market value at each year-end over the 63 trading days after each month-end from January 2007 to September 2025, and by how many points did ^COR3M exceed it on average in 2009 to 2016 and in 2017 to 2025?" %}

**Over the 19 years the index was on average about 5 points above the correlation that followed, and above it on about three days in four.**

That gap is too large and too steady to be chance. It works like an insurance premium: the seller of correlation earns it in quiet years and pays out when shares suddenly fall together. The three years in which the correlation came out higher than priced each held such a sell-off: the start of the credit crisis in the summer of 2007, the fall of late 2018 and April 2025, when the United States announced broad new import tariffs.

The gap also shrank. It was about 9 points from 2009 to 2016 and about 3 from 2017 to 2025, small enough in the later years that it could simply be chance. I chose that split after looking at the years, but a split one year earlier tells the same story. More traders selling correlation would lower its price, but the data cannot show why the gap shrank.

## A High Reading Came Before Better Returns, but So Did a High VIX

Robert Pollet and Mungo Wilson showed in [Average Correlation and Stock Market Returns](https://doi.org/10.1016/j.jfineco.2010.02.011){:target="_blank"} (Journal of Financial Economics, 2010) that when shares move closely together, the market as a whole tends to earn more over the next quarter. Their reading is that high correlation reveals high market-wide risk, which investors want to be paid for. A high implied correlation did come before better returns, but no more than a high VIX:

{% capture code_returns %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

toolkit = Toolkit(["^COR3M", "^SP500TR", "^VIX"], api_key=API_KEY, start_date="2006-12-01", end_date="2025-12-31", benchmark_ticker=None)
prices = toolkit.get_historical_data()
data = pd.DataFrame({"implied": prices["Close"]["^COR3M"], "sp500": prices["Adj Close"]["^SP500TR"], "vix": prices["Close"]["^VIX"]}).dropna()
data.index = pd.to_datetime(data.index.astype(str))

month_end = data.resample("ME").last()
month_end["ahead"] = month_end["sp500"].shift(-3) / month_end["sp500"] - 1
month_end = month_end.dropna()

fifths = ["Lowest", "Second", "Middle", "Fourth", "Highest"]
by_implied = month_end.groupby(pd.qcut(month_end["implied"], 5, labels=fifths), observed=True)["ahead"].mean()
by_vix = month_end.groupby(pd.qcut(month_end["vix"], 5, labels=fifths), observed=True)["ahead"].mean()
```
{% endcapture %}
{% include ft-chart.html id="imc-returns" src="/assets/data/article-charts.json" label="S&P 500 total return over the next three months, month-ends in fifths by implied correlation and by the VIX" code=code_returns mcp="Using Cboe's implied correlation index ^COR3M, the VIX ^VIX and the S&P 500 total return index ^SP500TR from FinancialModelingPrep, month-ends from January 2007 to September 2025, group the month-ends in fifths by ^COR3M and, separately, by ^VIX. What was the average S&P 500 total return over the next three months in each fifth?" %}

**After the month-ends with the highest implied correlation, the S&P 500 returned about 5% over the next three months, more than after any other fifth.**

A high VIX was followed by about the same return, and once the VIX is taken into account, implied correlation adds nothing that can be told apart from chance. The direction fits the textbook, since the market paid more after times of high risk, but the edge is too small and too uncertain to time the market with.

## A Record Low Was Not a Calm Market

There are two ways the index can be misread. The first is to take a low correlation for low risk. In the months up to the record low of July 2024 the largest shares swung about as much as usual, and the S&P 500 was calm only because their moves offset each other. A month later, on 5 August 2024, when traders rushed out of yen-funded trades after the Bank of Japan raised rates, implied correlation jumped to 36 in a day. A low reading means the largest shares offset each other, and that can change within days.

The second is the size of the gap, which depends on how it is measured. My basket may not match Cboe's exactly, so I measured the gap two more ways:

{% capture code_measures %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit
from financetoolkit.options import get_implied_correlation

API_KEY = "FINANCIAL_MODELING_PREP_KEY"


def daily(frame):
    frame.index = pd.to_datetime(frame.index.astype(str))
    return frame.sort_index()


discovery = Discovery(api_key=API_KEY)
members = {year: discovery.get_index_constituents("S&P 500", date=f"{year}-12-31") for year in range(2006, 2025)}
tickers = sorted(set().union(*[set(m.index) for m in members.values()]))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2006-12-01", end_date="2025-12-31", benchmark_ticker=None)
prices = toolkit.get_historical_data()
close, returns = daily(prices["Close"]), np.log(daily(prices["Adj Close"])).diff()
accounts = Toolkit(tickers, api_key=API_KEY, start_date="2000-01-01", end_date="2025-12-31")
statements = accounts.get_income_statement()
shares = statements.xs("Weighted Average Shares Diluted", level=1)
shares = shares.where(shares > 0, statements.xs("Weighted Average Shares", level=1))

baskets = {}
for year, m in members.items():
    listed = [t for t in m.index if t in shares.index and t in close.columns]
    latest = shares.loc[listed, [p for p in shares.columns if p.year <= year]].ffill(axis=1).iloc[:, -1]
    value = (close.loc[:f"{year}-12-31", listed].iloc[-1] * latest).dropna()
    value = value[value > 0]
    table = pd.DataFrame({"value": value, "cik": m.loc[value.index, "CIK"].fillna(value.index.to_series())})
    top = table.sort_values("value", ascending=False).drop_duplicates("cik").head(50)
    baskets[year + 1] = (list(top.index), latest[top.index])


indices = Toolkit(["^COR3M", "^COR1M", "^GSPC"], api_key=API_KEY, start_date="2006-12-01", end_date="2025-12-31", benchmark_ticker=None)
implied = daily(indices.get_historical_data()["Close"])
sp500 = np.log(implied["^GSPC"]).diff().reindex(returns.index)


def realised(window, basket_volatility=False):
    out = {}
    for i, day in enumerate(returns.index):
        if day.year not in baskets or i + window >= len(returns):
            continue
        basket, basket_shares = baskets[day.year]
        ahead = returns.iloc[i + 1:i + 1 + window][basket]
        weights = (close.loc[day, basket] * basket_shares).dropna()
        covered = ahead[weights.index].notna().mean() >= 0.95
        weights = weights[covered[covered].index] / weights[covered[covered].index].sum()
        ahead = ahead[weights.index].fillna(0)
        # the whole index, as in Cboe's formula, or the 50 shares held together
        whole = (ahead * weights).sum(axis=1) if basket_volatility else sp500.iloc[i + 1:i + 1 + window]
        out[day] = get_implied_correlation(whole.std() * np.sqrt(252), ahead.std() * np.sqrt(252), weights) * 100
    return pd.Series(out)


gaps = {
    "Three months, S&P 500 volatility": implied["^COR3M"] - realised(63),
    "Three months, basket volatility": implied["^COR3M"] - realised(63, basket_volatility=True),
    "One month, S&P 500 volatility": implied["^COR1M"] - realised(21),
}
table = pd.DataFrame({name: {"2009 to 2016": g.loc["2009":"2016"].mean(), "2017 to 2025": g.loc["2017":"2025"].mean()} for name, g in gaps.items()})

# the one-month index against its own three-month average, by month of the quarter
one_month = implied["^COR1M"].dropna()
season = (one_month / one_month.rolling(63, center=True).mean() - 1).groupby((one_month.index.month - 1) % 3).mean()
```
{% endcapture %}
{% include ft-chart.html id="imc-measures" src="/assets/data/article-charts.json" label="Implied minus realised correlation in 2009 to 2016 and 2017 to 2025, measured three ways" code=code_measures mcp="Using Cboe's implied correlation indices ^COR3M and ^COR1M, and the options tool's get_implied_correlation fed with realised volatilities of the 50 largest S&P 500 members at each year-end, what was the average gap in points between ^COR3M and the realised correlation over the next 63 trading days, measured with the volatility of the S&P 500 and with that of the 50 shares held together, and between ^COR1M and the realised correlation over the next 21 trading days, in 2009 to 2016 and in 2017 to 2025?" %}

**On every measure the gap was smaller after 2016 than before.**

On two of them nothing was left in the later years: measured against the 50 shares held together instead of the whole S&P 500, the gap even turned negative, and with Cboe's one-month index it was zero. So the shrinking gap holds up, but its size in any one period depends on the method.

## What This Means for a Portfolio Manager

From 2007 to 2025 implied correlation was a good gauge of how much the market feared its largest shares falling together, and it rose in the months when they did. Diversification still lowered risk in those months, only by less, and the index shows how much less the market expects. Options priced more correlation than came, as the theory predicts, but that premium was much smaller after 2016. A high reading said little about later returns beyond what the VIX said, and a low one did not mean calm. For a portfolio manager that makes it a useful reading of risk next to the VIX, and too weak a signal to time the market with. The series to watch is the gap between the index and the correlation the largest shares then show: if it widens again for several years, the premium is back.

### Data and method

**Source:** Cboe's S&P 500 implied correlation indices, three months (COR3M, from 29 January 2007) and one month (COR1M, from 15 February 2007), the VIX, the S&P 500 and the S&P 500 Total Return, daily closes via FinancialModelingPrep; the S&P 500 members on each 31 December from 2006 to 2024, their daily prices and their yearly diluted share counts, also via FinancialModelingPrep. Data to 31 December 2025.

**How the series is built:** Cboe's [factsheet](https://cdn.cboe.com/resources/indices/documents/Cboe_USO_ImpliedCorrelation_0421_v2.0.2.pdf){:target="_blank"} describes the index as the expected average correlation of the 50 largest S&P 500 members by market value, from at-the-money implied volatilities of a constant maturity of three months (one month for COR1M), with the basket set on the trading day before. Cboe describes the index family in a factsheet of 2021; the data here starts in January 2007.

**What I did to it:** for the realised correlation I took the S&P 500 members on each 31 December, ranked them by closing price times diluted shares of the latest fiscal year, kept the 50 largest with one share class per company and held them through the next year, weighted by market value day by day. On each day, the correlation over the next 63 trading days comes from the same formula as the index: the realised volatility of the S&P 500 against those of the 50 members, from daily log returns. A member with returns on fewer than 95% of the window's days is left out of that window. The last 63 trading days of 2025 have no full window ahead. The statistics behind "chance" are in the chart notes: the gap on the first trading day of each quarter, so the windows do not overlap, and regressions with errors that allow for overlapping months.

**Limits:** the basket is my own reconstruction. The data has prices for about 70% of the members at the end of 2006, rising to all of them only from 2022, because many companies that later left the index are missing (Wachovia, Merrill Lynch and Wyeth among them). General Electric has no price at the end of 2006 either, so it is missing from the 2007 basket. Their places go to the next largest. Cboe resets its basket daily and uses at-the-money volatilities, which differ from the volatility of returns. The 19 years hold only about 75 separate quarters, and a few crises weigh heavily.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches Cboe's indices and the index members and calculates the correlation with its `get_implied_correlation` function. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Joost Driessen, Pascal Maenhout and Grigory Vilkov, [The Price of Correlation Risk: Evidence from Equity Options](https://doi.org/10.1111/j.1540-6261.2009.01467.x){:target="_blank"} (Journal of Finance, 2009), on why index options were dear next to options on their members; Robert Pollet and Mungo Wilson, [Average Correlation and Stock Market Returns](https://doi.org/10.1016/j.jfineco.2010.02.011){:target="_blank"} (Journal of Financial Economics, 2010), on correlation as a signal of market-wide risk; and Harry Markowitz, [Portfolio Selection](https://doi.org/10.2307/2975974){:target="_blank"} (Journal of Finance, 1952), where correlation entered portfolio risk.

{% include ft-charts-script.html %}
