---
title: "Fukushima and the Yen: A Disaster That Made It Stronger"
seo_title: "Fukushima 2011 and the Yen: The Record and the G7 Intervention"
date: 2035-01-02 15:00:00 +0100
last_modified_at: 2035-01-02
permalink: /articles/fukushima-earthquake-yen-2011
excerpt: "Six days after the earthquake of March 2011 a dollar bought fewer yen than ever before, about 5% fewer than the day before the disaster. A joint G7 intervention pushed the yen back, but by October it set a new record."
description: "After the 2011 Fukushima earthquake the yen rose to a record: a dollar bought 5% fewer yen in a week. How the G7 intervention of 18 March pushed it back."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In March 2011 Japan lived through an earthquake, a tsunami and a nuclear accident in a single week. Its currency went the other way to what most people would expect."
cover:
  image: /assets/images/articles/fukushima-earthquake-yen-2011/cover.jpg
  alt: "An aerial photograph taken from a helicopter over the flooded coast near Sendai, with water covering fields and roads, a second helicopter flying low and a large column of black smoke rising over the port."
  credit: "SH-60 helicopter over the port of Sendai, 12 March 2011, U.S. Navy, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:SH-60B_helicopter_flies_over_Sendai.jpg"
  position: "45% 55%"
  creator: "United States Navy"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At 2.46 in the afternoon of Friday 11 March 2011 an earthquake of magnitude 9.0 struck off the coast of north-eastern Japan. The tsunami that followed swept away whole towns along the coast of Tohoku, and about 18,000 people died or were never found.[^npa] At the Fukushima Daiichi nuclear plant the wave cut the power and the cooling, and over the next three days the cores of three reactors largely melted.[^wna]

A disaster of that size would be expected to weaken a country's currency. The yen did the opposite: within a week a dollar bought fewer yen than ever before, and it took the central banks of the G7 acting together to push it back. I follow those weeks in the daily exchange rates of the Bank for International Settlements and the closing prices of the Tokyo stock market, from January to May 2011, and compare them with the summer of 2024, when the yen jumped once more.

## The Yen Hit a Record Six Days After the Quake

The yen was already strong before the earthquake. Japan's interest rates had been close to zero for years, and a dollar had cost less than 85 yen for most of the previous autumn. In the days after 11 March it moved on what traders expected Japanese investors to do next. The price of a dollar in yen fell for five trading days in a row:

{% capture code_march %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2011-01-01", end_date="2011-05-31")

# yen per US dollar, daily, from the Bank for International Settlements
rates = economics.get_exchange_rates(period="daily")
yen = rates["Japan"].dropna().loc["2011-01-03":"2011-05-31"]
```
{% endcapture %}
{% include ft-chart.html id="fky-march" src="/assets/data/article-charts.json" label="Japanese yen per US dollar, daily, January to May 2011" code=code_march mcp="Using the Bank for International Settlements daily exchange rates, how many Japanese yen did one US dollar buy on each trading day from 3 January to 31 May 2011, and on which day was it lowest?" %}

**On 17 March a dollar bought about 79 yen, some 5% fewer than on the day before the earthquake.**

The Federal Reserve Bank of New York gave two reasons in its report on those weeks.[^nyfed] The first was the memory of Kobe. After the earthquake there in January 1995 the yen had risen for three months, and traders expected Japanese companies to sell their foreign assets again and bring the money home to pay for the damage. The second was a group of Japanese households that had bought foreign currencies with borrowed money. When the yen rose, their brokers asked for more money, and many had to close their positions by buying yen, which pushed it up further.

For the first reason nobody had to bring any money home yet. It was enough that traders expected others to do so and bought yen ahead of them. On the night of 16 to 17 March the yen rose further within a few hours than the daily rate shows.

## Shares Lost a Sixth in Two Days

The quake struck a quarter of an hour before the Tokyo market closed on Friday. The selling came on Monday and Tuesday, when the news from Fukushima got worse with every explosion at the plant. The Bank of Japan put large amounts of money into the banking system on Monday and added about 5 trillion yen to its asset purchases, mostly of company debt and some shares, to stop the fall from spreading to firms and households.[^boj11] It made little difference in the first two days:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^N225", "9501.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2011-01-01", end_date="2011-05-31", benchmark_ticker=None)

closes = toolkit.get_historical_data()["Close"]

# both with the close of 10 March 2011, the day before the earthquake, = 100
spring = closes.loc["2011-03-01":"2011-05-31"]
indexed = spring / spring.loc["2011-03-10"] * 100
```
{% endcapture %}
{% include ft-chart.html id="fky-shares" src="/assets/data/article-charts.json" label="Nikkei 225 and Tokyo Electric Power, daily, January to May 2011" code=code_shares mcp="What were the daily closing prices of the Nikkei 225 (^N225) and Tokyo Electric Power (9501.T) from 1 March to 31 May 2011, and how far had each fallen by 15 March and by 31 May from the close of 10 March 2011?" %}

**The Nikkei 225 fell by about a sixth on the Monday and Tuesday after the earthquake.**

On the Tuesday alone it lost more than a tenth, one of the worst days in its history. Most of that came back quickly: by the end of May the index was about 7% below where it stood the day before the earthquake. The shares of Tokyo Electric Power, the company that ran Fukushima Daiichi, did not come back. Investors could see that the costs of the accident would fall on the company, and by the end of May its shares had lost about 85% of their value. At the end of 2025 they were at less than a third of their price on the day before the earthquake.

## The G7 Pushed the Yen Back, for a While

For Japan a stronger yen came at a bad moment. It made the goods of its exporters dearer abroad while factories in the north-east stood still and the country had to pay for the rebuilding. On 17 March the finance ministers and central bank governors of the G7 announced that the United States, the United Kingdom, Canada and the European Central Bank would join Japan the next day "in concerted intervention in exchange markets".[^g7] Each central bank sold yen at the start of its own trading day. The rest of the year shows how long that worked:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2011-01-01", end_date="2025-12-31")

rates = economics.get_exchange_rates(period="daily")
yen = rates["Japan"].dropna()

# 2011, and 2011 to 2025
year_2011 = yen.loc["2011-01-03":"2011-12-30"]
since_2011 = yen.loc["2011-01-03":"2025-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="fky-after" src="/assets/data/article-charts.json" label="Japanese yen per US dollar, daily, 2011 and 2011 to 2025" code=code_after mcp="Using the Bank for International Settlements daily exchange rates, how many Japanese yen did one US dollar buy on each trading day of 2011, what was the lowest rate of 2011, and what was the average rate in December 2025?" %}

**By the end of October the yen was at a new record, stronger than on the worst day of March.**

On the day of the intervention a dollar bought about 3% more yen, and by early April the rate was back above 85. Then the yen crept up again. The worries of the summer, about the debt of the euro area and the rating of the United States, sent money looking for safety, and the yen was one of the few places it went. Japan's Ministry of Finance sold yen on its own on 4 August and again on 31 October, the second time about 8 trillion yen in one day, more than on any earlier day in its records.[^mof] The other G7 countries did not join. On 28 October a dollar bought less than 76 yen.

The joint intervention calmed the market for a few months, and the yen kept its strength for almost two years. A dollar did not cost more than 85 yen again until the end of 2012, after Shinzo Abe won the election of December 2012 promising to end deflation with far looser money. A new governor at the Bank of Japan followed in the spring of 2013 [and carried out that plan](/articles/abenomics). That made holding yen less attractive for a long time, which the ministry's sales of yen had not done.

In December 2025 a dollar bought about 156 yen on average, twice as many as on 17 March 2011.

## Then and Now: In the Summer of 2024 the Yen Jumped Again

In 2024 the yen started from the other end. After years of near-zero rates in Japan and much higher rates elsewhere, the yen was at its weakest in almost four decades, and investors around the world [borrowed in yen to buy assets that paid more](/articles/currency-carry-trade-returns). The ministry had bought yen to support it in late April and again in July 2024. On 31 July the Bank of Japan raised its policy rate to around 0.25%.[^boj24] Days later weak figures from the United States set off the selling, and the trades built on cheap yen were closed all at once.[^bis] The start was much like March 2011, with many investors having to buy yen at the same moment, but what followed was different:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="2011-01-01", end_date="2024-12-31")

rates = economics.get_exchange_rates(period="daily")
yen = rates["Japan"].dropna()

toolkit = Toolkit(["^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2011-01-01", end_date="2024-12-31", benchmark_ticker=None)

nikkei = toolkit.get_historical_data()["Close"].dropna()

# 40 trading days from 10 March 2011 and from 11 July 2024, that day = 100
yen_2011 = yen.loc["2011-03-10":].iloc[:41]
yen_2024 = yen.loc["2024-07-11":].iloc[:41]
nikkei_2011 = nikkei.loc["2011-03-10":].iloc[:41]
nikkei_2024 = nikkei.loc["2024-07-11":].iloc[:41]

yen_paths = {"2011": (yen_2011 / yen_2011.iloc[0] * 100).values, "2024": (yen_2024 / yen_2024.iloc[0] * 100).values}
nikkei_paths = {"2011": (nikkei_2011 / nikkei_2011.iloc[0] * 100).values, "2024": (nikkei_2024 / nikkei_2024.iloc[0] * 100).values}
```
{% endcapture %}
{% include ft-chart.html id="fky-then-now" src="/assets/data/article-charts.json" label="Yen per dollar and Nikkei 225 by trading days from 10 March 2011 and 11 July 2024" code=code_then_now mcp="How many Japanese yen did one US dollar buy, using the Bank for International Settlements daily exchange rates, and what was the daily close of the Nikkei 225 (^N225), on each trading day from 10 March to 12 May 2011 and from 11 July to 9 September 2024?" %}

**From 11 July to 5 August 2024 a dollar lost about 12% against the yen, and on 5 August the Nikkei 225 fell 12% in a day.**

That was a larger fall than on the Tuesday after the earthquake, and it came without a disaster of any kind. In 2011 the rise of the yen was undone within weeks once the G7 had stepped in. In 2024 nobody sold yen to push it back, and most of the rise held for the two months after. The mechanism was the one the New York Fed described in 2011. When Japanese money comes home, or when traders who borrowed in yen have to pay it back, they all buy yen at the same moment, and shares fall as they sell what they bought with it. This time the Nikkei won back a tenth the next day. The Nikkei 225 ended 2025 at about 50,000, almost five times its close on the day before the earthquake.

To see the next jump in the yen coming, I would watch the gap between Japanese and American interest rates and the size of the bets against the yen. Next to that, the news from Japan itself mattered less in both episodes than how many investors would have to buy yen at the same time.

[^npa]: [National Police Agency of Japan, Damage Situation and Police Countermeasures associated with the 2011 Tohoku district, off the Pacific Ocean Earthquake](https://www.npa.go.jp/news/other/earthquake2011/pdf/higaijokyo_e.pdf){:target="_blank"}
[^wna]: [World Nuclear Association, Fukushima Daiichi Accident](https://world-nuclear.org/information-library/safety-and-security/safety-of-plants/fukushima-daiichi-accident){:target="_blank"}
[^nyfed]: [Federal Reserve Bank of New York, Treasury and Federal Reserve Foreign Exchange Operations, January-March 2011](https://www.newyorkfed.org/medialibrary/media/newsevents/news/markets/2011/fxq111.pdf){:target="_blank"}
[^boj11]: [Bank of Japan, Enhancement of Monetary Easing, 14 March 2011](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2011/k110314a.pdf){:target="_blank"}
[^g7]: [U.S. Department of the Treasury, Statement of G-7 Finance Ministers and Central Bank Governors, 17 March 2011](https://home.treasury.gov/news/press-releases/tg1110){:target="_blank"}
[^mof]: [Ministry of Finance Japan, Foreign Exchange Intervention Operations](https://www.mof.go.jp/english/policy/international_policy/reference/feio/index.html){:target="_blank"}
[^boj24]: [Bank of Japan, Change in the Guideline for Market Operations, 31 July 2024](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2024/k240731a.pdf){:target="_blank"}
[^bis]: [Matteo Aquilina, Marco Lombardi, Andreas Schrimpf and Vladyslav Sushko, "The market turbulence and carry trade unwind of August 2024", BIS Bulletin No 90, 2024](https://www.bis.org/publ/bisbull90.htm){:target="_blank"}

### Data and method

**Source:** the US dollar exchange rates of the Bank for International Settlements, daily, the yen from 1994 to 2025. The daily closes of the Nikkei 225 and of Tokyo Electric Power from FinancialModelingPrep, 2010 to 2025. The days of intervention and the amounts come from the records of Japan's Ministry of Finance.

**How the series is built:** the exchange rate is the number of yen one dollar buys, one rate per trading day, so it does not show the highs and lows within a day. The Nikkei 225 is a price index of 225 large companies listed in Tokyo, without dividends.

**What I did to it:** in the second tab of the share chart I set the Nikkei 225 and Tokyo Electric Power to 100 at their close of 10 March 2011, the day before the earthquake. For the comparison with 2024 I took 40 trading days from 10 March 2011 and from 11 July 2024, the last day before the yen began to rise, with that day set to 100. The exchange rates and the Tokyo market do not have quite the same trading days, so the days in the two tabs can differ by one or two.

**Limits:** the data shows when the yen and the shares moved, not who bought and sold. The reasons for the rise of the yen come from the New York Fed's report and the BIS study of 2024 and are their reading, and mine, not something these series prove. A daily rate misses the night of 16 to 17 March 2011, when the yen moved most.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both the exchange rates and the share prices ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** the Federal Reserve Bank of New York's "[Treasury and Federal Reserve Foreign Exchange Operations, January-March 2011](https://www.newyorkfed.org/medialibrary/media/newsevents/news/markets/2011/fxq111.pdf){:target="_blank"}", for the markets in the week of the earthquake and how the intervention was carried out. Aquilina, Lombardi, Schrimpf and Sushko, "[The market turbulence and carry trade unwind of August 2024](https://www.bis.org/publ/bisbull90.htm){:target="_blank"}" (BIS Bulletin No 90, 2024), on how large the bets on a weak yen were and how they were closed.

{% include ft-charts-script.html %}
