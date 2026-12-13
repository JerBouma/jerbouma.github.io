---
title: "The Equity Risk Premium Since 1871: 4.6% a Year"
seo_title: "Equity Risk Premium History: US Stocks vs Bonds Since 1871"
date: 2026-12-31 15:00:00 +0100
last_modified_at: 2026-12-31
permalink: /articles/equity-risk-premium-history
excerpt: "Between January 1871 and December 2025 US shares returned 4.6% a year more than ten-year government bonds. Bonds were ahead in 54 of the 154 calendar years, and once shares went 249 months without gaining on them."
description: "Equity risk premium history from 1871 to 2025: US shares beat government bonds by 4.6% a year, 3.9% without higher valuations, and over 20 years by -1.9% to 14.3%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A pension contribution or a cost of capital assumes that shares pay more than bonds. Over 155 years they did, although an investor could wait 20 years to see any of it."
key_points:
  - "Between January 1871 and December 2025 US shares returned 4.6% a year more than ten-year government bonds: 7.1% a year after inflation against 2.4%."
  - "Over 20 years the premium ran from -1.9% a year, in the 20 years to June 1932, to 14.3% a year, in the 20 years to March 1962, and from September 1929 shares went 249 months without gaining on bonds."
  - "Without the rise in the price-to-earnings ratio to 29.1 from 11.1 the premium was 3.9% a year, and in the 41 years from December 1984 it was 2.7% instead of 5.4%."
cover:
  image: /assets/images/articles/equity-risk-premium-history/cover.jpg
  alt: "Painting of men in dark coats and top hats standing close together at the Paris stock exchange, one of them leaning over the shoulder of a bearded man with glasses to tell him something."
  credit: "Portraits at the Stock Exchange, Edgar Degas, about 1878 to 1879, public domain (Musée d'Orsay, via Google Art Project, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Edgar_Degas_-_Portraits_at_the_Stock_Exchange_-_Google_Art_Project.jpg"
  position: "50% 35%"
  creator: "Edgar Degas"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between January 1871 and December 2025 US shares returned 4.6% a year more than ten-year US government bonds. One dollar in shares grew to the buying power of $40,264, and one dollar in bonds to $41.

How much more did shares earn than bonds, and how long could an investor wait for it? Over those 155 years the answer is 4.6% a year, but bonds were ahead in 54 of the 154 calendar years and once shares went 249 months without gaining on them. That difference is the equity risk premium. It goes into every cost of capital, pension contribution and strategic asset mix, and since those look 10 to 30 years ahead, the average of 155 years is of limited help.

Finance theory says that shares should earn more than bonds over time, because their value swings more and investors want to be paid for that. This history agrees with it, and the long waits are part of that same risk. What it can't tell you is how large the premium will be from here. I use Robert Shiller's monthly US stock market data from January 1871 to December 2025, and the Jordà-Schularick-Taylor Macrohistory Database for 16 countries, which runs from 1871 to 2020.

## Shares Returned 4.6% a Year More Than Bonds

The premium became a research question with [The Equity Premium: A Puzzle](https://doi.org/10.1016/0304-3932(85)90061-3){:target="_blank"}, which Rajnish Mehra and Edward Prescott published in the Journal of Monetary Economics in March 1985. Between 1889 and 1978 US shares had returned 6.98% a year after inflation on average and short-term government paper 0.80%, a premium of 6.18 percentage points. Their model of investors who dislike swings in what they can consume gave a premium of 0.35 points at most. Theory predicted a small premium and the data showed a large one, and that is the puzzle.

I measure the premium against the ten-year government bond, which is what a pension fund or an insurer would hold in place of shares, and I measure it compounded: the growth per year of a dollar in shares divided by a dollar in bonds. One dollar of January 1871 in each, after consumer prices, and in the second tab the difference per calendar year:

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

**Between January 1871 and December 2025 shares returned 4.6% a year more than bonds.** Shares returned 7.1% a year after inflation and bonds 2.4%. The two compound, which is why the premium is a little less than the difference between them. At the end the shareholder had 986 times as much as the bondholder.

The second tab shows what that average was made of. Bonds returned more than shares in 54 of the 154 calendar years, which is more than one year in three. The average year gave shares 5.9 percentage points more than bonds, but a single year was often far from that average. In 2008 shares lost 39.3% after inflation and bonds gained 19.3%, the largest difference of any year.

## Over 20 Years the Premium Ran From -1.9% to 14.3% a Year

Few investors have 155 years, and a pension fund or an endowment sets its asset mix for something like 20. The data holds 1,620 periods of that length, one ending in every month from January 1891. The premium per year over the 20 years to each month, with periods of 10 and 30 years in the other tabs:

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

**Over 20 years the premium ran from -1.9% a year, in the 20 years to June 1932, to 14.3% a year, in the 20 years to March 1962.** The median was 3.3%. Bonds were ahead in 30 of the 1,620 periods, and those ended in 1893, 1932, 1933, 1949, 2008, 2009 and 2020, so they are spread over the whole history.

Over 10 years bonds were ahead far more often, in 244 of the 1,740 periods, and in the ten years to March 2009 shares returned 9.6% a year less than bonds. Over 30 years bonds were ahead in two periods only, both ending in 1932. That looks reassuring, but the 30 years to August 2011 gave a premium of 0.5% a year, which is very little for carrying the risk of shares for three decades.

## Shares Went 249 Months Without Gaining on Bonds

A period of 20 years has a fixed start and end, which an investor doesn't choose, so I also looked at how long it took before shares were further ahead of bonds than they had been before. For that I use the drawdown, the distance to the highest earlier level, which [shows the depth and length of a fall where volatility doesn't](/articles/risk-exposure-major-indices), applied to shares divided by bonds. That distance for every month:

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

**From September 1929 it took until June 1950, 249 months, before shares were further ahead of bonds than they had been.** At the lowest point, in June 1932, someone who had moved from bonds to shares at the high had 83.2% less than someone who had stayed in bonds.

The second-longest wait ran from January 2000 to December 2017, which is 215 months, and in March 2009 shares were 69.4% behind. In both cases the wait began after years in which share prices had risen much faster than earnings. Over the whole period shares were below an earlier high against bonds in 84.5% of all months. That is less alarming than it sounds, because an investment that swings a lot is usually somewhere below its last high, also when it earns more in the end. By December 2025 shares were further ahead of bonds than ever before.

## Without Higher Valuations the Premium Was 3.9% a Year

The return on shares has three parts: the dividends, the growth of earnings per share, and the change in the price-to-earnings ratio, which is what investors pay for a dollar of earnings. Companies supply the first two, but the third only adds to the return when investors pay more for the same earnings, and a ratio can't keep rising. The three parts in four periods, and in the second tab the premium with and without the change in the ratio:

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

**Without the rise in the price-to-earnings ratio the premium was 3.9% a year instead of 4.6%.** The ratio went to 29.1 in December 2025 from 11.1 in January 1871, and that added 0.6% a year to the return on shares (the figures are rounded, so they don't add up exactly).

The ratio matters more when the period is split, with a premium of 3.1% a year from January 1871 to December 1949 and 6.1% from December 1949 to December 2025. In the first period the ratio fell to 7.1, and in the second it rose fourfold.

Without the change in the ratio the premium was 3.7% a year in the first period and 4.1% in the second. So what companies paid out and earned above bonds was about 4% a year in both, and the difference between the two periods came almost entirely from what investors were willing to pay.

Eugene Fama and Kenneth French made the same point in [The Equity Premium](https://doi.org/10.1111/1540-6261.00437){:target="_blank"} (2002). For 1951 to 2000 they estimated the premium from the growth of dividends at 2.55% and from the growth of earnings at 4.32%, against 7.43% from the average return on shares, and concluded that a large part of the realised return was a gain in valuation that investors had not expected.

## Since 1985 the Premium Was 5.4%, and Half of It Was Valuation

You might expect the premium to have shrunk once it had been described. To check that, I split the history at the end of 1984, just before Mehra and Prescott's article came out. The premium before and after, compounded and as the average calendar year, and in the other tabs the premium in 16 countries:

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

**From January 1871 to December 1984 the premium was 4.2% a year, and in the 41 years from December 1984 it was 5.4%.** The premium did not get smaller after it was described, although returns move so much from year to year that the difference between the two periods could simply be chance. And the price-to-earnings ratio rose to 29.1 from 9.9 in those 41 years. Without that rise the premium was 2.7% a year.

Next to that, it makes quite a difference which average you use. Shares returned 5.9 percentage points more than bonds in the average calendar year and 4.6% a year compounded, because a loss of 50% takes a gain of 100% to make up. A projection over 20 years that compounds the 5.9 overstates what the history gave. The premium over the whole history is too large to be chance, but even after 154 calendar years its exact size is uncertain.

The United States also did better than most other countries. In the Macrohistory Database, which ends in 2020, US shares returned 4.3% a year more than government bonds, the fifth-highest of the 16 countries. The median was 3.4%, and in Portugal bonds returned more than shares over 141 years. Germany is at the top with 6.0%, because its bonds lost 0.9% a year after inflation.

Against bills, which is what Mehra and Prescott used, the premium was higher: 4.7% a year for the United States and 4.4% for the median country. For their own years, 1889 to 1978, this database gives an average of 6.5 percentage points a year, close to their 6.18.

## What This Means for a Return Assumption

A premium of 4.6% a year over government bonds is what the US history gave, and it is a fair description of the past. As an assumption for the future it includes 0.6% a year from a price-to-earnings ratio that went from 11.1 to 29.1. An assumption of 3.9% leaves the valuation where it is, and anyone who uses a figure from after 1950 or after 1985 should know that between a third and a half of it was valuation.

In a risk model I would look at the range before the average. For example, a study of assets and liabilities over 20 years that draws its premium from a narrow band around 4% leaves out what happened from 1929 and from 2000, when shares went 249 and 215 months without gaining on bonds. Those are two episodes in 155 years, and both began at a high price-to-earnings ratio.

The series to watch is the premium without the change in valuation. It was 3.7% and 4.1% a year in the two halves of this history, and 2.7% in the 41 years from December 1984, when bonds started with a yield of 11.5%. Whether that lower figure comes from the unusual start of bonds or from a smaller premium, the data can't say. The history covers one country in detail, the one whose market grew into the largest, and 16 countries more roughly, and none of it includes costs or taxes.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the price, dividend and earnings of the S&P Composite index, the consumer price index, the long interest rate, the real total return price and the price-to-earnings ratio. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly total returns after inflation on equity, government bonds and bills for 16 countries, 1871 to 2020, used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Prices are the average of the daily closes in each month, and the real total return price reinvests one twelfth of the yearly dividend each month. The long interest rate is the yield on ten-year US government bonds, a yearly series before 1953. The Macrohistory returns include dividends and coupons and are deflated with each country's consumer prices.

**What I did to it:** the return on bonds is calculated from Shiller's interest rate as a ten-year bond bought at par, held for a month and sold at the new rate with 119 months left. I set shares and bonds to 1 in January 1871 and divided one by the other. The premium over a period is the growth per year of that ratio, so inflation drops out. The return of a calendar year runs from December to December. A wait is counted from the month of a high of the ratio to the first month above it. The return on shares is split into dividends (the return with dividends divided by the return on price alone), the growth of real earnings and the change in the price-to-earnings ratio on the earnings of the past twelve months. For the 16 countries I compounded every year that has a return on shares, bonds and bills, between 115 and 150 years per country.

**Limits:** the bond return is an approximation of a bond index, and before 1953 it rests on yearly yields. Monthly averages make falls smaller than daily closes would. Nobody could buy this index for most of the period, and no costs or taxes are taken off. The price-to-earnings ratio on one year of earnings moves with the business cycle, so the split depends on the start and end month. The Macrohistory Database leaves out years in which a market was closed or a series is missing, among them the German hyperinflation of 1922 and 1923, which flatters the returns of those countries.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Rajnish Mehra and Edward Prescott, [The Equity Premium: A Puzzle](https://doi.org/10.1016/0304-3932(85)90061-3){:target="_blank"} (Journal of Monetary Economics, 1985). Eugene Fama and Kenneth French, [The Equity Premium](https://doi.org/10.1111/1540-6261.00437){:target="_blank"} (Journal of Finance, 2002), on the part of the premium that was a gain in valuation. Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan Taylor, [The Rate of Return on Everything, 1870-2015](https://doi.org/10.1093/qje/qjz012){:target="_blank"} (Quarterly Journal of Economics, 2019), for the returns of the 16 countries.

{% include ft-charts-script.html %}
