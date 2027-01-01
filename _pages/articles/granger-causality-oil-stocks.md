---
title: "Oil and Stocks Tested: A Forecast That Stopped in 2003"
seo_title: "Granger Causality Between Oil and Stocks, 1960 to 2025"
date: 2038-06-22 15:00:00 +0200
last_modified_at: 2038-06-22
permalink: /articles/granger-causality-oil-stocks
excerpt: "From 1986 to 2003, US shares returned about 0.8 percentage points less in the month after oil rose 10%, and nine other markets showed the same. After the study that found it, the pattern was gone in all ten."
description: "Granger causality between oil and stocks, 1960 to 2025: a rise in oil came before weaker share returns from 1986 to 2003, and not after. Tested in ten markets."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "In 2003, three economists in Rotterdam found that the price of oil told you something about next month's stock market. Over two more decades of data, the question is whether it still did, and whether the stock market told you something about oil."
key_points:
  - "From 1986 to April 2003, the S&P 500 returned about 0.8 percentage points less in the month after oil rose 10%, close to the 0.9 points the original study found for the US."
  - "From May 2003 to 2025 that gap was gone in all ten stock markets tested, already in the five years before the financial crisis. In the US and most other markets, the change is too large to be chance."
  - "After 2003 the lead ran the other way, from shares to oil, but only in the crashes of 2008 and 2020: without those 12 months it disappears."
cover:
  image: /assets/images/articles/granger-causality-oil-stocks/cover.jpg
  alt: "Black and white photograph of the Lucas gusher at Spindletop, Texas, in January 1901: a column of oil rising from the top of a wooden derrick, with a few men standing at its foot."
  credit: "The Lucas gusher at Spindletop, Beaumont, Texas, 10 January 1901, photograph by John Trost, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Lucas_gusher.jpg"
  position: "50% 40%"
  creator: "John Trost"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In October 2003, three economists at Erasmus University Rotterdam reported that the price of oil predicted the stock market. Over thirty years of monthly data, Gerben Driesprong, Ben Jacobsen and Benjamin Maat found that shares tended to do worse in the month after oil had risen, and better after it had fallen, in 12 of the 18 developed markets they tested.[^djmwp] When the paper appeared in the Journal of Financial Economics in 2008, its abstract put it plainly: "A rise in oil prices drastically lowers future stock returns."[^djm]

Does the price of oil help forecast the stock market? For most of the years they studied, it did. From 1986 to April 2003, US shares returned about 0.8 percentage points less in the month after oil rose 10%, and the nine other markets I tested showed the same. After their data ended, the pattern was gone in all ten. Over the whole span from 1960 to 2025, neither series told you much about the next month of the other.

That is what the textbook would expect. In an efficient market, a price that everyone can see should not tell you next month's return, and a pattern that is found and published tends to shrink afterwards. The test used here measures forecasting. It says whether one series ran ahead of the other, and nothing about whether oil moved shares. How oil and shares moved together within the same month is a separate question, which I looked at in [Do Rising Oil Prices Hurt Stocks?](/articles/oil-prices-and-stock-returns). I use the World Bank's monthly price of crude oil from 1960, and the month-end closes of the S&P 500 and nine other stock market indices, up to December 2025.

## Over 66 Years, Neither Series Forecast the Other

The test comes from Clive Granger. In 1969 he proposed to call one series a cause of another when its past helps predict the other better than the other's own past does.[^granger] It is a statement about forecasts: if last month's change in the oil price improves a forecast of this month's share return, oil is said to "Granger-cause" shares, whatever the real chain of events behind it.

There were good reasons to expect oil to run ahead. James Hamilton had shown in 1983 that rises in the oil price came before most US recessions after the Second World War.[^ham] Driesprong, Jacobsen and Maat argued that investors were slow to take in what a change in the oil price meant for the economy, so the market only caught up over the following weeks.

A simple way to see whether one series ran ahead is the correlation between this month's change in one and next month's change in the other. A correlation of zero means that the first month says nothing about the second. Over the whole span, both correlations were close to zero, and the two periods since 1986 pointed in opposite directions:

{% capture code_periods %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Econometrics, Economics, Toolkit

economics = Economics(start_date="1959-12-01", end_date="2025-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")["Crude oil average"].astype(float).pct_change()

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1959-12-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

shares = toolkit.get_historical_data(period="monthly")["Return"]

data = pd.DataFrame({"Oil": oil, "Shares": shares}).dropna()
data["Shares next month"] = data["Shares"].shift(-1)
data["Oil next month"] = data["Oil"].shift(-1)

periods = {"1960 to 1985": ("1960-01", "1985-12"), "1986 to April 2003": ("1986-01", "2003-04"), "May 2003 to 2025": ("2003-05", "2025-11"), "1960 to 2025": ("1960-01", "2025-11")}
correlations = pd.DataFrame({
    name: {
        "Oil, then shares": data.loc[start:end, "Oil"].corr(data.loc[start:end, "Shares next month"]),
        "Shares, then oil": data.loc[start:end, "Shares"].corr(data.loc[start:end, "Oil next month"]),
    }
    for name, (start, end) in periods.items()
}).T

econometrics = Econometrics(data=data.loc["1986-01":"2003-05", ["Oil", "Shares"]], changes="none")

granger = econometrics.get_granger_causality(max_lag=1)
```
{% endcapture %}
{% include ft-chart.html id="gco-periods" src="/assets/data/article-charts.json" label="Correlation of this month's oil price change with next month's S&P 500 return, and the other way round, by period, 1960 to 2025" code=code_periods mcp="Using the World Bank monthly crude oil price (the average of Brent, Dubai and WTI) and the monthly S&P 500, does a Granger causality test with one lag find that oil helps forecast shares, or shares help forecast oil, from January 1986 to May 2003?" %}

**From 1960 to 2025 as a whole, a month of oil said almost nothing about the next month of shares, and a month of shares almost nothing about the next month of oil.** The correlations were -0.04 and 0.07, small enough to be chance.

The average hides two periods that cancel out. From 1986 to 2003, a rise in oil came before weaker shares. From 2003, shares ran slightly ahead of oil instead. The next sections take them one at a time.

## From 1986 to 2003, Dearer Oil Came Before Weaker Shares

The measure that answers the paper's question is how much lower next month's return was after a rise in the oil price. From 1986, when the price of oil halved as Saudi Arabia raised its output, it was clearly negative. It stayed there until the end of the paper's data, and in later years it went the other way:

{% capture code_roll %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Econometrics, Economics, Toolkit

economics = Economics(start_date="1959-12-01", end_date="2025-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")["Crude oil average"].astype(float).pct_change()

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1959-12-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

shares = toolkit.get_historical_data(period="monthly")["Return"]

data = pd.DataFrame({"Oil": oil, "Shares": shares}).dropna()
data["Shares next month"] = data["Shares"].shift(-1)
data = data.loc["1973-10":"2025-11"].dropna()

# the slope of next month's return on this month's oil price change, times 10%
periods = {"1973 to 1985": ("1973-10", "1985-12"), "1986 to April 2003": ("1986-01", "2003-04"), "May 2003 to 2025": ("2003-05", "2025-11")}
by_period = {}
for name, (start, end) in periods.items():
    econometrics = Econometrics(data=data.loc[start:end, ["Shares next month", "Oil"]], changes="none")
    by_period[name] = econometrics.get_ols(dependent_ticker="Shares next month", independent_tickers="Oil", cov_type="HC1")

since_1986 = data.loc["1986-01":]
windows = [since_1986.iloc[i - 120:i] for i in range(120, len(since_1986) + 1)]
ten_years = pd.Series(
    [0.10 * window["Oil"].cov(window["Shares next month"]) / window["Oil"].var() for window in windows],
    index=[window.index[-1] + 1 for window in windows],
)
```
{% endcapture %}
{% include ft-chart.html id="gco-roll" src="/assets/data/article-charts.json" label="Next month's S&P 500 return after a 10 percent rise in the oil price, over ten-year windows from 1996 to 2025 and by period since 1973" code=code_roll mcp="Using the World Bank monthly crude oil price and the monthly S&P 500, does a Granger causality test with one lag find that the oil price change helps forecast the S&P 500 return from October 1973 to December 1985, from January 1986 to May 2003 and from May 2003 to December 2025?" %}

**From 1986 to April 2003, the S&P 500 returned about 0.8 percentage points less in the month after oil rose 10%.** That is close to what Driesprong, Jacobsen and Maat found for the US over their whole sample, about 0.9 points, with other oil prices and an index that includes dividends.[^djmwp] It is also too large to be chance. For a market that returned a little under 1% in the average month, it is a big gap. Over the paper's whole window, from October 1973, the gap in my data was smaller, about 0.3 points, and could be chance. The World Bank's price barely moved before the mid-1980s, for reasons I come back to below, so the clear result in this data starts in 1986.

After April 2003 the gap was gone. Over the rest of the data to 2025, a 10% rise in oil came before a return that was about 0.4 points higher, a difference that could simply be chance. It was gone before the financial crisis too: in the five years from the end of their data to the summer of 2008, a rise in oil said nothing about next month's shares. The change from the first period to the second is too large to be chance as well. The ten-year windows only turn at 2008 because until then each still holds mostly years from before 2003. Once the crash months enter them they turn positive, and in the windows that end in the 2020s the gap was close to zero.

## Nine Other Markets Showed the Same Turn

The paper's strongest point was that the pattern showed up in many countries at once, which makes it harder to put down to chance in one market. The same holds in this data, in both directions. Before May 2003, every one of ten markets did worse in the month after oil rose, and after it, none did:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Econometrics, Economics, Toolkit

economics = Economics(start_date="1959-12-01", end_date="2025-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")["Crude oil average"].astype(float).pct_change()

indices = ["^GSPC", "^FTSE", "^GDAXI", "^FCHI", "^AEX", "^SSMI", "^N225", "^HSI", "^GSPTSE", "^AXJO"]
toolkit = Toolkit(indices, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1959-12-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

returns = toolkit.get_historical_data(period="monthly")["Return"]

result = {}
for index in indices:
    data = pd.DataFrame({"Oil": oil, "Shares": returns[index]}).dropna()
    data["Shares next month"] = data["Shares"].shift(-1)
    result[index] = {}
    for name, (start, end) in {"1986 to April 2003": ("1986-01", "2003-04"), "May 2003 to 2025": ("2003-05", "2025-11")}.items():
        econometrics = Econometrics(data=data.loc[start:end, ["Shares next month", "Oil"]].dropna(), changes="none")
        result[index][name] = econometrics.get_ols(dependent_ticker="Shares next month", independent_tickers="Oil", cov_type="HC1")
```
{% endcapture %}
{% include ft-chart.html id="gco-markets" src="/assets/data/article-charts.json" label="Next month's stock market return after a 10 percent rise in the oil price, in ten markets, 1986 to April 2003 and May 2003 to 2025" code=code_markets mcp="Using the World Bank monthly crude oil price and the monthly FTSE 100, DAX, Nikkei 225 and S&P/TSX, does a Granger causality test with one lag find that the oil price change helps forecast the return of each index from May 2003 to December 2025?" %}

**Before May 2003 all ten markets returned less in the month after oil rose, and in six of them the gap was too large to be chance. After it, none of them did.** The gaps were largest in Germany and Japan, at more than 1 percentage point after a 10% rise in oil. Hong Kong was the one market where the gap was close to zero. In most of the markets the change from the first period to the second is too large to be chance.

That the pattern faded everywhere at about the same time fits what has been found for many other patterns in share returns. David McLean and Jeffrey Pontiff followed 97 of them and found that their returns were on average 58% lower after the paper that described them was published.[^mp] A pattern that traders can exploit tends to be traded away. It can also fade because the world changed. Hamilton found that the rise in oil up to 2008 came from strong demand meeting world output that had stopped growing, where the earlier shocks had come from cuts in supply, so a rise in oil came together with a strong world economy.[^ham09] The data shows the timing, and it can't tell the two apart.

## After 2003, Shares Led Oil Only in Two Crashes

In the later years the lead ran the other way. This month's S&P 500 return helped forecast next month's change in the price of oil, with a correlation of about 0.2, measured on month-end prices of the oil future traded in New York. That is just about too large to be chance. It came from a few very large months, in the months after Lehman Brothers failed in September 2008 and in the pandemic of 2020:

{% capture code_crashes %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC", "CL=F"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-05-01", end_date="2020-07-31", benchmark_ticker=None, enforce_source="YahooFinance")

returns = toolkit.get_historical_data(period="monthly")["Return"]

crash_2008 = returns.loc["2008-06":"2009-06"]
crash_2020 = returns.loc["2020-01":"2020-07"]
```
{% endcapture %}
{% include ft-chart.html id="gco-crashes" src="/assets/data/article-charts.json" label="Monthly change of the S&P 500 and the WTI crude oil future, June 2008 to June 2009 and January to July 2020" code=code_crashes mcp="What were the monthly returns of the S&P 500 (^GSPC) and the WTI crude oil future (CL=F) from June 2008 to June 2009 and from January to July 2020?" %}

**Three times, a large month for shares was followed by an even larger month for oil in the same direction: after the fall of September 2008, the fall of February 2020 and the rise of April 2020.** In April 2020 the S&P 500 rose 13%, and in May the oil future rose 88%. Oil did not simply follow shares, though. It fell in January 2020 while shares were flat, and it rose in February 2009 while shares were still falling.

My reading is that both markets reacted to the same news about the world economy, and that in those months oil moved further, because its price depends on what tankers and storage tanks can hold. In the spring of 2020 the tanks were filling up, and the expiring contract briefly traded below zero. The data shows the order in which they moved, and I can't read the reason from it.

## Where It Misleads: Average Prices and a Dozen Months

Two choices decide how large the lead of shares over oil looks, and both push it up. The first is the price of oil used. The World Bank's price is an average over the month, and the average of next month still holds the oil moves made in the last weeks of this month. Set against this month's share return, it shows a lead that is partly a matter of arithmetic. The second is which months are counted:

{% capture code_lead %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Econometrics, Economics, Toolkit

economics = Economics(start_date="2003-04-01", end_date="2025-12-31")

average_oil = economics.get_commodity_prices(commodity="Crude oil average")["Crude oil average"].astype(float).pct_change()

toolkit = Toolkit(["^GSPC", "CL=F"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2003-04-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

returns = toolkit.get_historical_data(period="monthly")["Return"]

crashes = list(pd.period_range("2008-09", "2009-03", freq="M")) + list(pd.period_range("2020-02", "2020-06", freq="M"))
futures = pd.DataFrame({"Shares": returns["^GSPC"], "Oil next month": returns["CL=F"].shift(-1)}).loc["2003-05":"2025-11"]
averages = pd.DataFrame({"Shares": returns["^GSPC"], "Oil next month": average_oil.shift(-1)}).loc["2003-05":"2025-11"]

lead = {
    "Monthly average oil price": averages["Shares"].corr(averages["Oil next month"]),
    "Month-end oil future": futures["Shares"].corr(futures["Oil next month"]),
    "Month-end future, without April 2020": futures.drop(pd.Period("2020-04", "M"))["Shares"].corr(futures.drop(pd.Period("2020-04", "M"))["Oil next month"]),
    "Month-end future, without the 12 crash months": futures.drop(crashes)["Shares"].corr(futures.drop(crashes)["Oil next month"]),
}

econometrics = Econometrics(data=returns.loc["2003-04":"2025-12"], changes="none")

granger = econometrics.get_granger_causality(max_lag=1)
```
{% endcapture %}
{% include ft-chart.html id="gco-lead" src="/assets/data/article-charts.json" label="Correlation of this month's S&P 500 return with next month's oil price change, May 2003 to 2025, by the oil price used and the months left out" code=code_lead mcp="Does the S&P 500 (^GSPC) help forecast the WTI crude oil future (CL=F) in a Granger causality test with one monthly lag from May 2003 to December 2025?" %}

**With the monthly average price of oil, the correlation was about 0.3. With month-end prices it was 0.2, and without the 12 months of the two crashes it was close to zero.** Leaving out April 2020 alone took almost a third of it away. A lead that lives in a dozen months out of about 270 says something about how markets behaved in those crashes. It is no rule for the months in between.

Another trap is the span of the data, and this one works against the original finding. From October 1973 to 1985, the years in which the paper found its pattern too, my data shows almost nothing. Most oil was then sold at official prices that changed only now and then, and the World Bank's price moved by less than half a percent in about a third of those months, while the paper used a market price that moved every month. With the World Bank data the test simply has little to work with before the mid-1980s, so I would not read the quiet 1970s as evidence against the paper.

The last trap is choice. A test like this can be run with one month of lags or twelve, on averages or month-end prices, in any period that looks interesting, and some of those runs will show a lead by chance. I kept to one lag and to the split the paper itself gives, the end of its data in April 2003, and checked the result in ten markets. The start in 1986 is my own choice, for the reason above: over the paper's whole window from 1973, the result in this data could be chance.

## What This Means for a Macro Forecaster

I would not use last month's oil price as a signal for next month's stock market. It worked from 1986 to 2003, in the US and in nine other markets, and after 2003 it was gone in every one of them. The textbook view held up. A forecast that anyone could make from a public price did not last once it was known. Oil still matters for shares within the same month. When the Arab oil embargo of 1973 and Iraq's invasion of Kuwait in 1990 cut the supply of oil, US share prices fell, and that is where an oil stress test belongs.

The lead of shares over oil after 2003 is more useful as a description of crashes than as a forecast. In 2008 and in 2020, a few of the largest months for shares were followed by even larger months for oil. In the other months, shares said nothing about next month's oil.

For anyone testing a lead between two markets, the checks that changed the result here are cheap to run: test both directions, use month-end prices instead of monthly averages, split the data at the end of the sample the idea was found in, and rerun it without the largest months. What would change my mind is a period after 2003 of at least ten years in which a rise in oil again came before weaker shares in most markets, with month-end prices and without a crash to carry it.

[^djmwp]: [Gerben Driesprong, Ben Jacobsen and Benjamin Maat, Striking Oil: Another Puzzle?, ERIM Report Series ERS-2003-082-F&A, Erasmus University Rotterdam, October 2003](https://repub.eur.nl/pub/1017/ERS%20082%20Jacobsen.pdf){:target="_blank"}
[^djm]: [Gerben Driesprong, Ben Jacobsen and Benjamin Maat, Striking Oil: Another Puzzle?, Journal of Financial Economics 89(2), 2008](https://doi.org/10.1016/j.jfineco.2007.07.008){:target="_blank"}
[^granger]: [C. W. J. Granger, Investigating Causal Relations by Econometric Models and Cross-spectral Methods, Econometrica 37(3), 1969](https://doi.org/10.2307/1912791){:target="_blank"}
[^ham]: [James D. Hamilton, Oil and the Macroeconomy since World War II, Journal of Political Economy 91(2), 1983](https://doi.org/10.1086/261140){:target="_blank"}
[^ham09]: [James D. Hamilton, Causes and Consequences of the Oil Shock of 2007-08, Brookings Papers on Economic Activity, Spring 2009](https://www.brookings.edu/articles/causes-and-consequences-of-the-oil-shock-of-2007-08/){:target="_blank"}
[^mp]: [R. David McLean and Jeffrey Pontiff, Does Academic Research Destroy Stock Return Predictability?, Journal of Finance 71(1), 2016](https://doi.org/10.1111/jofi.12365){:target="_blank"}

### Data and method

**Source:** the World Bank's monthly price of crude oil (Commodity Price Data, the Pink Sheet), the average of Brent, Dubai and West Texas Intermediate in US dollars, from January 1960. Month-end closes of the S&P 500 from 1960, the FTSE 100, Nikkei 225 and S&P/TSX from 1986, the Hang Seng, DAX, CAC 40, SMI, AEX and S&P/ASX 200 from their first month of data between 1987 and 1992, and the NYMEX WTI front-month future from September 2000, via Yahoo Finance. All data runs to 31 December 2025.

**How the series is built:** every change is from one month to the next. The oil price is an average over the month, the indices and the future are closing prices on the last trading day of the month. The indices are price indices in local currency, without dividends. The future rolls to the next contract each month.

**What I did to it:** each test pairs this month's change in one series with next month's change in the other. The Granger test uses one lag of both series, the slope a regression of next month's return on this month's oil price change with errors that allow for uneven volatility. The ten-year windows hold 120 months each. The split at May 2003 is the first month after the paper's data ended. The change in the slope between the two periods is tested with an interaction term in one regression from 1986 to 2025. The crash months are September 2008 to March 2009 and February to June 2020. When I say a result could be chance or is too large to be chance, I mean a t-value, or the F-test's p-value, below or above the usual 5% level. The values are in the notes of the charts.

**Limits:** the paper used month-end prices of Arab Light crude and MSCI indices with dividends, so my numbers for its period differ from its own, most of all before 1986. A lead found in monthly data says nothing about what happens within the month, and the Granger test measures whether a forecast improves. It says nothing about what causes what. With one sample of oil prices, the markets are not independent tests: a shock to oil reached all of them at once.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which fetches the World Bank oil price and the index prices and runs the [Granger causality test](/projects/financetoolkit/docs/econometrics/granger-causality) and the regressions. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Driesprong, Jacobsen and Maat's [working paper of 2003](https://repub.eur.nl/pub/1017/ERS%20082%20Jacobsen.pdf){:target="_blank"}, with the results for all 18 markets, the sectors and a trading rule. R. David McLean and Jeffrey Pontiff, [Does Academic Research Destroy Stock Return Predictability?](https://doi.org/10.1111/jofi.12365){:target="_blank"} (Journal of Finance, 2016), on what happens to patterns in returns after they are published. On this site, [The Size Effect After Its Discovery](/articles/small-cap-effect), on another pattern that faded once it was known.

{% include ft-charts-script.html %}
