---
title: "The Equity Risk Premium Since 1871: 4.6% a Year"
seo_title: "Equity Risk Premium History: US Stocks vs Bonds Since 1871"
date: 2027-02-16 15:00:00 +0100
last_modified_at: 2026-12-31
permalink: /articles/equity-risk-premium-history
excerpt: "Over 155 years US shares returned 4.6% a year more than government bonds. Over shorter periods the gap was far less steady, and once shares needed more than 20 years to get back ahead. Part of the premium came from rising valuations."
description: "Equity risk premium history from 1871 to 2025: US shares beat ten-year government bonds by 4.6% a year, part of it from rising valuations, with waits of more than 20 years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A pension contribution or a cost of capital assumes that shares pay more than bonds. Over 155 years they did, although an investor could wait 20 years to see any of it."
key_points:
  - "Between 1871 and 2025 US shares returned 4.6% a year more than ten-year government bonds, after inflation."
  - "Over 20 years shares nearly always beat bonds, but by very different amounts, and an investor who switched to shares at the peak of 1929 waited more than 20 years to be ahead again."
  - "Without the rise in what investors paid for each dollar of earnings the premium was 3.9% a year, and since 1985 that rise accounted for about half of it."
cover:
  image: /assets/images/articles/equity-risk-premium-history/cover.jpg
  alt: "Painting of men in dark coats and top hats standing close together at the Paris stock exchange, one of them leaning over the shoulder of a bearded man with glasses to tell him something."
  credit: "Portraits at the Stock Exchange, Edgar Degas, about 1878 to 1879, public domain (Musée d'Orsay, via Google Art Project, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Edgar_Degas_-_Portraits_at_the_Stock_Exchange_-_Google_Art_Project.jpg"
  position: "50% 35%"
  creator: "Edgar Degas"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between 1871 and 2025 US shares returned 4.6% a year more than ten-year US government bonds. A dollar put into shares in January 1871 grew to the buying power of about $40,000, and a dollar in bonds to about $41.

That gap is the equity risk premium, what shares earn on top of a safe government bond. It goes into every cost of capital, pension contribution and strategic asset mix. These decisions look 10 to 30 years ahead, and over such periods the premium was far less steady than the long average suggests. Once, shares went more than 20 years without gaining on bonds, and part of the premium came from investors paying more and more for each dollar of earnings.

Finance theory says that shares should earn more than bonds over time, because their value swings more and investors want to be paid for carrying that. This history agrees with it, and the long waits are part of that same risk. What it can't tell you is how large the premium will be from here. I use Robert Shiller's monthly US stock market data from January 1871 to December 2025, and the Jordà-Schularick-Taylor Macrohistory Database for 16 countries, which runs from 1871 to 2020.

## Over 155 Years Shares Earned Far More Than Bonds

The premium became a research question in 1985, when Rajnish Mehra and Edward Prescott published [The Equity Premium: A Puzzle](https://doi.org/10.1016/0304-3932(85)90061-3){:target="_blank"} in the Journal of Monetary Economics. Between 1889 and 1978 US shares had returned about 6 percentage points a year more than short-term government paper. Their model of how investors weigh risk could explain less than half a point of that, and the gap between the two is the puzzle.

I measure the premium against the ten-year government bond, which is what a pension fund or an insurer would hold in place of shares. Over 155 years the two ended up very far apart:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# a ten-year government bond: bought at par at the yield of the month before, sold a month later at the new yield
yield_before, yield_now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + yield_now / 12) ** -119
bond_return = (yield_before / yield_now) * (1 - discount) + discount + yield_before / 12 - 1

# one dollar of January 1871 in shares and in bonds, with all income reinvested and after consumer prices
consumer_prices = shiller["Consumer Price Index"] / shiller["Consumer Price Index"].iloc[0]
shares = shiller["Real Total Return Price"] / shiller["Real Total Return Price"].iloc[0]
bonds = (1 + bond_return.fillna(0)).cumprod() / consumer_prices
shares_in_bonds = shares / bonds

years = (len(shiller) - 1) / 12
return_per_year = {"Shares": shares.iloc[-1] ** (1 / years) - 1, "Bonds": bonds.iloc[-1] ** (1 / years) - 1}
premium = shares_in_bonds.iloc[-1] ** (1 / years) - 1

# the return of each calendar year, December to December
december = pd.DataFrame({"Shares": shares, "Bonds": bonds})
december = december[december.index.str[5:] == "12"]
calendar_years = december.pct_change().dropna()
difference = calendar_years["Shares"] - calendar_years["Bonds"]

years_with_bonds_ahead = int((difference < 0).sum())
average_year, standard_deviation = difference.mean(), difference.std()
```
{% endcapture %}
{% include ft-chart.html id="erp-growth" src="/assets/data/article-charts.json" label="Value of one dollar of January 1871 in US shares and in ten-year government bonds after consumer prices, and the return on shares minus the return on bonds per calendar year, to 2025" code=code_growth mcp="Using Robert Shiller's US stock market data, what were the real total return price of the S&P Composite index, the consumer price index and the long interest rate in January 1871 and in December 2025, and how many times did the real total return price grow?" %}

**Over 155 years shares returned 4.6% a year more than bonds.** Shares returned about 7% a year after inflation and bonds about 2%, so by the end the shareholder had almost a thousand times as much as the bondholder.

That average hides a lot of bad years, because bonds did better than shares in more than one calendar year in three. In 2008, the year of the financial crisis, shares lost about 40% after inflation and bonds gained almost 20%, the largest gap of any year.

## Over 20 Years Shares Nearly Always Won, by Very Different Amounts

Few investors have 155 years. A pension fund or an endowment sets its asset mix for something like 20, so I measured the premium over every 20-year period in the data, one ending in each month from 1891:

{% capture code_rolling %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# a ten-year government bond: bought at par at the yield of the month before, sold a month later at the new yield
yield_before, yield_now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + yield_now / 12) ** -119
bond_return = (yield_before / yield_now) * (1 - discount) + discount + yield_before / 12 - 1

# one dollar of January 1871 in shares and in bonds, with all income reinvested and after consumer prices
consumer_prices = shiller["Consumer Price Index"] / shiller["Consumer Price Index"].iloc[0]
shares = shiller["Real Total Return Price"] / shiller["Real Total Return Price"].iloc[0]
bonds = (1 + bond_return.fillna(0)).cumprod() / consumer_prices
shares_in_bonds = shares / bonds

# the premium per year over the 10, 20 and 30 years that end in each month
rolling = {}
for years in [10, 20, 30]:
    rolling[years] = ((shares_in_bonds / shares_in_bonds.shift(12 * years)) ** (1 / years) - 1).dropna()

lowest = {years: (premium.idxmin(), premium.min()) for years, premium in rolling.items()}
highest = {years: (premium.idxmax(), premium.max()) for years, premium in rolling.items()}
median = {years: premium.median() for years, premium in rolling.items()}
periods_with_bonds_ahead = {years: (int((premium < 0).sum()), len(premium)) for years, premium in rolling.items()}
lowest_30_years_after_1950 = (rolling[30].loc["1950-01":].idxmin(), rolling[30].loc["1950-01":].min())
```
{% endcapture %}
{% include ft-chart.html id="erp-rolling" src="/assets/data/article-charts.json" label="Return per year of US shares above ten-year government bonds over periods of 10, 20 and 30 years, to December 2025" code=code_rolling mcp="Using the Jordà-Schularick-Taylor long-run asset returns after inflation, what did US equity and US government bonds return in each year from 1912 to 1932 and from 1942 to 1962, and what return per year does that give for each of them over those two periods?" %}

**Over 20 years shares nearly always beat bonds, but the premium ran from a loss of about 2% a year to a gain of 14%.** The worst 20 years ended in 1932, in the depths of the Great Depression, and the best in 1962, after the post-war boom. In a typical 20-year period shares were about 3% a year ahead. The few periods in which bonds came out ahead are spread over the whole history, from the 1890s to 2020.

Over ten years bonds came out ahead far more often, in about one period in seven. Over 30 years they almost never did, but the 30 years to August 2011 gave shares only half a percent a year more, which is very little for three decades of carrying their risk.

## Shares Once Needed More Than 20 Years to Get Back Ahead of Bonds

Those 20-year periods start in every month, but an investor gets only one starting point, and it can be a bad one. So I also asked how long someone who moved from bonds to shares at the worst moment had to wait before shares were ahead again. That is measured by the drawdown: how far shares, compared with bonds, are below their highest earlier level. A drawdown [shows the depth and length of a fall where volatility doesn't](/articles/risk-exposure-major-indices), and it shows that the wait for shares to pay off could be very long:

{% capture code_behind %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# a ten-year government bond: bought at par at the yield of the month before, sold a month later at the new yield
yield_before, yield_now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + yield_now / 12) ** -119
bond_return = (yield_before / yield_now) * (1 - discount) + discount + yield_before / 12 - 1

# one dollar of January 1871 in shares and in bonds, with all income reinvested and after consumer prices
consumer_prices = shiller["Consumer Price Index"] / shiller["Consumer Price Index"].iloc[0]
shares = shiller["Real Total Return Price"] / shiller["Real Total Return Price"].iloc[0]
bonds = (1 + bond_return.fillna(0)).cumprod() / consumer_prices
shares_in_bonds = shares / bonds

# the distance of shares measured in bonds to the highest earlier level
behind = shares_in_bonds / shares_in_bonds.cummax() - 1
share_of_months_behind = (behind < 0).mean()

# every stretch below an earlier high: the high, the month it was passed, the months between and the lowest point
stretches, high = [], None
for position, (month, distance) in enumerate(behind.items()):
    if distance < 0 and high is None:
        high = behind.index[position - 1]
    if distance == 0 and high is not None:
        stretch = behind.loc[high:month]
        stretches.append((high, month, len(stretch) - 1, stretch.min(), stretch.idxmin()))
        high = None
longest = sorted(stretches, key=lambda stretch: -stretch[2])[:5]
```
{% endcapture %}
{% include ft-chart.html id="erp-behind" src="/assets/data/article-charts.json" label="Distance of US shares divided by ten-year government bonds to the highest earlier level of that ratio, 1871 to 2025" code=code_behind mcp="Using the Jordà-Schularick-Taylor long-run asset returns after inflation, what did US equity and US government bonds return in each year from 2000 to 2017, and in which of those years did bonds return more than equity?" %}

**An investor who moved from bonds to shares at the peak of 1929, just before the crash, had to wait until 1950, more than 20 years, to be ahead again.** At the low, in 1932, they had over 80% less than someone who had stayed in bonds.

The second-longest wait began in January 2000, at the height of the dot-com boom, and lasted almost 18 years. Both waits started after years in which share prices had risen much faster than earnings. By December 2025 shares were further ahead of bonds than ever before.

## Part of the Premium Came From Investors Paying More

The return on shares has three sources: dividends, the growth of earnings, and the change in the price-to-earnings ratio, which is what investors pay for each dollar of earnings. Companies supply the first two. The third only adds to the return when investors pay more for the same earnings, and that can't go on forever. How much each source gave depended a lot on the period:

{% capture code_parts %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# a ten-year government bond: bought at par at the yield of the month before, sold a month later at the new yield
yield_before, yield_now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + yield_now / 12) ** -119
bond_return = (yield_before / yield_now) * (1 - discount) + discount + yield_before / 12 - 1

# one dollar of January 1871 in shares and in bonds, with all income reinvested and after consumer prices
consumer_prices = shiller["Consumer Price Index"] / shiller["Consumer Price Index"].iloc[0]
shares = shiller["Real Total Return Price"] / shiller["Real Total Return Price"].iloc[0]
bonds = (1 + bond_return.fillna(0)).cumprod() / consumer_prices
shares_in_bonds = shares / bonds


def per_year(series, start, end):
    span = (int(end[:4]) - int(start[:4])) + (int(end[5:]) - int(start[5:])) / 12
    return (series[end] / series[start]) ** (1 / span) - 1


# the parts of the return on shares, and the premium with and without the change in the price-to-earnings ratio
periods = {"1871 to 2025": ("1871-01", "2025-12"), "1871 to 1949": ("1871-01", "1949-12"), "1950 to 2025": ("1949-12", "2025-12"), "1985 to 2025": ("1984-12", "2025-12")}
parts = {}
for label, (start, end) in periods.items():
    total = per_year(shiller["Real Total Return Price"], start, end)
    price = per_year(shiller["Real Price"], start, end)
    valuation = per_year(shiller["P/E"], start, end)
    bond = per_year(bonds, start, end)
    parts[label] = {
        "Dividends": (1 + total) / (1 + price) - 1,
        "Earnings growth": per_year(shiller["Real Earnings"], start, end),
        "Change in P/E": valuation,
        "Premium": per_year(shares_in_bonds, start, end),
        "Without the change in P/E": (1 + total) / (1 + valuation) / (1 + bond) - 1,
        "P/E at the start": shiller["P/E"][start],
        "P/E at the end": shiller["P/E"][end],
    }
parts = pd.DataFrame(parts).T
```
{% endcapture %}
{% include ft-chart.html id="erp-parts" src="/assets/data/article-charts.json" label="Return per year on US shares after inflation split into dividends, earnings growth and the change in the price-to-earnings ratio, and the premium over bonds with and without that change, 1871 to 2025" code=code_parts mcp="Using Robert Shiller's US stock market data, what were the price-to-earnings ratio, the real earnings, the real price and the real total return price of the S&P Composite index in January 1871, December 1949, December 1984 and December 2025?" %}

**Without the rise in the price-to-earnings ratio, the premium was 3.9% a year instead of 4.6%.** The ratio went from about 11 in 1871 to about 29 at the end of 2025, and that rise accounts for the difference.

Splitting the history at 1950 makes this clearer. Before 1950 the ratio fell and after it the ratio rose. The premium was about 3% a year in the first period and about 6% in the second, while without the change in valuation it was close to 4% in both. So what companies delivered on top of bonds, through dividends and earnings growth, hardly changed, and nearly all of the difference between the two periods came from what investors were willing to pay.

Eugene Fama and Kenneth French came to the same conclusion in [The Equity Premium](https://doi.org/10.1111/1540-6261.00437){:target="_blank"} (2002). They used the growth of dividends and of earnings to estimate what premium investors could have expected between 1951 and 2000. It came out well below what shares actually delivered, and they concluded that a large part of the return was a gain in valuation that investors had not expected.

## Since 1985 Half of the Premium Came From Higher Valuations

You might expect the premium to have shrunk once it had been described. To check that, I split the history at the end of 1984, just before Mehra and Prescott's article came out:

{% capture code_check %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# a ten-year government bond: bought at par at the yield of the month before, sold a month later at the new yield
yield_before, yield_now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + yield_now / 12) ** -119
bond_return = (yield_before / yield_now) * (1 - discount) + discount + yield_before / 12 - 1

# one dollar of January 1871 in shares and in bonds, with all income reinvested and after consumer prices
consumer_prices = shiller["Consumer Price Index"] / shiller["Consumer Price Index"].iloc[0]
shares = shiller["Real Total Return Price"] / shiller["Real Total Return Price"].iloc[0]
bonds = (1 + bond_return.fillna(0)).cumprod() / consumer_prices
shares_in_bonds = shares / bonds


def per_year(series, start, end):
    span = (int(end[:4]) - int(start[:4])) + (int(end[5:]) - int(start[5:])) / 12
    return (series[end] / series[start]) ** (1 / span) - 1


def compound(returns):
    return (1 + returns).prod() ** (1 / len(returns)) - 1


# the sensitivity check: the premium before and after 1985, compounded and as the average calendar year
december = pd.DataFrame({"Shares": shares, "Bonds": bonds})
december = december[december.index.str[5:] == "12"]
calendar_years = december.pct_change().dropna()
difference = calendar_years["Shares"] - calendar_years["Bonds"]
difference.index = difference.index.str[:4]

check = pd.DataFrame({
    "1871 to 1984": {"Compounded": per_year(shares_in_bonds, "1871-01", "1984-12"), "Average year": difference.loc["1872":"1984"].mean()},
    "1985 to 2025": {"Compounded": per_year(shares_in_bonds, "1984-12", "2025-12"), "Average year": difference.loc["1985":"2025"].mean()},
    "1871 to 2025": {"Compounded": per_year(shares_in_bonds, "1871-01", "2025-12"), "Average year": difference.mean()},
}).T
standard_error = difference.std() / len(difference) ** 0.5

# sixteen countries: yearly returns after inflation on shares, government bonds and bills, 1871 to 2020
history = Economics(start_date="1870-01-01", end_date="2020-12-31")

real = {}
for asset in ["equity", "bonds", "bills"]:
    real[asset] = history.get_long_run_asset_returns(asset_class=asset, real=True, accept_licence=True)

countries = {}
for country in real["equity"].columns:
    returns = pd.DataFrame({asset: real[asset][country] for asset in real}).dropna()
    countries[country] = {
        "Years": len(returns),
        "Bonds": compound(returns["bonds"]),
        "Above bonds": (1 + compound(returns["equity"])) / (1 + compound(returns["bonds"])) - 1,
        "Above bills": (1 + compound(returns["equity"])) / (1 + compound(returns["bills"])) - 1,
    }
countries = pd.DataFrame(countries).T.sort_values("Above bonds", ascending=False)

# the years of Mehra and Prescott: the average return of US shares above bills, 1889 to 1978
united_states = pd.DataFrame({asset: real[asset]["United States"] for asset in real}).dropna()
united_states.index = united_states.index.astype(str)
average_above_bills = (united_states["equity"] - united_states["bills"]).loc["1889":"1978"].mean()
```
{% endcapture %}
{% include ft-chart.html id="erp-check" src="/assets/data/article-charts.json" label="Return per year of US shares above government bonds before and after 1985, and of shares above government bonds and bills in 16 countries, 1871 to 2020" code=code_check mcp="Using the Jordà-Schularick-Taylor long-run asset returns after inflation, what was the average yearly return on equity, on government bonds and on bills in the United States, the United Kingdom, Germany, Japan and Portugal between 1950 and 2020?" %}

**Since 1985 about half of the premium came from investors paying more for each dollar of earnings.** Shares returned 5.4% a year more than bonds from 1985 to 2025, against 4.2% before, so the premium did not get smaller after it was described. Returns swing so much from year to year, though, that the difference between the two periods could simply be chance. In those 41 years the price-to-earnings ratio roughly tripled, and without that rise the premium was 2.7% a year.

Next to that, it makes quite a difference which average you use. In the average calendar year shares beat bonds by about 6 percentage points, more than the 4.6% a year an investor actually earned, because a loss of 50% takes a gain of 100% to make up. A 20-year projection that compounds the yearly average overstates what the history gave. The premium over the whole history is too large to be chance, but even after 154 years its exact size is uncertain.

The United States also did better than most other countries. In the Macrohistory Database, which ends in 2020, shares in the typical country returned about 3.4% a year more than its bonds, and the United States came fifth of the 16. In Portugal bonds beat shares over the whole period. Measured against short-term bills, as Mehra and Prescott did, the database gives almost the same premium for their years as they found.

## What This Means for a Return Assumption

A premium of 4.6% a year over government bonds is what the US history gave, and it is a fair description of the past. As an assumption for the future it includes the part that came from investors paying more for each dollar of earnings. An assumption of 3.9% counts on no further rise in valuations, and anyone who uses a figure from after 1950 or after 1985 should know that between a third and a half of it came from higher valuations.

In a risk model I would look at the range before the average. For example, a pension fund that tests its assets against its liabilities over 20 years, with a premium that only varies a little around 4%, leaves out what happened from 1929 and from 2000, when shares needed more than 20 and almost 18 years to get back ahead of bonds. Those are two episodes in 155 years, and both began when shares were expensive against their earnings.

The figure to watch is the premium without the change in valuation. It was close to 4% a year in both halves of this history and 2.7% since 1985, when bonds started with a yield of 11.5%. Whether that lower figure comes from the unusually high starting yield of bonds or from a smaller premium, the data can't say. The history covers one country in detail, the one whose market grew into the largest, and 16 countries more roughly, and none of it includes costs or taxes.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the price, dividend and earnings of the S&P Composite index, the consumer price index, the long interest rate, the real total return price and the price-to-earnings ratio. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly total returns after inflation on equity, government bonds and bills for 16 countries, 1871 to 2020, used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Prices are the average of the daily closes in each month, and the real total return price reinvests one twelfth of the yearly dividend each month. The long interest rate is the yield on ten-year US government bonds, a yearly series before 1953. The Macrohistory returns include dividends and coupons and are deflated with each country's consumer prices.

**What I did to it:** the return on bonds is calculated from Shiller's interest rate as a ten-year bond bought at par, held for a month and sold at the new rate with 119 months left. I set shares and bonds to 1 in January 1871 and divided one by the other. The premium over a period is the growth per year of that ratio, so inflation drops out. The return of a calendar year runs from December to December. A wait is counted from the month of a high of the ratio to the first month above it. The return on shares is split into dividends (the return with dividends divided by the return on price alone), the growth of real earnings and the change in the price-to-earnings ratio on the earnings of the past twelve months. For the 16 countries I compounded every year that has a return on shares, bonds and bills, between 115 and 150 years per country.

**Limits:** the bond return is an approximation of a bond index, and before 1953 it rests on yearly yields. Monthly averages make falls smaller than daily closes would. Nobody could buy this index for most of the period, and no costs or taxes are taken off. The price-to-earnings ratio on one year of earnings moves with the business cycle, so the split depends on the start and end month. The Macrohistory Database leaves out years in which a market was closed or a series is missing, among them the German hyperinflation of 1922 and 1923, which flatters the returns of those countries.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Rajnish Mehra and Edward Prescott, [The Equity Premium: A Puzzle](https://doi.org/10.1016/0304-3932(85)90061-3){:target="_blank"} (Journal of Monetary Economics, 1985). Eugene Fama and Kenneth French, [The Equity Premium](https://doi.org/10.1111/1540-6261.00437){:target="_blank"} (Journal of Finance, 2002), on the part of the premium that was a gain in valuation. Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan Taylor, [The Rate of Return on Everything, 1870-2015](https://doi.org/10.1093/qje/qjz012){:target="_blank"} (Quarterly Journal of Economics, 2019), for the returns of the 16 countries.

{% include ft-charts-script.html %}
