---
title: "Implied Correlation Tested: Options Priced It Too High"
seo_title: "Implied Correlation Tested: Did Options Overprice It? 2007 to 2025"
date: 2037-09-01 15:00:00 +0200
last_modified_at: 2037-09-01
permalink: /articles/implied-correlation
excerpt: "From 2007 to 2025 S&P 500 options priced the largest shares to move together about 5 points more, on a scale of 0 to 100, than they then did. The gap was larger before 2017 than after."
description: "Cboe's S&P 500 implied correlation index tested, 2007 to 2025: how it rose in sell-offs, whether options priced too much correlation, and what came next."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Implied correlation is the price options put on shares moving as one, when spreading money within an index helps least. I tested whether options priced it too high and what a high or low reading said about what came next."
key_points:
  - "From 2007 to 2025 options priced the 50 largest S&P 500 shares to move together about 5 points more, on a scale of 0 to 100, than they did over the next three months, on about three days in four."
  - "The gap was about 9 points from 2009 to 2016 and about 3 from 2017 to 2025, small enough after 2016 that it could be chance."
  - "A high reading came before somewhat better S&P 500 returns, but no more than a high VIX did, and the difference could simply be chance."
cover:
  image: /assets/images/articles/implied-correlation/cover.jpg
  alt: "Two rowing crews on the Charles River in Cambridge, Massachusetts, in silhouette against water lit by a low sun, with a coach's launch behind them and two people sitting on the stone bank in front."
  credit: "Rowing crews on the Charles River, Harvard University area, Cambridge, April 1973, photo by Ernst Halberstadt for the US Environmental Protection Agency's Documerica project, public domain (U.S. National Archives, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:ROWING_CREWS_ON_THE_CHARLES_RIVER,_HARVARD_UNIVERSITY_AREA_CAMBRIDGE_-_NARA_-_550054.jpg"
  position: "50% 30%"
  creator: "Ernst Halberstadt"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 3 July 2024 Cboe's S&P 500 implied correlation index closed at 7.6, its lowest close from 2007 to 2025. Its average over those 19 years was 42, and its highest close, 90.8, came in December 2011, at the height of the euro crisis. The index measures how closely options expect the 50 largest shares in the S&P 500 to move together over the next three months, on a scale from 0, each share on its own, to 100, all of them as one.

Did options price that correlation correctly? On average they priced it about 5 points too high, on about three days in four, which is what the academic work on a correlation risk premium predicts. The gap was about three times as large from 2009 to 2016 as from 2017 to 2025. This is in line with the textbook. Spreading money over many shares lowers risk, it lowers it less when shares move together, and that is why investors are willing to pay for protection against it. The test covers Cboe's index against the correlation the largest shares then had, daily from January 2007 to December 2025, and what the index said about later returns. It does not test the trading strategies built on it.

## Implied Correlation Peaked in the Euro Crisis, Not in 2008

The idea goes back to Harry Markowitz's [Portfolio Selection](https://doi.org/10.2307/2975974){:target="_blank"} of 1952: the risk of a portfolio depends on how risky each holding is and on how closely the holdings move together. Correlation measures that second part, from 1 when two shares always move in step to 0 when they are unrelated. Options on the S&P 500 and options on its members each carry an expected volatility, and the index's volatility can only be squared with those of its members at one average correlation. That is the implied correlation. Cboe calculates it for the 50 largest members, weighted by market value, and describes it in a factsheet of 2021; the data here starts in January 2007. The index rose in every crisis of these years, though not most in the one people remember best:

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

In the spring of 2020, when the pandemic closed down economies, it closed at 90 for one day, on 16 March. My reading of why 2008 stayed lower is that the panic started in the banks, and for months bank shares fell far more than the rest, while in 2011, when markets worried that the euro would break up, almost every large share rose and fell on the same headlines. The record low of July 2024 came in a market led by a handful of technology companies, whose shares often went their own way. The data shows the levels, not the reasons.

## It Rose When Shares Fell

A rise in correlation hurts most when the market falls, because that is when an investor needs the holdings to offset each other. The index did rise in exactly those months:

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

**In the fifth of months when the S&P 500 did worst, the index rose about 8 points on average; in the best fifth it fell about 6.**

This is the pattern behind the saying that correlations go to one in a crisis, and [the test of diversification in a crash](/articles/diversification-in-a-crash) found the same across countries. Implied correlation moves with the VIX, but it measures something narrower. The VIX rises when options expect the index to swing more, which can come from riskier shares or from shares moving together. The level of the VIX accounts for only about a third of the ups and downs of implied correlation. The rest tells whether options price the risk in a few companies or in all of them at once.

## Options Priced More Correlation Than Came

If investors pay to be protected against shares moving as one, the options price more correlation than later arrives, in the same way that the VIX on average sits above the volatility that follows, as [the test of the variance risk premium](/articles/variance-risk-premium) showed. Joost Driessen, Pascal Maenhout and Grigory Vilkov made this case in [The Price of Correlation Risk](https://doi.org/10.1111/j.1540-6261.2009.01467.x){:target="_blank"} (Journal of Finance, 2009): index options were expensive next to the options on their members, and the difference paid for correlation risk. To test it, I built the index's basket myself, the 50 largest S&P 500 members by market value at the end of each year, and measured with the index's own formula how closely they actually moved together over the three months after each day. The index was higher in most years:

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

That gap is too large and too steady to be chance. It works like an insurance premium: the seller of correlation earns it in quiet years and pays out when shares suddenly fall together. In 2007, 2018 and 2025 the correlation that followed came out higher than priced, and each of those years held a sudden sell-off: the start of the credit crisis in the summer of 2007, the fall of late 2018 and the tariff shock of April 2025, when the United States announced broad new import tariffs.

The gap also shrank. It was about 9 points from 2009 to 2016 and about 3 from 2017 to 2025, and in the later years it was small enough that it could simply be chance. I chose the split at 2017 after looking at the years, but a split at 2016 tells the same story, about 7 points before and 4 after. The data does not say why it shrank. More traders selling correlation would lower its price, but these numbers cannot show that.

## A High Reading Came Before Better Returns, but So Did a High VIX

Robert Pollet and Mungo Wilson showed in [Average Correlation and Stock Market Returns](https://doi.org/10.1016/j.jfineco.2010.02.011){:target="_blank"} (Journal of Financial Economics, 2010) that when shares move closely together, the market as a whole tends to earn more over the next quarter. Their reading is that high correlation reveals high market-wide risk, and investors want to be paid for bearing it. If that holds, a high implied correlation should come before better returns. It did, but no more than a high VIX:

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

**After the fifth of month-ends with the highest implied correlation, the S&P 500 returned about 5% over the next three months, against 1% to 3% after the middle fifths.**

The VIX sorted the months almost the same way, and with the VIX taken into account the implied correlation adds nothing that can be told apart from chance. The lowest fifth also did better than the middle, so the pattern is not a clean line, and the whole difference could simply be chance in 19 years. The direction fits the textbook, since the market paid more after times of high risk, but the edge is too small and too uncertain to time the market with.

## A Record Low Was Not a Calm Market

There are three ways the index can be misread. The first is to take a low correlation for low risk. In the three months up to the record low of July 2024, the 50 largest shares each swung by about 25% a year, close to their average over the whole period. The index swung by only 10%, because the shares offset each other. A month later, on 5 August 2024, when traders rushed out of yen-funded trades after the Bank of Japan raised rates, the index jumped to 36 in a day. A low reading means the largest shares offset each other, and that can change within days.

The second is the one-month version of the index, which dips in every earnings season. In the first month of each quarter, when most companies report, options on single shares price their own news, and the one-month index stood about 14% below its own three-month average. The three-month index hardly shows it, which is why this test uses it.

The third is how the gap is measured. My basket may not match Cboe's exactly, so I measured it two more ways. All three show a smaller gap after 2016:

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

The size of the gap moves with the method. Measured against the volatility of the 50 shares held together instead of the whole S&P 500, it was about 14 points before 2017 and slightly negative after. With the one-month index it fell from about 4 points to zero. Every version shows a smaller gap after 2016 than before, so that part of the result holds, while the size of the premium in any one period depends on how it is measured.

## What This Means for a Portfolio Manager

From 2007 to 2025 implied correlation was a good gauge of the risk the market priced of its largest shares falling together, and it rose in the months when they did. On average it priced more correlation than followed, as the theory of a correlation risk premium predicts, and the three years when it fell short each held a sudden sell-off, which is the risk the premium pays for. The gap was clearly smaller from 2017 than before. Diversification lowers risk even when correlation rises, only by less, and the index shows how much less the market expects. For a portfolio manager that makes it a useful reading of how much of the market's risk sits in shares falling together, next to the VIX, more than a signal for timing the market, since a high reading added little to later returns beyond what the VIX said. A low reading did not mean calm either, as July 2024 showed. The series to watch is the gap between Cboe's three-month index and the correlation the largest shares then show: if it widens again for several years, the premium is back.

### Data and method

**Source:** Cboe's S&P 500 implied correlation indices, three months (COR3M, from 29 January 2007) and one month (COR1M, from 15 February 2007), the VIX, the S&P 500 and the S&P 500 Total Return, daily closes via FinancialModelingPrep; the S&P 500 members on each 31 December from 2006 to 2024, their daily prices and their yearly diluted share counts, also via FinancialModelingPrep. Data to 31 December 2025.

**How the series is built:** Cboe's [factsheet](https://cdn.cboe.com/resources/indices/documents/Cboe_USO_ImpliedCorrelation_0421_v2.0.2.pdf){:target="_blank"} describes the index as the expected average correlation of the 50 largest S&P 500 members by market value, from at-the-money implied volatilities of a constant maturity of three months (one month for COR1M), with the basket set on the trading day before. Cboe describes the index family in a factsheet of 2021; the data here starts in January 2007.

**What I did to it:** for the realised correlation I took the S&P 500 members on each 31 December, ranked them by closing price times diluted shares of the latest fiscal year, kept the 50 largest with one share class per company and held them through the next year, weighted by market value day by day. On each day, the correlation over the next 63 trading days comes from the same formula as the index: the realised volatility of the S&P 500 against those of the 50 members, from daily log returns. A member with returns on fewer than 95% of the window's days is left out of that window. The last 63 trading days of 2025 have no full window ahead. The statistics behind "chance" are in the chart notes: the gap on the first trading day of each quarter, so the windows do not overlap, and regressions with errors that allow for overlapping months.

**Limits:** the basket is my own reconstruction. The data has prices for about 70% of the members at the end of 2006, rising to all of them only from 2022, because many companies that later left the index are missing (Wachovia, Merrill Lynch and Wyeth among them). General Electric has no price at the end of 2006 either, so it is missing from the 2007 basket. Their places go to the next largest. Cboe resets its basket daily and uses at-the-money volatilities, which differ from the volatility of returns. The 19 years hold only about 75 separate quarters, and a few crises weigh heavily.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches Cboe's indices and the index members and calculates the correlation with its `get_implied_correlation` function. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Joost Driessen, Pascal Maenhout and Grigory Vilkov, [The Price of Correlation Risk: Evidence from Equity Options](https://doi.org/10.1111/j.1540-6261.2009.01467.x){:target="_blank"} (Journal of Finance, 2009), on why index options were dear next to options on their members; Robert Pollet and Mungo Wilson, [Average Correlation and Stock Market Returns](https://doi.org/10.1016/j.jfineco.2010.02.011){:target="_blank"} (Journal of Financial Economics, 2010), on correlation as a signal of market-wide risk; and Harry Markowitz, [Portfolio Selection](https://doi.org/10.2307/2975974){:target="_blank"} (Journal of Finance, 1952), where correlation entered portfolio risk.

{% include ft-charts-script.html %}
