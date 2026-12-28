---
title: "Do Credit Spreads and Stocks Price the Same Risk?"
seo_title: "Credit Spreads and Stocks: Do They Price the Same Risk?"
date: 2036-01-22 15:00:00 +0100
last_modified_at: 2036-01-22
permalink: /articles/credit-spreads-and-stocks
excerpt: "Since the late 1990s the extra yield on US corporate bonds rose in four of every five months in which the S&P 500 fell sharply. Before that it rose in only about half of them, as often as it fell."
description: "Credit spreads and stocks, 1973 to 2025: since the late 1990s US corporate bond spreads widened in four of five sharp stock market falls, before that in about half."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Shareholders and lenders have a claim on the same companies, so the stock market and the corporate bond market should take fright at the same time. For a long time they did not."
key_points:
  - "Since the late 1990s the extra yield on US corporate bonds rose in four of every five months in which shares fell sharply. Before that it rose in about half of them."
  - "The change came mostly from government bonds. In a bad month for shares Treasury yields used to rise, and since 1999 they have fallen, which widens the spread."
  - "The spread followed shares: it moved mostly in the same month and kept widening the month after, but a wider spread said little about where shares went next."
cover:
  image: /assets/images/articles/credit-spreads-and-stocks/cover.jpg
  alt: "Engraving of Wall Street in the 1860s, crowded with men in top hats and a horse-drawn carriage, with the spire of Trinity Church at the end of the street between stone bank buildings."
  credit: "Wall Street from the corner of Hanover Street, from Matthew Hale Smith, Twenty Years Among the Bulls and Bears of Wall Street, 1870, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Twenty_years_among_the_bulls_and_bears_of_Wall_street_(1870)_(14776679474).jpg"
  position: "50% 70%"
  creator: "Matthew Hale Smith (book)"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In March 2020, as the pandemic closed much of the economy, the S&P 500 fell by about an eighth and the extra yield that US companies pay to borrow nearly doubled. Both markets took fright in the same month. In October 1987, when the S&P 500 lost more than a fifth in the crash of Black Monday, that extra yield barely moved.

Do the stock market and the corporate bond market price the same risk? Since the late 1990s they mostly have: the extra yield widened in four of every five sharp falls in US shares. Before that, the two markets hardly moved together at all. That matters for anyone who holds corporate bonds next to shares, because it decides how much of the bonds' risk is really stock market risk. I use the credit spread of US companies from the Federal Reserve Board from 1973, Moody's daily corporate bond yields from 1986 and German corporate bonds and the DAX from 1988, all to December 2025.

## Lenders and Shareholders Own the Same Company

The idea comes from Robert Merton, who in 1974 priced a company's debt with the same tools as an option.[^merton] Shareholders own what is left of the company after its debt is paid, which is like holding a call option on the value of the company. Lenders get their money back unless that value falls below the debt, so a corporate bond is a safe bond minus the risk of that loss. Both claims depend on the same two things: what the company is worth, and how much that value swings.

That gives two predictions. When share prices fall, the extra yield on the company's bonds, called the credit spread, should rise. And when shares swing more, lenders should ask for more, because a fall in value large enough to hurt them becomes more likely. Volatility measures those swings: how far share prices move up and down over a year. The second prediction shows up in the data year after year:

{% capture code_vol %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import FixedIncome, Toolkit

fixedincome = FixedIncome(start_date="1973-01-01", end_date="2025-12-31")

# the GZ credit spread of Gilchrist and Zakrajšek, monthly from 1973
spread = fixedincome.get_excess_bond_premium()["GZ Credit Spread"]
spread.index = spread.index.astype(str)
spread_per_year = spread.groupby(spread.index.str[:4]).mean()

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1972-12-29", end_date="2025-12-31", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Adj Close"]
prices.index = prices.index.astype(str)

# the volatility of daily returns in each calendar year, annualised
returns = np.log(prices.astype(float)).diff().dropna()
volatility = returns.groupby(returns.index.str[:4]).std() * np.sqrt(252)

correlation = spread_per_year.corr(volatility)
```
{% endcapture %}
{% include ft-chart.html id="cst-vol" src="/assets/data/article-charts.json" label="Yearly average GZ credit spread against S&P 500 volatility, 1973 to 2025" code=code_vol mcp="For each year from 1973 to 2025, what was the average GZ credit spread of Gilchrist and Zakrajšek, and what was the annualised volatility of daily S&P 500 returns in that year?" %}

**In years when US shares swung more, companies paid more to borrow.** In 2008, when Lehman Brothers failed, the spread was at its widest and the swings at their largest. In 2000 to 2002, when the dot-com bubble burst, spreads were wider than the swings alone would suggest, which is a first sign that the link is loose.

Merton's model also says how much the spread should move, and there it does less well. Pierre Collin-Dufresne, Robert Goldstein and Spencer Martin found that the variables that should in theory drive spread changes "have rather limited explanatory power", and that most of what is left moves together across bonds, as if one market-wide force sets it.[^cgm] So the direction is right, but the spread carries more than the risk of default.

## The Two Markets Only Moved Together From the Late 1990s

The first prediction, that a fall in shares comes with a wider spread, should show up month by month. A correlation measures that in one number: -1 if the spread always widened in step when shares fell, zero if the two had nothing to do with each other. For about two decades it stayed close to zero, and then it turned:

{% capture code_roll %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome, Toolkit

fixedincome = FixedIncome(start_date="1973-01-01", end_date="2025-12-31")

spread = fixedincome.get_excess_bond_premium()["GZ Credit Spread"]
spread.index = spread.index.astype(str)

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1972-12-29", end_date="2025-12-31", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Adj Close"]
prices.index = prices.index.astype(str)
month_end = prices.astype(float).groupby(prices.index.str[:7]).last()

changes = spread.diff().to_frame("spread").join(month_end.pct_change().rename("shares")).loc["1973-02":].dropna()

# the correlation over the five years to each month
rolling = changes["spread"].rolling(60).corr(changes["shares"])

# months in which the S&P 500 fell more than 5%, and how often the spread rose in them
for start, end in [("1973", "1996"), ("1997", "2025")]:
    falls = changes.loc[f"{start}-01":f"{end}-12"].query("shares < -0.05")
    print(start, end, len(falls), (falls["spread"] > 0).sum())

# Germany: the Bundesbank's corporate bond spread against the DAX, both as monthly averages
germany = fixedincome.get_corporate_bond_yields(countries="Germany", spread=True)[("Germany", "All ratings")]
germany.index = germany.index.astype(str)

dax_toolkit = Toolkit(["^GDAXI"], start_date="1987-12-30", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

dax = dax_toolkit.get_historical_data(period="daily")["Adj Close"]
dax.index = dax.index.astype(str)
dax_monthly = dax.astype(float).groupby(dax.index.str[:7]).mean()

german_changes = germany.diff().to_frame("spread").join(dax_monthly.pct_change().rename("shares")).loc["1988-02":].dropna()
german_rolling = german_changes["spread"].rolling(60).corr(german_changes["shares"])
```
{% endcapture %}
{% include ft-chart.html id="cst-roll" src="/assets/data/article-charts.json" label="Five-year correlation of monthly credit spread changes with share returns, United States 1977 to 2025 and Germany 1993 to 2025" code=code_roll mcp="Using month-end S&P 500 prices and the monthly GZ credit spread of Gilchrist and Zakrajšek from January 1973 to December 2025, what was the correlation of monthly spread changes with monthly S&P 500 returns over each rolling five-year window?" %}

**Since the late 1990s the spread rose in four of every five months in which US shares fell sharply, against about half before.** A sharp fall here is a month in which the S&P 500 lost more than 5%. Before the late 1990s such a fall told you nothing about the spread, which went up about as often as it went down. From 2003 the link stayed strong, through the financial crisis and the pandemic.

Germany went the same way a few years later: its corporate bond spread, from the Bundesbank, turned with the DAX in the early 2000s. Two sets of bonds and two stock markets making the same turn make it unlikely that the change comes from how one series was put together.

## Treasuries Made Much of the Difference

A credit spread is the yield on a company's bond minus the yield on a government bond of the same maturity. So it can widen because corporate yields rise, or because Treasury yields fall. With Moody's daily yields from 1986 I split the change in the spread in the months of a sharp fall in shares into those two parts:

{% capture code_split %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome, Toolkit

# Moody's yields come from FRED: set a free key in the FRED_API_KEY environment variable
fixedincome = FixedIncome(start_date="1986-01-01", end_date="2025-12-31")

yields = fixedincome.get_moodys_corporate_bond_yields(period="daily")["Baa"]
spread = fixedincome.get_moodys_corporate_bond_yields(period="daily", spread=True)["Baa"]
yields.index = yields.index.astype(str)
spread.index = spread.index.astype(str)

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1986-01-02", end_date="2025-12-31", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Adj Close"]
prices.index = prices.index.astype(str)

daily = yields.to_frame("Baa yield").join(spread.rename("Spread")).join(prices.astype(float).rename("S&P 500"), how="inner")
daily["Treasury yield"] = daily["Baa yield"] - daily["Spread"]
month_end = daily.groupby(daily.index.str[:7]).last()

changes = month_end[["Baa yield", "Treasury yield", "Spread"]].diff()
changes["S&P 500"] = month_end["S&P 500"].pct_change()
changes = changes.loc["1986-02":].dropna()

# the average change in each yield in months the S&P 500 fell more than 5%
for start, end in [("1986", "1998"), ("1999", "2025")]:
    period = changes.loc[f"{start}-01":f"{end}-12"]
    falls = period[period["S&P 500"] < -0.05]
    print(start, end, len(falls), falls[["Baa yield", "Treasury yield", "Spread"]].mean().round(4).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="cst-split" src="/assets/data/article-charts.json" label="Change in US corporate and Treasury yields in months the S&P 500 fell more than 5 percent, 1986 to 1998 and 1999 to 2025" code=code_split mcp="Using Moody's daily Baa corporate bond yield and its spread over the 10-year Treasury from January 1986 to December 2025, with month-end values, what was the average monthly change in the Baa yield, the Treasury yield and the spread in the months in which the S&P 500 fell more than 5 percent, for 1986 to 1998 and for 1999 to 2025?" %}

**In a bad month for shares, corporate bond yields rose by about a tenth of a point in both periods, so the Treasury yield decided what happened to the spread.** Up to 1998 it rose by almost as much, so the spread hardly moved. From 1999 it fell instead, as investors moved into government bonds, and the spread widened by about a quarter of a point.

That ties in with [the turn in the correlation between stocks and bonds](/articles/stock-bond-correlation) around 2000, when Treasuries began to rise in price when shares fell. Corporate bonds still spread risk in those months, since a yield rise of a tenth of a point is a small loss next to a fall of more than 5% in shares. But the protection came from the Treasury part of their yield. My reading is that in the earlier years inflation and interest rate news moved all yields together, though the data shows the timing, not the cause.

## The Spread Followed Shares

If both markets price the same risk at the same time, the spread should move in the same month as shares, not before or after. Simon Kwan showed in 1996 that for single companies past stock returns helped explain changes in their bond yields, while past bond yields said nothing about their stocks.[^kwan] The market as a whole shows the same:

{% capture code_lead %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome, Toolkit

fixedincome = FixedIncome(start_date="1973-01-01", end_date="2025-12-31")

spread = fixedincome.get_excess_bond_premium()["GZ Credit Spread"]
spread.index = spread.index.astype(str)

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1972-12-29", end_date="2025-12-31", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Adj Close"]
prices.index = prices.index.astype(str)
month_end = prices.astype(float).groupby(prices.index.str[:7]).last()

changes = spread.diff().to_frame("spread").join(month_end.pct_change().rename("shares")).loc["1973-02":].dropna()

# the spread change in a month against the share return two months earlier up to two months later
lags = {
    "Shares two months earlier": changes["spread"].corr(changes["shares"].shift(2)),
    "Shares one month earlier": changes["spread"].corr(changes["shares"].shift(1)),
    "Shares the same month": changes["spread"].corr(changes["shares"]),
    "Shares one month later": changes["spread"].corr(changes["shares"].shift(-1)),
    "Shares two months later": changes["spread"].corr(changes["shares"].shift(-2)),
}
```
{% endcapture %}
{% include ft-chart.html id="cst-lead" src="/assets/data/article-charts.json" label="Correlation of credit spread changes with share returns before and after, United States and Germany" code=code_lead mcp="Using the monthly GZ credit spread of Gilchrist and Zakrajšek and month-end S&P 500 prices from January 1973 to December 2025, what is the correlation of the monthly change in the spread with the S&P 500 return of the same month, of the month before and of the month after?" %}

**Most of the move came in the same month, and what came later followed shares: after a fall in stocks the spread kept widening the next month, but a wider spread told little about the next month's shares.** Weekly US data and the German data show the same pattern.

Since 2010 that delay has almost gone. For a professional it means that a widening spread mostly repeated what the stock market had already said. That is in line with [what the credit spread said about recessions](/articles/credit-spreads-recession-signal): more often confirmation than warning.

## Where the Link Misleads

The first trap is that at times the bond market moved first. In the summer of 2007, when two Bear Stearns hedge funds collapsed on subprime mortgage losses, the spread jumped by about half a point in a single month, while the S&P 500 went on to a record in October:

{% capture code_2007 %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome, Toolkit

fixedincome = FixedIncome(start_date="2006-01-01", end_date="2008-12-31")

spread = fixedincome.get_excess_bond_premium()["GZ Credit Spread"]
spread.index = spread.index.astype(str)

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-01-01", end_date="2008-12-31", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Adj Close"]
prices.index = prices.index.astype(str)
month_end = prices.astype(float).groupby(prices.index.str[:7]).last()

window = spread.loc["2006-01":"2008-12"].to_frame("GZ credit spread").join(month_end.rename("S&P 500"))
```
{% endcapture %}
{% include ft-chart.html id="cst-2007" src="/assets/data/article-charts.json" label="GZ credit spread and the S&P 500, 2006 to 2008" code=code_2007 mcp="What were the monthly GZ credit spread of Gilchrist and Zakrajšek and the month-end S&P 500 price from January 2006 to December 2008?" %}

**In 2007 the bond market took fright three months before the stock market peaked.** The spread covers companies outside finance, so this was not about the banks' own losses. My reading is that lenders asked more of every borrower once credit markets tightened, before the trouble showed in profits and share prices. One such episode in 53 years does not make a signal.

The second trap is the measure. Moody's and Bundesbank yields are built from quoted prices of many bonds, some of which trade rarely, so part of the delay behind shares may simply be bond prices that are updated late. That the delay shrank after 2010 fits this, but the data can't separate the two.

The third is the crisis years. The yearly link between spreads and the swings in shares is much weaker without 2008 and 2009. The month-to-month link is not: without the worst months of the financial crisis and March 2020 it is about as strong as with them.

## What This Means for Corporate Bonds Next to Shares

From the late 1990s to 2025 the credit spread of US companies behaved like a stock market measure. It widened in four of five sharp falls in shares and moved mostly in the same month as shares, and Germany shows the same from the early 2000s. **The credit part of a corporate bond carries stock market risk, and the Treasury part was what protected a portfolio of shares.**

For a professional that means two things. A corporate bond portfolio spreads risk less than its bond label suggests, because its spread widens when shares fall. That is Merton's point: a lender has in effect sold the shareholders an option on the company. And a widening spread is mostly a reading of the same news that moved shares, with 2007 as the exception worth watching for: a spread that widens while shares rise. The series to watch side by side are the credit spread, share prices and the correlation between stocks and Treasuries, since the protection depends on the last one.

[^merton]: [Robert C. Merton, On the Pricing of Corporate Debt: The Risk Structure of Interest Rates, Journal of Finance 29(2), 1974](https://doi.org/10.1111/j.1540-6261.1974.tb03058.x){:target="_blank"}
[^cgm]: [Pierre Collin-Dufresne, Robert S. Goldstein and J. Spencer Martin, The Determinants of Credit Spread Changes, Journal of Finance 56(6), 2001](https://doi.org/10.1111/0022-1082.00402){:target="_blank"}
[^kwan]: [Simon H. Kwan, Firm-Specific Information and the Correlation between Individual Stocks and Bonds, Journal of Financial Economics 40(1), 1996](https://ideas.repec.org/a/eee/jfinec/v40y1996i1p63-80.html){:target="_blank"}

### Data and method

**Source:** the GZ credit spread of Gilchrist and Zakrajšek from the [Federal Reserve Board](https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html){:target="_blank"}, monthly from January 1973. Moody's daily Baa corporate bond yield and its spread over the 10-year Treasury yield via FRED, from January 1986. The Deutsche Bundesbank's yield of German corporate bonds outstanding over Bunds, monthly, from 1957 (used from 1988). Daily S&P 500 prices via FinancialModelingPrep and daily DAX prices via Yahoo Finance. All data to 31 December 2025.

**How the series is built:** the GZ spread is the average spread of the senior unsecured bonds of a large sample of US non-financial companies, each over a synthetic Treasury bond with the same cash flows. Moody's Baa yield is the average yield of seasoned bonds rated Baa with 20 years or more to maturity; the Treasury yield in the split is that yield minus Moody's spread. The Bundesbank series and the monthly Moody's series are monthly averages; the GZ spread follows month-end Moody's yields far more closely than monthly averages, so I treat it as a month-end value.

**What I did to it:** for the US I paired the GZ spread with month-end S&P 500 prices, and the German spread with the monthly average of the DAX, so that both sides of each pair are measured the same way. Weekly changes run from Wednesday to Wednesday, to avoid Monday and Friday holidays. Volatility is the standard deviation of daily log returns in a calendar year times the square root of 252. A sharp fall is a month in which the S&P 500 price index fell more than 5%. Share returns are price returns without dividends.

**Limits:** correlations of monthly changes say whether the two markets moved together, not by how much a spread should move for a given fall in shares. The 1997 split comes from the turn in the five-year correlation, so the counts on both sides of it are not an independent test. The bars for shares one period earlier are too large to be chance in all three data sets; those for shares one period later could simply be chance. The free history of the ICE BofA high yield spread covers only a few years, which is why the article uses the GZ spread instead.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the GZ spread, Moody's yields and the Bundesbank yields in its [fixed income module](/projects/financetoolkit/docs/fixedincome) and the index prices through the Toolkit class. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** John Y. Campbell and Glen B. Taksler, [Equity Volatility and Corporate Bond Yields](https://doi.org/10.3386/w8961){:target="_blank"} (NBER working paper, 2002; Journal of Finance, 2003), who found that the volatility of a company's own shares "can explain as much cross-sectional variation in yields as can credit ratings". Simon Gilchrist and Egon Zakrajšek, [Credit Spreads and Business Cycle Fluctuations](https://doi.org/10.1257/aer.102.4.1692){:target="_blank"} (American Economic Review, 2012), on how the spread they built splits into expected defaults and an excess bond premium. For what the extra yield paid against defaults, see [what corporate bonds paid over a century](/articles/credit-spread-default-history).

{% include ft-charts-script.html %}
