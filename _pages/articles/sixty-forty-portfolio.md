---
title: "60/40 Portfolio History: When Shares and Bonds Both Fell"
seo_title: "60/40 Portfolio History: Returns From 1871 to 2025"
date: 2027-07-08 15:00:00 +0200
last_modified_at: 2027-07-08
permalink: /articles/sixty-forty-portfolio
excerpt: "US shares and bonds both lost money in 5 of the 154 calendar years from 1872 to 2025. After inflation it happened in 18 of them, and a 60/40 portfolio lost 11.1% on average in those years."
description: "60/40 portfolio history from 1871 to 2025: it returned 5.5% a year after inflation, and US shares and bonds both fell in 18 of 154 years, mostly with inflation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Bonds are in a balanced portfolio to hold up when shares fall. They did that in most of the bad years. In nearly all the others, prices were rising fast."
key_points:
  - "A US portfolio of 60% shares and 40% ten-year bonds returned 5.5% a year after inflation from 1871 to 2025, against 7.1% for shares alone, with a volatility of 9.1% against 14.1%."
  - "Shares and bonds both lost money after inflation in 18 of 154 calendar years, and 15 of those had inflation above 4%. Before inflation it happened in only five years, with 2022 as the worst."
  - "The record flatters the portfolio: from 1981 to 2021 it returned 7.7% a year after inflation, against 4.8% in the 111 years before. In 12 of 16 markets it fell by more than half at some point."
cover:
  image: /assets/images/articles/sixty-forty-portfolio/cover.jpg
  alt: "Oil painting of two rowers in white shirts and blue headscarves sitting one behind the other in a narrow red racing boat, with steamboats and a wooded river bank behind them."
  credit: "The Biglin Brothers Racing, Thomas Eakins, 1872, CC0 (National Gallery of Art, Washington, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Thomas_Eakins,_The_Biglin_Brothers_Racing,_1872,_NGA_42848.jpg"
  position: "50% 72%"
  creator: "Thomas Eakins"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 2022 US shares lost 20.1% after inflation and ten-year government bonds lost 20.2%. Every mix of the two, from all shares to all bonds, ended that year about 20% lower.

Spreading money over shares and bonds lowers the risk, and a portfolio of 60% shares and 40% bonds shows it: from 1871 to 2025 its returns moved about a third less than those of shares alone. But how often do both parts fall in the same year? Before inflation, both lost money in only 5 of the 154 calendar years from 1872 to 2025. After inflation it was 18, and in 15 of those years prices rose by more than 4%. The bonds are there for the years in which shares fall, so the years in which they fall too decide what the 40% is worth.

I use Robert Shiller's monthly US data from January 1871 to December 2025 and the yearly returns of 16 markets from 1871 to 2020. The bonds are ordinary government bonds and every portfolio stays within one country, so the test says nothing about bonds linked to inflation or about spreading over several countries.

## Bonds Took a Third Off the Risk

Nobody knows who came up with 60/40. Steve Foerster of the Ivey Business School went looking in [In Search of the 60/40 Stock/Bond Asset Allocation Origin](https://benefitscanada.com/wp-content/uploads/sites/7/2023/11/Steve-60-40-portfolio-IIC-2023-11-12.pdf){:target="_blank"} (a talk from 2023) and ended up with the managers of balanced funds, who moved from half and half to 60/40 in the early 1960s. The reasoning is easier to trace. Shares bring the return, and when the economy weakens interest rates fall and the bonds go up, as a 'shock absorber' for the portfolio. Foerster also points out that everything from before the 1960s is a real test, because the people who settled on the mix had not built it on that data. The value after inflation of $1 in each:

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

**The 60/40 portfolio returned 5.5% a year after inflation, against 7.1% for shares alone, with a volatility of 9.1% against 14.1%.** So the bonds took away about a third of the risk and a bit less than a quarter of the return.

Over 155 years that quarter adds up: $1 became about $3,780 in the mix and $40,300 in shares. Before 1960 the mix returned 5.8% a year and after it 5.0%, which means that the idea did fine on the years its inventors never looked at.

The benefit is smaller for someone who holds on for a decade. After ten years, 10.5% of all starting months had led to a loss with the 60/40 portfolio, against 11.1% with shares. The worst decade was milder with bonds, a loss of 3.9% a year against 5.9%, but the odds of a lost decade were hardly lower. Over 20 years a loss was rare for both. It happened a little more often to the mix, in less than 1% of cases, with starting months around 1901 and in the early 1960s, because inflation took a large part of the bonds' value in the 20 years that followed.

## Both Fell in 18 Years After Inflation and in 5 Before It

When shares fall, the bonds have to do their work. Shares lost money after inflation in 47 calendar years, and in 29 of those the bond had a gain, which fits [how bonds did in the worst years for shares](/articles/diversification-in-a-crash). These are the other 18, with the five years before inflation in the second tab:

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

**In the 18 years in which both fell, the 60/40 portfolio lost 11.1% on average, against 4.3% in the 29 years in which only shares fell.** The shares themselves did about the same in both groups, with average losses of 12.8% and 12.0%. The difference came from the bond, which lost 8.5% in the one and gained 7.8% in the other.

Inflation separates the two groups rather well. Prices rose by more than 4% in 39 of the 154 years, and both fell in 15 of those. In the other 115 years it happened three times, in 1966, 1994 and 2018, when interest rates went up without much inflation. This makes sense for a bond with fixed coupons, because higher prices make the coupons worth less and higher interest rates push down the price. Why shares fall in the same years is a harder question, which these returns don't answer.

Measured in dollars, most of this disappears. 1974 looks like a year in which bonds did their job, with a gain of 2.6% while shares lost 26.1%. Prices rose 12.3% that year, so the bond lost 8.7% of its purchasing power.

Seen this way 2022 was unusual because the loss showed up in dollars: the bond lost 15.0% before inflation, where the second-worst bond loss in the five years was 5.0%, in 1969.

## Inflation Hid a Fall of 44%

Calendar years cut the long falls into pieces, and those are what a pension fund or an endowment has to sit through. The distance of the 60/40 portfolio below its earlier high, in purchasing power and in dollars:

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

**Between December 1915 and June 1920 the 60/40 portfolio lost 43.7% of its purchasing power, while its value in dollars went up 14.3%.** Consumer prices doubled in those years. Shares and bonds each lost 44% after inflation, so no mix of the two would have helped. An investor who only looked at the account statement would not have seen the second-worst fall in the record.

The worst one was a different kind of fall. From September 1929 to June 1932 shares lost 76.8% and the mix 50.4%, because the bonds gained 38.1% while prices fell. The portfolio was back at its high in August 1935, more than a year before shares were. This is the crash that a 60/40 investor has in mind, and the bonds did what was expected of them.

The fall of 37.0% in 1973 and 1974 had inflation again, and it took until January 1985 to make up for it. In dollars the portfolio was whole nine years earlier, in January 1976. After the loss of 2022 the wait was shorter: the high of December 2021 was passed in December 2024, and a year later the portfolio stood 9.1% above it. Over the whole period the portfolio was more than 20% below its earlier high in 14.2% of months after inflation, and in 4.3% of months before inflation.

## In 14 of 15 Other Markets Both Fell More Often

The United States had no war on its own soil in these years and no hyperinflation. The same portfolio of domestic shares and government bonds in 16 markets, with the return in the first tab and the share of years in which both fell in the second:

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

**Shares and bonds both lost money after inflation in 18.3% of the years across the 16 markets, against 12.1% in the United States.** Only Denmark had fewer of those years. In France, Spain and Portugal it was about one year in four. Before inflation the share for all markets together is 6.9%, so abroad too most of these years only show up after inflation.

The American return was also the highest of the 16, at 5.5% a year in this database, and the median was 4.1%. In France it was 1.1%. The depth of the falls differs even more. In 12 of the 16 markets the portfolio lost more than half of its purchasing power at some point, and the median worst fall was 68.5%, against 46.8% in the United States. In France, Germany, Japan and Portugal more than 90% was lost, most of it in long periods of high inflation.

## Forty Good Years Carry the Reputation

Much of what is written about 60/40 rests on data from the 1980s on, and that period was exceptional. From December 1981 to December 2021 the ten-year yield went from 13.7% to 1.5%, and the portfolio returned 7.7% a year after inflation. In the 111 years before, it was 4.8%. The bonds account for a large part of it, with 4.9% a year after inflation in the good period and 1.8% before it. A yield that has already come down that far can't do it again.

The second trap is in the name. The 60 and the 40 are shares of the money, and the risk is divided differently. Edward Qian calculated in [Risk Parity Portfolios](https://www.panagora.com/assets/PanAgora-Risk-Parity-Portfolios-Efficient-Portfolios-Through-True-Diversification.pdf){:target="_blank"} (PanAgora, 2005) that shares were responsible for 93% of the risk of a 60/40 portfolio between 1983 and 2004. In Shiller's data it is 95% for the whole period and 87% from 1960 on, when the bond yield is a monthly series. A balanced portfolio is mostly a smaller position in shares.

The third is costs, which are left out everywhere above. With 1% a year the 5.5% becomes 4.4%. The choice of bond matters less here. With a five-year bond at the same yield the portfolio returned about the same, and both fell in 17 years instead of 18.

## What This Means for a Strategic Allocation

The 60/40 portfolio did what it promises in a recession or a crash with falling prices. Between 1929 and 1932, and again from October 2007 to March 2009, when shares halved after inflation and the bonds gained 18.8%, it lost far less than shares. It failed when inflation was the problem, in the 1910s, the 1940s, the 1970s and in 2022. A strategic allocation that relies on nominal bonds as its only protection is therefore covered for one of the two ways in which shares have lost money.

A stress test should have both. One with falling shares and falling interest rates is the easy case for a balanced portfolio. The other needs shares and bonds that fall together, and 1917 (a loss of 28.2%), 1974 (24.6%) and 2022 (20.0%) give the size of it. I would also measure the results after inflation, because the fall of 1915 to 1920 doesn't exist in dollars. For a return assumption the 5.5% is already generous, with 4.1% as the median of the 16 markets and 4.8% in the United States before 1982.

The series to watch is inflation, with 4% as a rough line. Above it, the 60/40 portfolio lost 1.7% a year on average after inflation, and below it the portfolio gained 8.8%. That is a description of 154 years and says nothing about what inflation will do next. It would stop being useful if central banks answered higher inflation in a way that kept bond prices up, or if the bonds in the portfolio were linked to inflation. [The withdrawal plans that ran out of money](/articles/four-percent-rule) started in the years before the inflation of the 1970s, with the same two assets.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the real total return price of the S&P Composite index, the long interest rate and consumer prices. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly returns on equity and government bonds for 16 countries, 1871 to 2020 (its last year), used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Shiller's prices are monthly averages of daily closes, with dividends reinvested. The long interest rate is the yield on ten-year US government bonds, with older long-term government yields before 1953.

**What I did to it:** the bond return is that of a ten-year bond bought at par at the yield of the month and sold a month later at the new yield. The 60/40 portfolio is brought back to its mix every month, and every year for the 16 markets. Calendar years run from December to December. Returns after inflation are divided by consumer prices. Volatility is the standard deviation of monthly returns after inflation, times the square root of 12. The share of the risk is each part's contribution to the variance of the monthly returns before inflation. For the 16 markets, 19 years without a return for shares or bonds are left out.

**Limits:** no taxes, and no costs except where stated. Monthly averages smooth the share prices, so the loss of 2022 differs from the one between two year-ends. The bond is a calculation from yields, and before 1953 those are yearly figures, which makes the bond look calmer than it was. Consumer prices before 1913 are an estimate, so the years 1887, 1899 and 1902 are less certain. From 1914 on, both fell in 15 of 112 years. The years that are missing abroad are mostly war years, so the worst falls were probably deeper.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Clifford Asness, [Why Not 100% Equities](https://www.aqr.com/Insights/Research/Journal-Article/Why-Not--Equities){:target="_blank"} (Journal of Portfolio Management, 1996), on a 60/40 portfolio with borrowed money against shares alone. Edward Qian, [Risk Parity Portfolios: Efficient Portfolios Through True Diversification](https://www.panagora.com/assets/PanAgora-Risk-Parity-Portfolios-Efficient-Portfolios-Through-True-Diversification.pdf){:target="_blank"} (PanAgora, 2005). Nga Pham, Bei Cui and Ummul Ruthbah, [The Performance of the 60/40 Portfolio: A Historical Perspective](https://rpc.cfainstitute.org/sites/default/files/docs/research-reports/monash-report-1_performance-of-the-6040_online.pdf){:target="_blank"} (CFA Institute, 2025), on four markets from 1900.

{% include ft-charts-script.html %}
