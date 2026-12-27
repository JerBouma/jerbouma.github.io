---
title: "Hong Kong's 1998 Stock Market Intervention: Buying Shares to Save a Peg"
seo_title: "Hong Kong 1998 Stock Market Intervention: Why the Government Bought Shares"
date: 2035-09-25 15:00:00 +0200
last_modified_at: 2035-09-25
permalink: /articles/hong-kong-stock-market-intervention-1998
excerpt: "In August 1998 Hong Kong's government spent HK$118 billion in ten trading days buying the shares of the Hang Seng Index, to stop hedge funds that were betting against its currency and its stock market at the same time. The index rose 18% while it bought."
description: "Hong Kong's 1998 stock market intervention explained: the hedge funds' double play on the peg and the Hang Seng, the HK$118 billion of buying and the Tracker Fund sale."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Hong Kong was the free market that economists held up as the model. In the summer of 1998 its government became the largest buyer on its own stock exchange, and it did so to protect its currency."
cover:
  image: /assets/images/articles/hong-kong-stock-market-intervention-1998/cover.jpg
  alt: "The skyline of Central, Hong Kong, seen from a ferry in Victoria Harbour, with a tall glass tower in the middle and a tower under construction with a crane on its top on the left."
  credit: "Central 1998.07.06, the Hong Kong waterfront photographed from the Lantau ferry on 6 July 1998, photo by Joybot, CC BY-SA 2.0 (Wikimedia Commons, resized)"
  link: "https://commons.wikimedia.org/wiki/File:Central_1998.07.06_(25861826050).jpg"
  position: "50% 45%"
  creator: "Joybot"
  license: "https://creativecommons.org/licenses/by-sa/2.0/"
---

On Friday 14 August 1998 the Financial Secretary of Hong Kong, Donald Tsang, and the head of the Hong Kong Monetary Authority, Joseph Yam, called the heads of the three largest brokers to a press conference. The government, they said, had started buying shares that morning, and it would go on buying. For ten trading days the Exchange Fund, the reserve that stands behind the Hong Kong dollar, bought the shares of all 33 companies in the Hang Seng Index.[^chan11]

Why would the government of the world's most open market buy up its own stock exchange? The shares had become part of an attack on the currency. Hedge funds were selling Hong Kong dollars to drive interest rates up and selling the stock market short to profit from what those rates would do to share prices. By buying shares, the government took away the second half of the bet. I follow the episode in the daily closes of the Hang Seng Index and the Hong Kong dollar's exchange rate from the Bank for International Settlements, from 1997 to 1999, and close with China's own rescue of its stock market in 2015.

## The Peg Held, and Interest Rates Paid for It

Hong Kong has tied its dollar to the American dollar since October 1983, at HK$7.80. It does so with a currency board: every Hong Kong dollar the banks hold at the Monetary Authority is backed by US dollars, and when money leaves, the supply of Hong Kong dollars shrinks by the same amount. There is no central bank that sets an interest rate. When someone sells Hong Kong dollars in size, the money between banks becomes scarce and its price, the interbank rate, goes up by itself.[^yam]

That is how the first attack ended, in October 1997. Thailand, Indonesia and South Korea had already let their currencies fall in the [Asian financial crisis](/articles/asian-financial-crisis-1997), and speculators turned to Hong Kong. On 23 October the overnight interbank rate briefly touched 280%.[^ar97] The exchange rate barely moved:

{% capture code_hkd %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1997-01-01", end_date="1998-12-31")

hkd = economics.get_exchange_rates(countries=["Hong Kong"], period="daily")

economics_long = Economics(start_date="1981-01-01", end_date="2025-12-31")

hkd_long = economics_long.get_exchange_rates(countries=["Hong Kong"], period="daily")

# the average of the daily rates in each month
hkd_long.index = hkd_long.index.to_timestamp()
hkd_monthly = hkd_long.resample("ME").mean()
```
{% endcapture %}
{% include ft-chart.html id="hki-hkd" src="/assets/data/article-charts.json" label="Hong Kong dollars per US dollar, daily from 1997 to 1998 and monthly averages from 1981 to 2025" code=code_hkd mcp="According to the Bank for International Settlements, how many Hong Kong dollars did one US dollar cost on each trading day from January 1997 to December 1998, and what was the average rate in December 2025?" %}

**Through both attacks the Hong Kong dollar stayed within a few cents of its peg.**

The defence had its cost in the stock market. Higher interest rates make shares worth less, because future profits are discounted more heavily and borrowing to hold shares costs more. On the day of the 280% rate the Hang Seng fell by a tenth. The peg survived, but Hong Kong paid for it with a falling stock market, and the speculators noticed.

The peg has held ever since. Since 2005 the Monetary Authority has promised to keep the rate between HK$7.75 and HK$7.85, and in December 2025 a US dollar cost HK$7.78 on average.

## Betting Against the Currency and the Shares at Once

By the summer of 1998 a few large hedge funds had found a way to make the defence work for them. Norman Chan, who led the operation for the Monetary Authority, later called it a "double play".[^chan11] The first half was a bet on the stock market: the funds sold Hang Seng futures, contracts that make money when the index falls. The second half was a push on the currency. From January to the middle of August, international institutions such as the World Bank issued more than HK$30 billion of Hong Kong dollar debt, and the hedge funds borrowed large amounts of Hong Kong dollars and held on to them.[^yam]

If they sold those Hong Kong dollars all at once, interest rates would jump, as they had in October, and the stock market would fall. The futures would pay. For that the funds did not need the peg to break, only for its defence to work as it had in October.

By then the Asian crisis had reached Hong Kong's own economy. Property prices were falling and the economy was shrinking. On 13 August the Hang Seng closed at its lowest level of the crisis, three-fifths below its peak of August 1997, a few weeks after the handover from Britain to China.

## Ten Trading Days of Buying

The government chose to fight in the stock market itself. Every day from 14 August it bought shares and futures, as much as it took to hold the index up and make the short sellers pay. On the last day, 28 August, when the August futures came due, the stock exchange traded a record HK$79 billion of shares, with the Monetary Authority, in Chan's words, "almost being the only buyer in town". Over the ten days the Exchange Fund spent HK$118 billion, about US$15 billion and close to a fifth of everything it owned.[^chan18] The index went up as it bought:

{% capture code_hsi %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^HSI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1997-01-01", end_date="2025-12-31", enforce_source="YahooFinance")

hang_seng = toolkit.get_historical_data()["Close"]["^HSI"]

# leave out the holidays, on which the series repeats the previous close
hang_seng = hang_seng[hang_seng.diff() != 0]
daily = hang_seng.loc["1997-01-01":"1999-12-31"]

# the last close of each month
hang_seng.index = hang_seng.index.to_timestamp()
monthly = hang_seng.resample("ME").last()
```
{% endcapture %}
{% include ft-chart.html id="hki-hsi" src="/assets/data/article-charts.json" label="Hang Seng Index, daily closes from 1997 to 1999 and month-end closes from 1997 to 2025" code=code_hsi mcp="What were the daily closes of the Hang Seng Index (^HSI) from 13 August to 30 September 1998, by how much did it rise from 13 August to 28 August 1998, and what was its close on 31 December 2025?" %}

**While the government bought, the Hang Seng rose 18%.**

The reaction abroad was harsh. Yam told an audience in Singapore that October that Milton Friedman, the economist who had praised Hong Kong more than any other, "thought that we had simply gone crazy". Alan Greenspan, the chairman of the Federal Reserve, told Congress he did not think it a wise effort to "jack up" a stock market.[^yam]

The buying did not settle things by itself. On the first trading day after it stopped, the index fell 7%, as Wall Street sank in the weeks after [Russia's default](/articles/russia-1998-default). It never went back to the low of mid-August, though. In early September the Monetary Authority added seven technical measures, among them a promise to convert the banks' Hong Kong dollars into US dollars at a fixed rate, which made it much harder to squeeze interest rates the way the funds had.[^measures] Then the Federal Reserve cut its rate in the autumn, after the [near-collapse of LTCM](/articles/ltcm-collapse-1998), and by the end of October the speculators had closed their positions and left.[^chan18] In October alone the index rose by more than a quarter. The data shows when this happened, and it can't say how much of it the buying did. My reading is that the purchases took away the funds' easy profit, and the currency measures and the turn in world markets did the rest.

## Selling the Shares Back to the Public

After August the government owned a large part of the Hong Kong stock market. Analysts estimated it held around a third of the free-floating shares of the 33 companies.[^chan18] Some critics said it was nationalising the largest companies through the back door. To answer that, the Monetary Authority put the shares in a company of their own, Exchange Fund Investment Limited, with a former Chief Justice as its chairman.

In November 1999 it began to sell them through the Tracker Fund of Hong Kong, a fund that simply holds the Hang Seng shares. The first sale raised HK$33.3 billion, at the time the largest public offering in Asia outside Japan, and smaller sales followed until 2002.[^chan18] By November 1999 the index stood almost twice as high as on the day the buying began, so the shares were sold back for much more than they had cost.

Where the Hang Seng stands later is in the second tab of the chart above. It reached its highest month-end close in January 2018, and on 31 December 2025 it closed at about 25,600, almost four times its low of August 1998.

## Then and Now: China's 2015 Rescue Could Not Hold Shanghai Up

In the summer of 2015 China's government tried the same thing on a far larger stock market. Shares in Shanghai had more than doubled in a year, much of it on borrowed money, and from mid-June they fell fast. Over the weekend of 4 and 5 July, 21 brokers promised to put at least 120 billion yuan into shares and not to sell while the index was below 4,500.[^fortune] State-backed institutions led by the China Securities Finance Corporation began to buy as well, and they came to be known as the "national team".[^caixin]

Set side by side, the two rescues went very different ways:

{% capture code_paths %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^HSI", "000001.SS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-06-01", end_date="2015-12-31", enforce_source="YahooFinance")

closes = toolkit.get_historical_data()["Close"]

def path(close, start):
    # trading days from the last close before the buying, that close = 100
    close = close.loc[start:].dropna()
    close = close[close.diff() != 0].iloc[:61]
    return (close / close.iloc[0] * 100).reset_index(drop=True)

paths = pd.DataFrame({
    "Hang Seng 1998": path(closes["^HSI"], "1998-08-13"),
    "Shanghai 2015": path(closes["000001.SS"], "2015-07-03"),
})
```
{% endcapture %}
{% include ft-chart.html id="hki-paths" src="/assets/data/article-charts.json" label="Hang Seng Index from 13 August 1998 and Shanghai Composite from 3 July 2015, by trading days, the last close before the buying = 100" code=code_paths mcp="What were the daily closes of the Hang Seng Index (^HSI) for the 60 trading days after 13 August 1998, and of the Shanghai Composite (000001.SS) for the 60 trading days after 3 July 2015, each as a percentage of its close on that first day?" %}

**Sixty trading days after the buying began, the Hang Seng was about half higher and the Shanghai Composite almost a fifth lower.**

The comparison is not fair to China in every way. Hong Kong bought after the index had lost three-fifths of its value, when shares were cheap. Shanghai was less than a third below its peak when the national team stepped in, and in August the yuan's [surprise devaluation](/articles/china-devaluation-2015) set off a second fall. But the two rescues also faced different sellers. In Hong Kong a few funds held large short positions that had to be closed by a known date, and a buyer with deep pockets could make that expensive. In China millions of investors wanted out of shares they had bought on credit, and no buyer could stand in for all of them for long.

For a professional, the question when a government says it will support a market is who is selling, and whether those sellers have to buy back. Short interest, open positions in index futures and the interbank rate showed it in Hong Kong. Margin debt and the share of trading on borrowed money showed it in China.

[^chan11]: [Norman Chan, "Asian Financial Crisis: The Battle to Defend Hong Kong's Financial Stability", HKMA inSight, 11 September 2019](https://www.hkma.gov.hk/eng/news-and-media/insight/2019/09/20190911/){:target="_blank"}
[^yam]: [Joseph Yam, "Defending Hong Kong's monetary stability", speech in Singapore, 14 October 1998, BIS Review 85/1998](https://www.bis.org/speeches/19981027-mr-yam-speaks-defending-hong-kongs-monetary-stability-central-bank-articles-and-speeches-14-oct-98.pdf){:target="_blank"}
[^ar97]: [Hong Kong Monetary Authority, Annual Report 1997, chapter 5](https://www.hkma.gov.hk/eng/publications-and-research/annual-report/1997/ch05.shtml){:target="_blank"}
[^chan18]: [Norman Chan, "Asian Financial Crisis: Difficult Decisions in the Disposal of Shares After Stock Market Operation", HKMA inSight, 18 September 2019](https://www.hkma.gov.hk/eng/news-and-media/insight/2019/09/20190918/){:target="_blank"}
[^measures]: [Hong Kong Monetary Authority, "Strengthening of Currency Board Arrangements in Hong Kong", press release, 5 September 1998](https://www.hkma.gov.hk/eng/news-and-media/press-releases/1998/09/980905/){:target="_blank"}
[^caixin]: [Caixin Global, "Caixin Explains: How a Stock Market Crash Created China's 'National Team'", 19 October 2018](https://www.caixinglobal.com/2018-10-19/caixin-explains-how-a-stock-market-crash-created-chinas-national-team-101337087.html){:target="_blank"}
[^fortune]: [Fortune (Reuters), "China brokers to buy stocks to rescue shaky market", 4 July 2015](https://fortune.com/2015/07/04/china-to-buy-stocks-to-prop-shaky-market/){:target="_blank"}

### Data and method

**Source:** the daily closes of the Hang Seng Index from January 1997 to December 2025 and of the Shanghai Composite from July to October 2015 are from Yahoo Finance. The Hong Kong dollar per US dollar, daily from 1981 to 2025, is from the Bank for International Settlements' US dollar exchange rates. The amounts of the intervention, the turnover on 28 August 1998, the size of the Tracker Fund sale and the overnight interbank rate of October 1997 come from the Hong Kong Monetary Authority (Chan 2019 and the 1997 annual report).

**How the series is built:** the Hang Seng and the Shanghai Composite are price indices without dividends. The BIS series is the price of one US dollar in Hong Kong dollars at the end of each trading day.

**What I did to it:** I left out the days on which the index series repeats the previous close, which are holidays, so that the Then and Now chart counts trading days. The month-end tab takes the last close of each month, and the long exchange rate tab the average of the daily rates in each month. In the Then and Now chart each index is set to 100 at its last close before the buying: 13 August 1998 in Hong Kong and 3 July 2015 in Shanghai.

**Limits:** the charts show the timing of the intervention and of the recovery, not how much of the recovery the buying caused: the currency measures of September 1998, the Fed's rate cuts and the end of the Russian and LTCM turmoil came in the same weeks. The interbank rate, where the attacks showed most, is not in the Toolkit for 1997 and 1998, so the 280% figure is the Monetary Authority's.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices and the BIS exchange rates directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Charles Goodhart and Lu Dai, "[Intervention to Save Hong Kong: The Authorities' Counter-Speculation in Financial Markets](https://econpapers.repec.org/RePEc:oxp:obooks:9780199261109){:target="_blank"}" (Oxford University Press, 2003), the full account of the operation with the futures positions. Joseph Yam, "[Defending Hong Kong's monetary stability](https://www.bis.org/speeches/19981027-mr-yam-speaks-defending-hong-kongs-monetary-stability-central-bank-articles-and-speeches-14-oct-98.pdf){:target="_blank"}" (BIS Review, 1998), the Monetary Authority's own case, made two months later. Norman Chan, "[Difficult Decisions in the Disposal of Shares After Stock Market Operation](https://www.hkma.gov.hk/eng/news-and-media/insight/2019/09/20190918/){:target="_blank"}" (HKMA, 2019), on how the shares were sold.

{% include ft-charts-script.html %}
