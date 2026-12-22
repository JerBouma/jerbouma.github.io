---
title: "Do Real Yields Drive the Gold Price?"
seo_title: "Gold and Real Yields: The Link Tested From 2003 to 2025"
date: 2033-10-25 15:00:00 +0200
last_modified_at: 2033-10-25
permalink: /articles/gold-real-yields
excerpt: "From 2008 to 2021 gold moved closely against the US real yield. After 2022 the link in levels broke: by December 2025 gold cost three to four times what the old relationship gave, though month to month a rise in real yields still pulled it down."
description: "Do real yields drive gold? Gold moved against the 10-year TIPS yield from 2008 to 2021, then broke away: by 2025 it cost three to four times the model price."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Gold pays no interest, so it should be worth less when safe bonds pay more after inflation. From the financial crisis of 2008 to 2021 the gold price behaved much like that. Then real yields rose and gold went up anyway."
key_points:
  - "From 2003 to 2021 the gold price after inflation moved against the 10-year US real yield, most clearly from 2008: each percentage point on the yield came with a gold price about a quarter lower."
  - "In 2022 the real yield rose by more than two percentage points and the old relationship gave a gold price about half as high. Gold lost about 6% after inflation, and by December 2025 it cost three to four times what the relationship gave."
  - "Month to month the link held: a month in which the real yield rose was usually a weak month for gold, before 2022 and after it. In Britain the link came and went before 2003, and after 2022 it broke in Britain and Germany too."
cover:
  image: /assets/images/articles/gold-real-yields/cover.jpg
  alt: "Painting of a woman in a blue jacket and white headscarf weighing gold on a small hand scale at a table by a leaded window, in a room with a gilded leather wall."
  credit: "Woman Weighing Gold, Pieter de Hooch, about 1664, public domain (Gemäldegalerie, Berlin, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_de_Hooch_(1629_-_in_oder_nach_1679)_-_Woman_weighing_Gold_-_1401B_-_Gemäldegalerie.jpg"
  position: "50% 45%"
  creator: "Pieter de Hooch"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2022 the yield on a 10-year US inflation-protected Treasury rose from about -1% to about 1.4%. By the relationship that had held since the financial crisis of 2008, gold should have lost about half of its value after inflation. It lost about 6%.

Do real yields drive the price of gold? For most of the years from 2003 to 2021 they did: each percentage point on the real yield came with a gold price about a quarter lower. After 2022 the link in levels broke, and by December 2025 gold cost three to four times what the old relationship gave. Month to month, though, a rise in real yields still pulled gold down, after 2022 as much as before. That matters to anyone who values gold, or hedges it, with a model built on real yields. I use the US Treasury's yields on inflation-protected bonds and the World Bank's monthly gold price from January 2003 to December 2025, with Britain from 1988 and Germany from 2014 as a check.

## Gold Pays No Interest, So Real Yields Should Matter

A bar of gold pays nothing. An inflation-protected government bond pays a fixed return on top of inflation, the real yield. When that yield is high, holding gold costs a lot in income given up, and when it is below zero, holding gold costs nothing at all. Claude Erb and Campbell Harvey put the two side by side in 2013 and found a correlation of -0.82 since 1997, where -1 would mean that the two always moved in opposite directions.[^eh] They also warned that it could be a coincidence of one period, as in Britain the link was far weaker.

The real yield used here is that of a 10-year Treasury Inflation-Protected Security (TIPS), and it went a long way in these years:

{% capture code_yield %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2003-01-01", end_date="2025-12-31")

real_yields = economics.get_real_yield_curve(countries="United States", period="daily")

# the 10-year TIPS yield, averaged per month to match the monthly gold price
real_yield = real_yields[("United States", "10Y")].groupby(real_yields.index.asfreq("M")).mean()
```
{% endcapture %}
{% include ft-chart.html id="gry-yield" src="/assets/data/article-charts.json" label="US 10-year real yield, January 2003 to December 2025" code=code_yield mcp="Using the US Treasury real par yield curve, what was the 10-year TIPS yield in each month from January 2003 to December 2025, as the average of the trading days of each month?" %}

**The 10-year real yield fell from more than 2% in 2003 to about -1% in 2020 and 2021, and rose back above 2% within two years.** The spike at the end of 2008 came in the weeks after Lehman Brothers failed, when TIPS were among the hardest bonds to sell and their yields jumped, the same stress that [pushed the TIPS breakeven below zero](/articles/tips-breakeven-inflation). The fall to below zero came with the Federal Reserve's bond buying after that crisis and again in the pandemic, and the rise in 2022 with the fastest interest rate increases in the US since the early 1980s.

## From 2003 to 2021 Gold Followed the Real Yield

If the opportunity cost explains the gold price, a fall in the real yield should lift it. Measured in dollars of December 2025, gold cost about $640 an ounce at the start of 2003 and about $2,500 at its peak in 2011, with the real yield close to zero. A simple relationship between the two, fitted to these 19 years, follows the gold price well from about 2008:

{% capture code_fit %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics

economics = Economics(start_date="2003-01-01", end_date="2025-12-31")

real_yields = economics.get_real_yield_curve(countries="United States", period="daily")
gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
prices = economics.get_shiller_stock_market_data()["Consumer Price Index"].astype(float)

real_yield = real_yields[("United States", "10Y")].groupby(real_yields.index.asfreq("M")).mean() * 100
real_gold = gold / prices * prices.loc["2025-12"]

data = pd.DataFrame({"Real yield": real_yield, "Gold": real_gold}).dropna().loc["2003-01":"2025-12"]

# the logarithm of the gold price after inflation against the real yield, January 2003 to December 2021
window = data.loc[:"2021-12"]
model = sm.OLS(np.log(window["Gold"]), sm.add_constant(window["Real yield"])).fit()
data["From the real yield"] = np.exp(model.predict(sm.add_constant(data["Real yield"])))

print(np.exp(model.params["Real yield"]) - 1, window["Real yield"].corr(np.log(window["Gold"])))
print(data.loc["2013-01":"2021-12", "Real yield"].corr(np.log(data.loc["2013-01":"2021-12", "Gold"])))
```
{% endcapture %}
{% include ft-chart.html id="gry-fit" src="/assets/data/article-charts.json" label="Gold price after inflation and the price the 10-year real yield gave, January 2003 to December 2021" code=code_fit mcp="Using the World Bank gold price, deflated with the US consumer price index from Shiller's data, and the US Treasury 10-year real yield, what was the correlation of the real yield and the logarithm of the real gold price from January 2003 to December 2021?" %}

**From 2003 to 2021 each percentage point on the real yield came with a gold price about a quarter lower, and the correlation of the two was -0.82, the same as Erb and Harvey found.** The clearest single episode came in 2013, in the taper tantrum, when the Fed said it would slow its bond buying. The real yield rose by about one and a half points that year, and gold lost more than a quarter of its value after inflation.

In the first five years it did not work. The real yield moved sideways around 2% while gold almost doubled after inflation, so the fitted price starts far above the real one.

A pattern found in the data often fades once it is published. This one held up: in the nine years after Erb and Harvey's paper, the two moved against each other even more closely than before. Economists at the Chicago Fed, with a different measure of the real interest rate, found a strong link from 2001 and none in the decades before.[^cf]

## After 2022 Gold Came Loose From the Real Yield

Then the real yield rose by more than two percentage points in a single year. By the relationship of 2003 to 2021, gold should have lost about half of its value after inflation in 2022. It lost about 6%, and in the three years that followed, with the real yield still around 2%, it more than doubled:

{% capture code_gap %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics

economics = Economics(start_date="2003-01-01", end_date="2025-12-31")

real_yields = economics.get_real_yield_curve(countries="United States", period="daily")
gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
prices = economics.get_shiller_stock_market_data()["Consumer Price Index"].astype(float)

real_yield = real_yields[("United States", "10Y")].groupby(real_yields.index.asfreq("M")).mean() * 100
real_gold = gold / prices * prices.loc["2025-12"]
data = pd.DataFrame({"Real yield": real_yield, "Gold": real_gold}).dropna().loc["2003-01":"2025-12"]

# fitted on January 2003 to December 2021 and carried forward with each month's real yield
window = data.loc[:"2021-12"]
model = sm.OLS(np.log(window["Gold"]), sm.add_constant(window["Real yield"])).fit()
multiple = data["Gold"] / np.exp(model.predict(sm.add_constant(data["Real yield"])))

print(multiple.loc[["2021-12", "2022-12", "2023-12", "2024-12", "2025-12"]].round(2))

# the same relationship fitted to other windows: the fall it implies for 2022 and the multiple in December 2025
change_2022 = data.loc["2022-12", "Real yield"] - data.loc["2021-12", "Real yield"]
for start, end in [("2003-01", "2012-12"), ("2013-01", "2021-12"), ("2008-01", "2021-12")]:
    part = data.loc[start:end]
    refit = sm.OLS(np.log(part["Gold"]), sm.add_constant(part["Real yield"])).fit()
    fitted = np.exp(refit.predict(sm.add_constant(data["Real yield"])))
    print(start, end, round(np.exp(refit.params["Real yield"] * change_2022) - 1, 2), round(data.loc["2025-12", "Gold"] / fitted.loc["2025-12"], 1))
```
{% endcapture %}
{% include ft-chart.html id="gry-gap" src="/assets/data/article-charts.json" label="Gold price as a multiple of the price the 10-year real yield gave, January 2003 to December 2025" code=code_gap mcp="Using the World Bank gold price in US dollars and the US Treasury 10-year real yield, how did the gold price and the real yield change between December 2021 and December 2025?" %}

**By December 2025 gold cost about four times the price the real yield gave.** Even at the end of 2024, before gold's rise of more than half in 2025, it cost almost three times as much.

The gold price can't show by itself what changed. At the end of February 2022, days after Russia invaded Ukraine, the US and its allies froze the reserves the Russian central bank held with them.[^ust] Reserves in dollar bonds turned out to be something another government could take away, and gold in a central bank's own vaults could not be frozen in the same way. Central banks bought more than 1,000 tonnes of gold in each of 2022, 2023 and 2024, more than twice their average of the twelve years before.[^wgc] My reading is that this buyer, which cares far less about the income it gives up, took over from the investors who compare gold with bonds. The data shows the timing, not the cause.

## Month to Month the Link Held

A correlation of two levels is easy to get when both drift in one direction for years, as gold and the real yield did in the 2000s. A stricter test compares the changes: was a month in which the real yield rose a bad month for gold? Over every three years since 2003 it mostly was, including after 2022:

{% capture code_changes %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="2003-01-01", end_date="2025-12-31")

real_yields = economics.get_real_yield_curve(countries="United States", period="daily")
gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
prices = economics.get_shiller_stock_market_data()["Consumer Price Index"].astype(float)

real_yield = real_yields[("United States", "10Y")].groupby(real_yields.index.asfreq("M")).mean() * 100
data = pd.DataFrame({"Real yield": real_yield, "Gold": np.log(gold / prices)}).dropna().loc["2003-01":"2025-12"]

# monthly changes: the real yield in percentage points, gold in log points
changes = data.diff().dropna()
rolling = changes["Real yield"].rolling(36).corr(changes["Gold"])

print(changes.loc[:"2021-12"].corr().iloc[0, 1], changes.loc["2022-01":].corr().iloc[0, 1])
```
{% endcapture %}
{% include ft-chart.html id="gry-changes" src="/assets/data/article-charts.json" label="Correlation of monthly changes in the gold price and the US 10-year real yield over the past three years, December 2005 to December 2025" code=code_changes mcp="Using the World Bank gold price in US dollars and the US Treasury 10-year real yield, what was the correlation of their monthly changes from February 2003 to December 2021, and from January 2022 to December 2025?" %}

**The correlation of the monthly changes was about -0.5 before 2022 and after it.** A rise of a tenth of a percentage point in the real yield in a month came with a gold price about 1% lower in both periods, a link far too strong to be chance.

The real yield still mattered to gold after 2022. Gold kept reacting to each move in it, from a price that kept rising for other reasons. The link did weaken in 2025: over the three years to December the correlation was about -0.3, the weakest since early 2008. In 2025 the real yield ended about where it began, and gold rose by more than half after inflation.

## Before 2003 and Outside the US the Link Came and Went

Erb and Harvey's warning was about Britain, where inflation-linked bonds trade from the early 1980s, much longer than in the US. The same test with gold after inflation in pounds and euros, five years at a time:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")

real_yields = economics.get_real_yield_curve(countries=["United States", "United Kingdom", "Germany"], period="daily")
monthly = real_yields.groupby(real_yields.index.asfreq("M")).mean()

prices = economics.get_shiller_stock_market_data()["Consumer Price Index"].astype(float)
gold = {
    "United States": economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float) / prices,
    "United Kingdom": economics.get_commodity_prices(commodity="Gold", currency="GBP", deflate_with="United Kingdom")["Gold"].astype(float),
    "Germany": economics.get_commodity_prices(commodity="Gold", currency="EUR", deflate_with="Euro Area")["Gold"].astype(float),
}

# correlation of the 10-year real yield and the gold price in local currency after inflation over the past five years
rolling = {}
for country, price in gold.items():
    both = pd.DataFrame({"Real yield": monthly[(country, "10Y")], "Gold": np.log(price)}).dropna()
    rolling[country] = both["Real yield"].rolling(60).corr(both["Gold"])

print(pd.DataFrame(rolling).loc["1992-12":"2025-12"].iloc[::12].round(2))
```
{% endcapture %}
{% include ft-chart.html id="gry-markets" src="/assets/data/article-charts.json" label="Correlation of the gold price and the 10-year real yield over five years in the US, Britain and Germany, 1989 to 2025" code=code_markets mcp="Using the Bank of England 10-year real yield of index-linked gilts and the World Bank gold price in pounds after UK inflation, what was the correlation of the two from January 1988 to December 2002, and from January 2003 to December 2021?" %}

**In Britain before 2003 the link came and went: gold and the real yield moved in opposite directions in the early 1990s and in the same direction in the late 1990s, the reverse of what the idea predicts.** In those later years the British real yield fell and gold fell with it, while European central banks sold large amounts of gold, until they agreed in 1999 to limit their sales.

By 2021 the link was strong in all three markets, and after 2022 it broke in all three at about the same time. That makes it look like a feature of one period, from about 2008 to 2021, more than a law of the market.

## Where It Misleads: A Fitted Price Is Not a Fair Price

The first trap is to read the fitted price as what gold is worth. It is the price that matched the real yield in one period, and by December 2025 it was a quarter of the market price. A gold position valued on it, or a forecast built on it, would have been wrong by a factor of three to four within four years. How far off depends on the years it is fitted to: fitted to 2003 to 2012 alone it gave a fall of about three fifths in 2022, and fitted to 2013 to 2021 one of about a third. By December 2025 gold cost more than three times the fitted price either way.

The second is the choice of years. Fitted to 2003 to 2012 only, the relationship still tracked gold well until 2021. Fitted to Britain before 2003, it points the other way. Any fit of two levels that both drift for years can look like a law, and Erb and Harvey said as much about their own result.

The third is how few independent cases there are. The whole US sample has three large moves of the real yield: a fall after 2008, and two rises, in 2013 and in 2022. In the first two gold moved the way the idea predicts, and in the third it barely moved.

## What This Means for a Gold Valuation Model

The textbook reason for the link held up: gold pays no income, and a higher real yield makes holding it more expensive. The data agrees month to month, before 2022 and after it, and that is how I would use it: as a sensitivity in a risk model, about 1% off the gold price for each tenth of a point on the real yield.

What the real yield did not give is the level. A model that sets a fair value for gold from the real yield alone worked from about 2008 to 2021 and then missed by a factor of three to four, after the buyers changed. **For a gold allocation, the real yield helps explain gold's moves from month to month and says little about where its price belongs.** Its other textbook role, as a hedge against inflation, [held up mainly in the 1970s](/articles/gold-inflation-hedge), so neither gives gold a fair value on its own.

Next to the real yield, the series to watch are central bank gold purchases and the share of gold in their reserves. What would bring the old relationship back is a long stretch in which central banks stop buying and gold falls toward the price the real yield gives.

[^eh]: [Claude Erb and Campbell Harvey, The Golden Dilemma, Financial Analysts Journal, 2013](https://people.duke.edu/~charvey/Research/Published_Papers/P113_The_golden_dilemma.pdf){:target="_blank"}
[^cf]: [Robert Barsky, Craig Epstein, Adrian Lafont-Mueller and Younggeun Yoo, What Drives Gold Prices?, Chicago Fed Letter No. 464, 2021](https://www.chicagofed.org/publications/chicago-fed-letter/2021/464){:target="_blank"}
[^ust]: [US Treasury, Treasury Prohibits Transactions with Central Bank of Russia, 28 February 2022](https://home.treasury.gov/news/press-releases/jy0612){:target="_blank"}
[^wgc]: [World Gold Council, Gold Demand Trends full year 2024: central banks](https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2024/central-banks){:target="_blank"}

### Data and method

**Source:** the U.S. Department of the Treasury's daily real par yield curve of TIPS (from January 2003), the Bank of England's real spot curve of index-linked gilts (from 1985) and the Deutsche Bundesbank's real yields of inflation-linked federal securities (from 2014). The gold price is the World Bank's monthly average in US dollars from its [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), also in pounds and euros, and US consumer prices come from Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}. All of them run to December 2025.

**How the series is built:** the real yield is the 10-year point of each curve, averaged over the trading days of each month to match the monthly average gold price. The US gold price is divided by the US consumer price index and shown in dollars of December 2025. In Britain and Germany the gold price is converted into pounds and euros and divided by UK consumer prices (from 1988) and euro area consumer prices. For the US the result is about the same with or without the adjustment for inflation.

**What I did to it:** I regressed the logarithm of the US gold price after inflation on the 10-year real yield from January 2003 to December 2021 and carried that relationship forward to December 2025 without fitting it again. As a check I fitted it to January 2003 to December 2012, January 2013 to December 2021 and January 2008 to December 2021 as well. The correlations of levels over five years and of monthly changes over three years are rolling windows. The 1,000 tonnes of central bank purchases are the World Gold Council's estimates and are not part of the charts.

**Limits:** monthly averages hide the sharpest days. Levels that both trend over years give high correlations easily, which is why the monthly changes are the stricter test. The US sample holds only three large moves of the real yield, and British index-linked gilts pay the retail prices index, a different measure of inflation from the US one. No costs of holding gold are included.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the real yield curves, the gold price and Shiller's data directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Claude Erb and Campbell Harvey, [The Golden Dilemma](https://people.duke.edu/~charvey/Research/Published_Papers/P113_The_golden_dilemma.pdf){:target="_blank"} (Financial Analysts Journal, 2013). Robert Barsky, Craig Epstein, Adrian Lafont-Mueller and Younggeun Yoo, [What Drives Gold Prices?](https://www.chicagofed.org/publications/chicago-fed-letter/2021/464){:target="_blank"} (Chicago Fed Letter, 2021).

{% include ft-charts-script.html %}
