---
title: "China's 2007 Stock Bubble: Six Times Higher, Then Down 72%"
seo_title: "China's 2007 Stock Market Bubble: How Shanghai Rose and Fell"
date: 2038-04-06 15:00:00 +0200
last_modified_at: 2038-04-06
permalink: /articles/china-stock-bubble-2007
excerpt: "From the summer of 2005 to October 2007 the Shanghai Composite rose six times, and in the year after it lost 72%. Two thirds of the fall came before Lehman Brothers failed."
description: "China's 2007 stock bubble explained: how the Shanghai Composite rose sixfold from 2005 to 2007, why rate rises could not stop it, and why it fell 72% in a year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Tens of millions of Chinese savers opened their first share account in 2006 and 2007, most of them with their own money. The government tried to cool the market for a year, and then spent another year trying to hold it up."
cover:
  image: /assets/images/articles/china-stock-bubble-2007/cover.jpg
  alt: "The grey Shanghai Stock Exchange building in Pudong, a tall block covered in a white diagonal lattice with a large square opening through its middle, next to glass office towers under a pale sky."
  credit: "Shanghai Stock Exchange Building at Pudong, photo by 螺钉, CC BY-SA 3.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Shanghai_Stock_Exchange_Building_at_Pudong.JPG"
  position: "50% 55%"
  creator: "螺钉"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

In May 2007 Ding Xiurui, a 45-year-old office worker, stood in line at a broker in Beijing to open her first share account, and her sister opened one too. Asked which shares she would buy, she said: "I don't know. I'm still learning." The branch opened 40 to 50 accounts a day, against four or five half a year earlier.[^fever] On 16 October 2007 the Shanghai Composite Index closed at 6,092, six times its low of two summers before.

How did a market that had gone nowhere for years rise six times, and why did it lose almost three quarters of that in the year after? A reform of the share market, an economy growing faster than at any time since the early 1990s and savers whose bank deposits paid less than prices rose all pushed in the same direction, and half a dozen attempts by the government to cool it did not work. Most of the fall then came before Lehman Brothers failed in September 2008, which makes it a Chinese crash more than a piece of the global one. I follow it in the daily closes of the Shanghai Composite from 2005 to 2009, the rates of the People's Bank of China and Chinese inflation, and set the fall next to the crash of 2015.

## Shares Rose Six Times in a Little Over Two Years

Until 2005 about two thirds of the shares of China's listed companies could not be traded at all. They belonged to the state and to other companies, and investors feared that one day the government would sell them and swamp the market. In April 2005 the regulator started a reform to make those shares tradable over time, with a waiting period of up to three years, and with compensation for the owners of the shares that already traded.[^rieti] In July the central bank let the yuan rise against the dollar for the first time in a decade, and money flowed in from abroad in the hope of more. Shanghai shares had been falling since 2001, and from that summer the climb started:

{% capture code_index %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["000001.SS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-01-01", end_date="2025-12-31", enforce_source="YahooFinance")

closes = toolkit.get_historical_data()["Close"][["000001.SS"]]
closes.index = closes.index.to_timestamp()

# the series repeats the previous close on holidays: keep trading days only
closes = closes[closes["000001.SS"].diff() != 0]

daily = closes.loc["2005-01-01":"2009-12-31"]
month_end = closes.loc["2005-01-01":"2025-12-31"].resample("ME").last()
```
{% endcapture %}
{% include ft-chart.html id="cn7-index" src="/assets/data/article-charts.json" label="Shanghai Composite Index, daily closes from 2005 to 2009 and month-end closes from 2005 to 2025" code=code_index mcp="What were the daily closing values of the Shanghai Composite Index (000001.SS, Yahoo Finance) from January 2005 to December 2009, on which days were its lowest close of 2005 and its highest close of 2007, and what was its closing value at the end of December 2025?" %}

**From its low of July 2005 to 16 October 2007 the Shanghai Composite rose six times.**

The index more than doubled in 2006 alone, and by the spring of 2007 the number of share accounts had passed 95 million, a sixth of them opened in the four months before.[^fever] One person could hold several accounts, for different kinds of shares and for funds, so there were fewer investors than accounts, but the rush was real. Most of the new buyers were individuals with little experience of shares, and many of them put in savings they had kept in the bank until then.

By the end of 2025 the index had not closed above its peak of 2007 again. It came closest in June 2015, about 15% short of it, and at the end of December 2025 it closed at about 3,970, a third below the level of October 2007.

## Six Rate Rises Did Not Cool It

The economy gave the rally its story. Chinese output grew by about 14% in 2007 after inflation, the fastest pace since 1992, and company profits grew with it. Much of the money that bought shares came out of the bank, where it earned less than prices rose. Chinese families saved up to 40% of their income, and in the spring of 2007 a bank account paid about 3% a year, below the rate of inflation.[^fever] The People's Bank of China raised its rates six times in 2007, and inflation kept rising past them:

{% capture code_rates %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2003-01-01", end_date="2025-12-31")

rate = economics.get_central_bank_policy_rate(countries=["China"], period="daily")
inflation = economics.get_inflation_rate(countries=["China"], period="monthly")
growth = economics.get_gross_domestic_product(inflation_adjusted=True, countries=["China"], growth=True)

# the lending rate at the end of each month next to inflation, 2005 to 2009
rate.index = pd.PeriodIndex(rate.index).to_timestamp()
rate = rate["China"].ffill().resample("ME").last()
inflation.index = pd.PeriodIndex(inflation.index, freq="M").to_timestamp("M")
money = pd.DataFrame({"Lending rate": rate, "Inflation": inflation["China"]}).loc["2005-01":"2009-12"]
```
{% endcapture %}
{% include ft-chart.html id="cn7-rates" src="/assets/data/article-charts.json" label="China's benchmark one-year lending rate and inflation, monthly from 2005 to 2009" code=code_rates mcp="What was the central bank policy rate of China at the end of each month and the yearly inflation rate of China in each month from January 2005 to December 2009, and what was China's inflation-adjusted GDP growth in 2007?" %}

**By the last rate rise of 2007, in December, the one-year deposit rate was 4.14% and inflation close to 7%, the highest since 1996.**[^rates]

Money in the bank lost value every month, so for a saver the choice was between a certain loss and a market that kept going up. The government tried other brakes too. On 27 February 2007 the Shanghai index fell almost 9% in a day, and the fall spread around the world: that evening the Dow Jones Industrial Average lost 416 points, its worst day since the attacks of September 2001.[^sneeze] Three months later, in the middle of the night, the ministry of finance tripled the stamp duty on share trades, from 0.1% to 0.3%, to cool a market that had risen more than 60% that year.[^stamp] Shares fell by about 15% in a week, and by late July they were at new highs.

## Most of the Fall Came Before Lehman

Three weeks after the peak, on 5 November 2007, the oil company PetroChina listed its shares in Shanghai, and on its first day their price nearly tripled. At that price all of its shares together were worth about a trillion dollars, more than twice as much as Exxon Mobil, though only a small part of them traded in Shanghai.[^petro] The index had already turned by then. At the peak, shares in Shanghai cost on average about 70 times their companies' yearly profits, about as much as in Tokyo at the top of Japan's bubble of the 1980s.[^rieti]

In 2008 the supply came. The waiting periods of the 2005 reform ran out one by one in 2008, and each month more of the shares held by the state and by companies could be sold, which was exactly what investors had feared before the reform.[^rieti] Inflation kept rising into the new year, so the central bank kept its rates high. The market fell for a year, and it fell long before the trouble in America reached China:

{% capture code_fall %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["000001.SS", "^HSI", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-10-01", end_date="2008-12-31", enforce_source="YahooFinance")

closes = toolkit.get_historical_data()["Close"][["000001.SS", "^HSI", "^GSPC"]]
closes.index = closes.index.to_timestamp()

# carry a closed market's last close forward, then drop days on which all three repeat it
closes = closes.loc["2007-10-16":].ffill()
closes = closes[(closes.diff() != 0).any(axis=1)]

# each index with its close on 16 October 2007 = 100
rebased = closes / closes.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="cn7-fall" src="/assets/data/article-charts.json" label="Shanghai Composite, Hang Seng and S&P 500, daily closes from 16 October 2007 to 31 December 2008, 16 October 2007 = 100" code=code_fall mcp="What were the daily closes of the Shanghai Composite (000001.SS), the Hang Seng (^HSI) and the S&P 500 (^GSPC) from Yahoo Finance from 16 October 2007 to 31 December 2008, each as a percentage of its close on 16 October 2007?" %}

**On the last trading day before Lehman Brothers failed, the Shanghai Composite had already lost two thirds of its value, against a fifth for the S&P 500.**

In April 2008 the government cut the stamp duty back to 0.1%, and in the week after Lehman it went further: buyers no longer paid the duty at all, and the state investment company Central Huijin bought shares of the three largest banks.[^dawn] The index rose 9.5% the next day. But that rescue came when most of the damage was done, and the index reached its lowest close in November 2008, 72% below the peak. The stimulus package that followed that month, and the flood of bank loans that came with it, lifted Chinese shares by about four fifths in 2009.

## Then and Now: The 2015 Crash Was Faster but Shallower

Eight years later the Shanghai market had a second bubble, told in [China's 2015 stock market crash](/articles/china-stock-market-bubble-2015). This time the rally came with rate cuts instead of rate rises, and it was built on borrowed money. In 2007 some savers had mortgaged their homes to buy shares,[^fever] but brokers were only allowed to lend to their clients from March 2010,[^margin] and by 2015 they and a grey market of lenders outside the rules had lent trillions of yuan. The index rose about two and a half times from its low of 2014, much less than the six times of 2005 to 2007. Counted from each peak, the two falls took different paths:

{% capture code_paths %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["000001.SS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-01-01", end_date="2025-12-31", enforce_source="YahooFinance")

closes = toolkit.get_historical_data()["Close"]["000001.SS"]
closes.index = closes.index.to_timestamp()

# the series repeats the previous close on holidays: keep trading days only
closes = closes[closes.diff() != 0]

# 500 trading days from the peaks of 16 October 2007 and 12 June 2015, peak = 100
then = closes.loc["2007-10-16":].iloc[:501]
later = closes.loc["2015-06-12":].iloc[:501]
paths = pd.DataFrame(
    {"2007": (then / then.iloc[0] * 100).values, "2015": (later / later.iloc[0] * 100).values},
    index=range(len(then)),
)
```
{% endcapture %}
{% include ft-chart.html id="cn7-then" src="/assets/data/article-charts.json" label="Shanghai Composite by trading days from the peaks of 16 October 2007 and 12 June 2015, peak = 100" code=code_paths mcp="What were the daily closes of the Shanghai Composite (000001.SS, Yahoo Finance) for the 500 trading days after 16 October 2007 and after 12 June 2015, each as a percentage of the close on the day of the peak?" %}

**Three months after the peak the 2015 market had lost more than a third and the 2007 one a tenth, but in 2007 the fall went on until shares had lost almost three quarters.**

In 2015 the index lost about half within these 500 trading days. In my reading the difference lies in whose money was in the market. A saver who had bought with their own money in 2007 could sit through a fall and sell slowly, as hopes faded and more state-held shares came up for sale, so the fall took a year and went deep. In 2015 a borrower holding several times their own money in shares had no such choice, and the lender sold their shares within weeks. The data shows the timing of the falls, not who sold. What both episodes share is a market of individual savers, and a government that tried to steer the price and could not. For a market like that, the figures I would watch are the number of new share accounts each month, the price of shares against company profits, and how much of the buying is done with borrowed money.

[^fever]: [Associated Press via Deseret News, "Stock market fever grips China", 16 May 2007](https://www.deseret.com/2007/5/16/20018853/stock-market-fever-grips-china/){:target="_blank"}
[^rieti]: [Research Institute of Economy, Trade and Industry (RIETI), "Stock Market at a Turning Point with Monetary Policy Easing and Measures in Place to Shore up Share Prices", September 2008](https://www.rieti.go.jp/en/china/08092401.html){:target="_blank"}
[^rates]: [MercoPress, "China raises interest rates and subsidizes pork farmers", 20 December 2007](https://en.mercopress.com/2007/12/20/china-raises-interest-rates-and-subsidizes-pork-farmers){:target="_blank"}
[^sneeze]: [Al Jazeera, "China stocks regain some ground", 28 February 2007](https://www.aljazeera.com/news/2007/2/28/china-stocks-regain-some-ground){:target="_blank"}
[^stamp]: [RTÉ News, "China duty hike sends shares tumbling", 30 May 2007](https://www.rte.ie/news/business/2007/0530/89520-china-business/){:target="_blank"}
[^petro]: [MercoPress, "Booming Shanghai makes PetroChina world's biggest firm", 6 November 2007](https://en.mercopress.com/2007/11/06/booming-shanghai-makes-petrochina-world-s-biggest-firm){:target="_blank"}
[^dawn]: [Dawn, "China scraps stamp duty, buys bank shares", 19 September 2008](https://www.dawn.com/news/321777/china-scraps-stamp-duty-buys-bank-shares){:target="_blank"}
[^margin]: [Mondo Visione, "Shanghai And Shenzhen Stock Exchanges: Pilot Margin Trading And Securities Lending Officially Kick Off", 31 March 2010](https://mondovisione.com/media-and-resources/news/shanghai-and-shenzhen-stock-exchanges-pilot-margin-trading-and-securities-lendin-2011124/){:target="_blank"}

### Data and method

**Source:** daily closes of the Shanghai Composite Index, the Hang Seng Index and the S&P 500 from Yahoo Finance, 2004 to 2025; the benchmark lending rate of the People's Bank of China and Chinese consumer prices from the Bank for International Settlements, 2005 to 2009; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for China's real GDP growth. The account numbers, the deposit rate, the price to earnings ratio at the peak and the details of the stamp duty, the share reform and the rescue come from the sources listed above.

**How the series is built:** all three indices are prices in their own currency without dividends. The Shanghai Composite covers all shares listed in Shanghai, weighted by the value of their shares, which gives the large state-owned companies the most weight. The BIS policy rate for China is the benchmark one-year lending rate, and inflation is the change in consumer prices against the same month a year earlier.

**What I did to it:** I left out the days on which the index series repeats the previous close, which are Chinese holidays, so that the charts count trading days. The long tab of the first chart takes the last close of each month. The crash chart sets the three indices to 100 at the Shanghai peak of 16 October 2007 and carries a closed market's last close forward on days when another one traded. In Then and Now both falls start at 100 on the day of the peak, 16 October 2007 and 12 June 2015, and run for 500 trading days.

**Limits:** the data holds no figures on who bought and sold, or with whose money, so the role of savers in 2007 and of borrowers in 2015 rests on the sources and on my reading of the timing. The lending rate is not the rate savers earned; the deposit rate was lower, and it comes from the sources, not from the chart. Index levels say nothing about the profits of the companies behind them.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Wei Xiong and Jialin Yu, "[The Chinese Warrants Bubble](https://www.aeaweb.org/articles?id=10.1257/aer.101.6.2723){:target="_blank"}" (American Economic Review, 2011), on the warrants that traded far above any value they could have in the same years. RIETI, "[Stock Market at a Turning Point](https://www.rieti.go.jp/en/china/08092401.html){:target="_blank"}" (September 2008), written in the middle of the fall.

{% include ft-charts-script.html %}
