---
title: "Tobin's Q Tested: Stock Prices Against Replacement Cost"
seo_title: "Tobin's Q History: Market Value to Replacement Cost Since 1951"
date: 2029-12-04 15:00:00 +0100
last_modified_at: 2027-10-28
permalink: /articles/tobins-q-history
excerpt: "At the end of 2025 the shares of American companies were worth more than twice what it would cost to replace everything they own, net of debt. Until 2009 a Tobin's Q above 1 always came back down, mostly because the companies grew. Since then it hasn't."
description: "Tobin's Q tested on US data from 1951 to 2025: what followed a ratio above or below 1 for share prices, company investment and returns, and why it reached 2.25."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "James Tobin expected companies to invest more when the stock market values them above the cost of their assets. They still do, but since 2002 far less than before."
key_points:
  - "Up to 2001 a high Q went away because companies grew: in the next ten years their net worth almost doubled after inflation, while their shares hardly rose."
  - "Companies still invest more when Q is high, but since 2002 they have invested about a third less of their capital each year than before."
  - "Assets missing from the books explain only a small part of today's high Q: the gap is about ten times all the software and research that is counted."
cover:
  image: /assets/images/articles/tobins-q-history/cover.jpg
  alt: "Black and white photo of two smiling welders in front of the steel hull of a ship, both making a V sign."
  credit: "Roger Smith, Electric welders at work on the Liberty ship SS Frederick Douglass, Baltimore, May 1943, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Electric_welders_at_work_on_the_Liberty_ship_USS_Frederick_Douglass_(1943).jpg"
  position: "50% 45%"
  creator: "Roger Smith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of 2025 the shares of American companies outside finance were worth 2.25 times their net worth, which is everything those companies own minus their debts. What they own is counted at what it would cost to buy it again today. The ratio is called Tobin's Q, after the economist James Tobin, and in 1982 it was below a third.

A Q of 1 means the shares are worth exactly the net worth. Should Q return there? Until 2009 a Q above 1 always came back down, and up to 2001 shares bought at a high Q earned far less over the next ten years than shares bought at a low one. Since the summer of 2009 it has stayed above 1. Companies still invest more when Q is high, only less than they used to.

The idea matters because it values a stock market without looking at profits or interest rates. If a company costs more on the stock exchange than it would cost to build, somebody should start building. I test that on the combined balance sheet of all US nonfinancial companies from the end of 1951 to the end of 2025.

## Q Is Close to Its Highest Since 1951

Tobin used the letter q in a [paper of 1969](https://ideas.repec.org/a/mcb/jmoncb/v1y1969i1p15-29.html){:target="_blank"} for 'the value of capital relative to its replacement cost'. Replacement cost is what it would take to buy the same buildings, machines and stocks of goods again, which can be far from what they once cost. The ratio since 1951:

{% capture code_level %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1951-10-01", end_date="2025-12-31", rounding=8)

# the market value of the shares divided by net worth at replacement cost, nonfinancial companies
q = economics.get_aggregate_tobins_q_ratio("United States", period="quarterly")["United States"]

# shares plus debts divided by all assets, closer to Tobin's own definition
whole = economics.get_aggregate_tobins_q_ratio("United States", period="quarterly", include_debt=True)["United States"]

lowest, highest = q.idxmin(), q.idxmax()
last_below_1 = q[q < 1].index[-1]
share_below_1 = (q < 1).mean()
average_to_2001, average_from_2002 = q.loc[:"2001Q4"].mean(), q.loc["2002Q1":].mean()
```
{% endcapture %}
{% include ft-chart.html id="tbq-level" src="/assets/data/article-charts.json" label="Tobin's Q of US nonfinancial companies, 1951 to 2025" code=code_level mcp="What was the aggregate Tobin's Q ratio of US nonfinancial companies in the second quarter of 1982, the first quarter of 2000, the first quarter of 2009 and the fourth quarter of 2025, for shares against net worth and with debt included?" %}

**Q was lowest in 1982, at about 0.3, and close to its highest at the end of 2025, at 2.25.** An investor in 1982 could have bought all these companies for less than a third of what their possessions would cost, net of debt.

The benchmark of 1 comes from the theory: in an economy that grows steadily, Tobin wrote, normal investment is 'compatible with q = 1'. He didn't say a stock market has to be there all the time, and up to 2001 Q was mostly below it. Stephen Wright found the same in data back to 1900, a ['systematic tendency'](https://ideas.repec.org/a/bla/revinw/v50y2004i4p561-584.html){:target="_blank"} for Q to stay below 1.

## A High Q Came Down Because Companies Grew

Q can go back to 1 in two ways: share prices can fall, or the assets can grow. Tobin was mostly interested in the second. When the market values a factory at more than it costs to build, it pays to build another, and every new one brings the ratio down a little. To see which of the two happened, I follow share values and net worth over the ten years after a Q below and above 1:

{% capture code_moves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1951-10-01", end_date="2025-12-31", rounding=8)

q = economics.get_aggregate_tobins_q_ratio("United States", period="quarterly")["United States"]
balance_sheet = economics.get_corporate_balance_sheet(period="quarterly")

# consumer prices in the last month of each quarter
shiller = economics.get_shiller_stock_market_data().astype(float)
prices = shiller.loc[shiller.index.month % 3 == 0, "Consumer Price Index"]
prices.index = prices.index.asfreq("Q")

real = balance_sheet[["Equity", "Net Worth", "Fixed Assets"]].div(prices, axis=0)
next_ten_years = (real.shift(-40) / real - 1).dropna()
start = q.loc[next_ten_years.index]

all_starts = next_ten_years.groupby(start < 1).mean()
up_to_2001 = next_ten_years.loc[:"2001Q4"].groupby(start < 1).mean()
```
{% endcapture %}
{% include ft-chart.html id="tbq-moves" src="/assets/data/article-charts.json" label="Change in share value and net worth in the ten years after a low and a high Tobin's Q" code=code_moves mcp="What were the market value of equity, the net worth and the consumer price index for US nonfinancial companies in the corporate balance sheet at the end of 1968, 1978, 1982 and 1992?" %}

**Up to 2001, when Q started above 1, net worth almost doubled over the next ten years after inflation, while the value of the shares rose by less than a tenth.** So high readings disappeared because the companies grew into their share price. After a Q below 1 it was the other way around: the shares more than doubled, while net worth grew much less.

Not all of that growth is new factories, as net worth also rises when land gets more expensive, but buildings, equipment and software alone point the same way. From 2002 the pattern broke: the shares grew faster than the assets, so Q moved further above 1.

## Companies Do Follow Q, at a Lower Level

Tobin's sentence about investment is careful: the rate of investment 'should be related, if to anything, to q'. To test it I use net investment, which is what companies spend on buildings, equipment and intellectual property minus what wears out in the same year, as a share of what they already have. I compare it with Q a year earlier:

{% capture code_invest %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Economics

economics = Economics(start_date="1951-10-01", end_date="2025-12-31", rounding=8)

q = economics.get_aggregate_tobins_q_ratio("United States", period="quarterly")["United States"]
balance_sheet = economics.get_corporate_balance_sheet(period="quarterly")

# investment and depreciation are at an annual rate, so this is a share of the stock per year
stock = balance_sheet["Fixed Assets"].shift(1)
rates = balance_sheet[["Gross Fixed Investment", "Depreciation"]].div(stock, axis=0).rolling(4).mean()
rates["Net Investment"] = rates["Gross Fixed Investment"] - rates["Depreciation"]
rates["Q"] = np.log(q.shift(4))
rates = rates.dropna()

# the link between Q and net investment up to 2001, carried on after it
until_2001 = rates.loc[:"2001Q4"]
slope, level = np.polyfit(until_2001["Q"], until_2001["Net Investment"], 1)
implied = level + slope * rates["Q"]

averages = until_2001.mean(), rates.loc["2002Q1":].mean()
gap = (rates["Net Investment"] - implied).loc["2002Q1":]
```
{% endcapture %}
{% include ft-chart.html id="tbq-invest" src="/assets/data/article-charts.json" label="Net investment of US nonfinancial companies and what Tobin's Q implied, 1952 to 2025" code=code_invest mcp="Using the corporate balance sheet of US nonfinancial companies, what were gross fixed investment, depreciation and fixed assets in the fourth quarter of 1966, 1982, 2000, 2009 and 2025?" %}

**Up to 2001 companies added about 3.5% to their capital each year, and from 2002 only about 2.3%, even though Q was far higher.** Investment still rises and falls with Q, but since 2002 it has always stayed below what the old link with Q would have given.

Germán Gutiérrez and Thomas Philippon found the same break in the early 2000s in their study ['Investmentless Growth'](https://www.brookings.edu/articles/investment-less-growth-an-empirical-investigation/){:target="_blank"}. They put about a third of it down to intangible assets, such as software and research, and the rest to less competition and to shareholders who would rather see the cash paid out. A company without rivals can stay worth more than its assets cost for a long time, because nobody builds the second factory.

A note of caution is due here. Total spending, before wear and tear, hardly changed. What went up is the amount that wears out each year, because software ages much faster than a building, so companies have to spend more just to stay where they are.

## Up to 2001 a Low Q Meant a Good Decade

The textbook claim for investors is that paying a higher price for the same assets means a lower return later, and over long periods most measures of valuation show that. For Q, this is the return on American shares, after inflation and with dividends, in the ten years after a low and a high reading:

{% capture code_returns %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1951-10-01", end_date="2025-12-31", rounding=8)

q = economics.get_aggregate_tobins_q_ratio("United States", period="quarterly")["United States"]

# the value of shares with dividends reinvested, after inflation, in the last month of each quarter
shiller = economics.get_shiller_stock_market_data().astype(float)
shiller = shiller[shiller.index.month % 3 == 0]
shiller.index = shiller.index.asfreq("Q")
wealth = shiller["Real Total Return Price"]

data = pd.DataFrame({"Q": np.log(q), "CAPE": np.log(shiller["CAPE"])})
data["Return"] = (wealth.shift(-40) / wealth) ** (1 / 10) - 1
data = data.dropna()

up_to_2001 = data.loc[:"2001Q4"].groupby(data["Q"] < 0)["Return"].agg(["mean", "count"])
from_2002 = data.loc["2002Q1":].groupby(data["Q"] < 0)["Return"].agg(["mean", "count"])

forecasts = {}
for position in range(79, len(data)):
    quarter = data.iloc[position]
    # only the periods of ten years that had ended by this quarter
    known = data.iloc[: position - 39]
    forecast = {"Return": quarter["Return"], "Average until then": known["Return"].mean()}
    for measure in ["Q", "CAPE"]:
        slope, level = np.polyfit(known[measure], known["Return"], 1)
        forecast[f"Forecast with {measure}"] = level + slope * quarter[measure]
    forecasts[data.index[position]] = forecast

forecasts = pd.DataFrame(forecasts).T
misses = forecasts.drop(columns="Return").rsub(forecasts["Return"], axis=0)
average_miss, average_miss_from_1990 = misses.abs().mean(), misses.loc["1990Q1":].abs().mean()
```
{% endcapture %}
{% include ft-chart.html id="tbq-returns" src="/assets/data/article-charts.json" label="Return on US shares in the ten years after a Tobin's Q below and above 1, and the forecast with Q" code=code_returns mcp="What was the aggregate Tobin's Q ratio of US nonfinancial companies in June 1982, December 1999, December 2010 and December 2015, and how did the real total return price in Robert Shiller's US stock market data change in the ten years after each?" %}

**Up to 2001 shares returned almost 10% a year after a Q below 1, and less than 1% a year after a Q above it.** Andrew Smithers and the same Stephen Wright used Q in their book *Valuing Wall Street* to warn of a fall in 2000. In the ten years from the end of 1999 shares lost about 3% a year.

For starts from 2002 to 2015, shares returned about the same after a Q below 1 as after a Q above it. Those years hold only about two separate ten-year periods, so that could simply be chance. CAPE, the share price against the average earnings of the past ten years, did still separate good starts from bad ones.

Used as a forecast, with only what was known at the time, Q did better than CAPE, as Matthew Harney and Edward Tower found in a [study from 2003](https://scholars.duke.edu/publication/644895){:target="_blank"}. Since 1990, though, simply taking the average return of earlier decades beat both, as it did for [market value against GDP](/articles/buffett-indicator-market-cap-to-gdp).

## Missing Assets Explain Only a Small Part

The easiest explanation for a high Q is that assets are missing from the count. The national accounts include software and research, but not a brand or the training of staff, and a company like Coca-Cola is worth far more than its bottling equipment. As a rough allowance for what is missing, I count the intellectual property on the books three times:

{% capture code_missing %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1951-10-01", end_date="2025-12-31", rounding=8)

balance_sheet = economics.get_corporate_balance_sheet(period="quarterly")

equity, net_worth = balance_sheet["Equity"], balance_sheet["Net Worth"]
intellectual_property = balance_sheet["Intellectual Property Products"]

q = equity / net_worth

# the same with intellectual property counted three times instead of once
counted_three_times = equity / (net_worth + 2 * intellectual_property)

share_of_fixed_assets = intellectual_property / balance_sheet["Fixed Assets"]

# how much the shares are worth above net worth, against all intellectual property on the books
missing = (equity - net_worth)["2025Q4"]
times_intellectual_property = missing / intellectual_property["2025Q4"]
```
{% endcapture %}
{% include ft-chart.html id="tbq-missing" src="/assets/data/article-charts.json" label="Tobin's Q of US nonfinancial companies with intellectual property counted once and three times, 1951 to 2025" code=code_missing mcp="What were the market value of equity, the net worth, the intellectual property products and the fixed assets of US nonfinancial companies in the corporate balance sheet at the end of 1951, 2001 and 2025?" %}

**Even with three times as much intellectual property, Q at the end of 2025 would still be about 1.8.** The gap between the value of the shares and net worth was about ten times all the intellectual property on the books, so to bring Q to 1 the accounts would have to be missing assets worth ten times the intellectual property they do count.

Intangible assets do help the theory: when Ryan Peters and Lucian Taylor [add them to the capital of each company](https://econpapers.repec.org/RePEc:eee:jfinec:v:123:y:2017:i:2:p:251-272){:target="_blank"}, Q explains investment better. What missing assets don't explain comes from high profits on the same assets or a high price for those profits, and Q doesn't tell you which.

Adding the debts to both sides of the ratio, which is closer to Tobin's own description, gives a lower level, but this version crosses 1 at the same moments.

## What This Means for a Valuation

I wouldn't use a Q above 1 as a signal that share prices have to fall. Up to 2001 high readings mostly went away over ten years because companies grew. An investor who bought at a high Q in those decades lost time more than money, with a return close to zero after inflation.

At the end of 2025 growth alone wouldn't be enough. If net worth almost doubled again in ten years, as it did after the high readings up to 2001, and the shares didn't rise at all after inflation, Q would still be about 1.2. Anyone who expects Q to be back at 1 within ten years is therefore expecting lower share prices, or far more investment than companies have made since 2002.

The question is why nobody builds the second factory. If new companies can't compete with the existing ones, a high Q lasts as long as their position does, which makes net investment the series to watch. If it goes back above 4% of the capital stock, as in the late 1960s and around 2000, competition for those profits is on its way and Tobin would get the adjustment he described. For what a measure based on profits says about the same years, see [the test of CAPE as a forecast](/articles/cape-ratio-predictive-power).

### Data and method

**Source:** the balance sheet, market value and investment of US nonfinancial companies come from the Federal Reserve's [Financial Accounts of the United States](https://www.federalreserve.gov/releases/z1/){:target="_blank"}, table B.103 and the tables behind it, quarterly from the end of 1951 to the end of 2025. Share returns, CAPE and consumer prices come from Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}.

**How the series is built:** Q is the market value of all shares divided by net worth, which the Federal Reserve publishes as corporate equities as a percentage of net worth. Net worth is all assets minus all debts. Buildings, equipment, intellectual property and inventories are in it at current cost and land at market value. The second version divides shares plus debts by all assets.

**What I did to it:** share value and net worth are corrected for inflation with consumer prices. Investment is an average of four quarters, divided by the stock of buildings, equipment and intellectual property a quarter earlier. The old relation with investment is a straight line on the logarithm of Q a year earlier, fitted up to 2001. Returns are per year, after inflation and with dividends, over the forty quarters after each start.

**Limits:** this is one country, and the periods of ten years overlap. The accounts are revised, so an investor in 1982 or 2000 saw somewhat different figures than the ones used here. The value of companies without a listing is an estimate by the Federal Reserve. The shares in the return test are those of large listed companies, while Q also covers smaller and private ones.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has these sources in its [Economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** James Tobin, [A General Equilibrium Approach to Monetary Theory](https://ideas.repec.org/a/mcb/jmoncb/v1y1969i1p15-29.html){:target="_blank"} (Journal of Money, Credit and Banking, 1969). Stephen Wright, [Measures of Stock Market Value and Returns for the U.S. Nonfinancial Corporate Sector, 1900-2002](https://ideas.repec.org/a/bla/revinw/v50y2004i4p561-584.html){:target="_blank"} (Review of Income and Wealth, 2004). Germán Gutiérrez and Thomas Philippon, [Investmentless Growth: An Empirical Investigation](https://www.brookings.edu/articles/investment-less-growth-an-empirical-investigation/){:target="_blank"} (Brookings Papers on Economic Activity, 2017).

{% include ft-charts-script.html %}
