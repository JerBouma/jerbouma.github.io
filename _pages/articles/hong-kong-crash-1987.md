---
title: "Hong Kong's 1987 Crash: The Stock Exchange That Shut for Four Days"
seo_title: "Hong Kong 1987 Crash: Why the Stock Exchange Closed for Four Days"
date: 2037-10-06 15:00:00 +0200
last_modified_at: 2037-10-06
permalink: /articles/hong-kong-crash-1987
excerpt: "After Black Monday in October 1987 Hong Kong closed its stock exchange for four days to save its futures market. When it opened again, the Hang Seng lost a third of its value in a single day."
description: "The 1987 crash in Hong Kong explained: why the stock exchange closed for four days after Black Monday, the futures rescue, the 33% fall on reopening and what followed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Hong Kong's stock market had one of the best years in the world in 1987, much of it on bets made in a futures market only a year old. When Black Monday came, the men who ran the exchange decided to stop the clock."
cover:
  image: /assets/images/articles/hong-kong-crash-1987/cover.jpg
  alt: "Colour photograph of Hong Kong seen from the Peak, with the office towers of Central in the foreground, Victoria Harbour with ships in the middle and Kowloon and its hills behind it."
  credit: "Hongkong 1980, view from the Peak over Central and Kowloon, 30 August 1980, photo by Ion Tichy, CC BY-SA 3.0 (Wikimedia Commons, resized)"
  link: "https://commons.wikimedia.org/wiki/File:Hongkong_1980_(View_from_Peak).jpg"
  position: "50% 60%"
  creator: "Ion Tichy"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

On the morning of Tuesday 20 October 1987, a day after Black Monday, Ronald Li, the chairman of the Stock Exchange of Hong Kong, announced that the exchange would not open. It stayed shut for the rest of the week, and the futures exchange closed with it, while the markets of New York, London and Tokyo kept trading.

Why would an exchange close at the very moment its investors most wanted to sell? The answer lay in the futures market, where many traders had bet on rising prices and could no longer pay their losses. The closure bought time to rescue the company that guaranteed those bets. It did not stop the fall: when trading started again on Monday 26 October, the Hang Seng Index lost a third of its value in one day. I follow the episode in the daily closes of the Hang Seng and the S&P 500 from Yahoo Finance, and end with the five weeks Athens closed its stock exchange in 2015.

## A Boom Built on Bets That Prices Would Rise

By the autumn of 1987 Hong Kong had a lot to be confident about. The agreement of 1984 between Britain and China on the handover of 1997 had settled the colony's future for the time being, and the economy was growing fast as factories moved across the border into China. In April 1986 Hong Kong's four stock exchanges had merged into one, and in May of that year the futures exchange started a contract on the Hang Seng Index.

The new contract quickly became popular. A Hang Seng future is a promise to buy or sell the index at a set price on a later date, and it takes only a small deposit, the margin, to control a large position. Most of the open contracts were bets by traders and brokers that prices would keep rising, and through most of 1987 they were right:

{% capture code_boom %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^HSI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1986-12-01", end_date="1987-12-31", enforce_source="YahooFinance")

hang_seng = toolkit.get_historical_data()["Close"]["^HSI"]

# leave out the holidays, on which the series repeats the previous close
hang_seng = hang_seng[hang_seng.diff() != 0]
hang_seng = hang_seng.loc["1987-01-01":"1987-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="hk7-boom" src="/assets/data/article-charts.json" label="Hang Seng Index, daily closes from 2 January to 31 December 1987" code=code_boom mcp="What were the daily closes of the Hang Seng Index (^HSI) in 1987, what was its highest close before October and how far was it below that level at its lowest close in December 1987?" %}

**From the start of the year to its record on 1 October, the Hang Seng rose by more than half.**

That kind of rise rested on borrowed money, and the futures market made the borrowing easy. Every evening the clearing house moved money from the losing side of each contract to the winning side, and behind it stood the Hong Kong Futures Guarantee Corporation, which promised to pay the winners if a loser could not. Its own capital was small next to the positions it stood behind, but as long as prices rose, nobody needed the promise.

## Four Days Shut, and a Third Gone in One Day

Hong Kong is half a day ahead of New York, so its Black Monday came before Wall Street's. After the American market had fallen sharply on Friday 16 October, the Hang Seng lost about a tenth on Monday 19 October. Then New York fell by a fifth that night, and in Hong Kong the buyers of futures faced margin calls that many of them could not meet. If enough of them defaulted, the guarantee corporation would fail, and with it the promise that every contract on the exchange would be paid.[^cox]

Li and his committee chose to close the stock exchange and the futures exchange while the government, the futures exchange and the largest members of the market put together a rescue. The lifeboat, as it came to be called, lent the guarantee corporation the money to settle the contracts. In the end it drew slightly under HK$2 billion, half from the government and half from the futures market's main participants, and it was paid back with interest by 1995 from a special levy on every trade on both exchanges.[^legco] New York kept trading through the same week:

{% capture code_spx %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^HSI", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1987-09-01", end_date="1987-12-31", enforce_source="YahooFinance")

closes = toolkit.get_historical_data()["Close"]

# leave out the days on which a series repeats the previous close (holidays and the closure)
both = pd.DataFrame({ticker: closes[ticker][closes[ticker].diff() != 0] for ticker in ["^HSI", "^GSPC"]})

# carry each index over the other market's holidays, but keep the Hong Kong closure as a gap
both = both.ffill()
both.loc["1987-10-20":"1987-10-23", "^HSI"] = None

# the close of Friday 16 October 1987 = 100
both = both / both.loc["1987-10-16"] * 100
```
{% endcapture %}
{% include ft-chart.html id="hk7-spx" src="/assets/data/article-charts.json" label="Hang Seng Index and S&P 500, daily closes from September to December 1987, close of 16 October 1987 = 100" code=code_spx mcp="What were the daily closes of the Hang Seng Index (^HSI) and the S&P 500 (^GSPC) from 1 September to 31 December 1987, each as a percentage of its close on 16 October 1987?" %}

**When the exchange opened again on Monday 26 October, the Hang Seng fell by a third, its worst day on record.**

The week of waiting had changed nothing about what shares were worth, and it gave investors a new reason to sell: their money could be locked up whenever the exchange chose. By early December the index stood at half its October record, while the S&P 500 was about a fifth below where it had been before Black Monday.

The closure did save the futures market, and that was its purpose. Whether it was worth the price is another question. My reading is that the fall on the day of reopening was the four days of selling that the rest of the world had done during the week, all in one go, together with a penalty for the closure itself. The data shows the size of the fall, not how it would have gone with the exchange open.

## The Long Road Back and a New Regulator

The crash ended the old way of running Hong Kong's markets. In January 1988 Ronald Li was arrested by the Independent Commission Against Corruption, and he was later convicted of taking shares in companies in return for approving their listings. A committee led by Ian Hay Davison, a British accountant, reviewed the whole securities industry, and its report of May 1988 led to a single independent regulator in place of the exchanges policing themselves.[^sfc] The Securities and Futures Commission started work in May 1989.[^sfcrole]

The index took much longer than New York to come back:

{% capture code_long %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^HSI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1986-12-01", end_date="2025-12-31", enforce_source="YahooFinance")

hang_seng = toolkit.get_historical_data()["Close"]["^HSI"]
hang_seng = hang_seng[hang_seng.diff() != 0]

# the last close of each month
hang_seng.index = hang_seng.index.to_timestamp()
monthly = hang_seng.resample("ME").last()
```
{% endcapture %}
{% include ft-chart.html id="hk7-long" src="/assets/data/article-charts.json" label="Hang Seng Index, month-end closes from January 1987 to December 1992 and to December 2025" code=code_long mcp="What were the month-end closes of the Hang Seng Index (^HSI) from January 1987 to December 1992, on which day did it first close above its record of 1 October 1987, and what was its close on 31 December 2025?" %}

**The Hang Seng did not close above its 1987 record again until July 1991, almost four years later.**

The S&P 500 was back at its own record two years sooner, in the summer of 1989. Hong Kong had more to recover from. Its fall had been far deeper, and in June 1989 the killings around Tiananmen Square in Beijing set off another large fall, as people in Hong Kong wondered what the handover would bring.

On 31 December 2025 the Hang Seng closed at about 25,600, roughly six and a half times its record of October 1987. That is without dividends, which in Hong Kong have been a large part of what shareholders earned.

## Then and Now: Athens Closed for Five Weeks in 2015

Closing an exchange has been tried since, and the clearest case is Greece. At the end of June 2015 the Greek government called a referendum on the terms of its bailout, the European Central Bank stopped increasing its emergency lending to Greek banks, and the government shut the banks and imposed capital controls. The Athens stock exchange closed with them. It opened again on Monday 3 August, after five weeks, with Greek investors still barred from using money in their bank accounts to buy shares. Bank shares fell by 30% that day, the most the exchange allowed.[^euronews] The two closures side by side:

{% capture code_close %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^HSI", "GD.AT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1987-10-01", end_date="2015-12-31", enforce_source="YahooFinance")

closes = toolkit.get_historical_data()["Close"]

def path(close, start):
    # trading days from the last close before the closure, that close = 100
    close = close.loc[start:].dropna()
    close = close[close.diff() != 0].iloc[:61]
    return (close / close.iloc[0] * 100).reset_index(drop=True)

paths = pd.DataFrame({
    "Hong Kong 1987": path(closes["^HSI"], "1987-10-19"),
    "Athens 2015": path(closes["GD.AT"], "2015-06-26"),
})
```
{% endcapture %}
{% include ft-chart.html id="hk7-close" src="/assets/data/article-charts.json" label="Hang Seng Index from 19 October 1987 and Athens General Index from 26 June 2015, by trading days, the last close before the closure = 100" code=code_close mcp="What were the daily closes of the Hang Seng Index (^HSI) for the 60 trading days after 19 October 1987, and of the Athens General Index (GD.AT) for the 60 trading days after 26 June 2015, each as a percentage of its close on that first day?" %}

**On the first day after the closure Athens fell by a sixth and Hong Kong by a third.**

In both cases the closure postponed the fall without making it smaller, and in both the index went on to sink further in the weeks after. Athens fell less on the day partly because its bad news had been known for weeks and much of the selling had happened before it closed, while Hong Kong shut in the middle of a crash that was still spreading.

For a professional, the warning in both episodes is that an exchange can close, and that the last price before it does says little about the first price after. In Hong Kong the signs were in the futures market: open positions far larger than the capital of the guarantee fund behind them. In Greece they were in the banks: deposits leaving and a central bank that could stop lending. When those numbers are stretched, the chance that the door is closed for a while belongs in the risk of holding the market.

[^cox]: [Robert T. Cox, "Central Counterparties in Crisis: The Hong Kong Futures Exchange in the Crash of 1987", Journal of Financial Market Infrastructures, 4(2), 2015](https://www.risk.net/journal-of-financial-market-infrastructures/2437961/central-counterparties-in-crisis-the-hong-kong-futures-exchange-in-the-crash-of-1987){:target="_blank"}
[^legco]: [Legislative Council Panel on Financial Affairs, "Current status of the Life Boat Loan set up after the 1987 stock market crash", 17 November 1997](https://www.legco.gov.hk/yr97-98/english/panels/fa/papers/fa1711-5.htm){:target="_blank"}
[^sfc]: [Securities and Futures Commission, Report of the Securities Review Committee, "The Operation and Regulation of the Hong Kong Securities Industry", May 1988](https://www.sfc.hk/en/Published-resources/Reports/one-off-reports){:target="_blank"}
[^sfcrole]: [Securities and Futures Commission, "Our role"](https://www.sfc.hk/en/About-the-SFC/Our-role){:target="_blank"}
[^euronews]: [Euronews, "Newly opened Athens stock market plunges after five-week shutdown", 3 August 2015](https://www.euronews.com/2015/08/03/newly-opened-athens-stock-market-plunges-after-five-week-shutdown){:target="_blank"}

### Data and method

**Source:** the daily closes of the Hang Seng Index from December 1986 to December 2025, of the S&P 500 for September to December 1987 and of the Athens General Index for June to December 2015 are from Yahoo Finance. The size of the lifeboat loan and its repayment come from the Legislative Council paper of November 1997.

**How the series is built:** all three are price indices without dividends, each in its own currency. The Hong Kong dollar was pegged to the US dollar from October 1983, so the currency hardly changes the comparison with New York.

**What I did to it:** I left out the days on which a series repeats the previous close, which are holidays and the days the exchanges were closed, so that the charts count trading days. The month-end chart takes the last close of each month. The comparison with New York sets both indices to 100 at their close of Friday 16 October 1987, and the Then and Now chart sets each index to 100 at its last close before the closure: 19 October 1987 in Hong Kong and 26 June 2015 in Athens.

**Limits:** the charts show what prices did after each closure, not what they would have done with the exchange open. Yahoo Finance's Hang Seng series starts at the end of 1986, so the run-up before 1987 is not in the charts. The futures positions and margin calls of October 1987 are not in the data, so the account of them comes from Cox (2015).

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices directly. The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert T. Cox, "[Central Counterparties in Crisis: The Hong Kong Futures Exchange in the Crash of 1987](https://www.risk.net/journal-of-financial-market-infrastructures/2437961/central-counterparties-in-crisis-the-hong-kong-futures-exchange-in-the-crash-of-1987){:target="_blank"}" (Journal of Financial Market Infrastructures, 2015), on the guarantee fund and the lifeboat. Richard Roll, "[The International Crash of October 1987](https://rpc.cfainstitute.org/research/financial-analysts-journal/1988/the-international-crash-of-october-1987){:target="_blank"}" (Financial Analysts Journal, 1988), on how the crash moved across 23 markets. For the American side of the same weeks, see [Black Monday 1987](/articles/black-monday-1987).

{% include ft-charts-script.html %}
