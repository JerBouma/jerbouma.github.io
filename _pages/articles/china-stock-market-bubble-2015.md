---
title: "China's 2015 Stock Market Crash: The Borrowed Money Ran Out"
seo_title: "China Stock Market Crash 2015: What Caused It?"
date: 2036-02-12 15:00:00 +0100
last_modified_at: 2036-02-12
permalink: /articles/china-stock-market-bubble-2015
excerpt: "In a year of rate cuts and borrowed money, Shanghai's main share index rose about two and a half times. When the regulator moved against the lending, it lost a third in under four weeks, and a state rescue could not stop the fall."
description: "China's 2015 stock market bubble and crash explained: how margin lending lifted Shanghai shares 2.5 times in a year, why they fell, and what the state rescue did."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Chinese savers opened share accounts by the million, many of them buying on credit. Then the regulator moved against the lending, and the government found out how hard it is to hold up a falling market."
cover:
  image: /assets/images/articles/china-stock-market-bubble-2015/cover.jpg
  alt: "A large bronze bull's head with long curved horns on a stone plinth, surrounded by red flowers and a low wooden fence, under green trees outside the Shenzhen Stock Exchange."
  credit: "Bull head sculpture outside Shenzhen Stock Exchange, photo by Stang_wm, CC BY 2.0 (Wikimedia Commons, resized)"
  link: "https://commons.wikimedia.org/wiki/File:Bull_head_sculpture_outside_Shenzhen_Stock_Exchange_(41840952362).jpg"
  position: "50% 40%"
  creator: "Stang_wm"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 12 June 2015 the Shanghai Composite Index closed at 5,166, about two and a half times its level of a year earlier. Savers had opened share accounts by the million that year, and many of them bought with money borrowed from their broker or from lenders outside the rules. Within four weeks the index had lost a third of its value, and the government was asking brokers and state funds, with money from the central bank, to buy shares.

How did borrowed money lift Chinese shares so far in a year, and why could the state not stop the fall? The rise came with interest rate cuts and a boom in lending to share buyers, and once the regulator moved against the lending, investors near their limits had to sell. The state's rescue slowed the fall for a few weeks, but it could not end it. I follow the episode in the daily closes of the Shanghai and Shenzhen share indices from 2014 to 2016, the policy rate of the People's Bank of China and the yearly output series of the Global Macro Database, and set it next to the rally that followed the central bank's package of September 2024.

## Shares Rose Two and a Half Times in a Year

After the crash of 2008 Chinese shares had gone nowhere for six years, and in the middle of 2014 the Shanghai index stood at about 2,000. Savers had put their money in property and in high-yield products sold by banks and trust companies instead. That changed in the second half of 2014. More than forty million new share accounts were opened between May 2014 and May 2015, and in April the People's Daily, the Communist Party's newspaper, wrote that 4,000 points was "just the beginning".[^laskai] The climb hardly paused:

{% capture code_index %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["000001.SS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", enforce_source="YahooFinance")

closes = toolkit.get_historical_data()["Close"][["000001.SS"]]
closes.index = closes.index.to_timestamp()

# the series repeats the previous close on holidays: keep trading days only
closes = closes[closes["000001.SS"].diff() != 0]

daily = closes.loc["2014-01-01":"2016-12-31"]
month_end = closes.resample("ME").last()
```
{% endcapture %}
{% include ft-chart.html id="csb-index" src="/assets/data/article-charts.json" label="Shanghai Composite Index, daily closes from 2014 to 2016 and month-end closes from 2014 to 2025" code=code_index mcp="What were the daily closing values of the Shanghai Composite Index (000001.SS, Yahoo Finance) from January 2014 to December 2016, on which day was it highest, and what was its closing value at the end of December 2025?" %}

**From the end of June 2014 to 12 June 2015 the Shanghai Composite rose about two and a half times.**

Most of the buyers were individuals, many of them inexperienced. Individual investors did most of the trading in China, so prices moved with their mood far more than in markets where pension funds and insurers set the tone.

That peak was not reached again. After the summer of 2015 the index did not close above 4,000 until October 2025, and in December 2025 it closed at about 3,970, almost a quarter below its level of June 2015.

## Cheap Money Met Borrowed Money

The rally began with the central bank. China's economy had grown more slowly every year since 2010, and from November 2014 the People's Bank of China cut its benchmark lending rate again and again to support it. Lower rates made deposits and bank products less attractive and made borrowing cheaper, including borrowing to buy shares:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2017-12-31")

rate = economics.get_central_bank_policy_rate(countries=["China"])
rate.index = rate.index.to_timestamp()

# the rate at the end of each month
rate = rate.resample("ME").last().loc["2014-01":"2016-12"]

growth = economics.get_gross_domestic_product(inflation_adjusted=True, countries=["China"], growth=True)
```
{% endcapture %}
{% include ft-chart.html id="csb-rates" src="/assets/data/article-charts.json" label="Policy rate of the People's Bank of China at the end of each month from 2014 to 2016, and China's real GDP growth from 2010 to 2017" code=code_rates mcp="What was the central bank policy rate of China at the end of each month from January 2014 to December 2016, and what was China's inflation-adjusted GDP growth in each year from 2010 to 2017?" %}

**Between November 2014 and October 2015 the benchmark lending rate came down from 6% to 4.35%, while the economy kept slowing.**

The borrowed money came from two places. Brokers lent to their clients against their shares, which the regulator allowed and limited. Their loans grew more than five times in a year, to about 2.2 trillion yuan by June 2015. Next to that, a grey market had grown up outside the rules: trust companies and online lenders lent to share buyers through trading software, and their clients held on average more than six times their own money in shares, against less than one and a half times in broker accounts.[^bian] In April 2015 the China Securities Regulatory Commission announced new rules to limit leveraged trading, after the market had risen about 80% in six months.[^cendrowski] The rally went on for another two months.

Share prices rising while the economy slows is not unusual, since a stock market looks ahead and lower rates raise what future profits are worth. But a rise of two and a half times in a year asks for more than that. My reading is that the money explains most of it: cheap credit, the party newspaper's encouragement and a flood of new accounts. The data shows the timing, not the cause.

## A Third Gone in Under Four Weeks

On 12 June, the day of the peak, the regulator published draft rules to rein in the grey-market lending, and the fall began on the next trading day. For an investor holding six times their own money in shares, a fall of about 15% wipes out their stake, and long before that the lender sells their shares to get its money back. Each sale pushed prices lower and brought other accounts to their limits. Jiangze Bian, Zhiguo He, Kelly Shue and Hao Zhou followed the trades of individual margin accounts through the crash and found exactly that: investors sold heavily as their borrowing reached its limit, and the grey-market accounts, though smaller, did more to drive the crash than the brokers' accounts. The daily price limit of 10% on single shares made it worse, since investors who could not sell a share that had hit its limit sold other shares instead. The fall was much faster than the rise:

{% capture code_crash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["000001.SS", "399001.SZ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-06-01", end_date="2015-07-31", enforce_source="YahooFinance")

closes = toolkit.get_historical_data()["Close"][["000001.SS", "399001.SZ"]]
closes.index = closes.index.to_timestamp()

# the series repeats the previous close on holidays: keep trading days only
closes = closes[(closes.diff() != 0).any(axis=1)]

# both indices with their close on 12 June 2015 = 100
rebased = closes / closes.loc["2015-06-12"] * 100
```
{% endcapture %}
{% include ft-chart.html id="csb-crash" src="/assets/data/article-charts.json" label="Shanghai Composite and Shenzhen Component, daily closes in June and July 2015, 12 June 2015 = 100" code=code_crash mcp="What were the daily closes of the Shanghai Composite (000001.SS) and the Shenzhen Component (399001.SZ) from Yahoo Finance in June and July 2015, each as a percentage of its close on 12 June 2015?" %}

**From the peak to 8 July the Shanghai Composite lost about a third of its value and the Shenzhen index almost two fifths.**

Over the first weekend of July the government stepped in: brokers promised to buy shares, new listings were halted, and the central bank gave money to the state's margin lender, the China Securities Finance Corporation, so that it could buy too. The rescue is told in more detail in [Hong Kong's 1998 stock market intervention](/articles/hong-kong-stock-market-intervention-1998), which ends with it. It did not work at first. By 8 July about half of the companies listed in Shanghai and Shenzhen had asked for their shares to be suspended, so that their owners could not sell, and that evening the regulator barred anyone holding more than 5% of a company from selling for six months.[^rescue] Only then did prices turn.

## The Rescue Slowed the Fall but Did Not Stop It

The state funds that bought shares that summer came to be called the "national team", and they bought at least 200 billion yuan of shares.[^caixin] They held the index up for a few weeks, but they could not stand in for every investor who wanted out. On 27 July the Shanghai index lost 8.5% in a day. Two weeks later the central bank let the yuan fall against the dollar, the [devaluation of August 2015](/articles/china-devaluation-2015), and investors took it as a sign that the economy was weaker than they had thought. The selling started again:

{% capture code_second %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["000001.SS", "399001.SZ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-08-01", end_date="2016-02-29", enforce_source="YahooFinance")

closes = toolkit.get_historical_data()["Close"][["000001.SS", "399001.SZ"]]
closes.index = closes.index.to_timestamp()

# the series repeats the previous close on holidays: keep trading days only
closes = closes[(closes.diff() != 0).any(axis=1)].loc["2015-08-03":]

# both indices with their close on 10 August 2015, the eve of the devaluation, = 100
rebased = closes / closes.loc["2015-08-10"] * 100
```
{% endcapture %}
{% include ft-chart.html id="csb-second" src="/assets/data/article-charts.json" label="Shanghai Composite and Shenzhen Component, daily closes from August 2015 to February 2016, 10 August 2015 = 100" code=code_second mcp="What were the daily closes of the Shanghai Composite (000001.SS) and the Shenzhen Component (399001.SZ) from Yahoo Finance from August 2015 to February 2016, each as a percentage of its close on 10 August 2015, and on which day were they lowest?" %}

**From the eve of the devaluation to the low of 28 January 2016 both indices lost about a third, which left Shanghai almost half below its peak.**

On Monday 24 August it fell by as much again, its worst day of the whole episode, and share prices fell around the world with it. In January 2016 a new rule made things worse. From the first trading day of the year a circuit breaker halted trading for 15 minutes when the market fell 5% and closed it for the day at 7%. On 4 January it closed the market for the day, and on 7 January it did so less than half an hour after the open. Investors had rushed to sell before the halt could lock them in, so the rule sped up the falls it was meant to stop, and the regulator suspended it that same evening, after four trading days.[^breaker]

## Then and Now: The 2024 Rally Held Up

On 24 September 2024 the governor of the People's Bank of China, Pan Gongsheng, announced a package for the stock market. Brokers, funds and insurers could swap their bonds and shares for government bonds that were easy to borrow against, for 500 billion yuan to start, as long as they used the money to buy shares, and banks could borrow 300 billion yuan cheaply from the central bank to lend to companies buying back their own shares.[^pboc] In the six trading days up to the first day after the October holiday, Shanghai rose by more than a quarter. Counted from each policy announcement, the 2024 rally kept its gains and the 2014 one did not:

{% capture code_paths %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["000001.SS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", enforce_source="YahooFinance")

closes = toolkit.get_historical_data()["Close"]["000001.SS"]
closes.index = closes.index.to_timestamp()

# the series repeats the previous close on holidays: keep trading days only
closes = closes[closes.diff() != 0]

# by trading days from the last close before each policy announcement, day 0 = 100
now = closes.loc["2024-09-23":"2025-12-31"]
then = closes.loc["2014-11-21":].iloc[: len(now)]
paths = pd.DataFrame(
    {"2014": (then / then.iloc[0] * 100).values, "2024": (now / now.iloc[0] * 100).values},
    index=range(len(now)),
)

recent = closes.loc["2024-07-01":"2025-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="csb-paths" src="/assets/data/article-charts.json" label="Shanghai Composite by trading days from 21 November 2014 and from 23 September 2024, day 0 = 100, and daily closes from July 2024 to December 2025" code=code_paths mcp="What were the daily closes of the Shanghai Composite (000001.SS, Yahoo Finance) for the 310 trading days from 21 November 2014 and from 23 September 2024 to 31 December 2025, each as a percentage of the first close?" %}

**At the end of 2025 the index was about two fifths above its level before the 2024 package, while the same number of trading days after the 2014 rate cut it was only a tenth above.**

The borrowers did come back. On 1 September 2025 margin loans passed their record of 2015, at about 2.29 trillion yuan. But the market had grown so much that this was about 2.3% of the value of the shares that could be traded, against a peak of 4.7% a decade earlier.[^margin] The central bank's money was borrowed too, but it went to brokers, funds, insurers and companies buying back their own shares, rather than to savers holding six times their own money in shares. In my reading that is what made the difference, because the borrowers of 2024 could sit through a fall in prices without being forced to sell.

The 2015 crash showed how fast a market built on borrowed money falls once the lending stops, and how little a buyer of last resort can do about it once millions of accounts must sell. To see who holds the shares and with whose money, the figures I would watch are margin loans against the value of the market, the number of new share accounts each month, and the gap between share prices and company profits.

[^laskai]: [Lorand Laskai, "The Stock Market Crash", The China Story Yearbook 2015, Australian Centre on China in the World](https://www.thechinastory.org/yearbooks/yearbook-2015/forum-the-well-%e4%ba%95/the-stock-market-crash/){:target="_blank"}
[^cendrowski]: [Scott Cendrowski, "China really wants a rising stock market", Fortune, 20 April 2015](https://fortune.com/2015/04/20/china-really-wants-a-rising-stock-market/){:target="_blank"}
[^bian]: [Jiangze Bian, Zhiguo He, Kelly Shue and Hao Zhou, "Leverage-Induced Fire Sales and Stock Market Crashes", Becker Friedman Institute Working Paper, 2019](https://bfi.uchicago.edu/working-paper/leverage-induced-fire-sales-and-stock-market-crashes/){:target="_blank"}
[^rescue]: [Reuters via Mail & Guardian, "China stocks rise after Beijing slaps curbs on selling", 9 July 2015](https://mg.co.za/article/2015-07-09-china-stocks-rise-after-beijing-slaps-curbs-on-selling){:target="_blank"}
[^caixin]: [Caixin Global, "Caixin Explains: How a Stock Market Crash Created China's 'National Team'", 19 October 2018](https://www.caixinglobal.com/2018-10-19/caixin-explains-how-a-stock-market-crash-created-chinas-national-team-101337087.html){:target="_blank"}
[^breaker]: [Reuters via Fortune, "China Suspends Market Circuit Breaker After Stock Rout", 7 January 2016](https://fortune.com/2016/01/07/china-suspends-market-circuit-breaker-after-stock-rout/){:target="_blank"}
[^pboc]: [Xinhua via the State Council of China, "China to create new monetary policy tools to support stock market: official", 24 September 2024](https://english.www.gov.cn/news/202409/24/content_WS66f22d00c6d0868f4e8eb322.html){:target="_blank"}
[^margin]: [Reuters via The Star, "China's stock margin financing hits record high as investors chase rally", 2 September 2025](https://www.thestar.com.my/business/business-news/2025/09/02/chinas-stock-margin-financing-hits-record-high-as-investors-chase-rally){:target="_blank"}

### Data and method

**Source:** daily closes of the Shanghai Composite Index and the Shenzhen Component Index from Yahoo Finance, 2014 to 2025; the policy rate of the People's Bank of China from the Bank for International Settlements, 2014 to 2016; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for China's real GDP, 2010 to 2017. The margin loan figures, the number of new accounts and the details of the rescue and the circuit breaker come from the sources listed above.

**How the series is built:** both indices are prices in yuan without dividends. The Shanghai Composite covers the shares listed in Shanghai, mostly large and state-owned companies. The Shenzhen Component covers 500 shares listed in Shenzhen, with more small, private and technology companies. The BIS policy rate for China is the benchmark one-year lending rate. Real GDP growth is the yearly change in total output at constant prices.

**What I did to it:** I left out the days on which the index series repeats the previous close, which are Chinese holidays, so that the charts count trading days. The long tab of the first chart takes the last close of each month. The crash charts set both indices to 100 at the peak of 12 June 2015 and at 10 August 2015, the last close before the devaluation. In Then and Now each rally starts at 100 on the last close before the policy announcement, 21 November 2014 and 23 September 2024, and both run for the 310 trading days from 23 September 2024 to 31 December 2025.

**Limits:** while about half of the listed shares were suspended in July 2015, their owners could not sell at any price, which the index closes do not show. The data holds no margin loans, so the role of borrowing rests on the sources and the paper by Bian and his co-authors, not on my own figures. Index levels say nothing about the profits of the companies behind them.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jiangze Bian, Zhiguo He, Kelly Shue and Hao Zhou, "[Leverage-Induced Fire Sales and Stock Market Crashes](https://bfi.uchicago.edu/working-paper/leverage-induced-fire-sales-and-stock-market-crashes/){:target="_blank"}" (Becker Friedman Institute, 2019), on how margin accounts sold through the crash. Lorand Laskai, "[The Stock Market Crash](https://www.thechinastory.org/yearbooks/yearbook-2015/forum-the-well-%e4%ba%95/the-stock-market-crash/){:target="_blank"}" (The China Story Yearbook 2015), a timeline of the year.

{% include ft-charts-script.html %}
