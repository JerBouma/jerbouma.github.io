---
title: "CAPE Ratio History: What Followed Its Peaks and Lows"
seo_title: "CAPE Ratio History: Ten-Year Returns After Peaks and Lows"
date: 2036-05-06 15:00:00 +0200
last_modified_at: 2036-05-06
permalink: /articles/cape-ratio-history
excerpt: "US shares bought at the four highest CAPE peaks since 1881 lost about half a percent a year after inflation over the next ten years. Bought at the four lowest troughs, they returned about 12% a year."
description: "CAPE ratio history since 1881: the peaks of 1901, 1929, 1966 and 1999, the lows of 1920, 1932, 1974 and 1982, and what US shares returned in the ten years after each."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, History]
share: true
series: history
standfirst: "Four times since 1881 Americans paid more for shares than ever before, and four times they would barely take them at any price. What happened next was very different each time, and not always what the price had said."
cover:
  image: /assets/images/articles/cape-ratio-history/cover.jpg
  alt: "A panoramic street photograph of a dense crowd of brokers in straw hats and bowlers trading in the open on Broad Street in New York, between tall stone office buildings, with a horse-drawn cab on the right."
  credit: "Curb market at Broad Street, New York, 15 July 1902, public domain (Library of Congress via Wikimedia Commons, resized)"
  link: "https://commons.wikimedia.org/wiki/File:Curb_market_at_Broad_Street_1902.jpg"
  position: "50% 50%"
  creator: "Falk"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the middle of October 1929 Irving Fisher, the best-known American economist of his day, told a dinner of purchasing agents in New York that share prices had reached "what looks like a permanently high plateau".[^fisher] Within two weeks the crash had begun. Shares had never been so expensive, and it took twenty years before anyone who bought them that autumn was ahead for good.

How expensive were they, and did it matter? The usual way to answer that is the cyclically adjusted price-to-earnings ratio, or CAPE, which compares the price of shares with the profits of the companies behind them over the previous ten years. Since 1881 it has reached four great peaks and four deep lows. After the peaks, American shares returned on average slightly less than nothing over the next ten years after inflation. After the lows, they returned about 12% a year. I follow the eight extremes with Robert Shiller's monthly data on the S&P Composite index, from 1871 to 2025.

## Four Peaks and Four Lows in 135 Years

The idea goes back to 1934. That year, in the middle of the Depression, Benjamin Graham and David Dodd advised investors to judge a company on its average earnings of "not less than five years, preferably seven or ten years", because the profit of a single year rises and falls with the economy.[^graham] In 1988 John Campbell and Robert Shiller turned that advice into a ratio for the whole market: the price of the index divided by its average earnings of the past ten years, both after inflation. A CAPE of 20 means that buyers paid 20 dollars for each dollar of average yearly profit. Over the long run it has swung around an average of about 18:

{% capture code_cape %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# CAPE from its first month, and its average from 1881 to 2025
cape = shiller["CAPE"].loc["1881-01":"2025-12"]
average = cape.mean()
until_2015 = cape.loc[:"2015-12"]
```
{% endcapture %}
{% include ft-chart.html id="cxt-cape" src="/assets/data/article-charts.json" label="CAPE of the S&P Composite, monthly, 1881 to 2015 and 1881 to 2025, with its average" code=code_cape mcp="Using Robert Shiller's US stock market data, what was the cyclically adjusted price-to-earnings ratio (CAPE) of the S&P Composite in June 1901, September 1929, January 1966, December 1999 and December 2025, and what was its average from 1881 to 2025?" %}

**The four highest peaks came in 1901, 1929, 1966 and 1999, each at least a third above the average.**

The four lowest points came in harder times. December 1920 fell in the sharp depression after the First World War, and June 1932 at the bottom of the Great Depression. December 1974 came after the oil embargo had quadrupled the price of oil and shares had lost almost half their value, and July 1982 in the deepest recession since the 1930s. At each of them shares cost between five and eight times average profits, less than half the usual price.

The peaks have something in common too. Each came after years in which the economy grew well and a new kind of company or investor seemed to change the rules. In 1901 that was the merger wave that created U.S. Steel, the first company worth more than a billion dollars. In 1929 it was radio, cars and buying shares on credit. In 1966 it was the fund managers of the "go-go years", and in 1999 the internet.

## After the Peaks, a Lost Decade Three Times Out of Four

What a buyer at a peak got depended mostly on how far the price fell back. Here is what $100 put into the index at each peak was worth over the next ten years, with dividends reinvested and after inflation:

{% capture code_peaks %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# the real total return over the 120 months after each peak, month of the peak = 100, one point a year
total = shiller["Real Total Return Price"]
peaks = {"1901-06": "June 1901", "1929-09": "September 1929", "1966-01": "January 1966", "1999-12": "December 1999"}
paths = pd.DataFrame({
    name: total.iloc[total.index.get_loc(date):total.index.get_loc(date) + 121].to_numpy()
    for date, name in peaks.items()
})
paths = paths / paths.iloc[0] * 100
by_year = paths.iloc[::12]
yearly = (paths.iloc[-1] / 100) ** (1 / 10) - 1
```
{% endcapture %}
{% include ft-chart.html id="cxt-peaks" src="/assets/data/article-charts.json" label="Real total return of the S&P Composite in the ten years after the CAPE peaks of 1901, 1929, 1966 and 1999, peak = 100" code=code_peaks mcp="Using Robert Shiller's US stock market data, how much did the real total return price of the S&P Composite change in the ten years after June 1901, September 1929, January 1966 and December 1999, and what is that per year?" %}

**Put in at the peak of December 1999, $100 was worth about $73 after inflation ten years later, even with every dividend reinvested.**

Alan Greenspan had asked in a speech in December 1996 how anyone could know "when irrational exuberance has unduly escalated asset values",[^greenspan] and CAPE was already higher then than at the peaks of 1901 and 1966. It went on rising for three more years. When the internet companies collapsed and the attacks of September 2001 and the crisis of 2008 followed, the buyer of 1999 had the worst decade of the four. The buyers of 1929 and 1966 lost less, but they too spent ten years going backwards, through the Depression in one case and [the inflation of the 1970s](/articles/us-stocks-1966-1982) in the other.

The peak of 1901 is the exception, and it shows what the ratio does not promise. Shares fell in the panic of 1907, but dividends were large in those years and prices in the shops rose slowly, so a buyer of 1901 still made about 4% a year. The losses came in the decade after that. By the end of 1920 the index was worth less than a third of its 1901 value after inflation, and over twenty years that buyer earned nothing at all.

## After the Lows, Rich Decades, Though Not Equally Rich

The lows were moments when almost nobody wanted shares. In 1920 prices in the shops were falling fast, after rising through the war. In 1932 a quarter of American workers had no job and thousands of banks had failed. In 1974 inflation was in double figures, and in 1982 the Federal Reserve was holding interest rates at the highest levels in its history to bring it down. Three years before that last low, Business Week had put "The Death of Equities" on its cover. A buyer who ignored all that did well:

{% capture code_lows %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# the real total return over the 120 months after each low, month of the low = 100, one point a year
total = shiller["Real Total Return Price"]
lows = {"1920-12": "December 1920", "1932-06": "June 1932", "1974-12": "December 1974", "1982-07": "July 1982"}
paths = pd.DataFrame({
    name: total.iloc[total.index.get_loc(date):total.index.get_loc(date) + 121].to_numpy()
    for date, name in lows.items()
})
paths = paths / paths.iloc[0] * 100
by_year = paths.iloc[::12]
yearly = (paths.iloc[-1] / 100) ** (1 / 10) - 1
```
{% endcapture %}
{% include ft-chart.html id="cxt-lows" src="/assets/data/article-charts.json" label="Real total return of the S&P Composite in the ten years after the CAPE lows of 1920, 1932, 1974 and 1982, low = 100" code=code_lows mcp="Using Robert Shiller's US stock market data, how much did the real total return price of the S&P Composite change in the ten years after December 1920, June 1932, December 1974 and July 1982, and what is that per year?" %}

**Bought at the four lows, shares returned about 12% a year after inflation over the next ten years, almost twice the long-run average.**

The best decade followed the low of 1920: the Roaring Twenties, when the money of a buyer at the bottom grew more than fourfold after inflation. The low of 1982 was nearly as good, as inflation fell and the price paid for profits went from one of its lowest levels to above its average.

The weakest of the four followed 1974. Shares were cheap, but inflation came back in the late 1970s, and the price investors paid for profits fell even further before it recovered. A buyer still made about 7% a year, close to the long-run average and far more than any buyer at a peak, but a low CAPE did not guarantee a quick reward. In 1932 the reward also came late: the recession of 1937 cut shares almost in half again, and the gains came mostly in the years after.

## Between the Extremes, Only a Rough Guide

The eight extremes are the clearest cases. The other years of the history show how loose the link is in between. Each grey point is one December, set against what shares returned in the ten years that followed:

{% capture code_scatter %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# CAPE in each month against the real total return per year over the next 120 months
total = shiller["Real Total Return Price"]
next_ten_years = (total.shift(-120) / total) ** (1 / 10) - 1
sample = shiller[["CAPE"]].assign(next_ten_years=next_ten_years).loc["1881-01":"2015-12"]
decembers = sample[sample.index.str.endswith("-12")]
correlation = sample.corr().iloc[0, 1]
```
{% endcapture %}
{% include ft-chart.html id="cxt-scatter" src="/assets/data/article-charts.json" label="CAPE of the S&P Composite against the real total return per year of the next ten years, every December from 1881 to 2015 and the eight extremes" code=code_scatter mcp="Using Robert Shiller's US stock market data, what was the CAPE of the S&P Composite in December of every year from 1881 to 2015, and what was the real total return per year over the ten years after each of those Decembers?" %}

**The cheaper the start, the better the next ten years tended to be, but in the middle of the range almost anything happened.**

The extremes sit at the two ends of a broad cloud. With CAPE between 13 and 20, where it spent much of its history, the next ten years ranged from a loss of about 5% a year to a gain of about 16%. What decided the result in those years was what happened next: wars, inflation, a recession, a new technology. The price paid at the start set the odds, and only at the extremes did it settle much.

Over a single year the ratio said very little. The market of December 1996 was already dearer than at the peaks of 1901 and 1966 and still rose for more than three years, and anyone who sold then because the price was high missed most of the boom. [Testing the ratio as a forecast](/articles/cape-ratio-predictive-power) gives the same picture: a good guide to whether a decade will be rich or poor, and a poor one to exact numbers.

## Then and Now: The Low of 2009 Paid Like the Old Lows

The most recent low came in March 2009, after the collapse of Lehman Brothers, when CAPE fell to about 13, its lowest since the mid-1980s. It was not as cheap as the great lows, and in the gloom of the time few saw it as a chance. The ten years that followed were as good as those after 1982:

{% capture code_recent %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# the real total return over the 120 months after March 2009 and after July 1982, low = 100, one point a year
total = shiller["Real Total Return Price"]
lows = {"2009-03": "After March 2009", "1982-07": "After July 1982"}
paths = pd.DataFrame({
    name: total.iloc[total.index.get_loc(date):total.index.get_loc(date) + 121].to_numpy()
    for date, name in lows.items()
})
paths = paths / paths.iloc[0] * 100
by_year = paths.iloc[::12]
cape = shiller["CAPE"].loc[["1982-07", "2009-03", "2025-12"]]
```
{% endcapture %}
{% include ft-chart.html id="cxt-2009" src="/assets/data/article-charts.json" label="Real total return of the S&P Composite in the ten years after March 2009 and after July 1982, low = 100" code=code_recent mcp="Using Robert Shiller's US stock market data, what was the CAPE of the S&P Composite in July 1982, March 2009 and December 2025, and how much did the real total return price change in the ten years after July 1982 and after March 2009?" %}

**From March 2009 shares returned about 14% a year after inflation for ten years, the same as from July 1982.**

The returns came from different places. After 1982 inflation and interest rates fell for years. After 2009 interest rates stayed close to zero, and the price investors paid for profits more than doubled, to about 30 in March 2019. Both times a large part of the return came from buyers paying more for each dollar of profit than they had at the low.

In December 2025 CAPE stood at about 40, more than twice its long-run average. It had been higher only in 1999 and 2000, at the peak of the internet boom. History says that a level like that has been followed by poor decades more often than by good ones, and the decade after 1901 shows it is not a rule. For a professional setting a long-run return assumption, the series to watch are CAPE itself, the dividends and earnings behind it, and the inflation and bond yields that decide what investors are willing to pay for them.

[^fisher]: [Federal Reserve History, "Stock Market Crash of 1929", with Fisher's remark as reported in the New York Times of 16 October 1929](https://www.federalreservehistory.org/essays/stock-market-crash-of-1929){:target="_blank"}
[^graham]: Benjamin Graham and David Dodd, Security Analysis (McGraw-Hill, 1934)
[^greenspan]: [Alan Greenspan, "The Challenge of Central Banking in a Democratic Society", speech of 5 December 1996](https://www.federalreserve.gov/boarddocs/speeches/1996/19961205.htm){:target="_blank"}

### Data and method

**Source:** Robert Shiller's monthly US stock market data ([Yale](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}), the dataset behind his book Irrational Exuberance, from January 1871 to December 2025: the S&P Composite index, its dividends and earnings per share, and the US consumer price index.

**How the series is built:** the index is the S&P 500 from 1957 and the Cowles Commission's index of New York shares before that, as monthly averages of daily closes. CAPE is the real price divided by the average of real earnings per share over the previous ten years, so it starts in January 1881. The real total return reinvests each month's dividend in the index and divides by the consumer price index.

**What I did to it:** the peaks and lows are the months in which CAPE was the highest or the lowest within five years on either side. Of those, I took the four highest peaks (June 1901, September 1929, January 1966, December 1999) and the four lowest troughs (December 1920, June 1932, December 1974, July 1982). The low of June 1949 was a little higher than that of 1974 and is left out. For each I followed the real total return over the next 120 months and turned it into a return per year. The averages of 12% after the lows and -0.5% after the peaks are plain averages of those four returns, against 6.7% for all starting months from 1881 to 2015. The scatter shows every December from 1881 to 2015 and the eight extreme months; the correlation of -0.49 in its note uses every month.

**Limits:** eight episodes are too few for a rule, and the ten-year windows of neighbouring years overlap. The returns are before costs, fees and taxes, which were high for most of the period, and nobody could buy the whole index before index funds. Accounting for earnings changed over 145 years, and so did the share of profits paid out as dividends, which affects what a given CAPE means. The history is of one country, the one whose market did best.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Shiller's data directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Campbell and Robert Shiller, "[Valuation Ratios and the Long-Run Stock Market Outlook](http://www.econ.yale.edu/~shiller/online/jpmalt.pdf){:target="_blank"}" (Journal of Portfolio Management, 1998), the paper that made the ratio known. Robert Shiller, Irrational Exuberance (Princeton University Press, 2000), which puts the peaks of 1901, 1929, 1966 and 2000 side by side. Elroy Dimson, Paul Marsh and Mike Staunton, Triumph of the Optimists (Princeton University Press, 2002), on how far the American record holds in other markets.

{% include ft-charts-script.html %}
