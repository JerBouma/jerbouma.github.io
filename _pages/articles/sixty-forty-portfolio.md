---
title: "60/40 Portfolio History: When Shares and Bonds Both Fell"
seo_title: "60/40 Portfolio History: Returns From 1871 to 2025"
date: 2029-01-02 15:00:00 +0100
last_modified_at: 2027-07-08
permalink: /articles/sixty-forty-portfolio
excerpt: "From 1872 to 2025 US shares and bonds both lost money after inflation in 18 of 154 calendar years. In nearly all of them prices were rising fast, which is when a 60/40 portfolio protected least."
description: "60/40 portfolio history from 1871 to 2025: bonds took a third off the risk, but shares and bonds fell together in 18 years, nearly all with high inflation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Bonds are in a balanced portfolio to hold up when shares fall. They did that in most of the bad years. In nearly all the others, prices were rising fast."
key_points:
  - "From 1871 to 2025 a US portfolio of 60% shares and 40% ten-year bonds returned 5.5% a year after inflation, a little less than shares alone, with about a third less risk."
  - "Shares and bonds both lost money after inflation in 18 of 154 calendar years, nearly all of them years in which prices rose fast. In dollars, most of those losses didn't show."
  - "The US record is a good one. In most other markets both fell more often, and the long fall in interest rates after 1981 flatters the average."
cover:
  image: /assets/images/articles/sixty-forty-portfolio/cover.jpg
  alt: "Oil painting of two rowers in white shirts and blue headscarves sitting one behind the other in a narrow red racing boat, with steamboats and a wooded river bank behind them."
  credit: "The Biglin Brothers Racing, Thomas Eakins, 1872, CC0 (National Gallery of Art, Washington, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Thomas_Eakins,_The_Biglin_Brothers_Racing,_1872,_NGA_42848.jpg"
  position: "50% 72%"
  creator: "Thomas Eakins"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 2022 US shares lost a fifth of their value after inflation, and ten-year government bonds lost a fifth as well. Every mix of the two, from all shares to all bonds, ended that year about 20% lower.

Spreading money over shares and bonds lowers the risk, and a portfolio of 60% shares and 40% bonds shows it: from 1871 to 2025 its returns swung about a third less than those of shares alone. The bonds are there for the years in which shares fall, so what the 40% is worth depends on the years in which bonds fall as well.

In dollars, shares and bonds both lost money in only 5 of the 154 calendar years from 1872 to 2025. After inflation, which means counting what the money could still buy, it happened in 18 of them, and in nearly all of those prices were rising fast.

I use Robert Shiller's monthly US data from January 1871 to December 2025 and the yearly returns of 16 markets from 1871 to 2020. The bonds are ordinary government bonds and every portfolio stays within one country, so the test says nothing about bonds linked to inflation or about spreading money over several countries.

## Bonds Took a Third Off the Risk

Nobody knows who came up with 60/40. Steve Foerster of the Ivey Business School went looking for its origin, in [In Search of the 60/40 Stock/Bond Asset Allocation Origin](https://benefitscanada.com/wp-content/uploads/sites/7/2023/11/Steve-60-40-portfolio-IIC-2023-11-12.pdf){:target="_blank"} (a talk from 2023) and ended up with the managers of balanced funds in the early 1960s. The reasoning is easier to trace. Shares bring the return, and when the economy weakens, interest rates fall and bond prices go up, as a 'shock absorber' for the portfolio. Over the long run the shares pulled far ahead, and the mix gave up part of that for a calmer ride:

{% capture code_record %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)

# monthly returns of US shares, and of a ten-year bond bought at par and rolled every month
prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
shares = (shiller["Real Total Return Price"] * prices).pct_change().fillna(0)
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = ((before / rate) * (1 - discount) + discount + before / 12 - 1).fillna(0)

# value of $1 before and after inflation, with the mix restored every month
nominal = pd.DataFrame({
    "US shares": (1 + shares).cumprod(),
    "60/40": (1 + 0.6 * shares + 0.4 * bonds).cumprod(),
    "Ten-year bonds": (1 + bonds).cumprod(),
})
real = nominal.div(prices / prices.iloc[0], axis=0)


def yearly_return(start, end):
    """Return per year after inflation between two months."""
    path = real.loc[start:end]
    return (path.iloc[-1] / path.iloc[0]) ** (12 / (len(path) - 1)) - 1


whole_period = yearly_return("1871-01", "2025-12")
before_1981, after_1981 = yearly_return("1871-01", "1981-12"), yearly_return("1981-12", "2021-12")
before_1960, after_1960 = yearly_return("1871-01", "1959-12"), yearly_return("1959-12", "2025-12")
volatility = real.pct_change().std() * 12**0.5

# share of ten-year and twenty-year periods that ended with a loss
lost = {years: ((real.shift(-12 * years) / real).dropna() < 1).mean() for years in (10, 20)}
ahead_of_shares = ((real.shift(-120) / real).dropna().pipe(lambda x: x["60/40"] > x["US shares"])).mean()


def share_of_risk(start):
    """Part of the variance of the 60/40 portfolio that comes from its shares."""
    covariance, weights = np.cov(shares[start:], bonds[start:]), np.array([0.6, 0.4])
    return 0.6 * (covariance @ weights)[0] / (weights @ covariance @ weights)


risk = {start: share_of_risk(start) for start in ("1871-02", "1960-01")}

# a yearly cost of 1%
after_costs = (real["60/40"].iloc[-1] * 0.99 ** ((len(real) - 1) / 12)) ** (12 / (len(real) - 1)) - 1
```
{% endcapture %}
{% include ft-chart.html id="sf-record" src="/assets/data/article-charts.json" label="Value after inflation of 1 dollar in US shares, ten-year bonds and a 60/40 portfolio, January 1871 to December 2025" code=code_record mcp="Using Robert Shiller's US stock market data, what were the real total return price, the long interest rate and the consumer price index in January 1871, December 1981 and December 2025?" %}

Volatility measures how far returns swing around their average, and it is the usual yardstick for risk. **The bonds took about a third off the volatility of shares and a bit less than a quarter off the return.** The mix returned 5.5% a year after inflation, against 7.1% for shares alone, and over 155 years that gap added up: $1 grew to more than ten times as much in shares as in the mix. The mix did about as well before 1960 as after it, so the idea also held up in the years after it was thought of.

For someone who holds on for ten years, the bonds helped less. A decade that ended with a loss after inflation was about as common with the mix as with shares alone, in around one in ten starting months, even though the worst decade was milder with bonds.

## When Both Fell, Prices Were Rising Fast

When shares fall, the bonds have to do their work. In 47 calendar years since 1872 shares lost money after inflation, and in 29 of those the bond made a gain, which fits [how bonds did in the worst years for shares](/articles/diversification-in-a-crash). In the other 18 years the bond lost money as well:

{% capture code_both %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)

# monthly returns of US shares, and of a ten-year bond bought at par and rolled every month
prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
shares = (shiller["Real Total Return Price"] * prices).pct_change().fillna(0)
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = ((before / rate) * (1 - discount) + discount + before / 12 - 1).fillna(0)

# value of $1 before and after inflation, with the mix restored every month
nominal = pd.DataFrame({
    "US shares": (1 + shares).cumprod(),
    "60/40": (1 + 0.6 * shares + 0.4 * bonds).cumprod(),
    "Ten-year bonds": (1 + bonds).cumprod(),
})
real = nominal.div(prices / prices.iloc[0], axis=0)

# calendar years, from December to December
december = real.index.str.endswith("-12")
by_year = real[december].pct_change().dropna()
by_year_nominal = nominal[december].pct_change().dropna()
inflation = prices[december].pct_change().dropna()

legs = ["US shares", "Ten-year bonds"]
both_fell = (by_year[legs] < 0).all(axis=1)
both_fell_nominal = (by_year_nominal[legs] < 0).all(axis=1)
after_inflation, before_inflation = by_year[both_fell], by_year_nominal[both_fell_nominal]

# the years in which shares fell, with and without the bond
averages = by_year[by_year["US shares"] < 0].groupby(both_fell).mean()

# years with inflation above 4% against all others
by_inflation = pd.DataFrame({"both fell": both_fell, "60/40": by_year["60/40"]}).groupby(inflation > 0.04).agg(["mean", "sum", "count"])
```
{% endcapture %}
{% include ft-chart.html id="sf-both" src="/assets/data/article-charts.json" label="Returns of US shares and ten-year government bonds in the calendar years from 1872 to 2025 in which both lost money" code=code_both mcp="Using Robert Shiller's US stock market data, what were the real total return price, the long interest rate and the consumer price index in December 1916, December 1917, December 2021 and December 2022?" %}

**In the years in which both fell, the 60/40 portfolio lost about 11% on average, against about 4% in the years in which only shares fell.** The shares lost about the same in both groups, so the difference came from the bond.

Inflation separates the two groups rather well. In 15 of those 18 years prices rose by more than 4%. The other three, 1966, 1994 and 2018, were years in which interest rates went up without much inflation. That makes sense for a bond with fixed coupons, because higher prices make the coupons worth less and higher interest rates push down its price. Why shares fall in the same years is a harder question, which these returns don't answer.

Measured in dollars, most of these losses disappear. In 1974, in the middle of the first oil crisis, the bond made a small gain in dollars, but prices rose 12% that year, so it still lost purchasing power. 2022, when inflation was at its highest in forty years, was unusual because the bond lost 15% in dollars too.

## Inflation Hid the Second-Worst Fall

Calendar years cut the long falls into pieces, while a pension fund has to sit through the whole fall. Measured as the distance below its earlier high, the 60/40 portfolio had its two deepest falls in very different periods:

{% capture code_falls %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)

# monthly returns of US shares, and of a ten-year bond bought at par and rolled every month
prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
shares = (shiller["Real Total Return Price"] * prices).pct_change().fillna(0)
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = ((before / rate) * (1 - discount) + discount + before / 12 - 1).fillna(0)

# value of $1 before and after inflation, with the mix restored every month
nominal = pd.DataFrame({
    "US shares": (1 + shares).cumprod(),
    "60/40": (1 + 0.6 * shares + 0.4 * bonds).cumprod(),
    "Ten-year bonds": (1 + bonds).cumprod(),
})
real = nominal.div(prices / prices.iloc[0], axis=0)

# distance below the highest value reached before
falls = pd.DataFrame({
    "After inflation": real["60/40"] / real["60/40"].cummax() - 1,
    "Before inflation": nominal["60/40"] / nominal["60/40"].cummax() - 1,
})

# what each part did between the high and the low
spells = [("1915-12", "1920-06"), ("1929-09", "1932-06"), ("1973-01", "1974-12"), ("2021-12", "2022-10")]
parts = pd.DataFrame({f"{high} to {low}": real.loc[low] / real.loc[high] - 1 for high, low in spells})
before_inflation = pd.DataFrame({f"{high} to {low}": nominal.loc[low] / nominal.loc[high] - 1 for high, low in spells})
```
{% endcapture %}
{% include ft-chart.html id="sf-falls" src="/assets/data/article-charts.json" label="Fall of a US 60/40 portfolio from its earlier high, after and before inflation, January 1871 to December 2025" code=code_falls mcp="Using Robert Shiller's US stock market data, what were the real total return price, the long interest rate and the consumer price index in December 1915, June 1920, January 1973 and December 1974?" %}

**Between December 1915 and June 1920 the 60/40 portfolio lost 44% of its purchasing power, while its value in dollars went up.** Consumer prices doubled in those years, during and after the First World War. Shares and bonds lost about the same, so no mix of the two would have helped, and an investor who only looked at the account statement would have seen little of the fall.

The worst fall was of a different kind. From September 1929 to June 1932, in the Great Depression, shares lost about three quarters and the mix about half, because the bonds gained while prices fell. This is the crash a 60/40 investor has in mind, and the bonds did what was expected of them.

Inflation was also behind the third deep fall, a loss of more than a third in 1973 and 1974, when the OPEC oil embargo quadrupled the price of oil. It took until 1985 to make up for it.

## Abroad Both Fell More Often

The United States had no war on its own soil in these years and no hyperinflation. The same portfolio of domestic shares and government bonds did less well in most of the other 15 markets:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly returns after inflation in 16 countries, used under the database's non-commercial licence
equity = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
bonds = economics.get_long_run_asset_returns(asset_class="bonds", real=True, accept_licence=True).astype(float)

results = {}
for country in equity:
    pair = pd.DataFrame({"shares": equity[country], "bonds": bonds[country]}).loc["1871":].dropna()
    mix = 1 + 0.6 * pair["shares"] + 0.4 * pair["bonds"]
    value = pd.concat([pd.Series([1.0]), mix.cumprod()])
    results[country] = {
        "Return": mix.prod() ** (1 / len(mix)) - 1,
        "Both fell": (pair < 0).all(axis=1).mean(),
        "Deepest fall": (value / value.cummax() - 1).min(),
    }

results = pd.DataFrame(results).T.sort_values("Return", ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="sf-markets" src="/assets/data/article-charts.json" label="Yearly return after inflation of a 60/40 portfolio and share of years in which shares and bonds both lost money in 16 markets, 1871 to 2020" code=code_markets mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what were the yearly returns after inflation on equity and on bonds in the United States, France and the United Kingdom from 1914 to 1920?" %}

**Across the 16 markets shares and bonds both lost money after inflation in almost one year in five, against about one in eight in the United States.** Only Denmark had fewer of those years, and in France, Spain and Portugal it was about one year in four.

The American return of 5.5% a year was also the highest of the 16, where the typical market made about 4%. The falls were deeper elsewhere as well. In 12 of the 16 markets the portfolio lost more than half of its purchasing power at some point, mostly in long periods of high inflation.

## Forty Good Years Carry the Reputation

Much of what is written about 60/40 rests on data from the 1980s on, and that period was exceptional. From December 1981 to December 2021 the ten-year yield fell from almost 14% to under 2%, and when yields fall, a bond that is already held goes up in price. The portfolio returned almost 8% a year after inflation in those 40 years, against less than 5% in the 111 years before. A yield that has already come down that far can't fall by as much again.

The second trap is in the name. The 60 and the 40 are shares of the money, and the risk is divided very differently. Edward Qian showed in [Risk Parity Portfolios](https://www.panagora.com/assets/PanAgora-Risk-Parity-Portfolios-Efficient-Portfolios-Through-True-Diversification.pdf){:target="_blank"} (PanAgora, 2005) that shares carried more than 90% of the risk of a 60/40 portfolio, and in Shiller's data it is about 95%. A balanced portfolio is mostly a smaller position in shares.

The third is costs, which are left out everywhere above. A cost of 1% a year turns the 5.5% into 4.4%.

## What This Means for a Strategic Allocation

The 60/40 portfolio did what it promises in a crash with falling prices, between 1929 and 1932 and again in the financial crisis of 2008. It failed when inflation was the problem, in the 1910s, the 1940s, the 1970s and in 2022. A strategic allocation that relies on ordinary government bonds as its only protection is therefore covered for one of the two ways in which shares have lost money.

A stress test should include both cases. Falling shares with falling interest rates is the easy case for a balanced portfolio. The hard case has shares and bonds falling together. In the worst such years, 1917, 1974 and 2022, the portfolio lost between a fifth and more than a quarter. I would measure this after inflation, because the fall of 1915 to 1920 hardly shows in dollars. I would also treat the 5.5% a year as a generous return assumption, as it comes from the best of the 16 markets.

The figure to watch is inflation, with 4% as a rough line. In the years above it the 60/40 portfolio lost about 2% on average after inflation, and in the years below it the portfolio gained about 9%. That is a description of 154 years and says nothing about what inflation will do next. It would stop being useful if central banks answered higher inflation in a way that kept bond prices up, or if the bonds in the portfolio were linked to inflation. [The withdrawal plans that ran out of money](/articles/four-percent-rule) started in the years before the inflation of the 1970s and held the same two assets.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the real total return price of the S&P Composite index, the long interest rate and consumer prices. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly returns on equity and government bonds for 16 countries, 1871 to 2020 (its last year), used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Shiller's prices are monthly averages of daily closes, with dividends reinvested. The long interest rate is the yield on ten-year US government bonds, with older long-term government yields before 1953.

**What I did to it:** the bond return is that of a ten-year bond bought at par at the yield of the month and sold a month later at the new yield. The 60/40 portfolio is brought back to its mix every month, and every year for the 16 markets. Calendar years run from December to December. Returns after inflation are divided by consumer prices. Volatility is the standard deviation of monthly returns after inflation, times the square root of 12. The share of the risk is each part's contribution to the variance of the monthly returns before inflation. For the 16 markets, 19 years without a return for shares or bonds are left out. With a five-year bond at the same yield the portfolio returned about the same, and both fell in 17 years instead of 18.

**Limits:** no taxes, and no costs except where stated. Monthly averages smooth the share prices, so the loss of 2022 differs from the one between two year-ends. The bond is a calculation from yields, and before 1953 those are yearly figures, which makes the bond look calmer than it was. Consumer prices before 1913 are an estimate, so the years 1887, 1899 and 1902 are less certain. From 1914 on, both fell in 15 of 112 years. The years that are missing abroad are mostly war years, so the worst falls were probably deeper.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Clifford Asness, [Why Not 100% Equities](https://www.aqr.com/Insights/Research/Journal-Article/Why-Not--Equities){:target="_blank"} (Journal of Portfolio Management, 1996), on a 60/40 portfolio with borrowed money against shares alone. Edward Qian, [Risk Parity Portfolios: Efficient Portfolios Through True Diversification](https://www.panagora.com/assets/PanAgora-Risk-Parity-Portfolios-Efficient-Portfolios-Through-True-Diversification.pdf){:target="_blank"} (PanAgora, 2005). Nga Pham, Bei Cui and Ummul Ruthbah, [The Performance of the 60/40 Portfolio: A Historical Perspective](https://rpc.cfainstitute.org/sites/default/files/docs/research-reports/monash-report-1_performance-of-the-6040_online.pdf){:target="_blank"} (CFA Institute, 2025), on four markets from 1900.

{% include ft-charts-script.html %}
