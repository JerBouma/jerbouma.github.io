---
title: "Do Low Real Interest Rates Raise Stock Valuations?"
seo_title: "Real Interest Rates and Stock Valuations Since 1881"
date: 2027-10-14 15:00:00 +0200
last_modified_at: 2027-10-14
permalink: /articles/real-interest-rates-stock-valuations
excerpt: "In December 2021 the real 10-year US yield was -1.0% and shares cost 38 times their ten-year average earnings. In December 2025 the yield was 1.9% and they cost 40 times. A lower real rate does raise prices when nothing else changes, but over longer periods something else nearly always did."
description: "Real interest rates and stock valuations tested on US data from 1881 to 2025 and sixteen markets: a clear link within a year, and none over a decade."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "A lower real rate makes future profits worth more, and that is often the whole argument for expensive shares. On the data since 1881 it also matters why the rate is low."
key_points:
  - "From 1982 to 2025 the US real 10-year yield and CAPE had a correlation of -0.73. From 1992 onwards it was -0.04."
  - "In sixteen countries shares returned 11.5% after inflation in years when the real yield fell and 2.9% when it rose, from 1960 to 2020."
  - "Over periods of ten years that difference was gone, with 5.1% a year when the real yield fell and 6.0% when it rose."
cover:
  image: /assets/images/articles/real-interest-rates-stock-valuations/cover.jpg
  alt: "Painting of a man in a red waistcoat opening the gates of a wooden canal lock under heavy clouds, while a small boat waits in the low water on the left."
  credit: "John Constable, Study of 'A boat passing a lock', about 1823 to 1826, National Gallery of Victoria, Melbourne, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:John_Constable_-_Study_of_A_boat_passing_a_lock_-_Google_Art_Project.jpg"
  position: "50% 60%"
  creator: "John Constable"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In December 2021 the 10-year inflation-linked US Treasury yielded -1.0%, and American shares cost 38 times their average earnings of the past ten years. Four years later the yield was 1.9% and shares cost 40 times those earnings.

Does a low real interest rate make shares more expensive? If nothing else changes, yes. Future profits are worth more when the rate used to discount them is lower, and the data shows this within a year, in America in 2022 and in most of the sixteen countries I looked at. Over ten years the link is gone, because the real rate rarely moves on its own.

This matters for anyone who defends a high valuation with a low interest rate, or expects shares to become cheap once rates go up. I use American data from 1881 to 2025 and share returns of sixteen countries up to 2020. The test is about what shares cost when real rates move and can't tell what they will return next.

## From 1982 the Real Yield Fell and CAPE Rose

Myron Gordon and Eli Shapiro wrote the formula down for companies in [1956](https://doi.org/10.1287/mnsc.3.1.102){:target="_blank"}: the dividend yield plus the growth of the dividend gives the return investors ask for. That return consists of a real interest rate and a premium for risk. With the same growth and the same premium, a lower real rate has to mean a lower dividend yield and therefore a higher price.

The years after 1982 look like a textbook example. The real yield is the 10-year Treasury yield minus expected inflation, and CAPE is the price over ten years of average earnings:

{% capture code_yields %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

# set a free FRED key in the FRED_API_KEY environment variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1982-01-01", end_date="2025-12-31", rounding=8)

shiller = economics.get_shiller_stock_market_data().astype(float)
expected_inflation = economics.get_model_inflation_expectations(maturity_years=[10])["10Y"].astype(float)

# the 10-year yield after the inflation the Cleveland Fed's model expects
real_yield = shiller["Long Interest Rate"] - expected_inflation
cape = shiller["CAPE"]

# the yield of the 10-year inflation-linked Treasury, averaged per month
linked = economics.get_real_yield_curve("United States")["United States"]["10Y"].astype(float).dropna()
linked = linked.groupby(linked.index.asfreq("M")).mean()

both = pd.concat([real_yield, np.log(cape)], axis=1, keys=["Real yield", "CAPE"]).dropna()
from_1982 = both.corr().iloc[0, 1]
from_1992 = both.loc["1992-01":].corr().iloc[0, 1]
```
{% endcapture %}
{% include ft-chart.html id="rrs-yields" src="/assets/data/article-charts.json" label="US real 10-year yield and CAPE, January 1982 to December 2025" code=code_yields mcp="What inflation did the Cleveland Fed model expect over ten years in July 1982, December 1991, July 2020 and December 2025, and what were the 10-year bond yield and CAPE in Robert Shiller's US stock market data in those months?" %}

**The real yield went from 8.0% in July 1982 to -0.7% in July 2020, and CAPE from 7 to 30.** Over the whole period to 2025 the correlation between the two is -0.73.

Most of that comes from the first ten years. By December 1991 the real yield had already come down to 3.6%, and from January 1992 the correlation is -0.04. In the late 1990s CAPE went to 44 while the real yield stayed around 3%. By December 2012 the yield was close to zero, and CAPE was 21.

## Before 1960 Low Real Yields Came With Cheap Shares

For the years before 1982 there is no measure of expected inflation that goes back far enough. I subtract the average inflation of the past ten years instead, which is what Robert Shiller does for his own comparison of shares and bonds. The months grouped by that real yield, and what shares typically cost in each group:

{% capture code_levels %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31", rounding=8)

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# the bond yield after the average inflation of the past ten years
prices = shiller["Consumer Price Index"]
real_yield = shiller["Long Interest Rate"] - ((prices / prices.shift(120)) ** (1 / 10) - 1)
inflation = prices / prices.shift(12) - 1

months = pd.DataFrame({"Real yield": real_yield, "Inflation": inflation, "CAPE": shiller["CAPE"]}).loc["1881-01":]

levels = [-1, 0, 0.01, 0.02, 0.03, 0.04, 0.05, 1]
medians, correlations = {}, {}
for start, end in [("1881-01", "1959-12"), ("1960-01", "2025-12")]:
    period = months.loc[start:end]
    medians[start] = period.groupby(pd.cut(period["Real yield"], levels))["CAPE"].agg(["median", "count"])
    correlations[start] = period["Real yield"].corr(np.log(period["CAPE"]))

by_inflation = months.groupby(pd.cut(months["Inflation"], [-1, 0, 0.02, 0.03, 0.04, 0.06, 0.08, 1]))["CAPE"].median()
```
{% endcapture %}
{% include ft-chart.html id="rrs-levels" src="/assets/data/article-charts.json" label="Median CAPE of US shares per level of the real yield, 1881 to 1959 and 1960 to 2025" code=code_levels mcp="Using Robert Shiller's US stock market data, what were CAPE, the 10-year bond yield and the consumer price index in June 1910, June 1920, June 1939, June 1949, June 1972 and June 1982?" %}

**With a real yield below zero shares typically cost 27 times earnings after 1960, and only 11 times before it.** The two periods slope in opposite directions.

What was different is the inflation behind it. Before 1960 the real yield was below zero mostly during and after the two world wars, when prices went up quickly and bond yields hardly moved. Investors got a low real rate and a lot of uncertainty with it. In the 2010s the real yield was low with inflation near 2%. The third tab shows that this matters by itself, as shares were most expensive with inflation between 2% and 3% and cost about half of that when it was above 8%. [Shares during inflation](/articles/stocks-during-inflation) goes further into why.

Robert Arnott, Denis Chaves and Tzee-man Chow called this pattern a ['mountain'](https://doi.org/10.3905/jpm.2017.44.1.055){:target="_blank"} in 2017. They found the highest valuations at moderate levels of both inflation and real rates, with lower ones on either side. I do find that shape for inflation. For real yields after 1960 I don't, because the low yields of the 2010s came with high valuations.

## The Formula Gives a CAPE of 12 Where It Was 40

How much should shares have reacted after 2021? The dividend yield was 1.3% in December 2021. If growth and the risk premium stay the same, every point that the real yield goes up is added to that 1.3%. The price this gives, next to the real one:

{% capture code_formula %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

# set a free FRED key in the FRED_API_KEY environment variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1982-01-01", end_date="2025-12-31", rounding=8)

shiller = economics.get_shiller_stock_market_data().astype(float)
cape = shiller["CAPE"]
dividend_yield = shiller["Dividend"] / shiller["Price"]

linked = economics.get_real_yield_curve("United States")["United States"]["10Y"].astype(float).dropna()
linked = linked.groupby(linked.index.asfreq("M")).mean()

# the formula: only the real yield changes from December 2021
start = "2021-12"
formula = cape[start] * dividend_yield[start] / (dividend_yield[start] + linked - linked[start])
compared = pd.DataFrame({"Actual": cape, "Formula": formula}).loc[start:]

# the changes over twelve months of the real yield and of CAPE
changes = pd.concat([linked.diff(12), np.log(cape).diff(12)], axis=1).loc["2022-01":].corr().iloc[0, 1]

# the dividend yield is the real yield plus the risk premium minus growth
expected_inflation = economics.get_model_inflation_expectations(maturity_years=[10])["10Y"].astype(float)
real_yield = shiller["Long Interest Rate"] - expected_inflation
parts = pd.DataFrame({"Dividend yield": dividend_yield, "Real yield": real_yield, "Risk premium minus growth": dividend_yield - real_yield})
averages = {f"{a} to {b}": parts.loc[f"{a}-01":f"{b}-12"].mean() for a, b in [(1982, 1991), (2012, 2021), (2023, 2025)]}
```
{% endcapture %}
{% include ft-chart.html id="rrs-formula" src="/assets/data/article-charts.json" label="CAPE of US shares and what the discount formula gives, December 2021 to December 2025" code=code_formula mcp="What were the 10-year real yields of US Treasuries in December 2021, October 2022 and December 2025, and what were CAPE, the dividend and the price in Robert Shiller's US stock market data in those months?" %}

**By December 2025 the formula gives a CAPE of 12, while the actual one was 40.** The direction was right at first. From December 2021 to October 2022 the real yield went up by 2.6 points and CAPE fell from 38 to 27. After that the yield stayed high and CAPE climbed back.

So growth or the premium must have moved as well, and the second tab shows by how much. Between the ten years to 1991 and the ten years to 2021 the average real yield fell by 5.0 points. The dividend yield followed by only 2.0 points. The other 3.0 points went into a higher risk premium, lower expected growth or both. After 2022 this part fell again, at the same time as the real yield rose.

The formula can't split the two, so what follows is my reading. Real rates tend to be low when people expect an economy to grow slowly or want safety above all, and neither is good news for shares. When expectations for growth pick up, the real rate goes up and profits are expected to grow faster as well, so the two effects partly cancel out.

## Sixteen Markets Agree on a Year and Not on a Decade

The United States is one country with one long fall in rates. I don't have CAPE for other countries over such a long period, but a change in valuation has to show up in the return. The average return on shares in sixteen countries, when the real yield fell and when it rose:

{% capture code_world %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

countries = [
    "Australia", "Belgium", "Denmark", "Finland", "France", "Germany", "Italy", "Japan",
    "Netherlands", "Norway", "Portugal", "Spain", "Sweden", "Switzerland",
    "United Kingdom", "United States",
]

economics = Economics(start_date="1900-01-01", end_date="2020-12-31", rounding=8)

# the licence of this database is for non-commercial use
shares = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)[countries]
bond_yields = economics.get_long_term_interest_rate(countries, period="yearly").astype(float)[countries]
inflation = economics.get_inflation_rate(countries, period="yearly").astype(float)[countries]

real_yield = bond_yields - (np.exp(np.log1p(inflation).rolling(10).mean()) - 1)

averages = {}
for years in [1, 5, 10]:
    returns = np.exp(np.log1p(shares).rolling(years).mean()) - 1
    periods = pd.DataFrame({
        "Change": real_yield.diff(years).loc["1960":].stack(),
        "Return": returns.loc["1960":].stack(),
    }).dropna()
    averages[years] = {
        "Real yield fell": periods.loc[periods["Change"] < 0, "Return"].mean(),
        "Real yield rose": periods.loc[periods["Change"] > 0, "Return"].mean(),
    }
```
{% endcapture %}
{% include ft-chart.html id="rrs-world" src="/assets/data/article-charts.json" label="Return on shares in sixteen countries when the real yield fell or rose, over 1, 5 and 10 years" code=code_world mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what was the real total return on equity of each of the sixteen countries in 1974, 1986 and 2019?" %}

**In years when the real yield fell shares returned 11.5% after inflation, and in years when it rose 2.9%.** That difference is too large to be chance, and fifteen of the sixteen countries have it. Japan is the exception. In the United States it is there as well, but it is less than a point.

Over five years the gap is a lot smaller, and over ten years it has turned around to 5.1% against 6.0%, a difference that could simply be chance. My explanation is that a fall in the rate gives a price increase once, while over ten years the return mostly depends on what companies earn.

## One Long Fall in Rates Is Close to One Observation

The first trap is the -0.73 itself. It comes from 528 months, which sounds like a lot, but they contain one large fall in the real yield and one large rise in CAPE. Over shorter windows the link keeps changing sign:

{% capture code_windows %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics

# set a free FRED key in the FRED_API_KEY environment variable or as Economics(..., fred_api_key="...")
economics = Economics(start_date="1871-01-01", end_date="2025-12-31", rounding=8)

shiller = economics.get_shiller_stock_market_data().astype(float)
cape = np.log(shiller["CAPE"])
prices, bond_yield = shiller["Consumer Price Index"], shiller["Long Interest Rate"]

past_ten_years = bond_yield - ((prices / prices.shift(120)) ** (1 / 10) - 1)
rolling = past_ten_years.rolling(120).corr(cape).loc["1890-12":]
share_positive = (rolling > 0).mean()

# three measures of the same real yield
linked = economics.get_real_yield_curve("United States")["United States"]["10Y"].astype(float).dropna()
measures = pd.DataFrame({
    "Inflation-linked bond": linked.groupby(linked.index.asfreq("M")).mean(),
    "Past ten years": past_ten_years,
    "Past twelve months": bond_yield - (prices / prices.shift(12) - 1),
}).loc["2003-01":]

# how much of CAPE a straight line through time explains, against one through the real yield
expected_inflation = economics.get_model_inflation_expectations(maturity_years=[10])["10Y"].astype(float)
data = pd.DataFrame({"CAPE": cape, "Real yield": bond_yield - expected_inflation}).dropna()
data["Time"] = range(len(data))
explained = {name: sm.OLS(data["CAPE"], sm.add_constant(data[[name]])).fit().rsquared for name in ["Real yield", "Time"]}
```
{% endcapture %}
{% include ft-chart.html id="rrs-windows" src="/assets/data/article-charts.json" label="Ten-year correlation of the US real yield and CAPE, 1890 to 2025, and three measures of the real yield" code=code_windows mcp="Using Robert Shiller's US stock market data, what were the 10-year bond yield, the consumer price index and CAPE in December 2011, December 2020 and December 2021, and what was the US 10-year real yield in December 2021?" %}

**In 65% of all ten-year windows since 1890 a higher real yield went together with a higher CAPE.** Next to that, a straight line through the calendar explains 49% of the differences in CAPE since 1982 and the real yield 54%. So the date does nearly as well as the real yield, and almost anything that went down steadily from 1982 would have looked like a good explanation.

The second trap is which real yield you take. In December 2021 the inflation-linked bond gave -1.0%. With the inflation of the past twelve months it was -5.6%, because prices had just gone up by 7%. That last number only makes sense for a 10-year bond if inflation stays at 7% for ten years, which the bond market didn't expect.

The third is the level of CAPE. American shares have become more expensive over the past century for several reasons, and rates are only one of them. That is why I split the history at 1960, and the group with a real yield below zero shows what an average over all years would hide. [The test of CAPE as a forecast](/articles/cape-ratio-predictive-power) ran into the same problem.

## What This Means for a Valuation Model

In a discounted cash flow model the real rate, the growth rate and the risk premium are three separate inputs, and it is easy to change one of them. Based on this data I wouldn't. A model that only lowers the rate from the average of 1982 to 1991 to that of 2012 to 2021 counts 5.0 points, where the dividend yield moved by 2.0. If the rate in a model goes down, I would want to know which growth rate belongs to that lower rate.

For a scenario it depends on the horizon. A shock to the real rate within a year should hit share prices, and 2022 is a fair example with a CAPE that went down by 29% in ten months. For a scenario over ten years I would let rates and growth move together, and I wouldn't assume that a lower real rate gives a better return.

What I would watch is the inflation-linked yield next to the dividend yield. In December 2025 the first was 1.9% and the second 1.1%, with a CAPE of 40. In the formula this only works when the growth of dividends is higher than the risk premium, which was also the case in January 2000. So such a price depends on expected profits, and a fall in the real rate would only support it if those expectations stay where they are. How the same question looks with the normal bond yield is in [the test of the Fed model](/articles/fed-model-valuation).

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly from 1871 to December 2025. Expected inflation comes from the Federal Reserve Bank of Cleveland (from 1982) and the yield of inflation-linked bonds from the US Treasury (from 2003). Share returns of sixteen countries come from the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"}, which ends in 2020, and their bond yields and inflation from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}.

**How the series is built:** CAPE is the price of the S&P Composite index divided by average earnings of the past ten years, both after inflation. Daily real yields are averaged per month, as Shiller's prices are monthly averages as well. The bond yield is the 10-year Treasury yield from 1953 and that of long-term government bonds before it.

**What I did to it:** I measured the real yield in four ways: with expected inflation, with inflation-linked bonds, and with the inflation of the past ten years and past twelve months. Correlations use the logarithm of CAPE. The formula changes the real yield and keeps growth and the risk premium where they were in December 2021. Whether a difference could be chance is tested with standard errors that allow for months that resemble each other, and for the sixteen countries for years in which all markets moved together.

**Limits:** past inflation is a rough stand-in for expected inflation. The dividend yield leaves out share buybacks, so the level of what is left for premium and growth is too low in recent decades. A 10-year yield is short for shares, whose profits lie much further away. The other countries show returns and no valuations.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has all of these sources in its [Economics module](/projects/financetoolkit/docs/economics). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Robert Arnott, Denis Chaves and Tzee-man Chow, [King of the Mountain: The Shiller P/E and Macroeconomic Conditions](https://doi.org/10.3905/jpm.2017.44.1.055){:target="_blank"} (Journal of Portfolio Management, 2017). John Campbell and Robert Shiller, [The Dividend-Price Ratio and Expectations of Future Dividends and Discount Factors](https://ideas.repec.org/p/nbr/nberwo/2100.html){:target="_blank"} (NBER, 1986), which tests the formula with changing real rates. Myron Gordon and Eli Shapiro, [Capital Equipment Analysis: The Required Rate of Profit](https://doi.org/10.1287/mnsc.3.1.102){:target="_blank"} (Management Science, 1956).

{% include ft-charts-script.html %}
