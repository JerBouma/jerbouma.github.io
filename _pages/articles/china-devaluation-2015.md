---
title: "China's 2015 Devaluation: A 2% Move That Shook Markets"
seo_title: "China Devaluation 2015: The Yuan's 1.9% Fall Explained"
date: 2027-08-10 15:00:00 +0200
last_modified_at: 2027-08-08
permalink: /articles/china-devaluation-2015
excerpt: "On 11 August 2015 the yuan lost 1.9% against the dollar, its largest one-day fall since 2005. Two weeks later the S&P 500 had dropped 11.2% in six trading days, and holding the rate after that cost China $802 billion of reserves."
description: "China's 2015 devaluation explained: the yuan fell 1.9% on 11 August 2015, the S&P 500 lost 11.2% in six trading days and China's reserves fell $802 billion."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A currency that had barely moved for a decade moved 1.9% in a morning, and investors spent the next weeks working out what that said about China."
key_points:
  - "A dollar cost 6.3250 yuan on 11 August 2015, 1.9% more than the day before, the largest one-day fall of the yuan since its peg to the dollar ended in July 2005."
  - "The S&P 500 fell 11.2% in six trading days, from 17 to 25 August 2015, and the VIX closed at 40.74, its highest close since October 2011. The Shanghai Composite had already lost 24.0% before the devaluation."
  - "The fall did not stay at 2%. At the end of 2016 a dollar cost 6.9445 yuan, 11.8% more than before the devaluation, and China's reserves were $802 billion lower than at the end of 2014."
cover:
  image: /assets/images/articles/china-devaluation-2015/cover.jpg
  alt: "The towers of Shanghai's Lujiazui financial district seen across the Huangpu river in May 2015, with two barges on the water under a blue sky."
  credit: "Shanghai skyline from the Bund, May 2015, CC0 (Wikimedia Commons, resized)"
  link: "https://commons.wikimedia.org/wiki/File:Shanghai_skyline_from_the_bund.jpg"
  position: "50% 55%"
  creator: "pxfuel"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 11 August 2015 a dollar cost 6.3250 yuan in the Chinese market, against 6.2097 the day before. The yuan had lost 1.9% in a day, its largest one-day fall since its peg to the dollar ended in July 2005.

Why did a move of 2% shake markets for weeks? Two weeks later the S&P 500 had fallen 11.2% in six trading days and the VIX had closed at its highest level since 2011. The size of the move does not explain that. The yuan had hardly moved against the dollar for a decade, the Shanghai stock market had lost a quarter of its value in the two months before, and investors took the devaluation as a sign that China's economy was weaker than they had thought. A managed exchange rate carries a promise, and a small break in it tells people more than a large move in a floating one. I follow the episode from 2005 to 2019 with the daily exchange rates of the Bank for International Settlements, the daily closes of the Shanghai Composite, the S&P 500 and the VIX, and the World Bank's reserve figures.

## The Yuan Fell 1.9% in a Day

Until 20 July 2005 a dollar cost 8.2765 yuan, day after day. On 21 July 2005 China revalued by 2.0% to 8.11 and let the yuan rise slowly from there, with a pause between August 2008 and June 2010 in which it stayed between 6.78 and 6.89. Yuan per dollar since 2005, with the summer of 2015 in the second tab:

{% capture code_yuan %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2019-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
yuan = rates["China"].dropna()

# the change on the previous trading day
change = yuan.pct_change()
one_day = change.loc["2015-08-11"]
three_days = yuan.loc["2015-08-13"] / yuan.loc["2015-08-10"] - 1
largest_before = change.loc["2005-07-22":"2015-08-10"].abs().max()

# the strongest yuan of the period against the rate before the revaluation of 2005
strongest = yuan.loc[:"2016-12-30"].min()
rise_since_2005 = strongest / yuan.loc["2005-07-20"] - 1

since_2005 = yuan.loc["2005-01-03":"2016-12-30"]
summer_2015 = yuan.loc["2015-07-01":"2015-09-30"]
```
{% endcapture %}
{% include ft-chart.html id="cny-yuan" src="/assets/data/article-charts.json" label="Chinese yuan per US dollar from 2005 to 2016, and in the summer of 2015" code=code_yuan mcp="What was the daily exchange rate of the Chinese yuan against the US dollar in the BIS data from 3 January 2005 to 30 December 2016, by how much did it change on 11 August 2015 against the day before, and what was the largest one-day change between 22 July 2005 and 10 August 2015?" %}

By 14 January 2014 a dollar bought 6.0428 yuan, 27.0% fewer than before the revaluation. In all those years the rate never moved by more than 0.8% in a day.

On the morning of 11 August 2015 the People's Bank of China changed how it sets the daily fixing, the midpoint around which the yuan may trade 2% up or down. From then on, as John Clark of the Federal Reserve Bank of New York [describes it](https://www.newyorkfed.org/research/staff_reports/sr828){:target="_blank"}, the fixing would be set with reference to the previous day's closing level.

**A dollar cost 6.3250 yuan on 11 August 2015, 1.9% more than the day before, and 6.3982 two days later, 3.0% more.** In principle the new rule allowed far more. Clark notes that the yuan could have fallen as much as 10% in a week, and that the authorities intervened heavily to prevent it. The rate ended August at 6.3824.

## The Dollar Had Carried the Yuan Up 13%

Before the devaluation the yuan was tied to a dollar that was rising against almost every other currency. The price of a dollar in yuan, euros and yen from the middle of 2014 to the day before the devaluation, and in the second tab the yuan against the currencies of China's trading partners:

{% capture code_dollar %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2019-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# the price of a dollar in yuan, euros and yen, with 30 June 2014 at 100
dollar = rates[["China", "Euro Area", "Japan"]].loc["2014-06-30":"2015-08-10"].dropna()
dollar = dollar / dollar.iloc[0] * 100

# the yuan against China's trading partners, adjusted for inflation
effective = economics.get_real_effective_exchange_rate(countries="China")
effective.index = effective.index.astype(str)
effective = effective.loc["2005":"2016"]

rise = effective.loc["2015"] / effective.loc["2013"] - 1
```
{% endcapture %}
{% include ft-chart.html id="cny-dollar" src="/assets/data/article-charts.json" label="Price of a US dollar in yuan, euros and yen from June 2014 to August 2015, and the real effective exchange rate of China from 2005 to 2016" code=code_dollar mcp="How did the daily BIS exchange rates of the Chinese yuan, the euro and the Japanese yen against the US dollar move between 30 June 2014 and 10 August 2015 when 30 June 2014 is set to 100, and what was the real effective exchange rate of China in each year from 2005 to 2016?" %}

Between 30 June 2014 and 10 August 2015 the dollar gained 24.6% against the euro and 23.0% against the yen. Against the yuan it gained 0.1%. A Chinese exporter who sold in Europe or Japan had therefore become about a quarter more expensive in a year without doing anything.

**China's real effective exchange rate, which measures the yuan against the currencies of its trading partners after inflation, was 13.2% higher in 2015 than in 2013.** That is a large loss of price advantage for an economy whose growth had leaned on exports since [it joined the World Trade Organization in 2001](/articles/china-wto-accession). A 1.9% fall against the dollar gave back a small part of it.

There was a second reason for the timing. The International Monetary Fund was reviewing which currencies belong in its reserve asset, the Special Drawing Right, and a fixing that follows the market fits that claim better than one set by the central bank. On 30 November 2015 the Fund [decided to include the yuan](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr15540){:target="_blank"} from 1 October 2016. The data can't tell these two motives apart, and both fit what happened.

## Shanghai Had Already Lost 24%

Investors did not read the devaluation as a technical reform, and the Chinese stock market explains why. The Shanghai Composite from 2014 to 2016, and in the second tab how far each close stood below the highest close up to that day:

{% capture code_shanghai %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["000001.SS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-03", end_date="2019-12-31", benchmark_ticker=None)

shanghai = toolkit.get_historical_data()["Close"].dropna().astype(float)
shanghai.index = shanghai.index.astype(str)
window = shanghai.loc["2014-01-02":"2016-12-30"]

# each close as a percentage below the highest close since 2 January 2014
below_high = window / window.cummax() - 1

times_higher = shanghai.loc["2015-06-12"] / shanghai.loc["2014-06-30"]
before_devaluation = shanghai.loc["2015-08-10"] / shanghai.loc["2015-06-12"] - 1
seven_days = shanghai.loc["2015-08-26"] / shanghai.loc["2015-08-17"] - 1
worst_day = shanghai.pct_change().loc["2015-08-24"]

economics = Economics(start_date="2005-01-01", end_date="2019-12-31")

# the lending rate of the People's Bank of China on each day
policy_rate = economics.get_central_bank_policy_rate(period="daily")["China"]
policy_rate.index = policy_rate.index.astype(str)
policy_rate = policy_rate.loc["2015-06-26":"2015-08-27"]
```
{% endcapture %}
{% include ft-chart.html id="cny-shanghai" src="/assets/data/article-charts.json" label="Shanghai Composite index from 2014 to 2016, and its distance below its highest close" code=code_shanghai mcp="What were the daily closes of the Shanghai Composite index (000001.SS) from 2 January 2014 to 30 December 2016, how far did it fall between its close of 12 June 2015 and its close of 10 August 2015, and how far between 17 August 2015 and 26 August 2015?" %}

The index had risen two and a half times in a year, from 2,048.33 on 30 June 2014 to 5,166.35 on 12 June 2015. Then it turned. By 8 July it had lost 32.1%, and on 29 June the People's Bank of China had lowered its lending rate to 4.85% from 5.10%.

**On 10 August 2015, the day before the devaluation, the Shanghai Composite closed at 3,928.42, 24.0% below its high of two months earlier.** A country with a falling stock market and a central bank that was cutting rates then let its currency go. To investors that looked like an economy in need of help from its exchange rate. This is my reading of the mood, and Robert McCauley and Chang Shu of the Bank for International Settlements put it more briefly: the fixing reform "[shook global markets](https://www.bis.org/publ/work727.htm){:target="_blank"}".

The second leg down came a week later. From 17 to 26 August the index fell 26.7% in seven trading days, to 2,927.29. The 8.5% it lost on 24 August was its largest one-day fall since February 2007. On 26 August the People's Bank of China lowered its lending rate to 4.60% from 4.85%. The low of the whole episode came on 28 January 2016 at 2,655.66, 48.6% below the high.

## The S&P 500 Fell 11.2% in Six Trading Days

The rest of the world took a week to react. The S&P 500 in the second half of 2015, with the VIX in the second tab and two emerging market currencies next to the yuan in the third:

{% capture code_sp500 %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC", "^VIX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-03", end_date="2019-12-31", benchmark_ticker=None)

closes = toolkit.get_historical_data()["Close"].astype(float)
closes.index = closes.index.astype(str)
sp500 = closes["^GSPC"].dropna()
vix = closes["^VIX"].dropna()
days = list(sp500.index)

fall = sp500.loc["2015-08-25"] / sp500.loc["2015-08-17"] - 1
trading_days_down = days.index("2015-08-25") - days.index("2015-08-17")
trading_days_back = days.index("2015-11-02") - days.index("2015-08-25")
day_of_devaluation = sp500.pct_change().loc["2015-08-11"]
worst_day = sp500.pct_change().loc["2015-08-24"]

# the last earlier day on which the VIX closed at least as high as on 24 August 2015
earlier = vix.loc[:"2015-08-21"]
last_as_high = earlier[earlier >= vix.loc["2015-08-24"]].index[-1]

sp500 = sp500.loc["2015-07-01":"2015-12-31"]
vix = vix.loc["2015-07-01":"2015-12-31"]

economics = Economics(start_date="2005-01-01", end_date="2019-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# the price of a dollar in ringgit, lira and yuan, with 10 August 2015 at 100
currencies = rates[["Malaysia", "Turkey", "China"]].loc["2015-07-01":"2015-09-30"].dropna()
currencies = currencies / currencies.loc["2015-08-10"] * 100
```
{% endcapture %}
{% include ft-chart.html id="cny-sp500" src="/assets/data/article-charts.json" label="S&P 500 and VIX from July to December 2015, and the Malaysian ringgit, Turkish lira and yuan against the dollar from July to September 2015" code=code_sp500 mcp="What were the daily closes of the S&P 500 (^GSPC) and the VIX (^VIX) from 1 July 2015 to 31 December 2015, how far did the S&P 500 fall between its close of 17 August 2015 and its close of 25 August 2015, and how did the BIS exchange rates of the Malaysian ringgit, the Turkish lira and the Chinese yuan against the US dollar move from 1 July 2015 to 30 September 2015 when 10 August 2015 is set to 100?" %}

On the day of the devaluation the S&P 500 lost 1.0%. On 17 August it closed at 2,102.44, 0.1% below where it stood before the yuan moved. Up to that point American shares had more or less ignored the news.

**From 17 to 25 August 2015 the S&P 500 fell 11.2% in six trading days, to 1,867.61, which made it a correction, a fall of 10% or more from the recent peak.** The 3.9% of 24 August was its largest one-day loss since August 2011. The VIX, the volatility that option prices imply for the next 30 days, closed at 40.74 that day against 13.02 a week earlier. It had not closed that high since October 2011.

Those six days are the same days on which Shanghai fell 26.7%. The S&P 500 fell with the Chinese stock market and not with the yuan, and I think the devaluation mattered mostly because it changed how investors looked at China. The series give the dates and can't prove the cause.

Currencies of countries that sell to China or compete with it moved more than the yuan itself. By 24 August a dollar cost 8.4% more in Malaysian ringgit and 5.9% more in Turkish lira than on 10 August, against 3.1% more in yuan. On 17 September the Federal Reserve left its interest rate unchanged and wrote that "[recent global economic and financial developments](https://www.federalreserve.gov/newsevents/pressreleases/monetary20150917a.htm){:target="_blank"} may restrain economic activity somewhat". The S&P 500 closed above its level of 17 August again on 2 November 2015, 48 trading days after the low.

## Holding the Rate Cost $802 Billion of Reserves

After the first three days the People's Bank of China slowed the fall, and that had a price. China's foreign exchange reserves at the end of each year:

{% capture code_reserves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2019-12-31")

# total reserves including gold, from millions of dollars to dollars
reserves = economics.get_foreign_exchange_reserves(countries="China") * 1_000_000
reserves.index = reserves.index.astype(str)
reserves = reserves.loc["2005":"2017"]

lost = reserves.loc["2016"] - reserves.loc["2014"]
lost_share = reserves.loc["2016"] / reserves.loc["2014"] - 1

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
yuan = rates["China"].dropna()

# the price of a dollar at the end of 2016 against the day before the devaluation
weaker = yuan.loc["2016-12-30"] / yuan.loc["2015-08-10"] - 1
```
{% endcapture %}
{% include ft-chart.html id="cny-reserves" src="/assets/data/article-charts.json" label="Foreign exchange reserves of China at the end of each year, 2005 to 2017" code=code_reserves mcp="What were the total foreign exchange reserves of China including gold at the end of each year from 2005 to 2017 according to the World Bank, and by how much did they fall between the end of 2014 and the end of 2016?" %}

**China's reserves fell from $3.90 trillion at the end of 2014 to $3.10 trillion at the end of 2016, a loss of $802 billion or 20.6%.** In the nine years before, they had gone up every year.

Once people expect a currency to fall further, they move money out before it does, and a central bank that wants a slow fall has to sell dollars to everyone who is leaving. The 'one-off' adjustment turned into a slide anyway. At the end of 2016 a dollar cost 6.9445 yuan, 11.8% more than on the day before the devaluation, and it had taken 17 months and a fifth of the reserves to get there in small steps.

## Then and Now: In 2019 the Yuan Passed 7 and Shares Recovered in Four Days

Four years later the yuan made its next sharp move, and the reaction was much shorter. The yuan in 2019, and in the second tab the S&P 500 around both days:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="2005-01-01", end_date="2019-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
yuan = rates["China"].dropna()

one_day = yuan.pct_change().loc["2019-08-05"]
yuan = yuan.loc["2019-01-02":"2019-12-31"]

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-03", end_date="2019-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
days = list(sp500.index)


def around(last_close_before, before=20, after=60):
    position = days.index(last_close_before)
    path = sp500.iloc[position - before : position + after + 1]
    return pd.Series((path / sp500.loc[last_close_before] * 100).to_numpy(), index=range(-before, after + 1))


# the index from 20 trading days before to 60 after the last close before the yuan fell, with that close at 100
paths = pd.DataFrame({"Around 11 August 2015": around("2015-08-10"), "Around 5 August 2019": around("2019-08-02")})
```
{% endcapture %}
{% include ft-chart.html id="cny-then-now" src="/assets/data/article-charts.json" label="Chinese yuan per US dollar in 2019, and the S&P 500 around 11 August 2015 and 5 August 2019" code=code_then_now mcp="What was the daily BIS exchange rate of the Chinese yuan against the US dollar from 2 January 2019 to 31 December 2019, and how did the S&P 500 (^GSPC) move from 20 trading days before to 60 trading days after its closes of 10 August 2015 and 2 August 2019 when each of those closes is set to 100?" %}

On 5 August 2019, in the middle of a tariff dispute with the United States, a dollar went from 6.9384 to 7.0385 yuan. It was the first close above 7 since May 2008, and at 1.4% the largest one-day fall of the yuan since 11 August 2015. The S&P 500 lost 3.0% that day, its worst day of 2019, and the US Treasury [named China a currency manipulator](https://home.treasury.gov/news/press-releases/sm751){:target="_blank"} the same evening.

**The S&P 500 closed above its level of before the fall again on 8 August 2019, four trading days later, where in 2015 that took 60 trading days.** Its lowest close of the following weeks was 3.1% below the starting point, against 11.2% in 2015. The yuan weakened further, to 7.1787 on 3 September, and ended 2019 at 6.9615.

The two moves were nearly the same size, so the size can't explain the difference. In 2015 nobody outside the central bank knew what the new rule meant or how far the yuan would be allowed to go, and the Chinese stock market was falling at the same time. In 2019 the fixing rule had been in use for four years and the cause, the tariffs, was public. For a managed currency I would therefore watch three things besides the rate itself. The first is the effective exchange rate, which shows the pressure that builds up while the rate against the dollar looks calm. The second is the level of reserves, which shows what the calm costs. The third is the state of the country's own stock market on the day the rate moves.


### Data and method

**Source:** the daily US dollar exchange rates of the Bank for International Settlements, 2005 to 2019; the yearly real effective exchange rate of China from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 2005 to 2016; daily closes of the Shanghai Composite, the S&P 500 and the VIX via FinancialModelingPrep, 2005 to 2019; the World Bank's total reserves including gold, which come from the IMF's International Financial Statistics, 2005 to 2017; and the policy rates of the Bank for International Settlements.

**How the series is built:** the exchange rate is the number of yuan a dollar buys in the onshore market on each trading day. It is the market rate and not the daily fixing of the People's Bank of China, so the change of 11 August 2015 is the move in the market. The real effective exchange rate is a yearly average against trading partners, weighted by trade and adjusted for inflation. The three indices are closing values without dividends. Reserves are the level at the end of the year in US dollars.

**What I did to it:** I took the change in the exchange rate on the previous trading day, rebased the dollar's price in yuan, euros, yen, ringgit and lira to 100 on a start date, measured each close of the Shanghai Composite against the highest close since 2 January 2014, and converted reserves from millions of dollars to dollars. For the comparison of 2015 and 2019, each line is the S&P 500 divided by its last close before the yuan fell.

**Limits:** the real effective exchange rate is yearly, so it can't show the months around the devaluation. Reserves are valued in dollars, and part of their fall in 2015 comes from the lower dollar value of the euros and yen in them and not from sales. The series show the timing and the size of the moves. The reasons for the devaluation and for the reaction of share prices come from the sources named in the text and from my own reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Clark, "[China's Evolving Managed Float: An Exploration of the Roles of the Fix and Broad Dollar Movements in Explaining Daily Exchange Rate Changes](https://www.newyorkfed.org/research/staff_reports/sr828){:target="_blank"}" (Federal Reserve Bank of New York Staff Report 828, 2017), on how the daily fixing was set after August 2015. Robert McCauley and Chang Shu, "[Recent RMB policy and currency co-movements](https://www.bis.org/publ/work727.htm){:target="_blank"}" (BIS Working Paper 727, 2018), on how other currencies came to move with the yuan. Sonali Das, "[China's Evolving Exchange Rate Regime](https://ideas.repec.org/p/imf/imfwpa/2019-050.html){:target="_blank"}" (IMF Working Paper 2019/050, 2019), on the steps from the peg to a managed float.

{% include ft-charts-script.html %}
