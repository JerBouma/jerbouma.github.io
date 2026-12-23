---
title: "Sharpe Ratios Across Assets: Which Paid Best for Risk?"
seo_title: "Sharpe Ratio History: Stocks, Bonds and Houses Since 1870"
date: 2031-01-07 15:00:00 +0100
last_modified_at: 2028-03-09
permalink: /articles/sharpe-ratio-history
excerpt: "Over a century, US shares paid about twice as much for their risk as government bonds, and a mix of the two a little more. Shares also led bonds in most other countries, but over ten years the ranking flips often."
description: "Sharpe ratio history: since 1927 US shares paid about twice as much for their risk as Treasury bonds and a 60/40 mix a little more, and shares led bonds in most of 16 markets since 1870."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Shares earn more than bonds because they swing more. William Sharpe's ratio asks how much more per unit of that swing, and a century of returns in 16 markets, the US among them, gives the answer."
key_points:
  - "From 1927 to 2025 US shares paid about twice as much for their risk as ten-year Treasury bonds, and a 60/40 mix of the two a little more than shares alone."
  - "In most of 16 markets since 1870, shares also paid more for their risk than government bonds."
  - "Over ten years the measure jumps around too much to rank assets, and housing looks better than it is because its prices are smoothed."
cover:
  image: /assets/images/articles/sharpe-ratio-history/cover.jpg
  alt: "Black-and-white photograph of a dense crowd of men in hats and caps packed into Wall Street, many of them looking up at the camera."
  credit: "Bain News Service, Curb brokers in Wall Street, New York City, 1920, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Curb_brokers_in_Wall_Street,_New_York_City,_1920.jpg"
  position: "50% 45%"
  creator: "Bain News Service"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1927 to 2025 the US stock market returned about twice as much a year as ten-year Treasury bonds. It also swung up and down more than twice as much, so the higher return came with far more risk.

Which asset paid best for the risk it carried? William Sharpe's ratio answers that by dividing the extra return an asset earned above a safe rate by how much it swung. Over a century, US shares paid about twice as much per unit of risk as bonds, and a mix of the two did a little better still. In most other countries shares also paid more for their risk than bonds. That is what the textbooks say: higher risk earns a higher return, and spreading money over assets that don't move together improves the deal. Over ten years, though, the measure jumps around so much that it says little, and housing looks better than it is because its measured prices move more smoothly than real ones.

I use Kenneth French's US market and Treasury bill returns from 1926, Robert Shiller's ten-year Treasury yield, and the yearly returns of shares, government bonds, housing and bills in 16 markets from 1870 to 2020 from the Jordà-Schularick-Taylor database. The test covers whole asset classes before costs and taxes. It doesn't cover single funds, or whether volatility is the right measure of risk for every investor.

## Shares Paid About Twice as Much per Unit of Risk as Bonds

William Sharpe proposed the measure in [Mutual Fund Performance](https://doi.org/10.1086/294846){:target="_blank"} (Journal of Business, 1966) as a way to rank funds. In [The Sharpe Ratio](https://web.stanford.edu/~wfsharpe/art/sr/sr.htm){:target="_blank"} (Journal of Portfolio Management, 1994) he noted that others had started calling it by his name. The ratio is the average return above Treasury bills divided by how much that extra return swings from year to year, its volatility. Put simply, it says how much extra return an investor got for every unit of swing they sat through. Over the century since 1927 the order was clear:

{% capture code_us %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)

# Kenneth French's monthly US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc[:"2025-12"]

# Robert Shiller's ten-year Treasury yield, turned into the return of a ten-year bond bought at par each month
economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data(rounding=None)
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
rate = shiller["Long Interest Rate"]
half = rate / 2
bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

monthly = pd.DataFrame({"Stocks": factors["Mkt-RF"] + factors["RF"], "Bonds": bonds, "Bills": factors["RF"]}).loc["1926-07":"2025-12"]
monthly["60/40"] = 0.6 * monthly["Stocks"] + 0.4 * monthly["Bonds"]

# calendar-year returns and the Sharpe ratio: average return above bills over its standard deviation
yearly = ((1 + monthly).groupby(monthly.index.year).prod() - 1).loc[1927:2025]
excess = yearly[["Stocks", "Bonds", "60/40"]].sub(yearly["Bills"], axis=0)

sharpe_ratio = pd.DataFrame({
    "1927-2025": excess.mean() / excess.std(),
    "1927-1965": excess.loc[1927:1965].mean() / excess.loc[1927:1965].std(),
    "1966-2025": excess.loc[1966:2025].mean() / excess.loc[1966:2025].std(),
})
return_per_year = (1 + yearly).prod() ** (1 / len(yearly)) - 1
volatility = yearly.std()
```
{% endcapture %}
{% include ft-chart.html id="shr-us" src="/assets/data/article-charts.json" label="Sharpe ratio, return and volatility of US shares, ten-year Treasury bonds and a 60/40 mix, 1927 to 2025, and before and after 1966" code=code_us mcp="What were the yearly Mkt-RF and RF returns in Kenneth French's US factor data from 1927 to 2025?" %}

**US shares paid about twice as much for their risk as Treasury bonds, with a ratio of 0.44 against 0.23.** Shares earned a much higher return and swung much more, and they still came out ahead after the return was divided by the swing.

A 60/40 mix of the two did a little better than shares alone, which is what theory predicts. Harry Markowitz showed in 1952 that combining assets that don't move in step lowers risk by more than it lowers return, so a mix can pay more per unit of risk than anything in it. Shares and bonds moved only loosely together. Over the whole century the mix's lead over shares is small enough to be chance, but it points the way the theory says.

The ratio of shares was also about the same after Sharpe published his paper in 1966 as before. That is to be expected, because the measure is a yardstick, with no pattern in it for investors to trade away.

## Over Ten Years the Ranking Flipped Often

A century of data gives a fairly precise ratio. Ten years of data do not, and the ratios of shares and bonds moved a lot from one decade to the next:

{% capture code_rolling %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1953-01-01", end_date="2025-12-31", benchmark_ticker=None)

# Kenneth French's monthly US market return above Treasury bills, and the bill rate
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc[:"2025-12"]

# Robert Shiller's ten-year Treasury yield, turned into the return of a ten-year bond bought at par each month
economics = Economics(start_date="1952-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data(rounding=None)
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
rate = shiller["Long Interest Rate"]
half = rate / 2
bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

monthly = pd.DataFrame({"Stocks": factors["Mkt-RF"] + factors["RF"], "Bonds": bonds, "Bills": factors["RF"]}).loc["1953-01":"2025-12"]
monthly["60/40"] = 0.6 * monthly["Stocks"] + 0.4 * monthly["Bonds"]
excess = monthly[["Stocks", "Bonds", "60/40"]].sub(monthly["Bills"], axis=0)

# Sharpe ratio of the past 120 months, annualised
rolling_sharpe = (excess.rolling(120).mean() * 12 / (excess.rolling(120).std() * np.sqrt(12))).dropna()
bonds_ahead = (rolling_sharpe["Bonds"] > rolling_sharpe["Stocks"]).mean()
```
{% endcapture %}
{% include ft-chart.html id="shr-rolling" src="/assets/data/article-charts.json" label="Ten-year Sharpe ratio of US shares, ten-year Treasury bonds and a 60/40 mix, windows ending December 1962 to December 2025" code=code_rolling mcp="What was the monthly Long Interest Rate in Robert Shiller's US stock market data from 2015 to 2025?" %}

**In about a third of all ten-year periods since 1953, bonds paid more for their risk than shares.** Shares had their worst decade in the ten years to 1974, which ended in the bear market that followed the oil embargo, and earned less than bills over it. Bonds had theirs up to the autumn of 1981, when Paul Volcker's Federal Reserve pushed interest rates to their highest level in modern US history, and their best in the decade after.

Most of that movement is chance. Ten years of returns are too few to tell an asset that pays well for its risk from one that was lucky, so one decade says little about the next.

The decade to 2025 shows how fast it can turn. Shares ended it well ahead, while bonds earned less than bills, because the rate rises of 2022, when the Federal Reserve fought the highest inflation in four decades, wiped out years of interest payments. In the decade to 2015, ten years earlier, bonds had been ahead.

## Shares Beat Bonds per Unit of Risk in Most Markets

The US is one market, and its stock market did better than most. The Jordà-Schularick-Taylor database has yearly returns for 16 markets back to 1870, through two world wars and Germany's hyperinflation, and the US result was the rule rather than the exception:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly real total returns of shares, long-term government bonds and short-term bills in 16 markets (Jorda-Schularick-Taylor)
equity = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=None)
bonds = economics.get_long_run_asset_returns(asset_class="bonds", real=True, accept_licence=True, rounding=None)
bills = economics.get_long_run_asset_returns(asset_class="bills", real=True, accept_licence=True, rounding=None)
for data in (equity, bonds, bills):
    data.index = [int(str(year)[:4]) for year in data.index]


def sharpe_ratio(asset, start=1870, end=2020):
    """Average yearly return above bills over its standard deviation, per market, for the years with data."""
    excess = (asset - bills).loc[start:end]
    return excess.mean() / excess.std()


by_market = pd.DataFrame({"Shares": sharpe_ratio(equity), "Government bonds": sharpe_ratio(bonds)}).sort_values("Shares", ascending=False)
before_and_after = pd.DataFrame({
    "1870-1965": [sharpe_ratio(equity, 1870, 1965).median(), sharpe_ratio(bonds, 1870, 1965).median()],
    "1966-2020": [sharpe_ratio(equity, 1966, 2020).median(), sharpe_ratio(bonds, 1966, 2020).median()],
}, index=["Shares", "Government bonds"])
```
{% endcapture %}
{% include ft-chart.html id="shr-markets" src="/assets/data/article-charts.json" label="Sharpe ratio of shares and government bonds in 16 markets, 1870 to 2020, and the median before and after 1966" code=code_markets mcp="What were the yearly real total returns of equity in Germany, Japan, the United Kingdom and the United States from 2010 to 2020, in the Jorda-Schularick-Taylor data?" %}

**Shares paid more for their risk than government bonds in 12 of the 16 markets.** In three more, France, Belgium and Germany, the two were level. Only in Portugal were bonds clearly ahead, because shares lost most of their value in the years after the Carnation Revolution of 1974 ended the dictatorship.

After 1966, the year Sharpe's paper came out, the lead of shares became smaller. They paid about the same for their risk as before, while bonds paid more, helped by the four decades of falling interest rates that began in the early 1980s. Over half a century, which is a long time for an investor, the gap between the two can almost close.

## Smoothed Prices Flatter Housing

By the same measure, housing beat everything. Across the 16 markets it earned almost as much above bills as shares with less than half the swings, so its ratio was more than twice as high. Taken at face value that would mean the same return for half the risk, which goes against the textbook trade-off. Part of the reason is in how the returns are measured:

{% capture code_housing %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly real total returns of housing, shares and short-term bills in 16 markets (Jorda-Schularick-Taylor)
housing = economics.get_long_run_asset_returns(asset_class="housing", real=True, accept_licence=True, rounding=None)
equity = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=None)
bills = economics.get_long_run_asset_returns(asset_class="bills", real=True, accept_licence=True, rounding=None)
for data in (housing, equity, bills):
    data.index = [int(str(year)[:4]) for year in data.index]


def sharpe_ratio(returns):
    excess = (returns - bills.loc[returns.index, returns.name]).dropna()
    return excess.mean() / excess.std()


rows = {}
for market in housing.columns:
    measured = housing[market].dropna()
    # Geltner (1993): take out the part of each year's return that repeats the last one
    smoothing = measured.autocorr()
    unsmoothed = ((measured - smoothing * measured.shift(1)) / (1 - smoothing)).dropna()
    rows[market] = {
        "Housing": sharpe_ratio(measured),
        "Unsmoothed housing": sharpe_ratio(unsmoothed),
        "Shares": sharpe_ratio(equity[market].dropna()),
    }

result = pd.DataFrame(rows).T.sort_values("Housing", ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="shr-housing" src="/assets/data/article-charts.json" label="Sharpe ratio of housing as measured and unsmoothed, and of shares, in 16 markets, 1870 to 2020" code=code_housing mcp="What were the yearly real total returns of housing in France, Japan, Sweden and the United States from 2010 to 2020, in the Jorda-Schularick-Taylor data?" %}

**Correcting for the smoothing cut the ratio of housing by almost a third.** A house price index is built from appraisals and sales spread over months, so it moves more slowly than the price of any single house. One year's return partly repeats that of the year before, which hides some of the swings.

Even corrected, housing stayed ahead of shares in almost every market, so smoothing is only part of the story. The rest is risk that volatility doesn't see. A national index is spread over millions of homes, while an owner holds one or a few. Next to that, buying and selling a house costs several percent, money in one is hard to get out quickly, and the rents are estimates. Nobody could have earned the index return as measured.

The same trap catches bonds. From 1942 to 1951 the Federal Reserve held long-term Treasury yields at about 2.5% to help finance the war, and with the price held still, US bonds hardly swung at all. That helps explain why US bonds look so much better before 1966 than after it.

## What This Means for an Asset Allocation

Over a century the Sharpe ratio confirms what the textbook says. Shares paid more for their risk than government bonds in the US and in most other markets, and in the US a mix of the two paid a little more than shares alone. **For a long-run assumption, history supports a ratio of about 0.3 to 0.45 for shares and about 0.2 for government bonds, with a mix at or a little above shares.**

Over ten years the same measure can't separate a good asset from a lucky one. A fund with a high ratio over a decade may be no better than one with a low ratio, so a ten-year track record says more about the decade than about the asset.

The trap to watch is anything whose price doesn't move every day: housing, private equity, private credit, or a bond market whose price is held by policy. Their ratios look high because their swings are understated. Before comparing them with listed assets, I would correct the returns for smoothing and add the costs of buying, selling and waiting to sell. The thing to check next to the ratio is how much one year's return repeats the last: the more it does, the more the swings are understated.

### Data and method

**Source:** monthly US market returns with dividends and one-month Treasury bill returns from [Kenneth French's Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2025, the ten-year Treasury yield from [Robert Shiller's US stock market data](https://shillerdata.com/){:target="_blank"}, and yearly total returns of shares, long-term government bonds, housing and short-term bills in 16 markets from the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (R6), 1870 to 2020, where it ends.

**How the series is built:** the bond return is that of a ten-year Treasury bond bought at par each month at Shiller's yield and sold a month later at the next month's yield. Before 1953 Shiller's yields are yearly values spread evenly over the months. The 60/40 mix is set back to 60% shares and 40% bonds every month. The 16 markets' returns are after inflation, in each market's own currency, so that the German hyperinflation of 1922 doesn't swamp the average. Housing returns are house price changes plus rents after costs.

**What I did to it:** the US Sharpe ratios use calendar-year returns from 1927 to 2025, the average excess return over bills divided by its standard deviation. The ten-year windows use monthly returns from January 1953, annualised by multiplying the monthly ratio by the square root of 12. In the 16 markets each ratio uses the years that market has data for, which leaves out 1923 in Germany and gaps around the world wars, and starts some markets later. Housing is unsmoothed with David Geltner's method: each year's return minus its first-order autocorrelation times last year's return, divided by one minus that autocorrelation.

**Limits:** returns are before costs, fees and taxes. Volatility treats gains and losses alike and misses crashes that come rarely, so the ratio understates the risk of assets with large, sudden losses. The bond and housing ratios depend on how smooth their data are, as the housing section shows.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** William Sharpe, [The Sharpe Ratio](https://web.stanford.edu/~wfsharpe/art/sr/sr.htm){:target="_blank"} (Journal of Portfolio Management, 1994), his own account of the measure and how to use it. Andrew Lo, [The Statistics of Sharpe Ratios](https://doi.org/10.2469/faj.v58.n4.2453){:target="_blank"} (Financial Analysts Journal, 2002), on how precise an estimated ratio is and what serial correlation does to it. Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan Taylor, [The Rate of Return on Everything, 1870–2015](https://doi.org/10.1093/qje/qjz012){:target="_blank"} (Quarterly Journal of Economics, 2019), the paper behind the 16-market data.

{% include ft-charts-script.html %}
