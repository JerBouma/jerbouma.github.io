---
title: "Do Real Yields Drive the Gold Price?"
seo_title: "Gold and Real Yields: The Link Tested From 2003 to 2025"
date: 2033-10-25 15:00:00 +0200
last_modified_at: 2033-10-25
permalink: /articles/gold-real-yields
excerpt: "Until 2021 gold rose when the US real yield fell and fell when it rose. Since 2022 gold has come loose: by December 2025 it cost about four times what the old relationship gave, although a month in which real yields rose was still a weak month for gold."
description: "Do real yields drive gold? Gold moved against the 10-year TIPS yield until 2021, then broke away: by December 2025 it cost about four times the model price."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Gold pays no interest, so it should be worth less when safe bonds pay more after inflation. From the financial crisis of 2008 to 2021 the gold price behaved much like that. Then real yields rose and gold went up anyway."
key_points:
  - "Until 2021 gold moved against the US real yield, the return a safe bond pays on top of inflation: each percentage point more on the yield came with a gold price about a quarter lower."
  - "In 2022 the real yield jumped and the old relationship said gold should halve. It hardly fell, and by December 2025 it cost about four times what the relationship gave."
  - "Month to month the link held: a month in which the real yield rose was usually a weak month for gold, before 2022 and after it. Outside the US the link was far less reliable."
cover:
  image: /assets/images/articles/gold-real-yields/cover.jpg
  alt: "Painting of a woman in a blue jacket and white headscarf weighing gold on a small hand scale at a table by a leaded window, in a room with a gilded leather wall."
  credit: "Woman Weighing Gold, Pieter de Hooch, about 1664, public domain (Gemäldegalerie, Berlin, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_de_Hooch_(1629_-_in_oder_nach_1679)_-_Woman_weighing_Gold_-_1401B_-_Gemäldegalerie.jpg"
  position: "50% 45%"
  creator: "Pieter de Hooch"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2022 the yield on a 10-year US inflation-protected Treasury rose from about -1% to about 1.4%. That yield, known as the real yield, is what the bond pays on top of inflation. By the relationship that had held since the financial crisis of 2008, gold should have lost about half of its value after inflation. It lost about 6%.

Do real yields drive the price of gold? Until 2021 they largely did: when the real yield rose, gold fell, and the other way round. Since 2022 the gold price has come loose from it, and by December 2025 gold cost about four times what the old relationship gave. Month to month, though, a rise in real yields still pulled gold down. That matters to anyone who values gold, or hedges it, with a model built on real yields. I use the US Treasury's yields on inflation-protected bonds and the World Bank's monthly gold price from January 2003 to December 2025, with Britain from 1988 and Germany from 2014 as a check.

## Gold Pays No Interest, So Real Yields Should Matter

A bar of gold pays nothing. An inflation-protected government bond pays a fixed return on top of inflation, the real yield. When that yield is high, holding gold costs a lot in income given up, and when it is below zero, holding gold costs nothing at all. Claude Erb and Campbell Harvey put the two side by side in 2013 and found that since 1997 gold and the real yield had moved closely in opposite directions.[^eh] They also warned that this could be a coincidence of one period, because in Britain the link was far weaker.

I use the real yield of a 10-year Treasury Inflation-Protected Security (TIPS), and it swung widely in these years:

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

**The 10-year real yield fell from more than 2% in 2003 to about -1% in 2020 and 2021, and rose back above 2% within two years.** The fall came with the Federal Reserve's bond buying after the financial crisis and again in the pandemic, and the rise in 2022 with the fastest interest rate increases in the US since the early 1980s. The short spike at the end of 2008 came after Lehman Brothers failed, when TIPS were among the hardest bonds to sell. The same stress [pushed the TIPS breakeven below zero](/articles/tips-breakeven-inflation), so that the bond market seemed to expect falling prices.

## For Over a Decade Gold Followed the Real Yield

If the income given up explains the gold price, a fall in the real yield should lift it. To test that, I fitted a simple relationship between the gold price after inflation and the real yield over 2003 to 2021. It gives the price gold 'should' have had at each real yield, and from about 2008 that price and the actual one largely moved together:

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

**From 2003 to 2021 each percentage point more on the real yield came with a gold price about a quarter lower.** The clearest single case came in 2013, in the taper tantrum, when the Fed said it would slow its bond buying. The real yield rose by about one and a half percentage points that year, and gold lost more than a quarter of its value after inflation.

In the first five years it did not work: the real yield moved sideways while gold almost doubled. A pattern found in the data often fades once it is published, but this one held up, and in the years after Erb and Harvey's paper the two moved against each other even more closely. Economists at the Chicago Fed found the same strong link from 2001, and none in the decades before.[^cf]

## Then Gold Came Loose From the Real Yield

In 2022 the real yield rose by more than two percentage points. By the old relationship, gold should have lost about half of its value after inflation that year. It lost about 6%, and in the three years that followed, with the real yield still around 2%, it more than doubled:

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

**By December 2025 gold cost about four times what the old relationship gave for the real yield of that month.**

The gold price alone can't show what changed. At the end of February 2022, days after Russia invaded Ukraine, the US and its allies froze the reserves the Russian central bank held with them, its savings abroad for emergencies.[^ust] Dollar bonds turned out to be something another government could take away, while gold in a central bank's own vaults could not be frozen in the same way. In each of the next three years central banks bought more than twice as much gold as they had in an average year before.[^wgc] My reading is that these buyers, who care far less about the income they give up, took over from the investors who compare gold with bonds. The data shows the timing, not the cause.

## Month to Month the Link Held

Two series that both drift in one direction for years easily look linked, even when they are not. A stricter test looks at the changes: was a month in which the real yield rose a bad month for gold? The correlation measures that: -1 means the two always moved in opposite directions and 0 means they had nothing to do with each other. Since 2003 the answer has mostly been yes, also after 2022:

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
{% include ft-chart.html id="gry-changes" src="/assets/data/article-charts.json" label="Correlation of monthly changes in the gold price and the US 10-year real yield over the past three years, January 2006 to December 2025" code=code_changes mcp="Using the World Bank gold price in US dollars and the US Treasury 10-year real yield, what was the correlation of their monthly changes from February 2003 to December 2021, and from January 2022 to December 2025?" %}

**A rise of a tenth of a percentage point in the real yield in a month came with a gold price about 1% lower, before 2022 and after it.** That link is far too strong to be chance. Gold still reacted to each move in the real yield, but from a price that kept rising for other reasons. The link did weaken in 2025, a year in which the real yield ended about where it began and gold rose by more than half after inflation.

## Outside the US the Link Came and Went

Erb and Harvey's warning was about Britain, where inflation-linked bonds have traded since the early 1980s, far longer than in the US. Gold priced in pounds, and since 2014 in euros, shows how much the link depended on time and place:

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
{% include ft-chart.html id="gry-markets" src="/assets/data/article-charts.json" label="Correlation of the gold price and the 10-year real yield over five years in the US, Britain and Germany, December 1992 to December 2025" code=code_markets mcp="Using the Bank of England 10-year real yield of index-linked gilts and the World Bank gold price in pounds after UK inflation, what was the correlation of the two from January 1988 to December 2002, and from January 2003 to December 2021?" %}

**In Britain before 2003 the link came and went, and in the late 1990s it even ran the wrong way.** The British real yield fell in those years and gold fell with it. At the time European central banks were selling large amounts of gold, until they agreed in 1999 to limit their sales.

By 2021 the link was strong in all three markets, and after 2022 it broke in all three at about the same time. That makes the link look like a feature of one period, from about 2008 to 2021, more than a law of the market.

## Where It Misleads: A Fitted Price Is Not a Fair Price

The first trap is to read the fitted price as what gold is worth. It is only the price that matched the real yield in one period. Within four years, a gold position valued on it, or a forecast built on it, would have been wrong by a factor of three to four. Fitting it to other years changes how far off it is, but by December 2025 gold cost more than three times the fitted price whichever years I used.

The second is that any fit of two series that both drift for years can look like a law. Fitted to Britain before 2003, the same relationship points the other way, and Erb and Harvey said as much about their own result.

The third is how few real tests there are. The US data has three large moves of the real yield: a fall after 2008 and two rises, in 2013 and in 2022. In the first two gold moved the way the idea predicts, and in the third it barely moved.

## What This Means for a Gold Valuation Model

The textbook reason for the link held up: gold pays no income, and a higher real yield makes holding it more expensive. The data agrees month to month, before 2022 and after it, and that is how I would use it, as a sensitivity in a risk model: count on about 1% off the gold price for each tenth of a percentage point the real yield rises.

What the real yield did not give is the level. A fair value for gold built on the real yield alone worked from about 2008 to 2021 and then missed by a factor of three to four. My reading is that the buyers had changed. **For a gold allocation, the real yield helps explain gold's moves from month to month and says little about where its price belongs.** Its other textbook role, as a hedge against inflation, [held up mainly in the 1970s](/articles/gold-inflation-hedge), so neither link gives gold a fair value on its own.

Next to the real yield, the series to watch are central bank gold purchases and the share of gold in their reserves. What would bring the old relationship back is a long stretch in which central banks stop buying and gold falls toward the price the real yield gives.

[^eh]: [Claude Erb and Campbell Harvey, The Golden Dilemma, Financial Analysts Journal, 2013](https://people.duke.edu/~charvey/Research/Published_Papers/P113_The_golden_dilemma.pdf){:target="_blank"}
[^cf]: [Robert Barsky, Craig Epstein, Adrian Lafont-Mueller and Younggeun Yoo, What Drives Gold Prices?, Chicago Fed Letter No. 464, 2021](https://www.chicagofed.org/publications/chicago-fed-letter/2021/464){:target="_blank"}
[^ust]: [US Treasury, Treasury Prohibits Transactions with Central Bank of Russia, 28 February 2022](https://home.treasury.gov/news/press-releases/jy0612){:target="_blank"}
[^wgc]: [World Gold Council, Gold Demand Trends full year 2024: central banks](https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2024/central-banks){:target="_blank"}

### Data and method

**Source:** the U.S. Department of the Treasury's daily real par yield curve of TIPS (from January 2003), the Bank of England's real spot curve of index-linked gilts (from 1985) and the Deutsche Bundesbank's real yields of inflation-linked federal securities (from 2014). The gold price is the World Bank's monthly average in US dollars from its [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), also in pounds and euros, and US consumer prices come from Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}. All of them run to December 2025.

**How the series is built:** the real yield is the 10-year point of each curve, averaged over the trading days of each month to match the monthly average gold price. The US gold price is divided by the US consumer price index and shown in dollars of December 2025. In Britain and Germany the gold price is converted into pounds and euros and divided by UK consumer prices (from 1988) and euro area consumer prices. For the US the result is about the same with or without the adjustment for inflation.

**What I did to it:** I regressed the logarithm of the US gold price after inflation on the 10-year real yield from January 2003 to December 2021 and carried that relationship forward to December 2025 without fitting it again. As a check I fitted it to January 2003 to December 2012, January 2013 to December 2021 and January 2008 to December 2021 as well. The correlations of levels over five years and of monthly changes over three years are rolling windows. The central bank purchases are the World Gold Council's estimates and are not part of the charts.

**Limits:** monthly averages hide the sharpest days. Levels that both trend over years give high correlations easily, which is why the monthly changes are the stricter test. The US sample holds only three large moves of the real yield, and British index-linked gilts pay the retail prices index, a different measure of inflation from the US one. No costs of holding gold are included.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the real yield curves, the gold price and Shiller's data directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Claude Erb and Campbell Harvey, [The Golden Dilemma](https://people.duke.edu/~charvey/Research/Published_Papers/P113_The_golden_dilemma.pdf){:target="_blank"} (Financial Analysts Journal, 2013). Robert Barsky, Craig Epstein, Adrian Lafont-Mueller and Younggeun Yoo, [What Drives Gold Prices?](https://www.chicagofed.org/publications/chicago-fed-letter/2021/464){:target="_blank"} (Chicago Fed Letter, 2021).

{% include ft-charts-script.html %}
