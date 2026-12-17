---
title: "How Long Does the Stock Market Take to Recover?"
seo_title: "Stock Market Recovery Time: Every Fall Since 1871"
date: 2028-02-10 15:00:00 +0100
last_modified_at: 2028-02-10
permalink: /articles/stock-market-recovery-time
excerpt: "US shares fell 20% or more fifteen times between 1871 and 2025 and were back at their old high after a median of 3.9 years, with dividends and after inflation. The longest waits followed 1973 and 2000, at about 12 years each."
description: "How long does the stock market take to recover? Every US fall of 20% or more from 1871 to 2025, why 1929 took 7 years and not 25, and 16 other markets."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The best-known number in market history says it took 25 years to get back from the 1929 crash. How long investors really waited depends on what you count, and on where they lived."
key_points:
  - "US shares fell 20% or more below a previous high 15 times from 1871 to 2025. With dividends and after inflation, the median wait from the peak back to the old high was 3.9 years, and 10 of the 15 took less than five."
  - "The 1929 peak took 25 years to regain on the price index, but 7.2 years with dividends and after inflation. The longest waits came after 1973 and 2000, 12.0 and 12.8 years, when inflation and a high starting price did the damage."
  - "In 16 other markets from 1871 to 2020 the median longest wait was about 21 years, and 11 of them waited longer than the United States. An equal mix of all 16 never spent more than 10 years below its high."
cover:
  image: /assets/images/articles/stock-market-recovery-time/cover.jpg
  alt: "Painting of huge slabs of grey pack ice piled up into a jagged heap under a pale sky, with the stern of a crushed sailing ship half hidden in the ice on the right."
  credit: "Caspar David Friedrich, The Sea of Ice, 1823 to 1824, Hamburger Kunsthalle, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Caspar_David_Friedrich_-_Das_Eismeer_-_Hamburger_Kunsthalle_-_02.jpg"
  position: "50% 45%"
  creator: "Caspar David Friedrich"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

The Dow Jones Industrial Average closed at 381.17 on 3 September 1929 and did not close above it again until 23 November 1954. Those 25 years are the standard answer to the question of how long a stock market can take to recover, and they turn up in almost every discussion of a crash.

How long did investors really wait to get back? On Robert Shiller's US data, with dividends reinvested and after inflation, the 1929 peak was regained in 7.2 years. Across all 15 falls of 20% or more since 1871, the median wait from the peak back to the old high was 3.9 years. The longest waits came after 1973 and 2000, about 12 years each, and in most other stock markets the longest wait was far longer than anything the United States went through.

A broad stock market has come back from every fall in its history, and holding it for long periods has paid, as any textbook says. What this test adds is how long "coming back" took, which matters to anyone who has to plan around a fall, from a pension fund setting a recovery period to a saver near retirement. It uses Shiller's monthly US data from January 1871 to December 2025 and the yearly returns of 16 stock markets in the Jordà-Schularick-Taylor Macrohistory Database, 1871 to 2020.

## Three Quarters of All Months Were Spent Below a Previous High

A drawdown is how far an investment stands below the highest value it reached before. Sanford Grossman and Zhongquan Zhou put it at the centre of portfolio choice in [Optimal Investment Strategies for Controlling Drawdowns](https://doi.org/10.1111/j.1467-9965.1993.tb00044.x){:target="_blank"} (Mathematical Finance, 1993), for an investor who may never fall more than a fixed share below their previous peak. The time it takes to climb out is the other half of that risk. Here is how far US shares stood below their previous high in every month since 1871, with the three deepest lows marked:

{% capture code_under %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()

# the index with dividends reinvested after inflation, and the price after inflation
total_return = shiller["Real Total Return Price"].astype(float)
price = shiller["Real Price"].astype(float)

below_high = total_return / total_return.cummax() - 1
price_below_high = price / price.cummax() - 1

share_of_months_below = (below_high < 0).mean()
share_of_months_20_percent_below = (below_high <= -0.2).mean()
```
{% endcapture %}
{% include ft-chart.html id="smr-under" src="/assets/data/article-charts.json" label="US shares with dividends and after inflation, and the price after inflation, as a percentage below their previous high, monthly, January 1871 to December 2025" code=code_under mcp="Using Robert Shiller's US stock market data, how far below its previous high was the Real Total Return Price at the end of each year from 1871 to 2025, as a drawdown?" %}

**With dividends and after inflation, US shares were below an earlier high in 76% of all months since 1871, and at least 20% below it in 26%.** Most of the time an investor was somewhere on the way back from the last high, and about one month in four a fifth or more below it.

The second tab leaves the dividends out, and the picture gets much worse: the price after inflation was at least 20% below its high in 48% of all months. Over these 155 years dividends made up more than half of the return after inflation, so a price chart shows waits that the people who held the shares never had. In December 2025 the index with dividends stood at a record.

## Most Falls Were Made Up in Less Than Five Years

Fifteen times the index with dividends fell 20% or more below its previous high. For each of them, the time from the peak to the low and the time from the low back to the old high:

{% capture code_falls %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
total_return = shiller["Real Total Return Price"].astype(float)


def falls(value, threshold=0.2):
    """Every fall of at least 20% below a previous high, with the years down and the years back."""
    values, dates, rows, peak, k = value.to_numpy(), value.index, [], 0, 0
    while k < len(values):
        if values[k] >= values[peak]:
            peak, k = k, k + 1
            continue
        back = k
        while back < len(values) and values[back] < values[peak]:
            back += 1
        low = peak + int(np.argmin(values[peak:back]))
        if values[low] / values[peak] - 1 <= -threshold:
            rows.append({"Peak": dates[peak], "Low": dates[low], "Depth": values[low] / values[peak] - 1,
                         "Years down": (low - peak) / 12, "Years back": (back - low) / 12 if back < len(values) else None})
        peak, k = (back, back + 1) if back < len(values) else (peak, len(values))
    return pd.DataFrame(rows)


episodes = falls(total_return)
episodes["Years below the high"] = episodes["Years down"] + episodes["Years back"]
median_wait = episodes["Years below the high"].median()
```
{% endcapture %}
{% include ft-chart.html id="smr-falls" src="/assets/data/article-charts.json" label="Years from the peak to the low and from the low back to the previous high, and the depth, of each fall of 20 percent or more in US shares with dividends after inflation, 1871 to 2025" code=code_falls mcp="Using Robert Shiller's US stock market data, what were the drawdowns of the Real Total Return Price deeper than 20 percent between 1871 and 2025, and in which months did each peak, bottom and return to its previous high?" %}

**The median wait from the peak back to the old high was 3.9 years, and 10 of the 15 falls were made up within five.** Getting to the low took a median of a year and a half, and the climb back from it two years.

Three falls stand apart. After 1916, when the First World War and the inflation that followed it eroded what shares were worth, the wait was 7.8 years. After 1937, when the [recession of 1937](/articles/recession-of-1937) cut short the recovery from the Depression, it was 8.2 years. And after 1973 and 2000 it was 12.0 and 12.8 years, more than three times the median. The deeper the fall, the longer the wait as a rule, but depth alone doesn't explain these two, as the next section shows.

## The 25 Years After 1929 Were Seven With Dividends and Deflation

Mark Hulbert made the case in the New York Times in April 2009, in [25 Years to Bounce Back? Try 4½](https://www.nytimes.com/2009/04/26/your-money/stocks-and-bonds/26stra.html){:target="_blank"}, a month after the low of the financial crisis. On his numbers an investor who bought at the 1929 peak was back to break-even by late 1936, because prices fell in the Depression and the dividends were large. The same three big falls, measured four ways:

{% capture code_ways %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)

measures = {
    "Price": shiller["Price"],
    "Price after inflation": shiller["Real Price"],
    "With dividends": shiller["Real Total Return Price"] * shiller["Consumer Price Index"],
    "With dividends, after inflation": shiller["Real Total Return Price"],
}


def years_back(value, peak):
    """Years from the peak to the first month the series is at or above the peak again."""
    after = value.loc[peak:]
    back = after[after >= after.iloc[0]].index[1]
    return (back - after.index[0]).n / 12


peaks = {"1929": "1929-09", "1973": "1973-01", "2000": "2000-08"}
years = pd.DataFrame({name: {label: years_back(series, peak) for label, peak in peaks.items()} for name, series in measures.items()})
```
{% endcapture %}
{% include ft-chart.html id="smr-ways" src="/assets/data/article-charts.json" label="Years from the peaks of 1929, 1973 and 2000 back to the previous high of US shares, measured on the price, the price after inflation, with dividends, and with dividends after inflation" code=code_ways mcp="Using Robert Shiller's US stock market data, in which month after September 1929 were the Price, the Real Price and the Real Total Return Price each back at or above their level of September 1929?" %}

**On the price alone the 1929 peak took 25 years to regain, and with dividends and after inflation 7.2.** Consumer prices were 19% lower in late 1936 than at the peak, and at the low of 1932 the dividend was 14% of the price. Both worked in the investor's favour, and Shiller's data puts the break-even in November 1936, as Hulbert found.

The same correction works the other way in 1973, the year the OPEC oil embargo quadrupled the price of oil. The price was back in seven and a half years, but consumer prices had risen to about two and a half times their 1973 level by then, so the index with dividends took 12.0 years after inflation. In 2000, when the [dot-com bubble](/articles/dot-com-bubble-2000) burst, shares started from close to the highest valuation in the data and a dividend of 1.1% of the price, and the [financial crisis of 2008](/articles/lehman-brothers-2008-financial-crisis) hit before the first recovery was complete. With dividends and inflation counted, the buyers at the peaks of 1973 and 2000 waited longer than the buyer of 1929.

## Other Markets Waited Far Longer

The United States had one of the best stock markets of the past 150 years, which makes it a generous place to test how fast markets recover. Over long holding periods, [other markets lost money after inflation](/articles/time-diversification) far more often. The longest spell below a previous high in each of 16 markets, with a second bar for markets still below one at the end of 2020:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2020-12-31")

# yearly stock market returns with dividends, after inflation, in local currency
returns = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True)
returns.index = [period.year for period in returns.index]


def spells_below_high(yearly_returns):
    """Every spell below a previous high: (year of the high, year back or None, years, deepest fall)."""
    value = pd.concat([pd.Series([1.0], index=[yearly_returns.index[0] - 1]), (1 + yearly_returns).cumprod()])
    spells, peak, top, below = [], value.index[0], value.iloc[0], False
    for year, level in value.items():
        if level >= top:
            if below:
                spells.append((peak, year, year - peak, value.loc[peak:year].min() / top - 1))
            peak, top, below = year, level, False
        else:
            below = True
    if below:
        spells.append((peak, None, value.index[-1] - peak, value.loc[peak:].min() / top - 1))
    return spells


longest = {}
for country in returns.columns:
    series = returns[country].dropna()
    # Japan has no returns for 1946 and 1947; France is counted from 1950
    parts = {"Japan": [series.loc[:1945], series.loc[1948:]], "France": [series.loc[1950:]]}.get(country, [series])
    longest[country] = max(spell[2] for part in parts for spell in spells_below_high(part))

equal_mix = returns.mean(axis=1, skipna=True)
longest_for_the_mix = max(spell[2] for spell in spells_below_high(equal_mix))
```
{% endcapture %}
{% include ft-chart.html id="smr-markets" src="/assets/data/article-charts.json" label="Longest time below a previous high in 16 stock markets with dividends after inflation, and the fall below the previous high of an equal mix of the 16 markets and of the United States, yearly, 1871 to 2020" code=code_markets mcp="Using the Jordà-Schularick-Taylor long-run equity returns after inflation, how far below its previous high was the stock market of Germany, Italy, Japan, Spain and the United States at the end of each year from 1871 to 2020?" %}

**The median longest wait across the 16 markets was about 21 years, and 11 of them waited longer than the United States.** Sweden needed 33 years to get back to its high of 1912 and Italy 37 years to regain its high of 1961. Portugal, where the 1974 revolution closed the stock exchange, had not come back to its high of 1973 by 2020. Japan's market stood 63% below its 1989 high at the worst point and was still just below it in 2020, after the [bubble economy](/articles/japan-bubble-economy-1989) burst.

The second tab shows what spreading the money did. An equal mix of the 16 markets, in local currency and after inflation, never spent more than 10 years below its high, about as long as the worst US spells on the same yearly data. The long waits came from one country's war, inflation or revolution, and a portfolio spread over many countries had them only in part, which is the textbook case for diversification.

## Back Once Is Not Back for Good

The first trap is the date of recovery itself. The 1929 buyer was back at break-even in November 1936, and then the recession of 1937 took the index nearly half below its high of early 1937, and back under the level of 1929. Counted as the last month the index was below the level of September 1929, the 1929 buyer was back for good only in the summer of 1949, almost 20 years after the peak.

The second is the lump sum. Waits measured from a peak assume all the money went in on the worst possible day. A saver who put the same amount in every month from the peak, after inflation, was back above what they had paid in much sooner:

{% capture code_traps %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
total_return = shiller["Real Total Return Price"].astype(float)

savers = {}
for peak, low in {"1916-11": "1920-12", "1929-09": "1932-06", "1937-02": "1942-04", "1973-01": "1974-12", "2000-08": "2009-03"}.items():
    index = total_return.loc[peak:]
    paid_in = pd.Series(np.arange(1, len(index) + 1), index=index.index, dtype=float)
    worth = (1 / index).cumsum() * index
    back = (worth >= paid_in) & (index.index >= pd.Period(low, "M"))
    lump_sum = index[index >= index.iloc[0]].index[1]
    savers[peak[:4]] = {
        "Lump sum at the peak": (lump_sum - index.index[0]).n / 12,
        "The same amount every month from the peak": (back[back].index[0] - index.index[0]).n / 12,
    }
savers = pd.DataFrame(savers).T

# Kenneth French's daily US market return with dividends, for 2020
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-01-01", end_date="2020-12-31")

factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc["2020-01-01":"2020-12-31"]
value = (1 + factors["Mkt-RF"] + factors["RF"]).cumprod()
below_high_daily = value / value.cummax() - 1
```
{% endcapture %}
{% include ft-chart.html id="smr-traps" src="/assets/data/article-charts.json" label="Years back to break-even for a lump sum at the peak and for a monthly saver in the five longest US falls, and the fall below the previous high of the US stock market on daily closes in 2020" code=code_traps mcp="How far below its previous high did the S&P 500 index ^GSPC close on each trading day of 2020, and on which day was it back at its record close of February 2020?" %}

**In the 1973 fall the saver was back in three years, against 12 for the lump sum.** After 1929 it took the saver 3.7 years. The 2000 fall kept the saver waiting longest, nearly ten years, because a second crash came before the first was made up. The saver also had a smaller sum at risk at the peak, which is the main reason the waits are shorter, so it says little about which way of investing is better.

The third trap is the data. Shiller's prices are monthly averages, and they smooth away short falls. On daily closes the US market fell 34% in five weeks of early 2020, while the pandemic spread, and was back at its high by August. The monthly averages show a fall of about a fifth, short of the 20% that counts here. A fall that fast never makes the list of long waits, but it is just as real for anyone who had to sell in March.

## What This Means for a Recovery Assumption

The 25 years after 1929 are the wrong number for planning, in both directions. With dividends and after inflation the median US wait after a fall of 20% or more was about four years, and the worst cases were the 12-year spells after 1973 and 2000. In my reading those two came from inflation and a high starting valuation more than from the depth of the fall, though the data shows the timing and not the cause. A recovery period of three to five years fits most of US history and fails exactly in those two kinds of episodes.

For a pension fund, an insurer or a saver with a fixed horizon, I would take two things from it. Test a recovery assumption on real total returns, never on a price index, and include a high-inflation path in which the price recovers while the purchasing power does not. And don't calibrate the worst case on the United States alone: in the 16 markets, a single-country portfolio had a median worst wait of about 21 years, and the equal mix never more than 10.

What would change the reading is a market that starts from a high valuation and has a second crash before the first is made up, the combination the US data shows only once, after 2000. Japan after 1989 shows how long the wait can get then.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly from January 1871 to December 2025: the price of the S&P Composite and its forerunners, dividends, earnings, the consumer price index and the real total return price. The yearly returns with dividends after inflation of 16 stock markets come from the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), 1871 to 2020, where the database ends. The daily US market return with dividends for 2020 comes from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}.

**How the series is built:** Shiller's prices are monthly averages of daily closes, the real total return price reinvests dividends and deflates by the consumer price index. The Macrohistory returns are yearly, in local currency, and start later than 1871 for some markets (Denmark 1873, Norway 1881, Japan 1886, Finland 1896, the Netherlands, Spain and Switzerland 1900).

**What I did to it:** a fall counts when the index drops 20% or more below its previous high, and its wait runs from the peak to the first month at or above that high again. The nominal index with dividends is Shiller's real total return price multiplied by the consumer price index. Japan has no returns for 1946 and 1947, so its spells are counted before and after that gap. France is counted from 1950, because its share prices and consumer prices were both controlled during the occupation, which gives a peak in 1942 that isn't comparable. The equal mix averages the returns of the markets with data in each year. On yearly data the US spell after 2000 counts as 14 years, against 12.8 on monthly data.

**Limits:** all returns are before costs and taxes. The waits are measured from a peak known only afterwards. The Macrohistory returns are yearly and miss falls and recoveries within a year, and before 1950 some markets rest on a small number of listed companies.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Sanford Grossman and Zhongquan Zhou, [Optimal Investment Strategies for Controlling Drawdowns](https://doi.org/10.1111/j.1467-9965.1993.tb00044.x){:target="_blank"} (Mathematical Finance, 1993), on investing with a limit on how far wealth may fall below its peak. Mark Hulbert, [25 Years to Bounce Back? Try 4½](https://www.nytimes.com/2009/04/26/your-money/stocks-and-bonds/26stra.html){:target="_blank"} (New York Times, 2009), on the 1929 recovery with dividends and deflation. Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan Taylor, [The Rate of Return on Everything, 1870-2015](https://doi.org/10.1093/qje/qjz012){:target="_blank"} (Quarterly Journal of Economics, 2019), the paper behind the 16 markets.

{% include ft-charts-script.html %}
