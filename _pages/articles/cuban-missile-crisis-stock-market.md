---
title: "The Cuban Missile Crisis: Shares Fell Less Than in May"
seo_title: "Cuban Missile Crisis Stock Market: What 1962 Did to Shares"
date: 2034-11-21 15:00:00 +0100
last_modified_at: 2034-11-21
permalink: /articles/cuban-missile-crisis-stock-market
excerpt: "During the thirteen days of October 1962 the S&P 500 fell by about 7% at most, a quarter of what it had lost in the crash of that spring, and a year later it stood almost a third higher."
description: "The Cuban missile crisis and the stock market: the S&P 500 fell about 7% in October 1962, far less than the 28% of the spring crash, and rose 30% in a year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For thirteen days in October 1962 the United States and the Soviet Union stood closer to nuclear war than at any other time. Investors in New York had to decide what that was worth, only months after a crash of their own making."
cover:
  image: /assets/images/articles/cuban-missile-crisis-stock-market/cover.jpg
  alt: "Black and white photograph of President Kennedy and his advisers seated around a long table covered with papers in the White House Cabinet Room, with tall arched windows and an American flag behind them."
  credit: "Meeting of the Executive Committee in the Cabinet Room, 29 October 1962, Cecil Stoughton, White House, public domain (John F. Kennedy Presidential Library via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:EXCOMM_meeting,_Cuban_Missile_Crisis,_29_October_1962.jpg"
  position: "50% 50%"
  creator: "Cecil Stoughton"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the evening of Monday 22 October 1962 President Kennedy went on television and told Americans that the Soviet Union was building sites for nuclear missiles in Cuba, less than a hundred miles from Florida. He announced a naval 'quarantine' of the island and warned that the United States would treat any nuclear missile launched from Cuba as an attack by the Soviet Union itself.[^state] For the next six days nobody knew whether Soviet ships would try to break through the American line, or how the standoff would end.

What did those days do to American share prices? Much less than the crisis itself would suggest. The S&P 500 had its worst day of the crisis right after the speech, and at its lowest it stood about 7% below its level of mid-October, more than half of which it had lost before Kennedy spoke. Within two weeks of the speech it was higher than before the crisis, and that spring the same index had lost four times as much in a crash that had nothing to do with war. This is that story, told with daily prices of the S&P 500 from 1961 and 1962 and Robert Shiller's monthly stock market data from 1960 to 2025, next to the war between Israel and Iran in June 2025.

## The Bigger Fall Came in the Spring

The crisis came at the end of a bad year for shares. In December 1961 the S&P 500 stood at a record, after a long rise through the 1950s that had made shares expensive against what companies earned. In April 1962 US Steel and the other large producers raised their prices. Kennedy called the rise a "wholly unjustifiable and irresponsible defiance of the public interest", and within days the companies took it back.[^steel] An open fight between the president and the biggest companies in the country did not help confidence on Wall Street, although how much of what followed it explains is hard to say. Prices slid through the spring:

{% capture code_1962 %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1961-12-01", end_date="1962-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"]

peak = sp500.loc[:"1962-06-30"].max()
low = sp500.min()
fall_from_peak = low / peak - 1
flash_crash = sp500.loc["1962-05-28"] / sp500.loc["1962-05-25"] - 1
```
{% endcapture %}
{% include ft-chart.html id="cmc-1962" src="/assets/data/article-charts.json" label="S&P 500 daily close, 1 December 1961 to 31 December 1962" code=code_1962 mcp="What was the daily close of the S&P 500 (^GSPC) from 1 December 1961 to 31 December 1962, how far did it fall from its peak of December 1961 to its low of 1962, and how much did it fall on 28 May 1962?" %}

**From its record in December 1961 to its low in June 1962 the S&P 500 lost more than a quarter of its value, with no war and no recession.**

The worst of it came on Monday 28 May, when the index fell by almost 7% in one day. So many shares changed hands that the ticker, which printed the prices for brokers across the country, did not finish reporting the day's trades until two hours after the market had closed.[^sec] The next day prices rose almost as much again. The slide went on into late June, and by the autumn the index had made up only part of the loss. When the missiles were found, investors had just been through a crash that came from the market itself, after prices had run ahead of earnings.

## The Worst Day Came After Kennedy's Speech

A U-2 spy plane photographed the missile sites in Cuba on 14 October. Kennedy was shown the photographs two days later and called his closest advisers together that same morning.[^frus] For a week they met in secret, the group that became known as the Executive Committee, and weighed an air strike, an invasion and a blockade. Shares slipped during that week, before the president had said anything in public, and the data can't say why. Then came the speech, and with it the first days in which the public knew:

{% capture code_crisis %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1962-09-04", end_date="1962-11-30", benchmark_ticker=None)

prices = toolkit.get_historical_data()[["Close", "Volume"]]

daily_change = prices["Close"].pct_change()
fall_from_15_october = prices["Close"].loc["1962-10-23"] / prices["Close"].loc["1962-10-15"] - 1
volume_in_millions = prices["Volume"] / 1_000_000
```
{% endcapture %}
{% include ft-chart.html id="cmc-crisis" src="/assets/data/article-charts.json" label="S&P 500 and New York Stock Exchange volume by day, 4 September to 30 November 1962" code=code_crisis mcp="What were the daily close of the S&P 500 (^GSPC) and its trading volume from 4 September to 30 November 1962, how much did the index change each day from 15 October to 2 November 1962, and how far did it fall from 15 October to 23 October?" %}

**On 23 October, the day after the speech, the S&P 500 fell by almost 3%, its worst day of the crisis, and it ended about 7% below its close of mid-October.**

It was also the low. On 24 October the quarantine began, and over that day and the next some of the Soviet ships on their way to Cuba turned back from the line.[^state] Shares rose by about 3% that day, more than they had lost the day before. On the New York Stock Exchange more than twice the usual number of shares changed hands. The crisis was not over: on Saturday 27 October a U-2 was shot down over Cuba and Khrushchev demanded that the United States also take its missiles out of Turkey. On Sunday morning he announced on the radio that the Soviet missiles would be taken away. In return, the Americans promised not to invade Cuba and, in secret, to remove their missiles from Turkey.[^state]

On the Monday shares rose by 2%, and by early November the index was above where it had been before Kennedy ever saw the photographs. My reading is that investors priced the chance of war in a few days and then priced it out again just as fast. The prices show when investors reacted, and the reason for each day's move comes from the news in the sources.

## A Year Later Shares Were Almost a Third Higher

The end of the crisis also ended the slide of 1962. Shiller's data gives the S&P 500 as the average of its daily closes in each month, which irons out the single bad days:

{% capture code_monthly %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()

price = shiller["Price"]
consumer_prices = shiller["Consumer Price Index"]
after_inflation = price * consumer_prices.loc["2025-12"] / consumer_prices

year_after = price.loc["1963-10"] / price.loc["1962-10"] - 1
december_2025_against_october_1962 = after_inflation.loc["2025-12"] / after_inflation.loc["1962-10"]
```
{% endcapture %}
{% include ft-chart.html id="cmc-monthly" src="/assets/data/article-charts.json" label="S&P 500 by month, 1960 to 1965 and 1960 to 2025, also after inflation" code=code_monthly mcp="In Robert Shiller's US stock market data, what was the monthly S&P 500 price from January 1960 to December 2025, by how much did it rise from October 1962 to October 1963, and how many times higher was it in December 2025 than in October 1962, before and after US inflation?" %}

**In October 1963 the S&P 500 stood 30% higher than during the month of the crisis.**

By September 1963 it was back above its record of December 1961. Part of the rise came because shares had become cheaper during the slide, and part because the economy kept growing. A note of caution is due here. The crisis ended without a shot fired between the two powers, and the rally rewarded that outcome. The quick recovery shows that the worst case did not happen, and the prices can't tell how close it came.

The index has risen far beyond those levels since. In December 2025 the S&P 500 averaged about 6,850, against 56 in October 1962. After inflation that is about 11 times as much as in the month of the crisis.

## Then and Now: The Israel-Iran War Barely Moved Shares

Sixty-three years later another crisis turned on nuclear weapons. On 13 June 2025 Israel struck Iran's nuclear sites and military leaders, and Iran fired missiles back. On the evening of 21 June, American time, the United States bombed three Iranian nuclear sites, Fordow, Natanz and Isfahan.[^strikes] Three days later a ceasefire between Israel and Iran began.[^ceasefire] Counted from the last close before each crisis became public, the two paths look like this:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit


def after_crisis(start: str, end: str, last_close: str) -> pd.Series:
    """The S&P 500 by trading days from the last close before the crisis became public = 100."""
    toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker=None)
    sp500 = toolkit.get_historical_data()["Close"]
    sp500.index = sp500.index.astype(str)
    path = sp500.loc[last_close:].iloc[:31]
    return (path / path.iloc[0] * 100).reset_index(drop=True)


paths = pd.DataFrame({
    "Cuban missile crisis, 1962": after_crisis("1962-10-01", "1962-12-31", "1962-10-22"),
    "Israel-Iran war, 2025": after_crisis("2025-06-02", "2025-08-29", "2025-06-12"),
})

lowest = paths.min() - 100
after_30_days = paths.iloc[30] - 100
```
{% endcapture %}
{% include ft-chart.html id="cmc-then-now" src="/assets/data/article-charts.json" label="S&P 500 by trading day after the Cuban missile crisis (1962) and the Israel-Iran war (2025), last close before the crisis became public = 100" code=code_then_now mcp="What was the daily close of the S&P 500 (^GSPC) for 30 trading days after 22 October 1962 and after 12 June 2025, and what were its lowest close and its close after 30 trading days, each against the close of those two dates?" %}

**After the strikes of June 2025 the S&P 500 never closed more than about 1% below its level before the first strikes, and two weeks later it closed at a record.**

The reaction in 1962 was larger, but only for a day or two. Thirty trading days after Kennedy's speech the index was about 14% higher, against about 6% in 2025. The two starting points were far apart, which is my reading of the difference: in 1962 shares were just coming out of a crash, while in June 2025 they were close to the record of February that year.

In 1962 the worst day cost investors almost 3%, in 2025 the worst close was about 1% below the level before the strikes, and both times the crisis ended within days without the wider war that people feared. Share prices showed how likely investors thought the worst outcome was, and they changed their minds quickly once the news turned. To follow that worry directly, a professional can watch the geopolitical risk index of Dario Caldara and Matteo Iacoviello, two economists at the Federal Reserve. It counts newspaper articles about war and the threat of war, and it jumps in October 1962.

Neither episode shows what shares do when such a crisis escalates into a wider war. For that, the summer of 1914 is the closer case, when war in Europe [closed the stock exchanges of London and New York for months](/articles/stock-market-closed-1914). A crisis that hits the economy directly is different again: when Iraq invaded Kuwait in 1990, [the price of oil doubled within three months](/articles/oil-price-shock-1990).

[^steel]: [The American Presidency Project, The President's News Conference, 11 April 1962](https://www.presidency.ucsb.edu/documents/the-presidents-news-conference-194){:target="_blank"}
[^state]: [Office of the Historian, US Department of State, The Cuban Missile Crisis, October 1962](https://history.state.gov/milestones/1961-1968/cuban-missile-crisis){:target="_blank"}
[^sec]: [Securities and Exchange Commission Historical Society, timeline 1960 to 1975, 1962 market break](https://sechistorical.org/timeline/end-of-club-rules-dawn-of-screens/){:target="_blank"}
[^frus]: [Office of the Historian, Foreign Relations of the United States, 1961 to 1963, Volume XI, Cuban Missile Crisis and Aftermath](https://history.state.gov/historicaldocuments/frus1961-63v11/comp1){:target="_blank"}
[^strikes]: [Miller Center, University of Virginia, Address to the American People, 21 June 2025](https://millercenter.org/the-presidency/presidential-speeches/june-21-2025-address-american-people){:target="_blank"}
[^ceasefire]: [NPR, "Trump says Israel-Iran ceasefire 'in effect' after lashing out", 24 June 2025](https://www.npr.org/2025/06/24/nx-s1-5443201/israel-iran-ceasefire-trump){:target="_blank"}

### Data and method

**Source:** daily closes and trading volume of the S&P 500 come from FinancialModelingPrep, for December 1961 to December 1963 and May to August 2025. Monthly prices of the S&P 500 and US consumer prices come from Robert Shiller's US stock market data (Yale University), January 1960 to December 2025.

**How the series is built:** the S&P 500 is the price index of 500 large American companies weighted by market value, without dividends. Volume in 1962 is the number of shares traded on the New York Stock Exchange that day. Shiller's monthly price is the average of the daily closes in each month.

**What I did to it:** for the comparison of 1962 and 2025 each path is set to 100 on the last close before the crisis became public, 22 October 1962 and 12 June 2025, and counted in trading days, 30 after that date. The monthly index after inflation is the price multiplied by the rise in Shiller's consumer prices up to December 2025. The fall of about 7% runs from the close of 15 October 1962, the day before Kennedy was shown the photographs, to the close of 23 October.

**Limits:** a price index can't say why investors bought or sold on a given day, and the reasons I give for single days are my reading of the news named in the sources. Both crises ended within days without a wider war, so the two paths say nothing about what a crisis that escalates does to shares. The index in 1962 did not include dividends, which came to between 3% and 4% of the price a year at the time.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Dario Caldara and Matteo Iacoviello, "[Measuring Geopolitical Risk](https://www.federalreserve.gov/econres/ifdp/measuring-geopolitical-risk.htm){:target="_blank"}" (Federal Reserve International Finance Discussion Paper 1222, 2018, revised 2022), which builds an index of geopolitical risk from newspaper articles back to 1900. The documents of the crisis itself, including the transcripts of the secret meetings in the White House, are in [Foreign Relations of the United States, 1961 to 1963, Volume XI](https://history.state.gov/historicaldocuments/frus1961-63v11){:target="_blank"} (US Department of State, 1996).

{% include ft-charts-script.html %}
