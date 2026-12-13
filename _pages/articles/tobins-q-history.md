---
title: "Tobin's Q Tested: Stock Prices Against Replacement Cost"
seo_title: "Tobin's Q History: Market Value to Replacement Cost Since 1951"
date: 2027-10-28 15:00:00 +0200
last_modified_at: 2027-10-28
permalink: /articles/tobins-q-history
excerpt: "At the end of 2025 the shares of American companies were worth 2.25 times their net worth at replacement cost. Until 2009 a Tobin's Q above 1 always came back down, often because companies grew their assets while share values stood still. Since then it hasn't."
description: "Tobin's Q tested on US data from 1951 to 2025: what followed a ratio above or below 1 for share prices, company investment and returns, and why it reached 2.25."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "James Tobin expected companies to invest more when the stock market values them above the cost of their assets. They did, but since 2002 far less than the ratio suggests."
key_points:
  - "Up to 2001 net worth grew by 90% after inflation in the ten years after a Q above 1, and the value of the shares by 9%."
  - "Net investment fell from an average of 3.5% of the capital stock up to 2001 to 2.3% from 2002, while Q rose."
  - "Shares were worth $46 trillion more than net worth at the end of 2025, about ten times all the software, research and other intellectual property on the books."
cover:
  image: /assets/images/articles/tobins-q-history/cover.jpg
  alt: "Black and white photo of two smiling welders in front of the steel hull of a ship, both making a V sign."
  credit: "Roger Smith, Electric welders at work on the Liberty ship SS Frederick Douglass, Baltimore, May 1943, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Electric_welders_at_work_on_the_Liberty_ship_USS_Frederick_Douglass_(1943).jpg"
  position: "50% 45%"
  creator: "Roger Smith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of 2025 the shares of American companies outside finance were worth 2.25 times what those companies own, after subtracting their debts. In 1982 that was 0.31. The ratio is called Tobin's Q, after the economist James Tobin.

Should it return to 1? Until 2009 it always did. Up to 2001 shares bought at a Q above 1 also earned much less over the next ten years than shares bought below it. Since the summer of 2009 the ratio has been above 1 in every quarter. Part of the theory did hold: companies invest more when Q is high. They only do so at a lower level than before.

The idea matters because it gives a stock market a value that doesn't depend on profits or interest rates. If a company costs more on the stock exchange than it would cost to build, somebody should start building. I test that on the balance sheet of all US nonfinancial companies from the end of 1951 to the end of 2025.

## Q Went From 0.31 to 2.25

Tobin used the letter q in a [paper of 1969](https://mail.tku.edu.tw/niehcc/paper/T(1969-jmcb).pdf){:target="_blank"} for 'the value of capital relative to its replacement cost'. Replacement cost is what it would take to buy the same buildings, machines and stocks of goods again, and that can be far from what they once cost. The ratio since 1951:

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

**Q was 0.31 in the second quarter of 1982, 1.66 in the first quarter of 2000 and 2.25 at the end of 2025.** An investor in 1982 could buy all these companies for less than a third of what their possessions would cost, net of debt. It was the lowest reading of the whole period, and the highest is from the third quarter of 2025.

The 1 itself comes from the theory. Tobin describes an economy that grows steadily and shows that its normal rate of investment is 'compatible with q = 1'. He doesn't say that a stock market has to be there all the time. Up to 2001 the average was 0.89, and Stephen Wright found the same habit in data that goes back to 1900, with a ['systematic tendency'](https://ideas.repec.org/a/bla/revinw/v50y2004i4p561-584.html){:target="_blank"} for Q to be below 1.

## A High Q Came Down Because Companies Grew

Q can go back to 1 in two ways. Share prices can move, which is what investors look at, or the assets can. Tobin was mostly interested in the second one. When a factory is worth more than it costs, it pays to build another, and every new one makes the ratio a bit lower. What both sides did in the ten years after a low and a high Q:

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

**After a Q above 1, net worth grew by 90% in ten years and the value of the shares by 9%, for starts up to 2001.** So the high readings mostly disappeared because the companies underneath became bigger, while their shares went nowhere after inflation. After a Q below 1 it was the other way around. Net worth grew by 28% and the shares more than doubled.

Not all of that growth is new factories. Net worth also goes up when land gets more expensive, as it did in the 1970s, or when a company saves more. The stock of buildings, equipment and intellectual property alone grew by 48% after a high Q and by 27% after a low one. That is a smaller gap in the same direction.

The second tab adds the starts up to 2015, and then the picture changes. Net worth still grew more after a high Q than after a low one, but the shares grew as well. After a start from 2002 onwards both sides went up, and the ratio moved further above 1.

## Companies Do Follow Q, at a Lower Level

Tobin's sentence about investment is careful. The rate of investment 'should be related, if to anything, to q'. To test it I take what companies spend on buildings, equipment and intellectual property, minus depreciation, and compare it with Q a year earlier:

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

**Net investment averaged 3.5% of the capital stock per year up to 2001 and 2.3% from 2002, although Q was far higher in the second period.** It still moves with Q, at least as closely as before. But in every quarter from 2002 it was below what the old relation would have given. For the end of 2025 that relation says 4.3% and companies were at 2.9%.

Germán Gutiérrez and Thomas Philippon found the same break in the early 2000s in their study ['Investmentless Growth'](https://www.brookings.edu/articles/investment-less-growth-an-empirical-investigation/){:target="_blank"}. They put about a third of the drop down to intangible assets, and the rest to less competition and to shareholders who would rather see the cash paid out. A company without rivals can stay worth more than its assets for a long time, because nobody builds the second factory.

A note of caution is due here, since the second tab gives a milder view. Spending itself hardly changed, at 11.3% of the stock per year before 2002 and 11.4% after it. What went up is depreciation, from 7.7% to 9.1%. Software wears out much faster than a building, so a company that moves from one to the other has to spend more just to stay where it is.

## Up to 2001 a Low Q Meant a Good Decade

For investors the textbook claim is that a higher price for the same assets means a lower return later. Over long periods that is also what most measures of valuation show. The return on American shares after a Q below and above 1:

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

**Up to 2001 shares returned 9.8% a year after a Q below 1 and 0.8% after a Q above it.** Andrew Smithers and the same Stephen Wright used Q in their book *Valuing Wall Street* to predict a fall in 2000. At the end of 1999 a forecast with Q would have given a return of about zero for the next ten years. Shares lost 3.2% a year.

For starts from 2002 to 2015 the two groups are about equal, with 7.8% after a Q below 1 and 8.4% above it. That doesn't prove that price stopped mattering. These fourteen years only hold about two separate periods of ten years, and a difference this small could simply be chance. CAPE, the price over ten years of average earnings, did still sort the good from the bad starts in those years.

In the second tab I forecast each decade with only what was known at the time. Over the full test Q came closer than CAPE, which fits with a [study from 2003](https://scholars.duke.edu/publication/644895){:target="_blank"} by Matthew Harney and Edward Tower. From 1990 onwards, though, simply assuming the average of all earlier decades was better than both. The same happened with [market value against GDP](/articles/buffett-indicator-market-cap-to-gdp).

## Missing Assets Explain Only Part of the 2.25

The easiest explanation for a high Q is that the assets are counted wrong. The national accounts include software, research and development, and originals such as films. A brand, the training of staff or a way of working aren't in there. A company like Coca-Cola is worth far more than its bottling equipment, so its Q looks expensive. As a rough allowance for that, I count the intellectual property on the books three times:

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

**Even with three times as much intellectual property, Q at the end of 2025 would be 1.80.** The shares were worth $46 trillion more than net worth, and all the intellectual property on the books comes to $4.6 trillion. To bring Q to 1 the national accounts would have to miss about ten times what they count.

Intangible assets do help the theory. Ryan Peters and Lucian Taylor [add them to the capital of each company](https://econpapers.repec.org/RePEc:eee:jfinec:v:123:y:2017:i:2:p:251-272){:target="_blank"} and then Q explains investment better. But they can't explain 2.25 alone. The rest is high profits on the same assets, or a high price for those profits, and Q doesn't tell you which of the two.

Next to that, the definition matters. The 2.25 compares shares with net worth. If you add debts to both sides, as Tobin's description suggests, it was 1.68. Both are called Tobin's Q and both pass 1 at the same moment, but a level of one says nothing about the other. A Q from a company's annual report is a third version, as that uses what the assets once cost.

## What This Means for a Valuation

I wouldn't use a Q above 1 as a signal that share prices have to fall. Up to 2001 high readings mostly went away over ten years because companies grew. An investor in those decades lost time more than money, with an average return close to zero after inflation.

At the end of 2025 growth alone wouldn't be enough. Say net worth grows by 90% in ten years once more, as it did after the high readings up to 2001, and the shares don't rise at all after inflation. Q would then still be 1.18. Anyone who expects a return to 1 is therefore expecting lower share prices or much more investment than companies made from 2002 to 2025.

The question for the other side is why nobody builds the second factory. If it is because new companies can't compete with the existing ones, the high Q lasts as long as their position does. That makes net investment the series to watch next to the ratio. If it goes back above 4% of the capital stock, as it was in the second half of the 1960s and around 2000, competition for those profits is on its way, and Tobin would finally get the adjustment he described. What a measure based on profits says about the same years is in [the test of CAPE as a forecast](/articles/cape-ratio-predictive-power).

### Data and method

**Source:** the balance sheet, market value and investment of US nonfinancial companies come from the Federal Reserve's [Financial Accounts of the United States](https://www.federalreserve.gov/releases/z1/){:target="_blank"}, table B.103 and the tables behind it, quarterly from the end of 1951 to the end of 2025. Share returns, CAPE and consumer prices come from Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}.

**How the series is built:** Q is the market value of all shares divided by net worth, which the Federal Reserve publishes as corporate equities as a percentage of net worth. Net worth is all assets minus all debts. Buildings, equipment, intellectual property and inventories are in it at current cost and land at market value. The second version divides shares plus debts by all assets.

**What I did to it:** share value and net worth are corrected for inflation with consumer prices. Investment is an average of four quarters, divided by the stock of buildings, equipment and intellectual property a quarter earlier. The old relation with investment is a straight line on the logarithm of Q a year earlier, fitted up to 2001. Returns are per year, after inflation and with dividends, over the forty quarters after each start.

**Limits:** this is one country, and the periods of ten years overlap. The accounts are revised, so an investor in 1982 or 2000 saw somewhat different figures than the ones used here. The value of companies without a listing is an estimate by the Federal Reserve. The shares in the return test are those of large listed companies, while Q also covers smaller and private ones.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has these sources in its [Economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** James Tobin, [A General Equilibrium Approach to Monetary Theory](https://ideas.repec.org/a/mcb/jmoncb/v1y1969i1p15-29.html){:target="_blank"} (Journal of Money, Credit and Banking, 1969). Stephen Wright, [Measures of Stock Market Value and Returns for the U.S. Nonfinancial Corporate Sector, 1900-2002](https://ideas.repec.org/a/bla/revinw/v50y2004i4p561-584.html){:target="_blank"} (Review of Income and Wealth, 2004). Germán Gutiérrez and Thomas Philippon, [Investmentless Growth: An Empirical Investigation](https://www.brookings.edu/articles/investment-less-growth-an-empirical-investigation/){:target="_blank"} (Brookings Papers on Economic Activity, 2017).

{% include ft-charts-script.html %}
