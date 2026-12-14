---
title: "Buyback Yield History: What the Dividend Yield Leaves Out"
seo_title: "Buyback Yield History Since 1952"
date: 2027-11-11 15:00:00 +0100
last_modified_at: 2027-11-11
permalink: /articles/buyback-yield-history
excerpt: "The average dividend yield of US shares fell from 3.9% in 1952 to 1983 to 2.2% in 1984 to 2025. With the shares that companies retired on balance included, the payout went from 3.4% to 3.7%, or to just under 3% without the takeover wave of the 1980s."
description: "Buyback yield and dividend yield in the US since 1952: dividends fell from 3.9% to 2.2% of market value, the payout with net share retirement far less."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Companies can pay their shareholders with a dividend or by buying back shares. Anyone who only counts the dividend misses a large part of the money, and anyone who counts every buyback counts too much."
key_points:
  - "The US dividend yield averaged 3.9% from 1952 to 1983 and 2.2% from 1984 to 2025. With net share retirement included it was 3.4% and 3.7%, or just under 3% from 1991."
  - "From 1997 to 2025 US nonfinancial companies bought back $10.3 trillion of shares and sold $11.0 trillion of new ones."
  - "At 24 large US companies the median buyback since 2015 was 20% of the shares, but the median share count only fell by 11%."
cover:
  image: /assets/images/articles/buyback-yield-history/cover.jpg
  alt: "Still life of a laid table with a large pie decorated with a peacock's head, wings and tail, a roast bird, a cut lemon, bread, a pewter jug and a bowl of fruit."
  credit: "Pieter Claesz, Still Life with Peacock Pie, 1627, National Gallery of Art, Washington, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_Claesz,_Still_Life_with_Peacock_Pie,_1627,_NGA_132271.jpg"
  position: "50% 45%"
  creator: "Pieter Claesz"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

At the end of 2025 the dividend yield of American shares was 1.1%. At the end of 1982 it was 4.9%. From these two numbers it looks like shareholders get far less money out of their companies than they used to.

Is that true? Part of the fall comes from higher share prices, but companies also changed the way they pay. Since 1984 they have retired more shares than they sold in almost nine out of ten quarters. With that money included, the average payout went from 3.4% of market value in 1952 to 1983 to 3.7% in 1984 to 2025, while the dividend yield alone went from 3.9% to 2.2%. The takeovers of the 1980s lift that last average, and from 1991 it is just under 3%.

A buyback doesn't make shareholders richer by itself. Merton Miller and Franco Modigliani showed in [1961](https://doi.org/10.1086/294442){:target="_blank"} that, without taxes and other costs, the dividend policy of a company doesn't change what its shares are worth. But it does matter for anyone who wants to measure the payout, because the dividend yield leaves out a large part of it. I use the Federal Reserve's accounts of US companies from 1952, the S&P 500 from 2001 and the statements of 24 large companies, all up to the end of 2025.

## The Total Payout Fell Far Less Than the Dividend Yield

Until the early 1980s buying back shares was uncommon, partly because a company that traded in its own shares could be accused of manipulating the price. In November 1982 the American regulator adopted [Rule 10b-18](https://www.sec.gov/divisions/marketreg/r10b18faq0504.htm){:target="_blank"}, which protects companies from that accusation when they stay within limits on the timing, price and volume of their purchases. The dividend yield, and the same yield with the shares that companies retired minus the new ones they sold:

{% capture code_payout %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1951-01-01", end_date="2025-12-31", rounding=8)

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller = shiller[shiller.index.month % 3 == 0]
shiller.index = shiller.index.asfreq("Q")

# US nonfinancial companies, in millions of dollars per quarter
equity = economics.get_corporate_equity_issuance(period="quarterly").loc["1952Q1":]

yields = pd.DataFrame({
    "Dividends": shiller["Dividend"] / shiller["Price"],
    "Net retirement": -equity["Net Issuance"].rolling(4).sum() / equity["Market Value"],
}).loc["1952Q4":]
yields["With net retirement"] = yields["Dividends"] + yields["Net retirement"]

averages = pd.DataFrame({
    f"{start} to {end}": yields.loc[f"{start}Q1":f"{end}Q4"].mean()
    for start, end in [(1952, 1983), (1984, 2025), (1984, 1990), (1991, 2025)]
}).T
```
{% endcapture %}
{% include ft-chart.html id="bby-payout" src="/assets/data/article-charts.json" label="Dividend yield of US shares with and without net share retirement, 1952 to 2025" code=code_payout mcp="What were the net share issuance and the market value of US nonfinancial companies per quarter in 1984, 2007 and 2025, and what were the dividend and the price in Robert Shiller's US stock market data in December of those years?" %}

**The dividend yield nearly halved after 1983, while the average payout with net share retirement went from 3.4% to 3.7%.** Up to 1983 companies were net sellers of shares in most quarters, so the dividend was more than shareholders received on balance. After that it was the other way around.

Gustavo Grullon and Roni Michaely found in [Dividends, Share Repurchases, and the Substitution Hypothesis](https://doi.org/10.1111/1540-6261.00474){:target="_blank"} that companies paid for buybacks with money that would otherwise have raised the dividend. That fits with a total that moved much less than the dividend. The Federal Reserve also has its own dividend series for these companies, and with that one the total payout went up more, from 2.7% to 4.2%. The size of the change therefore depends on the series and the years you choose, but neither total was cut in half like the dividend yield.

## New Shares Were Worth as Much as the Buybacks

The word 'buyback' only covers part of this. When a company is taken over for cash, its shares disappear as well and the money ends up with shareholders. From 1997 the Federal Reserve shows the parts separately:

{% capture code_flows %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1997-01-01", end_date="2025-12-31", rounding=8)

# US nonfinancial companies, in millions of dollars per quarter
equity = economics.get_corporate_equity_issuance(period="quarterly")

flows = equity[["Repurchases", "Acquisitions", "Gross Issuance"]].groupby(equity.index.year).sum()
flows.columns = ["Buybacks", "Takeovers", "New shares"]

value = equity.loc[equity.index.quarter == 4, "Market Value"]
value.index = value.index.year
share_of_value = flows.div(value, axis=0)

total_in_trillions = flows.sum() / 1e6
```
{% endcapture %}
{% include ft-chart.html id="bby-flows" src="/assets/data/article-charts.json" label="Shares bought back, taken over and newly sold by US nonfinancial companies, 1997 to 2025" code=code_flows mcp="How much did US nonfinancial companies spend on share repurchases and on shares retired in acquisitions per year from 1997 to 2025, and how much did they raise with new shares?" %}

**From 1997 to 2025 companies bought back $10.3 trillion of shares and sold $11.0 trillion of new ones.** Takeovers retired another $9.1 trillion. On balance shareholders did receive money, and the amount is close to that of the takeovers.

These aren't the same companies, however. The new shares include listings on the stock exchange and the money that start-ups raise from venture capital, while most buybacks come from large companies that have been listed for years. Someone who owns the whole market is on both sides. Someone who owns only the large companies isn't, so it helps to look at those separately.

## Large Companies Bought a Fifth and Shrank by a Ninth

I take the companies that were in the Dow Jones Industrial Average at the end of 2015, so that the list doesn't depend on what happened afterwards. Six are left out, three because of mergers and break-ups and three because their fiscal year for 2025 ends in 2026. The shares they bought in ten years, and how much their share count really fell:

{% capture code_count %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

# the Dow at the end of 2015, without DD, GE, UTX, HD, NKE and WMT
tickers = [
    "AAPL", "AXP", "BA", "CAT", "CSCO", "CVX", "DIS", "GS", "IBM", "INTC", "JNJ", "JPM",
    "KO", "MCD", "MMM", "MRK", "MSFT", "PFE", "PG", "TRV", "UNH", "V", "VZ", "XOM",
]
toolkit = Toolkit(
    tickers, api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2015-01-01", end_date="2025-12-31", benchmark_ticker=None,
)

spent = -toolkit.get_cash_flow_statement().xs("Common Stock Purchased", level=1).T.astype(float)
shares = toolkit.get_income_statement().xs("Weighted Average Shares", level=1).T.astype(float)
prices = toolkit.get_historical_data(period="monthly")["Close"][tickers]

spent.index, shares.index = spent.index.year, shares.index.year
average_price = prices.groupby(prices.index.year).mean()

# the money spent each year divided by the average price of that year
bought_back = (spent / average_price).loc[2016:2025].sum() / shares.loc[2015]
fall_in_share_count = 1 - shares.loc[2025] / shares.loc[2015]

table = pd.DataFrame({"Bought back": bought_back, "Fall in share count": fall_in_share_count})
median = table.median()
```
{% endcapture %}
{% include ft-chart.html id="bby-count" src="/assets/data/article-charts.json" label="Shares bought back and the fall in the share count of 24 large US companies, 2015 to 2025" code=code_count mcp="For Apple, Microsoft, Chevron, Disney and Goldman Sachs, what were the common stock purchased in the cash flow statement and the weighted average shares in the income statement for each fiscal year from 2015 to 2025?" %}

**The median company bought back 20% of its shares, and its share count fell by 11%.** The rest went to replacing new shares, which companies give to their employees or use to pay for a takeover.

Apple is the exception that people usually have in mind. It spent $713 billion and its share count fell by 35%, as much as it bought. Microsoft spent $199 billion to get 9% fewer shares, while it bought 15%. Chevron bought back almost a quarter and ended up with 1% fewer, partly because it paid for the takeover of Hess in shares. Disney, which paid for a part of 21st Century Fox that way, even had more shares in 2025 than in 2015.

The money isn't necessarily wasted, as staff who are paid in shares would otherwise want a higher salary and a takeover adds a business. But to see how much larger your part of the company became, you need the share count and not the amount spent.

## After 2007 Buybacks Fell Four Times as Much as Dividends

Dividends and buybacks also behave differently over time. A company that cuts its dividend makes the news, whereas a buyback can be stopped without much attention. For the companies in the S&P 500 together:

{% capture code_sp500 %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="2001-01-01", end_date="2025-12-31", rounding=8)

# dividends and buybacks together, in index points over twelve months
index = economics.get_implied_equity_risk_premium(period="yearly", show_columns=["S&P 500", "Cash Flow"])
index.index = index.index.year

shiller = economics.get_shiller_stock_market_data().astype(float)
dividends = shiller.loc[shiller.index.month == 12, "Dividend"]
dividends.index = dividends.index.year

points = pd.DataFrame({"Dividends": dividends, "Buybacks": index["Cash Flow"] - dividends})
yields = points.div(index["S&P 500"], axis=0)

change_2007_to_2009 = points.loc[2009] / points.loc[2007] - 1
```
{% endcapture %}
{% include ft-chart.html id="bby-sp500" src="/assets/data/article-charts.json" label="Dividends and buybacks of the S&P 500, 2001 to 2025" code=code_sp500 mcp="What were the S&P 500 level and the cash flow in Damodaran's yearly implied equity risk premium data at the end of 2007, 2009 and 2025, and what was the December dividend in Robert Shiller's US stock market data in those years?" %}

**Between 2007 and 2009 buybacks fell by 78% and dividends by 19%.** So companies bought the most when the index was near its high and the least when it was far below it. A large part of that is simply a matter of cash, as profits collapsed and banks needed all the capital they had.

Buybacks have been larger than dividends in every year from 2004 onwards, except 2009. That makes the payout yield of the S&P 500 a less certain number than its dividend yield. At the end of 2007 it was 6.5%, and two years later 3.4%.

## With Share Retirement the Forecast Improves, up to a Point

A higher dividend yield has long been used as a sign of higher returns ahead, but [the forecasts it gave from 1988 were worse than the plain average](/articles/dividend-yield-predict-returns). Jacob Boudoukh and three co-authors argued in [On the Importance of Measuring Payout Yield](https://doi.org/10.1111/j.1540-6261.2007.01226.x){:target="_blank"} in 2007 that the dividend yield was the wrong yield to use, and that dividends plus net buybacks do predict returns. I make a forecast for each quarter with only the decades that had already ended by then:

{% capture code_forecast %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1951-01-01", end_date="2025-12-31", rounding=8)

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller = shiller[shiller.index.month % 3 == 0]
shiller.index = shiller.index.asfreq("Q")
equity = economics.get_corporate_equity_issuance(period="quarterly").loc["1952Q1":]

yields = pd.DataFrame({"Dividend yield": shiller["Dividend"] / shiller["Price"]}).loc["1952Q1":]
yields["With net retirement"] = (
    yields["Dividend yield"] - equity["Net Issuance"].rolling(4).sum() / equity["Market Value"]
)
yields = yields.loc["1952Q4":]

# the return after inflation over the next ten years, with dividends
wealth = shiller.loc["1952Q4":, "Real Total Return Price"]
next_ten_years = ((wealth.shift(-40) / wealth) ** (1 / 10) - 1).dropna()

forecasts = {}
for quarter in next_ten_years.loc["1988Q1":].index:
    known = next_ten_years.loc[: quarter - 40]
    forecasts[quarter] = {"Plain average": known.mean()}
    for name in yields:
        slope, start = np.polyfit(yields.loc[known.index, name], known, 1)
        forecasts[quarter][name] = start + slope * yields.loc[quarter, name]
forecasts = pd.DataFrame(forecasts).T

misses = forecasts.sub(next_ten_years.loc["1988Q1":], axis=0).abs()
average_miss = misses.mean()
miss_to_2003, miss_from_2004 = misses.loc[:"2003Q4"].mean(), misses.loc["2004Q1":].mean()
```
{% endcapture %}
{% include ft-chart.html id="bby-forecast" src="/assets/data/article-charts.json" label="Forecasts of the ten-year return on US shares from the dividend yield and the yield with net share retirement" code=code_forecast mcp="Using the quarterly net share issuance and market value of US nonfinancial companies and Robert Shiller's US stock market data, what were the dividend yield, the yield with net share retirement and the real total return price in March 1988, March 2000 and December 2015, and what was that price ten years later?" %}

The dividend yield missed by 7.2 percentage points a year on average, and nearly always because it was too low. It read every fall in the yield as a sign of expensive shares. **With net share retirement included the average miss is 4.0 points, and the forecast is no longer too low all the time.** It did have a bad start: in 1988 and most of 1989, at the end of a wave of takeovers, it expected more than 20% a year where about 15% followed.

That supports the paper, but only partly. The plain average of past decades missed by 4.6 points, so the gain over knowing nothing about yields is small. For the quarters from 2004, which are mostly after the paper, the plain average was even slightly better. Those hold just over two decades of data, so it could simply be chance.

## Seven Years Carry Much of the Result

The total payout was 7.3% on average from 1984 to 1990, far higher than before or after it. These were the years of the [leveraged buyouts and hostile takeovers](https://doi.org/10.1257/jep.15.2.121){:target="_blank"}, in which whole companies were bought with borrowed money. Without those seven years, the average from 1991 to 2025 is just under 3% instead of 3.7%. That is below the 3.4% of before 1984, although still much closer to it than the dividend yield of 1.9%.

The second trap is to add all buybacks to the dividend. For the S&P 500 that gives an average yield of 4.4% from 2001 to 2025, of which 2.6% is buybacks. But this is before any new shares, and the previous sections show how many of those there are.

The third is counting the same thing twice. Fewer shares raise the earnings per share, so the [growth of earnings per share](/articles/earnings-growth-vs-gdp-growth) already has the buybacks in it. If you add the payout yield to that growth, you count them again.

## What This Means for a Return Assumption

The long-term return on shares is usually built up from a yield, a growth rate and a change in valuation. There are two ways to do the first two that are both right: the dividend yield with the growth per share, or the net payout yield with the growth of all earnings together. At the end of 2025 the first starts from 1.1% and the second from 1.6%, and the growth rate should be lower in the second by about the same difference. I prefer the second one, as it makes you say out loud what you assume about the number of shares.

For a single company I would look at the share count over five or ten years before the amount spent on buybacks. If the count hasn't moved, the buyback was mostly a way to pay employees or sellers of other companies, and it belongs with the costs.

Both yields were low at the end of 2025 compared with their own history, so buybacks don't explain away the low dividend yield of that moment. Over the past forty years they do explain much of the fall. What would change this picture is a long period in which new shares outweigh the retired ones again, as in the 1970s. Then the dividend yield would be too high instead of too low.

### Data and method

**Source:** share issuance, retirement and market value of US nonfinancial companies are from the Federal Reserve's [Financial Accounts of the United States](https://www.federalreserve.gov/releases/z1/){:target="_blank"} (Z.1), from 1952, with the detail from 1997 in [Equity Issuance and Retirement](https://www.federalreserve.gov/releases/efa/efa-project-equity-issuance-retirement.htm){:target="_blank"}. Dividends, prices and returns come from Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, and the buybacks of the S&P 500 from [Aswath Damodaran](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/implpr.html){:target="_blank"}. Company statements and prices are from FinancialModelingPrep. Everything runs to 31 December 2025.

**How the series is built:** net retirement is the value of shares bought back or taken over for cash, minus the value of new shares sold, over four quarters and divided by the market value at the end of the last one. The Federal Reserve counts listed and private companies and leaves out banks and insurers, while the dividend yield is that of the S&P Composite.

**What I did to it:** quarterly figures before 1952 are yearly totals, so the first yield is that of the fourth quarter of 1952. The buybacks of the S&P 500 are Damodaran's total payout minus Shiller's dividends. Shares bought by each company are the money spent in a year divided by the average of the month-end prices in that year. The forecasts fit a straight line between the yield and the return after inflation over the next ten years.

**Limits:** before 1997 the accounts don't separate buybacks from takeovers. The 24 companies are large and American, and they were successful enough to be in the Dow in 2015. The ten-year returns overlap, so the test holds fewer than four separate decades. Taxes and trading costs are left out.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has these sources in its [Economics module](/projects/financetoolkit/docs/economics) and the company figures in its [statements and ratios](/projects/financetoolkit/docs/ratios). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Merton Miller and Franco Modigliani, [Dividend Policy, Growth, and the Valuation of Shares](https://doi.org/10.1086/294442){:target="_blank"} (Journal of Business, 1961). Jacob Boudoukh, Roni Michaely, Matthew Richardson and Michael Roberts, [On the Importance of Measuring Payout Yield](https://doi.org/10.1111/j.1540-6261.2007.01226.x){:target="_blank"} (Journal of Finance, 2007). The Federal Reserve's note on [Equity Issuance and Retirement by Nonfinancial Corporations](https://www.federalreserve.gov/econres/notes/feds-notes/equity-issuance-and-retirement-by-nonfinancial-corporations-20170616.htm){:target="_blank"} (2017) explains how the detail is measured.

{% include ft-charts-script.html %}
