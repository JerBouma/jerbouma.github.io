---
title: "Copper-Gold Ratio Tested: It Moved With Yields, Not Ahead"
seo_title: "The Copper-Gold Ratio and Bond Yields, Tested From 1972 to 2025"
date: 2035-09-04 15:00:00 +0200
last_modified_at: 2035-09-04
permalink: /articles/copper-gold-ratio
excerpt: "From 1990 to 2025 the copper-gold ratio and the US 10-year Treasury yield moved the same way in about two years out of three. As a forecast of the yield's next move, the ratio did about as well as a coin toss."
description: "Does the copper-gold ratio lead bond yields? From 1990 to 2025 it moved with the US 10-year yield at the same time, but it called the yield's next move no better than chance."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Copper rises when factories are busy and gold when investors are nervous, so the price of one in the other should say something about growth, and about where bond yields are heading."
key_points:
  - "From 1990 to 2025 the copper-gold ratio and the US 10-year Treasury yield went the same way in about two years out of three, and their yearly changes were linked too closely to be chance. Before 1990 there was no link."
  - "In weekly data from 2000, what the ratio had done said almost nothing about the yield's next move: it guessed the direction about as often as a coin."
  - "From the end of 2021 gold more than doubled while copper rose about a fifth, so the ratio fell to its lowest in the data while the 10-year yield went up."
cover:
  image: /assets/images/articles/copper-gold-ratio/cover.jpg
  alt: "A small clay crucible on a concrete step holding glowing molten metal, heated from above by the bright yellow flame of a brass torch, with dry leaves and stones beside it."
  credit: "Melting Gold + Copper, Maximilian Paradiz, 2009, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Melting_Gold_%2B_Copper_(3633969341).jpg"
  position: "50% 65%"
  creator: "Maximilian Paradiz"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In November 2025 the copper-gold ratio, the price of a pound of copper divided by that of an ounce of gold, fell to its lowest level since the data starts in 1972. Over the four years before, the 10-year US Treasury yield had gone the other way, from 1.5% at the end of 2021 to about 4.1%.

Does the copper-gold ratio tell where bond yields go next? Bond investors watch it as an early read on growth. Since 1990 the ratio and the 10-year yield have mostly risen and fallen at the same time. As a forecast of the yield's next move, the ratio did no better than a coin. The test is about direction and timing only, and it doesn't question that growth moves yields. I use the World Bank's monthly copper and gold prices and the 10-year government bond yields of the US, Germany, Britain and Japan from 1972 to 2025, and weekly closes of copper and gold futures from 2000.

## Copper for Growth, Gold for Fear

The case for the ratio was set out by Jeffrey Mayberry of DoubleLine, the bond firm founded by Jeffrey Gundlach. Copper is wired into houses, cars and power grids, so its price rises when the economy grows, and gold is held for safety, so its price rises when investors worry. Together, he wrote, "the ratio of copper to gold can serve as a leading indicator of the direction of the yield on the 10-year U.S. Treasury note".[^mayberry] That claim has two parts I can test: that the ratio and the yield move in the same direction, and that the ratio moves first. He also wrote that the level of the ratio doesn't matter, only its direction, and that when the two part ways the yield tends to catch up with the ratio.

Over half a century, the levels of the ratio and the yield had little in common:

{% capture code_ratio %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1972-01-01", end_date="2025-12-31")

# the World Bank's monthly average prices: copper in dollars per tonne, gold in dollars per troy ounce
metals = economics.get_commodity_prices(commodity=["Copper", "Gold"])

# the copper-gold ratio: copper in dollars per pound over gold in dollars per ounce, times 100
ratio = metals["Copper"] / 2204.62 / metals["Gold"] * 100

# the OECD's monthly average 10-year US Treasury yield
treasury = economics.get_long_term_interest_rate(countries="United States", period="monthly")["United States"]

correlation = ratio.corr(treasury)
```
{% endcapture %}
{% include ft-chart.html id="cgr-ratio" src="/assets/data/article-charts.json" label="Copper-gold ratio and the US 10-year Treasury yield, 1972 to 2025" code=code_ratio mcp="Using the World Bank's monthly commodity prices, what were the average prices of copper and gold in each month from January 1972 to December 2025, and what was the US long-term interest rate in each of those months?" %}

**The ratio was highest in 1973 and the yield in 1981, and over the whole period their levels did not move together.** Copper boomed in 1973, while gold was only starting to trade freely after the US stopped exchanging dollars for gold at a fixed price two years earlier. The yield peaked in 1981, when the Federal Reserve under Paul Volcker held interest rates high to break inflation. Mayberry sets the level aside for that reason, so I test the direction.

## Since 1990 They Moved in the Same Direction

To measure how closely two series move, I use the correlation of their changes: 1 means they always rose and fell together, 0 that one said nothing about the other. Before 1990 the changes in the ratio and in the yield were unrelated. After 1990 they moved together, most closely in the years after the financial crisis of 2008:

{% capture code_together %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1972-01-01", end_date="2025-12-31")

metals = economics.get_commodity_prices(commodity=["Copper", "Gold"])
ratio = metals["Copper"] / 2204.62 / metals["Gold"] * 100

yields = economics.get_long_term_interest_rate(
    countries=["United States", "Germany", "United Kingdom", "Japan"], period="monthly"
)

# three-month changes: the ratio and each metal in logs, the yield in percentage points
changes = pd.DataFrame(
    {
        "Ratio": np.log(ratio).diff(3),
        "Copper": np.log(metals["Copper"]).diff(3),
        "Gold": np.log(metals["Gold"]).diff(3),
        "Yield": yields["United States"].diff(3),
    }
).dropna()

# the correlation over the 60 months up to each month
rolling = pd.DataFrame(
    {name: changes[name].rolling(60).corr(changes["Yield"]) for name in ["Ratio", "Copper", "Gold"]}
).dropna()

# the same over 12-month changes from 1990, for each country's 10-year yield
twelve = np.log(ratio).diff(12).loc["1990-01":]
by_country = {country: twelve.corr(yields[country].diff(12).loc["1990-01":]) for country in yields.columns}
```
{% endcapture %}
{% include ft-chart.html id="cgr-together" src="/assets/data/article-charts.json" label="Rolling correlation of the copper-gold ratio, copper and gold with the US 10-year Treasury yield, 1977 to 2025" code=code_together mcp="Using the World Bank's monthly commodity prices of copper and gold and the US long-term interest rate, what was the correlation between the 12-month change in the copper price divided by the gold price and the 12-month change in the US 10-year yield from January 1990 to December 2025?" %}

**From 1990 to 2025 the ratio and the 10-year yield went the same way in about two years out of three.** That is far from a perfect record, and in the years in which the ratio rose or fell a lot, the yield mostly moved the same way. That link is too strong to be chance. It was closest from 2009 to 2021.

The ratio worked better than either metal on its own, because copper tended to move with the yield and gold a little against it. The link was mostly a US one. In Germany and Britain it was weaker, and in Japan, where yields stayed near zero for much of the period, it was hardly there.

## The Next Move Was a Coin Toss

Moving together is the first half of the claim. The second is that the ratio moves first. Monthly averages can't settle that, because averaging makes a series look as if it carries on from one month to the next, which can pass for a lead. So for this test I use weekly closes of copper and gold futures and the 10-year yield from 2000. In a given month the two went the same way about six times in ten:

{% capture code_lead %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

# COMEX copper and gold futures and the CBOE 10-year Treasury yield index (in %)
futures = Toolkit(
    ["HG=F", "GC=F", "^TNX"],
    start_date="2000-01-01",
    end_date="2025-12-31",
    enforce_source="YahooFinance",
    benchmark_ticker=None,
)
daily = futures.get_historical_data(period="daily")["Close"].astype(float).dropna()
daily.index = pd.to_datetime(daily.index.astype(str))
weekly = daily.resample("W-FRI").last().dropna()

ratio = np.log(weekly["HG=F"] / weekly["GC=F"])
treasury = weekly["^TNX"] / 100

# every week a starting point: did the yield move the same way as the ratio, over the same weeks and the next?
horizons = {"1 week": 1, "1 month": 4, "3 months": 13, "6 months": 26, "1 year": 52}
rows = {}
for name, weeks in horizons.items():
    past = ratio.diff(weeks)
    same = pd.DataFrame({"x": past, "y": treasury.diff(weeks)}).dropna()
    after = pd.DataFrame({"x": past, "y": treasury.shift(-weeks) - treasury, "own": treasury.diff(weeks)}).dropna()
    apart = after[np.sign(after["x"]) != np.sign(after["own"])]
    rows[name] = {
        "Over the same period": (np.sign(same["x"]) == np.sign(same["y"])).mean(),
        "Over the next period": (np.sign(after["x"]) == np.sign(after["y"])).mean(),
        "Followed the ratio after moving apart": (np.sign(apart["y"]) == np.sign(apart["x"])).mean(),
    }

hits = pd.DataFrame(rows).T
```
{% endcapture %}
{% include ft-chart.html id="cgr-lead" src="/assets/data/article-charts.json" label="How often the US 10-year yield moved the same way as the copper-gold ratio, same period and next period, 2000 to 2025" code=code_lead mcp="Using Yahoo Finance prices of copper futures (HG=F), gold futures (GC=F) and the 10-year Treasury yield index (^TNX) from September 2000 to December 2025, in what share of three-month periods did the yield move in the same direction as the copper price divided by the gold price, over the same three months and over the three months that followed?" %}

**In the month after, the yield went the ratio's way only about half the time, what a coin would do.** It was the same over a week, a quarter and a year: what the ratio had done said almost nothing about the yield's next move.

Mayberry's sharper claim is about the times the two part ways. After such a split the yield caught up with the ratio only a little more often than not, a small edge that could simply be chance. Since his paper came out in 2019 even that edge has gone.

## After 2021 Gold Pulled the Ratio Away

In 2022 the Federal Reserve raised interest rates at the fastest pace since the early 1980s to bring down inflation, and the 10-year yield rose to a peak of 4.8% in October 2023. The ratio fell anyway. Copper rose a little over those four years, and gold far more:

{% capture code_metals %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

metals = economics.get_commodity_prices(commodity=["Copper", "Gold"])

# both prices with December 2021 = 100
rebased = metals / metals.loc["2021-12"] * 100
```
{% endcapture %}
{% include ft-chart.html id="cgr-metals" src="/assets/data/article-charts.json" label="Copper and gold prices, 2019 to 2025, December 2021 = 100" code=code_metals mcp="Using the World Bank's monthly commodity prices, what were the average prices of copper and gold in each month from January 2019 to December 2025, rebased to 100 in December 2021?" %}

**From December 2021 to December 2025 gold more than doubled, while copper rose by about a fifth.** In the same years gold also [came loose from real yields](/articles/gold-real-yields), with which it had moved since the financial crisis of 2008. My reading is that whatever lifted gold had little to do with growth, so it pulled the ratio down without saying anything about yields. The data shows the timing, but it can't show the cause.

Over a year at a time the ratio and the yield still tended to move the same way after 2021, though less closely than before. What drifted apart was the level, and most charts of the ratio show the level.

## A Good Fit Picked After the Fact

The ratio is often drawn on the same chart as the 10-year yield, scaled so that the two lines overlap. Scaled over 2010 to 2021, the years in which they moved most closely, the fit looks very good. Outside those years it misleads:

{% capture code_level %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Economics

economics = Economics(start_date="1972-01-01", end_date="2025-12-31")

metals = economics.get_commodity_prices(commodity=["Copper", "Gold"])
ratio = metals["Copper"] / 2204.62 / metals["Gold"] * 100

treasury = economics.get_long_term_interest_rate(countries="United States", period="monthly")["United States"]

# scale the ratio to the yield with a straight line fitted over 2010 to 2021, then apply it to every month
slope, intercept = np.polyfit(ratio.loc["2010-01":"2021-12"], treasury.loc["2010-01":"2021-12"], 1)
pointed_to = intercept + slope * ratio
```
{% endcapture %}
{% include ft-chart.html id="cgr-level" src="/assets/data/article-charts.json" label="US 10-year Treasury yield and the yield the copper-gold ratio pointed to, 1972 to 2025" code=code_level mcp="Using the World Bank's monthly commodity prices of copper and gold and the US long-term interest rate, what were the copper price per pound divided by the gold price per ounce and the US 10-year yield in each month from January 2010 to December 2025?" %}

**In December 2025 the scaled ratio pointed to a 10-year yield of 0.8%, while the actual yield was 4.1%.** Any chart drawn over years in which two lines happen to fit looks convincing, which is why the years are worth checking.

## What This Means for a Rate View

The copper-gold ratio did carry information about bond yields from 1990 to 2025. When the outlook for growth changed, both tended to move, and the ratio tracked the yield better than copper alone. They moved at the same time, though, and in the weekly data from 2000 the ratio gave no sign of the yield's next move. **For a professional the ratio helps explain why yields moved, but it gave no forecast of where they would go next.**

In practice that means watching the ratio next to the yield over a few months to a year. When both move together, my reading is that the bond market is trading on growth. When they part, something else is driving one of them, such as inflation, the central bank or, from 2022 to 2025, the rise in gold, and that is worth knowing before reading anything into the gap.

[^mayberry]: [Jeffrey M. Mayberry, The Power of Copper-Gold: A Leading Indicator for the 10-Year Treasury Yield, DoubleLine, 2019](https://doubleline.com/wp-content/uploads/2022/06/The-Power-of-Copper-Gold_Mayberry_2019.pdf){:target="_blank"}

### Data and method

**Source:** the World Bank's Commodity Price Data (the Pink Sheet), monthly average prices of copper (LME grade A, dollars per tonne) and gold (London, dollars per troy ounce), and the OECD's monthly long-term interest rates for the US, Germany, Britain and Japan, January 1972 to December 2025. Daily closes of the front COMEX copper (HG=F) and gold (GC=F) futures and of the CBOE 10-year Treasury yield index (^TNX) from Yahoo Finance, September 2000 to December 2025. All data to 31 December 2025.

**How the series is built:** the copper-gold ratio is copper in dollars per pound divided by gold in dollars per troy ounce, times 100, the scale Mayberry uses. The OECD's long-term rate is the monthly average yield of 10-year government bonds. The data starts in 1972, after the US ended the exchange of dollars for gold at a fixed price in August 1971.

**What I did to it:** I converted copper from tonnes to pounds (2,204.62 pounds a tonne). Changes in the ratio and in each metal are in logs, changes in yields in percentage points. The rolling correlation uses three-month changes over 60 months; the calendar-year correlation uses December to December changes (0.57 from 1990 to 2025, a t-value of 4.0, and 0.05 from 1973 to 1989). For the lead test I took the Friday close of each week and used every week as a starting point, so each figure averages over all start weeks. A divergence is a window in which the ratio and the yield moved in opposite directions; the share that followed the ratio is the share in which the yield then moved the ratio's way over the same number of weeks.

**Limits:** monthly averages blur turning points and make changes look persistent, which is why the lead test uses weekly closes, available only from 2000. Six- and twelve-month windows from 2000 contain few independent cases (about 14 and 6 divergences), so I don't read anything into them. The futures roll from one contract to the next, which adds small jumps to the weekly prices. US copper futures traded well above the London price in parts of 2025, when tariffs on copper imports were discussed; ending in December 2024 gives the same results (52% for the next three months and 56% after a divergence). The level fit over 2010 to 2021 is chosen because that is when the lines overlapped best, so it flatters the level reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the World Bank prices and the OECD yields in its [economics module](/projects/financetoolkit/docs/economics) and the futures through the Toolkit class. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Victor Xing, [Is the Copper–Gold Ratio a Dependable Leading Indicator on Rates?](https://rpc.cfainstitute.org/blogs/enterprising-investor/2023/is-the-copper-gold-ratio-a-leading-indicator-on-rates){:target="_blank"} (CFA Institute Enterprising Investor, 2023), on why the ratio can part from yields when the dollar moves. Claude Erb and Campbell Harvey, [The Golden Dilemma](https://www.nber.org/papers/w18706){:target="_blank"} (Financial Analysts Journal, 2013), on how little the usual explanations of the gold price hold up.

{% include ft-charts-script.html %}
