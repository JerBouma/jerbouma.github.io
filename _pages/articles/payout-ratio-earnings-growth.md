---
title: "The Payout Ratio Tested: Earnings Caught Up With Dividends"
seo_title: "Payout Ratio and Future Earnings Growth Since 1871"
date: 2036-02-19 15:00:00 +0100
last_modified_at: 2036-02-19
permalink: /articles/payout-ratio-earnings-growth
excerpt: "From 1946 to 1991, US earnings per share shrank by 0.4% a year in the decade after the lowest payout ratios and grew 3.8% after the highest. Dividends grew about as fast after both, so earnings mostly caught up with them. After 1991 low payouts still came before the slowest growth, but earnings grew instead of shrinking."
description: "Payout ratio and future earnings growth, tested on US data since 1871: high payouts came before faster growth, mostly as earnings caught up with dividends."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Companies that keep more of their profit should grow faster. In 2003 Robert Arnott and Clifford Asness found that for the US market as a whole it worked the other way round, and the dividends themselves show why."
key_points:
  - "From 1946 to 1991, US earnings per share fell by 0.4% a year after inflation in the decade after the lowest payout ratios, and grew 3.8% a year after the highest."
  - "Dividends grew about as fast after both, 1.5% and 1.9% a year. The faster earnings growth came from earnings catching up with dividends that companies had held up."
  - "After 1991 low payouts still came before the slowest growth, but earnings grew about 2% a year after them, where the line of 1946 to 1991 had pointed to a fall."
cover:
  image: /assets/images/articles/payout-ratio-earnings-growth/cover.jpg
  alt: "Engraving of a tall hall with large windows and a statue in an arched niche, crowded with men in tricorn hats and long coats, and a few women, collecting their dividends at the counters."
  credit: "Dividend Day at the Bank, 1770, from Old and New London (1887), public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:ONL_(1887)_1.463_-_Dividend_Day_at_the_Bank,_1770.jpg"
  position: "50% 60%"
  creator: "Old and New London (Walter Thornbury and Edward Walford)"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In March 2009, during the financial crisis, the companies in the S&P 500 paid out almost four times their earnings of the past year as dividends. Earnings had collapsed, and dividends were cut far less. Over the next ten years real earnings per share grew by about 32% a year, from a very low starting point. In August 2000, at the peak of the dot-com bubble, companies paid out less than a third of their earnings, and over the decade that followed real earnings per share hardly grew at all.

Does a high payout ratio come before faster earnings growth? The textbook says the opposite: profit that a company keeps and invests should make its earnings grow faster. Robert Arnott and Clifford Asness found in 2003 that for the US market as a whole, high payouts came before faster growth and low payouts before slow growth. Their result holds up in the same years with data to 2025. But dividends grew about as fast after a high payout as after a low one, so the faster growth was mostly earnings catching up with dividends. After 1991 low payouts still came before the slowest growth, but earnings grew instead of shrinking. This is a test of the whole US market, per share, and says nothing about whether a single company should pay more out or what shares return. I use Robert Shiller's monthly US stock market data from 1871 to 2025.

## Retained Profit Should Mean Faster Growth

The payout ratio is the share of earnings that companies pay out as dividends, here the dividends of the past twelve months divided by the earnings of the same months. Merton Miller and Franco Modigliani showed in 1961 that, without taxes and other costs, how a company splits its profit between dividends and investment doesn't change what it is worth.[^mm] What it keeps is invested and should show up as faster growth later. Around 2000, some Wall Street strategists used that argument to say that the low payouts of the time pointed to fast growth ahead.

Arnott and Asness tested it on the market as a whole and found that "expected future earnings growth is fastest when current payout ratios are high and slowest when payout ratios are low".[^aa] The payout ratio moved a long way over the 155 years, and its highest points came when earnings collapsed:

{% capture code_payout %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# dividends over earnings, both of the past twelve months, and real earnings growth over the next ten years
payout_ratio = shiller["Dividend"] / shiller["Earnings"]
real_earnings = shiller["Real Earnings"]
growth_next_ten_years = (real_earnings.shift(-120) / real_earnings) ** (1 / 10) - 1
median_payout = {"1871 to 1945": payout_ratio.loc["1871":"1945"].median(), "1946 to 1991": payout_ratio.loc["1946":"1991"].median(), "1992 to 2025": payout_ratio.loc["1992":"2025"].median()}
```
{% endcapture %}
{% include ft-chart.html id="pye-payout" src="/assets/data/article-charts.json" label="Payout ratio of the S&P Composite index from 1871 to 2025 and the growth of real earnings per share over the next ten years" code=code_payout mcp="Using Robert Shiller's US stock market data, what were the dividend, the earnings and the real earnings of the S&P Composite index in August 2000, March 2009, August 2010 and March 2019?" %}

**Companies typically paid out about two thirds of their earnings before 1946, about half from 1946 to 1991, and about two fifths after that.** The spikes above 100% sit in years when earnings fell away: the slump after the First World War, the Great Depression and the financial crisis of 2008. In those years companies kept paying dividends they couldn't cover.

## From 1946 to 1991 Low Payouts Came Before Falling Earnings

Arnott and Asness focused on the years after the Second World War, when the payout ratio moved far less wildly than before. They sorted every month from 1946 to 1991 into four groups of equal size by its payout ratio and looked at how fast real earnings per share grew over the next ten years. With the same data and the same months I get almost exactly their result:

{% capture code_quarters %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

payout_ratio = shiller["Dividend"] / shiller["Earnings"]
real_earnings = shiller["Real Earnings"]
growth_next_ten_years = (real_earnings.shift(-120) / real_earnings) ** (1 / 10) - 1

# four groups of equal size of the starting months from 1946 to 1991, sorted by the payout ratio
months = pd.DataFrame({"Payout ratio": payout_ratio, "Growth": growth_next_ten_years}).loc["1946-01":"1991-12"]
groups = months.groupby(pd.qcut(months["Payout ratio"], 4, labels=False))
quarters = pd.DataFrame({
    "From": groups["Payout ratio"].min(),
    "To": groups["Payout ratio"].max(),
    "Growth": groups["Growth"].mean(),
    "Worst": groups["Growth"].min(),
    "Best": groups["Growth"].max(),
})
```
{% endcapture %}
{% include ft-chart.html id="pye-quarters" src="/assets/data/article-charts.json" label="Growth of real earnings per share over the next ten years for four groups of months sorted by the payout ratio, 1946 to 1991, with the result of Arnott and Asness" code=code_quarters mcp="Using Robert Shiller's US stock market data, what were the dividend, the earnings and the real earnings of the S&P Composite index in December 1962, December 1972, December 1982 and December 1992?" %}

**After the lowest quarter of payout ratios, real earnings per share shrank by 0.4% a year over the next decade. After the highest quarter they grew 3.8% a year.** Even the worst decade after a high payout beat the average decade after a low one. Arnott and Asness found the same pattern, with 4.2% for the highest quarter. The pattern is strong, but as they warned themselves, 46 years of overlapping decades hold only about five that are truly separate.

Over the whole history from 1871 the pattern is weaker, about 1% a year after the lowest quarter against 3% after the highest, with the two middle groups close together.

## Earnings Caught Up With Dividends

The growth of earnings per share splits exactly into two parts: the growth of dividends per share, and the change in the payout ratio. If the payout ratio falls back from a high level, earnings grow faster than dividends, and the other way around. That split shows where the faster growth came from:

{% capture code_split %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

payout_ratio = shiller["Dividend"] / shiller["Earnings"]

# in logs, earnings growth = dividend growth + the fall of the payout ratio
earnings = np.log(shiller["Real Earnings"].shift(-120) / shiller["Real Earnings"]) / 10
dividends = np.log(shiller["Real Dividend"].shift(-120) / shiller["Real Dividend"]) / 10
months = pd.DataFrame({"Payout ratio": payout_ratio, "Earnings growth": earnings, "Dividend growth": dividends})
months["Payout ratio falling back"] = months["Earnings growth"] - months["Dividend growth"]

split = {}
for label, (start, end) in {"1946 to 1991": ("1946-01", "1991-12"), "1871 to 2015": ("1871-01", "2015-12")}.items():
    part = months.loc[start:end].dropna()
    split[label] = part.groupby(pd.qcut(part["Payout ratio"], 4, labels=False))[["Dividend growth", "Payout ratio falling back", "Earnings growth"]].mean()
```
{% endcapture %}
{% include ft-chart.html id="pye-split" src="/assets/data/article-charts.json" label="Growth of real earnings per share over the next ten years split into dividend growth and the payout ratio falling back, for four groups of months sorted by the payout ratio, 1946 to 1991 and 1871 to 2015" code=code_split mcp="Using Robert Shiller's US stock market data, what were the dividend, the earnings, the real dividend and the real earnings of the S&P Composite index in December 1974, December 1984, December 1991 and December 2001?" %}

**From 1946 to 1991, dividends grew by about 1.5% a year after the lowest payouts and 1.9% after the highest.** Almost all of the gap in earnings growth came from the payout ratio returning to normal. After a high payout, earnings were low compared with dividends and caught up with them. After a low payout, earnings were high compared with dividends, and dividends didn't follow them up.

Over the whole history it is even clearer: dividends grew fastest after the lowest payouts. Owain ap Gwilym, James Seaton, Karyn Suddason and Stephen Thomas found the same in 11 other markets: higher payout ratios "do indeed lead to higher real earnings growth", but "not to higher real dividend growth".[^gwilym] This fits one of the explanations Arnott and Asness gave, that managers know more than the market: they set dividends at what they think earnings can carry, so a high payout says that earnings are below where they will be. My reading is that this is what the payout ratio measures, more than any effect of paying dividends on growth.

## After 1991 Low Payouts No Longer Meant Shrinking Earnings

The test of Arnott and Asness ends with the decades that started in 1991. The years after that make a test the paper couldn't have seen. Low payouts became normal: in 203 of the 288 starting months from 1992 to 2015, the payout ratio was below 45%, the lowest quarter of 1946 to 1991. A straight line fitted on the years 1946 to 1991 said that earnings should fall after those months. They didn't:

{% capture code_after %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

payout_ratio = shiller["Dividend"] / shiller["Earnings"]
real_earnings = shiller["Real Earnings"]
growth_next_ten_years = (real_earnings.shift(-120) / real_earnings) ** (1 / 10) - 1
months = pd.DataFrame({"Payout ratio": payout_ratio, "Growth": growth_next_ten_years})

# a straight line on the starting months of 1946 to 1991, with the payout ratio capped at its highest value then
fit = months.loc["1946-01":"1991-12"].dropna()
slope, intercept = np.polyfit(fit["Payout ratio"], fit["Growth"], 1)
months["Line of 1946 to 1991"] = intercept + slope * months["Payout ratio"].clip(upper=fit["Payout ratio"].max())

after = months.loc["1992-01":"2015-12"]
low_payout = after[after["Payout ratio"] <= fit["Payout ratio"].quantile(0.25)]
low_payout_result = {"Months": len(low_payout), "Actual": low_payout["Growth"].mean(), "Line": low_payout["Line of 1946 to 1991"].mean()}
december_2025 = months.loc["2025-12", "Line of 1946 to 1991"]
```
{% endcapture %}
{% include ft-chart.html id="pye-after" src="/assets/data/article-charts.json" label="Growth of real earnings per share over the next ten years against the forecast of a line fitted on 1946 to 1991, starting months 1992 to 2015" code=code_after mcp="Using Robert Shiller's US stock market data, what were the dividend, the earnings and the real earnings of the S&P Composite index in January 2004, January 2011, January 2014 and December 2025?" %}

**After the months with a payout below 45%, real earnings per share grew about 2.2% a year over the next decade, where the line of 1946 to 1991 had pointed to a fall of about 1.6% a year.** That is better than the 1.9% a year that earnings grew in the average decade from 1946 to 1991. The order held: low payouts still came before the slowest growth of those years. What changed was dividends, which grew about 4% a year after the low-payout months, against 1.5% from 1946 to 1991.

One possible reason is buybacks. From the 1980s American companies paid out more and more by buying back their own shares, and Gustavo Grullon and Roni Michaely showed that this was money that would otherwise have gone to dividends.[^gm] A buyback lowers the payout ratio and, with fewer shares, raises earnings per share, so the two moved apart for a reason that has nothing to do with earnings being too high. Shiller's data has no buybacks, so this is my reading and not something the data here proves. How much the payout changes with buybacks counted is in [the article on buyback yields](/articles/buyback-yield-history).

## Slumps Carried the Long History

The first trap in this test is that the same earnings sit on both sides of it. A slump pushes the payout ratio up and puts the start of the next decade at a low point, so the growth that follows is high by arithmetic alone. Call a slump a month in which real earnings were more than a quarter below their average of the past ten years. About one starting month in twelve since 1881 was one, mostly around 1921, the Great Depression, 2002 and 2009, and the payout ratio in those months averaged just over 100%. Without them the long history shows a much flatter picture:

{% capture code_slumps %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

payout_ratio = shiller["Dividend"] / shiller["Earnings"]
real_earnings = shiller["Real Earnings"]
growth_next_ten_years = (real_earnings.shift(-120) / real_earnings) ** (1 / 10) - 1

# a slump: real earnings more than a quarter below their average of the past ten years
slump = real_earnings / real_earnings.rolling(120).mean() < 0.75
months = pd.DataFrame({"Payout ratio": payout_ratio, "Growth": growth_next_ten_years, "Slump": slump}).loc["1881-01":"2015-12"]

quarters = {}
for label, part in {"All months": months, "Without slump months": months[~months["Slump"]]}.items():
    quarters[label] = part.groupby(pd.qcut(part["Payout ratio"], 4, labels=False))["Growth"].mean().values
quarters = pd.DataFrame(quarters, index=["Lowest quarter", "Second", "Third", "Highest quarter"])
slump_share = months["Slump"].mean()
```
{% endcapture %}
{% include ft-chart.html id="pye-slumps" src="/assets/data/article-charts.json" label="Growth of real earnings per share over the next ten years for four groups of months sorted by the payout ratio, all months and without slump months, 1881 to 2015" code=code_slumps mcp="Using Robert Shiller's US stock market data, what were the earnings and the real earnings of the S&P Composite index in December 1920, December 1932, December 2001 and March 2009?" %}

**Without the slump months, real earnings grew about 1.9% a year after the highest payouts and 0.9% after the lowest, a gap that could simply be chance.** With them the gap is more than twice as large. After a slump month, real earnings grew 7.7% a year over the next decade, against 1.5% in other months.

The result of 1946 to 1991 stands. Hardly any of those months were slumps, and with them taken out the pattern stays the same. Arnott and Asness also tested earnings against their 20-year average and found that the payout ratio still added something in those years. But outside them, much of what the payout ratio told you about later growth came from slumps.

The second trap is how few decades the test has. The 1,740 starting months from 1871 to 2015 hold no more than 15 decades that don't overlap, and the years after 1991 fewer than three. A pattern that looks strong across hundreds of months can rest on a handful of episodes. Since 1992, real earnings grew about 10% a year after the months with a payout above 56%, the highest quarter of 1946 to 1991. Without the 17 months from the summer of 2008 to the end of 2009, while the financial crisis ran its course, that halves to about 5%.

## What This Means for an Earnings Growth Assumption

A company that keeps its profit and invests it well can grow faster, as the textbook says. This test looks at something else: whether the payout of the market as a whole says anything about its earnings growth. In the years Arnott and Asness studied it did: low payouts came before shrinking earnings, high payouts before faster growth. Dividends grew about as fast in both cases, so the signal was in earnings returning to where dividends said they belonged.

That makes the payout ratio a check on the level of earnings more than a forecast of growth. A very high payout says that earnings are depressed and likely to recover, and a price-to-earnings ratio on those earnings then makes shares look more expensive than they are. A low payout said that earnings were high and at risk. After 1991 the order held but the level didn't: earnings grew after low payouts, because dividends grew faster than before.

In December 2025, where this data ends, the payout ratio was 33%, close to the lowest in 155 years. The line of 1946 to 1991 would turn that into a fall in real earnings per share of about 2% a year for the next decade. After 1991, months with a payout this low were followed by growth of about 2% a year. Before I used a low payout as a warning, I would look at the payout with buybacks counted and at earnings against their own ten-year average, and I wouldn't plan with the number from the line. All of this covers one market, per share, and says nothing about what shares will return.

[^mm]: [Merton H. Miller and Franco Modigliani, Dividend Policy, Growth, and the Valuation of Shares, Journal of Business 34(4), 1961](https://doi.org/10.1086/294442){:target="_blank"}
[^aa]: [Robert D. Arnott and Clifford S. Asness, Surprise! Higher Dividends = Higher Earnings Growth, Financial Analysts Journal 59(1), 2003](https://www.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/Surprise-Higher-Dividends-Equal-Higher-Earnings-Growth.pdf){:target="_blank"}
[^gwilym]: [Owain ap Gwilym, James Seaton, Karyn Suddason and Stephen Thomas, International Evidence on the Payout Ratio, Earnings, Dividends, and Returns, Financial Analysts Journal 62(1), 2006](https://doi.org/10.2469/faj.v62.n1.4057){:target="_blank"}
[^gm]: [Gustavo Grullon and Roni Michaely, Dividends, Share Repurchases, and the Substitution Hypothesis, Journal of Finance 57(4), 2002](https://doi.org/10.1111/1540-6261.00474){:target="_blank"}

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the price, dividend and earnings of the S&P Composite index, and the real dividend and real earnings.

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the Cowles Commission's index of New York shares. Dividends and earnings are those per share of the past twelve months, and the real series are deflated with the consumer price index. Shiller's earnings and dividends for the last months of 2025 rise in equal steps, which suggests they are estimates. Arnott and Asness built their earnings from the same source, with returns from Schwert and Ibbotson for the early years.

**What I did to it:** the payout ratio is dividends over earnings. Earnings growth is the growth per year of real earnings per share over the 120 months after each month, for the starting months up to December 2015. The four groups are quarters of the starting months sorted by the payout ratio, recalculated for each period. The split into dividend growth and the payout ratio falling back is done in logs, where it adds up exactly. The line of 1946 to 1991 is a straight line through the 552 starting months, growth = -9.7% + 0.225 times the payout ratio, with the payout capped at its highest value in those years (81%); Arnott and Asness found -11.6% + 0.25 times the payout in percent on data to 2001. A line through the same months gives a t-value of 5.5 with Newey-West standard errors over 120 lags. Without the slump months, the link between the logarithm of the payout ratio and later growth from 1881 to 2015 has a t-value of 0.4, against 3.0 with them.

**Limits:** the months overlap, so the history holds no more than 15 separate decades. The payout ratio and the growth that follows share the same earnings, which builds part of the link in by arithmetic. Shiller's data has no buybacks, so the payout with buybacks counted can't be tested with it. Earnings per share of the index are not those of a fixed set of companies, because the index adds and drops companies over time. The test covers one country, and growth per share, not returns.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Shiller's data directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data. The same data tested [whether dividend yields predict stock returns](/articles/dividend-yield-predict-returns) and [how earnings growth compares with GDP growth](/articles/earnings-growth-vs-gdp-growth).

**Further reading:** Robert Arnott and Clifford Asness, [Surprise! Higher Dividends = Higher Earnings Growth](https://doi.org/10.2469/faj.v59.n1.2504){:target="_blank"} (Financial Analysts Journal, 2003). Ping Zhou and William Ruland, [Dividend Payout and Future Earnings Growth](https://doi.org/10.2469/faj.v62.n3.4157){:target="_blank"} (Financial Analysts Journal, 2006), the same test company by company. Owain ap Gwilym, James Seaton, Karyn Suddason and Stephen Thomas, [International Evidence on the Payout Ratio, Earnings, Dividends, and Returns](https://doi.org/10.2469/faj.v62.n1.4057){:target="_blank"} (Financial Analysts Journal, 2006).

{% include ft-charts-script.html %}
