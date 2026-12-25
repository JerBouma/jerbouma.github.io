---
title: "Volmageddon: The Day the Bet on Calm Markets Failed"
seo_title: "Volmageddon, February 2018: How the VIX Spike Happened"
date: 2035-07-17 15:00:00 +0200
last_modified_at: 2035-07-17
permalink: /articles/volmageddon-2018
excerpt: "On 5 February 2018 the VIX more than doubled in a day, its largest rise since 1990. A fund that had almost tripled in 2017 by betting on calm lost 88% in two trading days."
description: "Volmageddon, 5 February 2018: the VIX rose 116% in a day and funds that bet on calm markets lost 80% to 90%. What happened, why, and how August 2024 compared."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "Through 2017 American shares hardly moved, and selling insurance against a fall paid off month after month. Then one Monday afternoon the insurance was needed, and the funds that had sold it had to buy it back all at once."
cover:
  image: /assets/images/articles/volmageddon-2018/cover.jpg
  alt: "A painting of a Dutch warship on a flat, glassy sea firing a cannon, a large cloud of white smoke drifting across the calm water, with rowing boats and a second ship in the distance."
  credit: "The Cannon Shot, Willem van de Velde the Younger, about 1680, public domain (Rijksmuseum via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Het_kanonschot_Rijksmuseum_SK-C-244.jpeg"
  position: "50% 55%"
  creator: "Willem van de Velde the Younger"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Monday 5 February 2018 was Jerome Powell's first day as chair of the Federal Reserve. By the close of trading the S&P 500 had lost 4.1%, its worst day in more than six years, and the VIX, the index that measures how much movement the options market expects, had more than doubled. By the next morning XIV, a note that let investors bet on calm markets, had lost most of its value, and Credit Suisse, which had issued it, announced that it would close it down.[^cs]

How could a market that had been so calm turn on a single afternoon? Funds that sold volatility had to buy it back as soon as it rose, and on 5 February their buying pushed it up further, until the bet itself was gone. Traders called the day 'Volmageddon'. I follow it with the Cboe's daily volatility indices from 1990 to 2025, and daily prices of the S&P 500 and of the funds that sold volatility in 2017, 2018 and 2024.

## 2017 Was the Calmest Year Since 1990

The VIX is calculated from the prices of options on the S&P 500. It says how much the index is expected to move over the next 30 days, as a yearly percentage: a VIX of 11 means options were priced for daily moves of about 0.7%. When investors pay up for protection against a fall, the VIX rises. When nobody is worried, it sinks. Through 2017 hardly anybody was:

{% capture code_calm %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")

implied_volatility = economics.get_implied_volatility(markets="US Equity", period="daily")

vix = implied_volatility["US Equity"]["1M"] * 100
vix.index = vix.index.astype(str)

daily = vix.loc["2016-01-04":"2018-03-29"]
monthly = vix.groupby(vix.index.str[:7]).mean()

average_2017 = vix.loc["2017-01-01":"2017-12-31"].mean()
closes_below_10_in_2017 = (vix.loc["2017-01-01":"2017-12-31"] < 10).sum()
closes_below_10_before_2017 = (vix.loc[:"2016-12-31"] < 10).sum()
average_1990_to_2025 = vix.mean()
december_2025 = monthly.loc["2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="vlm-calm" src="/assets/data/article-charts.json" label="The VIX, daily closes from January 2016 to March 2018 and monthly averages from 1990 to 2025" code=code_calm mcp="Using the Cboe volatility indices for US Equity, what was the daily 1-month implied volatility (the VIX) from January 2016 to March 2018, its average in each month from 1990 to 2025, and its average in 2017?" %}

**In 2017 the VIX averaged about 11, the lowest yearly average since the index begins in 1990.**

It closed below 10 on more than 50 days that year, against fewer than ten days in all the 27 years before. Shares rose almost every month, the economy grew, and the Federal Reserve raised its rate slowly and with plenty of warning. In such a market, protection against a fall looks like money thrown away, and anyone willing to sell that protection got paid for it, week after week.

In none of the years from 2018 to 2025 did it average less than 15. In December 2025 it averaged about 15.5, a little below its average of about 19 from 1990 to 2025.

## Selling Volatility Nearly Tripled a Fund's Price

Investors who wanted to bet on calm did not need options. Several exchange-traded products did it for them by selling VIX futures, contracts on where the VIX would stand a month or two ahead. Most of the time those futures cost more than the VIX itself, because investors pay extra to be protected for longer. A seller who holds on watches the futures price drift down towards the VIX as the contract runs out, and earns the gap. That is the variance risk premium, which [paid off in most months from 1990 to 2025 and lost heavily in a crash](/articles/variance-risk-premium). In 2017 the gap was there almost every day, and the funds that collected it rose far faster than shares:

{% capture code_bet %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SVXY", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-12-30", end_date="2018-02-27", benchmark_ticker=None)

prices = toolkit.get_historical_data()["Close"]

rebased = prices / prices.iloc[0] * 100
return_in_2017 = prices.loc["2017-12-29"] / prices.iloc[0] - 1

economics = Economics(start_date="2017-01-01", end_date="2018-03-29")

implied_volatility = economics.get_implied_volatility(markets="US Equity", period="daily")

curve = implied_volatility["US Equity"][["1M", "3M"]] * 100
curve.index = curve.index.astype(str)
curve = curve.loc["2017-01-03":"2018-03-29"]

in_2017 = curve.loc[:"2017-12-29"]
share_of_2017_with_vix_below_three_month = (in_2017["1M"] < in_2017["3M"]).mean()
```
{% endcapture %}
{% include ft-chart.html id="vlm-bet" src="/assets/data/article-charts.json" label="ProShares Short VIX Short-Term Futures ETF (SVXY) and the S&P 500, 30 December 2016 = 100, and the VIX against the three-month VIX, daily, 2017 to 2018" code=code_bet mcp="What were the daily closes of SVXY and the S&P 500 (^GSPC) from 30 December 2016 to 27 February 2018, and how much did each rise in 2017? Also, using the Cboe volatility indices for US Equity, what were the daily 1-month and 3-month implied volatility in 2017 and early 2018?" %}

**In 2017 ProShares' short VIX fund rose 182%, almost ten times as much as the S&P 500.**

The fund, SVXY, aimed to give the opposite of the daily move in an index of short-term VIX futures. XIV, an exchange-traded note of Credit Suisse, did the same. At the end of 2017 such inverse and leveraged volatility products held about $4 billion between them.[^bis] The bet has a known weakness, which is its daily reset. A fund that is short the futures index has to buy futures back when the index rises during the day, to keep its exposure in line with its smaller value. Funds that bet on a rise in volatility, often with double leverage, have to buy too. On a calm day those trades are small, but on a day when the VIX doubles they become large enough to move the futures themselves.

## On 5 February the VIX More Than Doubled

The trouble started on the Friday before. The jobs report showed wages 2.9% higher than a year earlier, and bond yields rose on the thought that inflation and interest rates would follow.[^bis] The S&P 500 fell 2.1% that day, its first large fall in months. On Monday it fell again, slowly in the morning and then fast in the afternoon:

{% capture code_day %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-02", end_date="2018-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"]

record = sp500.loc["2018-01-02":"2018-01-31"].max()
fall_to_low = sp500.loc["2018-02-01":"2018-02-28"].min() / record - 1
fall_on_5_february = sp500.loc["2018-02-05"] / sp500.loc["2018-02-02"] - 1
back_above_record = sp500.loc["2018-02-01":][sp500.loc["2018-02-01":] > record].index[0]

economics = Economics(start_date="1990-01-01", end_date="2018-03-29")

implied_volatility = economics.get_implied_volatility(markets="US Equity", period="daily")

vix = implied_volatility["US Equity"]["1M"] * 100
vix.index = vix.index.astype(str)

rise_on_5_february = vix.loc["2018-02-05"] / vix.loc["2018-02-02"] - 1
largest_daily_rises = vix.pct_change().nlargest(3)
```
{% endcapture %}
{% include ft-chart.html id="vlm-day" src="/assets/data/article-charts.json" label="The S&P 500 and the VIX, daily closes from 2 January to 29 March 2018" code=code_day mcp="What were the daily closes of the S&P 500 (^GSPC) from 2 January to 29 March 2018, and how far did it fall from its record of 26 January to its low in February? Also, using the Cboe volatility indices for US Equity, what was the daily 1-month implied volatility (the VIX) in the same period, and on which days since 1990 did it rise most in one day?" %}

**The VIX closed at 37 on 5 February, up from 17 on the Friday, a rise of 116% and the largest one-day rise in its closes since 1990.**

The Bank for International Settlements later found that the volatility products were a large part of why the VIX rose so far that afternoon.[^bis] As it rose, the funds that bet on calm and the funds that bet on a rise in volatility both had to buy VIX futures. They did it at the same moment, in the quarter of an hour after the stock market closed at four o'clock and before they published their daily values at a quarter past. Other traders, who knew this buying was coming, had started to bid up the futures from about half past three. At 4:08 more than 100,000 VIX futures changed hands within one minute.[^bis] Each rise in the futures made the next round of buying larger.

SVXY lost 88% from its close on the Friday to its close on the Tuesday. XIV's value had fallen by more than 80% during the Monday, which under its terms allowed Credit Suisse to end the note.[^cs] It did, and the last trading day was 20 February. Three weeks later ProShares cut SVXY's target to half the opposite of the futures index.[^proshares]

The shares themselves recovered within months. The S&P 500 fell about 10% from its record of late January to its low in early February, just enough to count as a correction, and was back above the record by late August 2018. The investors in the short volatility funds did not get that recovery: SVXY was worth about a quarter of what it had been at the start of 2017.

## Then and Now: August 2024 Hurt Far Less

On Monday 5 August 2024 the VIX jumped again. A weak American jobs report on the Friday and a rate rise by the Bank of Japan a few days earlier had set off a rush out of trades financed with cheap yen, the same kind of trade that had [halved the Australian dollar against the yen in 2008](/articles/yen-carry-trade-unwind-2008). The BIS again found that the unwinding of leveraged positions made the first move larger.[^bisaug] The VIX closed at almost 39, up from 23, a rise of 65%. Set against the Friday before each jump, the funds that bet on calm went through this:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit


def after_jump(tickers: list, start: str, end: str, last_close: str) -> pd.DataFrame:
    """Closes by trading days from the last close before the VIX jumped = 100."""
    toolkit = Toolkit(tickers, api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker=None)
    prices = toolkit.get_historical_data()["Close"]
    if isinstance(prices, pd.Series):
        prices = prices.to_frame(tickers[0])
    prices.index = prices.index.astype(str)
    path = prices.loc[last_close:].iloc[:21]
    return (path / path.iloc[0] * 100).reset_index(drop=True)


february_2018 = after_jump(["SVXY"], "2018-01-22", "2018-03-29", "2018-02-02")
august_2024 = after_jump(["SVXY", "SVIX"], "2024-07-22", "2024-09-30", "2024-08-02")

funds = pd.DataFrame({
    "SVXY 2018": february_2018["SVXY"],
    "SVXY 2024": august_2024["SVXY"],
    "SVIX 2024": august_2024["SVIX"],
})

first_day = funds.iloc[1] - 100
after_20_days = funds.iloc[20] - 100
```
{% endcapture %}
{% include ft-chart.html id="vlm-then-now" src="/assets/data/article-charts.json" label="SVXY in February 2018, and SVXY and SVIX in August 2024, by trading days from the last close before the VIX jumped = 100, and the VIX over the same days" code=code_then_now mcp="What were the daily closes of SVXY from 2 February to 5 March 2018, and of SVXY and SVIX from 2 August to 30 August 2024, each set to 100 on the first of those dates, and how much did each fall on the next trading day?" %}

**On 5 August 2024 SVXY lost about a fifth of its value, against 88% in two days in 2018, and within a week and a half it was back above its level of the Friday.**

The difference is mostly in how the fund was built. At half its old exposure, SVXY had to buy back only half as many futures for each rise in the VIX. A newer fund, SVIX, still aimed for the full opposite of the futures index, and it lost almost 40% on the day, twice as much as SVXY, but nothing like the 2018 loss. My reading is that the loop of buying was much weaker in 2024: the VIX rose by about half as much, and with SVXY at half its exposure there were fewer futures to buy back at four o'clock. The data shows the size of the moves, not how much each fund bought.

On both days a bet that had earned small amounts for a long time gave back a large part of them in one afternoon. The series to watch is the gap between the VIX and the three-month VIX: while longer protection costs more than short protection, the sellers earn their gap, and on the days the VIX rises above the three-month index, as on 2 and 5 February 2018, they have to pay. Next to that, the size of the funds that have to rebalance every day matters, because their buying is what turned a bad day in shares into the end of XIV.

[^cs]: [Credit Suisse AG, "Credit Suisse AG Announces the Event Acceleration of its XIV ETNs", 6 February 2018 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1053092/000095010318001572/dp86358_ex9901.htm){:target="_blank"}
[^bis]: [Bank for International Settlements, "Volatility is back", BIS Quarterly Review, March 2018, with Box A on the role of exchange-traded volatility products on 5 February](https://www.bis.org/publications/volatility-back){:target="_blank"}
[^proshares]: [ProShare Capital Management, "ProShare Capital Management LLC Plans to Reduce Target Exposure On Two ETFs", 26 February 2018 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1415311/000119312518059052/d503117dex991.htm){:target="_blank"}
[^bisaug]: [Bank for International Settlements, "The market turbulence and carry trade unwind of August 2024", BIS Bulletin No 90, 27 August 2024](https://www.bis.org/publ/bisbull90.htm){:target="_blank"}

### Data and method

**Source:** the VIX and the three-month VIX come from the Cboe's volatility indices, daily from January 1990 to December 2025. Daily closes of the S&P 500, the ProShares Short VIX Short-Term Futures ETF (SVXY) and the Volatility Shares -1x Short VIX Futures ETF (SVIX) come from FinancialModelingPrep, for 2016 to 2018 and July to September 2024.

**How the series is built:** the VIX is the Cboe's estimate of the S&P 500's expected volatility over 30 days, calculated from the prices of a range of S&P 500 options; the three-month VIX does the same for 93 days. Both are quoted in percent a year. The fund prices are closing prices on the stock exchange, adjusted for splits, which is why SVXY's fall of 5 February 2018 shows mostly on 6 February: the VIX futures it held kept trading for a quarter of an hour after the stock market closed.

**What I did to it:** the Toolkit gives the volatility indices as fractions, which I multiplied by 100 to show them in the usual points. The monthly VIX is the average of the daily closes in each month. SVXY and the S&P 500 are set to 100 on 30 December 2016 and the funds in the comparison to 100 on 2 February 2018 and 2 August 2024, counted in trading days. The fund prices are without dividends, which these funds don't pay, and the S&P 500 is the price index.

**Limits:** there are no prices of XIV in the data, because the note was delisted in February 2018, so its fall comes from the BIS and Credit Suisse and not from my own calculation. SVXY is the closest fund that survived. The three-month VIX is priced from options, not from VIX futures, so it shows the shape of the futures curve only roughly. How much of the rise of the VIX on 5 February came from the funds' buying is the BIS's estimate; the data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Cboe volatility indices and the daily prices directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Patrick Augustin, Ing-Haw Cheng and Ludwig Van den Bergen, "[Volmageddon and the Failure of Short Volatility Products](https://doi.org/10.1080/0015198X.2021.1913040){:target="_blank"}" (Financial Analysts Journal, 2021), on how the products were built and why they failed that day. The Cboe's [Volatility Index methodology](https://cdn.cboe.com/resources/indices/governance/Volatility_Index_Methodology_Cboe_Volatility_Index.pdf){:target="_blank"} explains how the VIX is calculated from option prices.

{% include ft-charts-script.html %}
