---
title: "How Long Does the Stock Market Take to Recover?"
seo_title: "Stock Market Recovery Time: Every Fall Since 1871"
date: 2030-10-15 15:00:00 +0200
last_modified_at: 2028-02-10
permalink: /articles/stock-market-recovery-time
excerpt: "US shares fell 20% or more fifteen times since 1871. Counting dividends and inflation, half of those falls were made up within about four years, the longest waits lasted 12 to 13, and many other countries waited far longer."
description: "How long does the stock market take to recover? Every US fall of 20% or more from 1871 to 2025, why 1929 took seven years and not 25, and how long 16 markets waited."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The best-known number in market history says it took 25 years to get back from the 1929 crash. How long investors really waited depends on what you count, and on where they lived."
key_points:
  - "US shares fell 20% or more below an earlier high fifteen times since 1871. Counting dividends and inflation, half of those falls were made up within about four years."
  - "The 1929 peak took 25 years to regain on the price alone, but seven with dividends and after inflation. The longest US waits, 12 to 13 years, came after 1973 and 2000."
  - "In most of 16 stock markets the worst wait was longer than in the United States, typically about 20 years. A mix of all 16 never stayed below its high for more than ten."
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

How long did investors really wait to get back? Those 25 years count the price alone. Investors also received dividends, and what matters is what their money could buy, so I count the dividends as reinvested and take out inflation. Measured that way, on Robert Shiller's US data, the 1929 peak was regained in about seven years, and half of all US falls of 20% or more since 1871 were made up within about four. The longest waits, after 1973 and 2000, lasted 12 to 13 years, and in most other countries the worst wait was longer still.

The US stock market has come back from every fall in its history, and holding shares for long periods has paid, as any textbook says. What I add here is how long coming back took, which matters to anyone who has to plan around a fall, from a pension fund to a saver near retirement. It uses Shiller's monthly US data from January 1871 to December 2025 and the yearly returns of 16 stock markets in the Jordà-Schularick-Taylor Macrohistory Database, 1871 to 2020.

## US Shares Spent Most of the Time Below an Earlier High

A drawdown is how far an investment stands below the highest value it reached before. Sanford Grossman and Zhongquan Zhou built a theory of investing around it in [Optimal Investment Strategies for Controlling Drawdowns](https://doi.org/10.1111/j.1467-9965.1993.tb00044.x){:target="_blank"} (Mathematical Finance, 1993). The time it takes to climb out is the other half of that risk, and for US shares the climb was rarely over:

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

**In about three months out of four since 1871, US shares stood below an earlier high.** Most of the time an investor was somewhere on the way back from the last record, although in December 2025 shares stood at a new one.

Leave the dividends out and the picture gets much worse: on the price alone, still after inflation, shares were a fifth or more below their high in about half of all months. Dividends made up more than half of the return after inflation over these years, so a price chart shows waits that the people who held the shares never had.

## Most Falls Were Made Up in Less Than Five Years

Fifteen times since 1871, US shares fell 20% or more below their previous high. Most of those falls were over well before a decade was out:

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

**Half of the falls were made up within about four years, counted from the peak back to the old high.** A few took longer, such as the one around the [recession of 1937](/articles/recession-of-1937), which cut short the recovery from the Depression.

Two waits stand apart, at 12 to 13 years: after 1973, the year the OPEC oil embargo quadrupled the price of oil, and after 2000, when the [dot-com bubble](/articles/dot-com-bubble-2000) burst. Deeper falls usually took longer to make up, but depth alone doesn't explain these two.

## Dividends and Falling Prices Shortened the Wait After 1929

Mark Hulbert made the case in the New York Times in April 2009, in [25 Years to Bounce Back? Try 4½](https://www.nytimes.com/2009/04/26/your-money/stocks-and-bonds/26stra.html){:target="_blank"}, a month after the low of the financial crisis. On his numbers an investor who bought at the 1929 peak was back to break-even by late 1936, because consumer prices fell in the Depression and the dividends were large. What you count decides the answer, for 1929 and for the two long waits after it:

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

**On the price alone the 1929 peak took 25 years to regain, with dividends and after inflation about seven.** Shiller's data puts the break-even in November 1936, as Hulbert found. In the Depression prices in the shops fell, so money bought more each year, and the dividends kept coming in on shares that had become very cheap.

After 1973 and 2000 it went the other way. After the 1973 peak the share price was back in about seven and a half years, but inflation had eaten so much of its value by then that, counting dividends and inflation, the wait was 12 years. In 2000 shares started from close to the highest valuation in the data, and the [financial crisis of 2008](/articles/lehman-brothers-2008-financial-crisis) hit before the first recovery was complete. Counted this way, the buyers at the peaks of 1973 and 2000 waited longer than the buyer of 1929.

## Other Markets Waited Far Longer

The United States had one of the best stock markets of the past 150 years, which makes it a generous place to test how fast markets recover. Over long holding periods, [other markets lost money after inflation](/articles/time-diversification) far more often, and their worst waits were longer too:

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

**In most of the 16 markets the worst wait was longer than in the United States, typically about 20 years.** Portugal, where the 1974 revolution closed the stock exchange, had still not come back to its high of 1973 by 2020. Japan was also still below its high of 1989, after the [bubble economy](/articles/japan-bubble-economy-1989) burst.

Spreading the money helped a lot. A mix with an equal share in each of the 16 markets never spent more than ten years below its high. The long waits came from one country's war, inflation or revolution, and a portfolio spread over many countries felt only part of each one, which is the textbook case for diversification.

## How the Wait Is Counted Changes It

The first trap is that a market can be back once and then fall below the old high again. The 1929 buyer was back at break-even in November 1936, and then the recession of 1937 pushed the index under the level of 1929 again. That buyer was back for good only in the summer of 1949, almost 20 years after the peak.

The second trap is the lump sum, which means putting all the money in at once. Waits measured from a peak assume that this happened on the worst possible day. A saver who put the same amount in every month from the peak much sooner had an account worth more than they had paid in:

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

**After the 1973 peak the saver was back in three years, against 12 for the lump sum.** The saver also had much less money at risk at the peak, which is the main reason the waits are shorter, so it says little about which way of investing is better.

The third trap is the data. Shiller's prices are monthly averages, and they smooth away short falls. On daily closes the US market fell 34% in five weeks of early 2020, as the pandemic spread, and was back at its high by August. A fall that fast never makes the list of long waits, but it was just as real for anyone who had to sell in March.

## What This Means for a Recovery Assumption

The 25 years after 1929 are the wrong number to plan with. Counting dividends and inflation, half of the big US falls were made up within about four years, and the worst cases were the waits of 12 to 13 years after 1973 and 2000. In my reading those two came from inflation and expensive shares more than from the depth of the fall, though the data shows the timing and not the cause. A recovery period of three to five years fits most of US history and fails in exactly those two kinds of episode.

For a pension fund, an insurer or a saver with a fixed horizon, I would take two things from it. Test a recovery assumption with dividends and after inflation, never on a price index, and include a path with high inflation in which the price recovers while what the money buys does not. Next to that, don't base the worst case on the United States alone: in most other markets one country's shares kept investors waiting longer, often for two decades or more, while a mix of many countries never took more than ten years.

The worst case is a market that starts out expensive and has a second crash before the first is made up. The US data shows that only once, after 2000, and Japan after 1989 shows how long the wait can get then.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly from January 1871 to December 2025: the price of the S&P Composite and its forerunners, dividends, earnings, the consumer price index and the real total return price. The yearly returns with dividends after inflation of 16 stock markets come from the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), 1871 to 2020, where the database ends. The daily US market return with dividends for 2020 comes from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}.

**How the series is built:** Shiller's prices are monthly averages of daily closes, the real total return price reinvests dividends and deflates by the consumer price index. The Macrohistory returns are yearly, in local currency, and start later than 1871 for some markets (Denmark 1873, Norway 1881, Japan 1886, Finland 1896, the Netherlands, Spain and Switzerland 1900).

**What I did to it:** a fall counts when the index drops 20% or more below its previous high, and its wait runs from the peak to the first month at or above that high again. The nominal index with dividends is Shiller's real total return price multiplied by the consumer price index. Japan has no returns for 1946 and 1947, so its spells are counted before and after that gap. France is counted from 1950, because its share prices and consumer prices were both controlled during the occupation, which gives a peak in 1942 that isn't comparable. The equal mix averages the returns of the markets with data in each year. On yearly data the US spell after 2000 counts as 14 years, against 12.8 on monthly data.

**Limits:** all returns are before costs and taxes. The waits are measured from a peak known only afterwards. The Macrohistory returns are yearly and miss falls and recoveries within a year, and before 1950 some markets rest on a small number of listed companies.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** Sanford Grossman and Zhongquan Zhou, [Optimal Investment Strategies for Controlling Drawdowns](https://doi.org/10.1111/j.1467-9965.1993.tb00044.x){:target="_blank"} (Mathematical Finance, 1993), on investing with a limit on how far wealth may fall below its peak. Mark Hulbert, [25 Years to Bounce Back? Try 4½](https://www.nytimes.com/2009/04/26/your-money/stocks-and-bonds/26stra.html){:target="_blank"} (New York Times, 2009), on the 1929 recovery with dividends and deflation. Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan Taylor, [The Rate of Return on Everything, 1870-2015](https://doi.org/10.1093/qje/qjz012){:target="_blank"} (Quarterly Journal of Economics, 2019), the paper behind the 16 markets.

{% include ft-charts-script.html %}
