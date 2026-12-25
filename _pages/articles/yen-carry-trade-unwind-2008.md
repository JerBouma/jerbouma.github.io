---
title: "The 2008 Yen Carry Trade Unwind: Down 46% in Three Months"
seo_title: "The 2008 Yen Carry Trade Unwind: How It Happened and Why"
date: 2035-06-05 15:00:00 +0200
last_modified_at: 2035-06-05
permalink: /articles/yen-carry-trade-unwind-2008
excerpt: "Between July and late October 2008 the Australian dollar lost 46% of its value against the yen, about seven years of the interest it paid over Japan in three months. Japanese savers who had bought it with borrowed money were forced out at the same time."
description: "The 2008 yen carry trade unwind: why Japanese savers borrowed yen to buy Australian dollars, and how that currency lost 46% against the yen in three months."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For years Japanese savers earned almost nothing at home and far more abroad, as long as the exchange rate held. In the autumn of 2008 it didn't, and they all had to leave at once."
cover:
  image: /assets/images/articles/yen-carry-trade-unwind-2008/cover.jpg
  alt: "The grey tower of the Reserve Bank of Australia's head office in Martin Place, Sydney, seen from below against a clear blue sky, with rows of narrow windows on two sides."
  credit: "Reserve Bank of Australia building, Martin Place, Sydney, 27 November 2008, Danausi, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:RBA_Building.jpg"
  position: "50% 50%"
  creator: "Danausi"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2007 and 2008 a large number of people in Japan traded currencies from home, in the evening, through an online account. They put down a deposit in yen, borrowed several times as much, and bought Australian or New Zealand dollars with it. A yen deposit at a Japanese bank paid close to nothing, while an Australian one paid around 7% a year. Traders in London and New York called them 'Mrs Watanabe', after a common Japanese surname.

What happened when the exchange rate turned against them? In the three months after July 2008 the Australian dollar lost almost half its value against the yen, and the people who held it with borrowed money were forced to sell at the same time, which pushed it down further. Borrowing a currency with a low interest rate to buy one with a high rate is called the carry trade, and the autumn of 2008 is its best-known crash. I follow it in the daily exchange rates and central bank policy rates of the Bank for International Settlements, from 2006 to 2009, and compare it with two smaller shakeouts, in the summer of 2007 and the summer of 2024.

## Japan Paid Almost Nothing and Australia About 7%

The Bank of Japan had kept its policy rate, the short-term interest rate a central bank sets, at or close to zero since the late 1990s, to fight falling prices. Australia's economy ran hot on the mining boom, and its central bank raised rates step by step until early 2008. The gap between the two was the reward for the trade:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2006-01-01", end_date="2025-12-31")

# policy rates by country, daily, from the Bank for International Settlements
rates = economics.get_central_bank_policy_rate(period="daily")
rates = rates[["Australia", "Japan", "United States"]].ffill() * 100

# the Japanese series starts on 9 March 2006
short = rates.loc["2006-03-09":"2009-12-31"]
long = rates.loc["2006-03-09":"2025-12-31"]
gap = rates["Australia"] - rates["Japan"]
```
{% endcapture %}
{% include ft-chart.html id="ycu-rates" src="/assets/data/article-charts.json" label="Central bank policy rates of Australia, Japan and the United States, daily, 2006 to 2025" code=code_rates mcp="Using the Bank for International Settlements daily central bank policy rates, what were the policy rates of Australia, Japan and the United States from March 2006 to December 2009, and what was the gap between Australia and Japan in July 2008, April 2009 and December 2025?" %}

**In July 2008 the Australian rate was 7.25% and the Japanese rate 0.5%, a gap of almost seven percentage points a year.**

Japanese households held a great deal of savings, and they reached for that gap in several ways. Next to the margin accounts, banks and brokers sold them bonds in Australian and New Zealand dollars. The margin accounts were the ones that mattered for the crash, because the positions in them were held with borrowed money and could be closed within seconds. A study by the Reserve Bank of Australia found that their bets on foreign currencies peaked at about $45 billion in August 2007, with large positions in the Australian and New Zealand dollars, and that the average position was six to eight times the size of the deposit behind it.[^rba09] Hedge funds and banks abroad ran the same trade.

The trade pays as long as the exchange rate stays roughly where it is. With a position six times the deposit, a fall of a sixth in the Australian dollar is enough to lose all of it, and seven percentage points of interest a year don't make up for that. [Over long periods](/articles/currency-carry-trade-returns) the interest has won, but the losses have come in a few sharp episodes.

## The Australian Dollar Lost Almost Half Its Value in Yen

The first warning came in the summer of 2007, when the American mortgage market began to break. On 9 August 2007 the French bank BNP Paribas froze three of its funds that held American mortgage debt, and by the middle of August an Australian dollar bought about a sixth fewer yen than in July. Japanese margin traders cut their positions to less than half in that month.[^rba09] By the autumn the rate had come most of the way back, and again by the summer of 2008, and many traders came back with it. The real break came after Lehman Brothers failed in September 2008:

{% capture code_aud %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2025-12-31")

# yen per US dollar and Australian dollars per US dollar, daily, from the Bank for International Settlements
rates = economics.get_exchange_rates(period="daily")
rates = rates[["Japan", "Australia"]].dropna()

# yen per Australian dollar
aud = rates["Japan"] / rates["Australia"]

crisis = aud.loc["2006-01-02":"2009-12-31"]
since_2006 = aud.loc["2006-01-02":"2025-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="ycu-aud" src="/assets/data/article-charts.json" label="Japanese yen per Australian dollar, daily, 2006 to 2025" code=code_aud mcp="Using the Bank for International Settlements daily exchange rates, how many Japanese yen and how many Australian dollars did one US dollar buy on each trading day from January 2006 to December 2009, what is the yen per Australian dollar that follows from them, on which days in 2008 was it highest and lowest, and what was its average in December 2025?" %}

**From its high in July 2008 to 27 October the Australian dollar lost 46% against the yen, about seven years of the extra interest it paid, in three months.**

October 2008 was the month in which banks stopped lending to each other and stock markets fell around the world. Everyone who had borrowed to hold something had to sell it, and the yen trades were among the easiest to close. On 24 October the Australian dollar lost about a tenth of its value in yen in a single day, the worst day in this data from 2005 to 2025. The Reserve Bank of Australia found the market so disorderly on several days that month that it used its foreign reserves to buy Australian dollars.[^smp] On 27 October, the low of that year, the finance ministers and central bank governors of the G7 put out a statement of three sentences, with one about Japan's currency: "We are concerned about the recent excessive volatility in the exchange rate of the yen and its possible adverse implications for economic and financial stability."[^g7]

In early February 2009 the Australian dollar bought slightly fewer yen than at the October low, and it took until the spring of 2013, after the Bank of Japan [began its far looser policy under Abenomics](/articles/abenomics), for it to pass its level of July 2008 again.

In December 2025 an Australian dollar bought about 104 yen on average, almost twice as many as at the low of October 2008 and close to where it stood before the crash.

## The Yen Rose and the Australian Dollar Fell

The fall in yen had two parts. The yen itself rose, because Japanese investors and foreign traders who had borrowed yen had to buy it back. Next to that, the Australian dollar fell against almost every currency, including the US dollar, as the prices of the coal and iron ore Australia sells dropped with the world economy, and as investors left the currency as an easy way to raise cash.[^smp] For someone in Tokyo who had borrowed yen to hold Australian dollars, both parts hit at once:

{% capture code_three %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2008-07-01", end_date="2009-03-31")

rates = economics.get_exchange_rates(period="daily")
rates = rates[["Japan", "Australia", "New Zealand"]].dropna().loc["2008-07-21":"2009-03-31"]

# each currency in yen, and the Australian dollar in US dollars, 21 July 2008 = 100
in_yen = {
    "Australian dollar": rates["Japan"] / rates["Australia"],
    "New Zealand dollar": rates["Japan"] / rates["New Zealand"],
    "US dollar": rates["Japan"],
}
indexed = {name: series / series.iloc[0] * 100 for name, series in in_yen.items()}
aud_in_usd = 1 / rates["Australia"]
indexed["Australian dollar in US dollars"] = aud_in_usd / aud_in_usd.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="ycu-three" src="/assets/data/article-charts.json" label="Australian dollar, New Zealand dollar and US dollar in yen, daily, 21 July 2008 to 31 March 2009" code=code_three mcp="Using the Bank for International Settlements daily exchange rates of the yen, the Australian dollar and the New Zealand dollar against the US dollar, by how much had the Australian dollar, the New Zealand dollar and the US dollar fallen in yen between 21 July 2008 and 27 October 2008, and by how much had the Australian dollar fallen against the US dollar?" %}

**The US dollar lost about 13% against the yen in those three months, while the Australian dollar lost about 37% against the US dollar.**

Most of the loss was the Australian dollar itself, and the yen's rise was the smaller part. So the crash was about more than one group of investors in Tokyo. Australia's export prices and its interest rate were both about to fall, and the carry trade made that fall faster and deeper. The New Zealand dollar, the other favourite of Japanese margin traders, lost about 38% in yen over the same weeks.

## Then and Now: In 2007 and 2024 the Interest Gap Stayed

Carry trades have been shaken out more than once since. In the summer of 2024 the yen was at its weakest in almost four decades, and investors around the world had again borrowed it to buy currencies and assets that paid more. From the middle of July the yen began to rise as these trades were closed. On 31 July 2024 the Bank of Japan raised its policy rate, and two days later weak American jobs figures brought the sharpest part of the selling.[^bis] By 5 August an Australian dollar bought about a sixth fewer yen than in mid-July, the same size of fall as in August 2007:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2007-01-01", end_date="2025-01-31")

rates = economics.get_exchange_rates(period="daily")
rates = rates[["Japan", "Australia"]].dropna()

aud = rates["Japan"] / rates["Australia"]

# 130 trading days from the highest close before each fall, that day = 100
paths = {}
for year, high in {"2007": "2007-07-20", "2008": "2008-07-21", "2024": "2024-07-11"}.items():
    path = aud.loc[high:].iloc[:131]
    paths[year] = (path / path.iloc[0] * 100).values
```
{% endcapture %}
{% include ft-chart.html id="ycu-then-now" src="/assets/data/article-charts.json" label="Yen per Australian dollar by trading days from the highs of July 2007, July 2008 and July 2024" code=code_then_now mcp="Using the Bank for International Settlements daily exchange rates, what was the yen per Australian dollar (yen per US dollar divided by Australian dollars per US dollar) on each trading day for 130 trading days from 20 July 2007, from 21 July 2008 and from 11 July 2024, and how far was it below the first day at its lowest point each time?" %}

**In 2007 and 2024 the Australian dollar lost about a sixth in yen and then won part of it back, while in 2008 it kept falling for three months.**

My reading of the difference is the interest gap. In 2007 and 2024 the extra interest on Australian dollars stayed, so once the forced selling was done the trade paid again and buyers came back. In 2007 that lasted only until the new turmoil of January 2008 took the rate back down close to its August low. In 2008 the reason for the trade disappeared as well. The Reserve Bank of Australia cut its rate from 7.25% to 3% between September 2008 and April 2009, and the Bank of Japan went from 0.5% to 0.1%, so the gap shrank from almost seven percentage points to under three. The data shows the timing, not the cause, and in 2008 the world economy fell with it, which neither 2007 nor 2024 had.

At the end of 2025 the gap between the Australian and the Japanese policy rate was a little under three percentage points, less than half of what it was in July 2008. To see the next unwind coming, I would watch that gap first. Next to that, the published positions of Japanese margin traders and of speculators in yen futures in Chicago show how many would have to buy yen at the same moment if it turned.

[^rba09]: [Andrew Zurawski and Patrick D'Arcy, "Japanese Retail Investors and the Carry Trade", Reserve Bank of Australia Bulletin, March 2009](https://www.rba.gov.au/publications/bulletin/2009/mar/1.html){:target="_blank"}
[^smp]: [Reserve Bank of Australia, Statement on Monetary Policy, November 2008, International and Foreign Exchange Markets](https://www.rba.gov.au/publications/smp/2008/nov/intl-fx-mkts.html){:target="_blank"}
[^g7]: [Statement of G7 Finance Ministers and Central Bank Governors, 27 October 2008 (G7 Information Centre, University of Toronto)](https://g7.utoronto.ca/finance/fm081027.htm){:target="_blank"}
[^bis]: [Matteo Aquilina, Marco Lombardi, Andreas Schrimpf and Vladyslav Sushko, "The market turbulence and carry trade unwind of August 2024", BIS Bulletin No 90, 2024](https://www.bis.org/publ/bisbull90.htm){:target="_blank"}

### Data and method

**Source:** the US dollar exchange rates and the central bank policy rates of the Bank for International Settlements, daily, 2005 to 2025 (the Japanese policy rate from March 2006).

**How the series is built:** the exchange rates are the number of units of each currency that one US dollar buys, one rate per trading day. The policy rates are the rates each central bank sets, on the days they took effect, which is usually the day after the decision.

**What I did to it:** the yen per Australian dollar and per New Zealand dollar are the yen per US dollar divided by the other currency per US dollar on the same day. Days on which one of the rates is missing are left out. The policy rates are carried forward over days without a value, such as holidays. For the comparison of 2007, 2008 and 2024 each path starts at the highest close before the fall, set to 100, and runs for 130 trading days. The "seven years" of interest is the fall from July to October 2008 divided by the gap between the policy rates in July 2008; it leaves out compounding and the actual deposit rates investors earned.

**Limits:** a policy rate is not what a margin trader or a fund earned or paid, which depended on the broker and the market rates of the day. The data shows the exchange rates and the rates, not who bought and sold. The role of Japanese households comes from the Reserve Bank of Australia's study, and the reasons for the fall are its reading, and mine, not something these series prove.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both the exchange rates and the policy rates ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Brunnermeier, Nagel and Pedersen, "[Carry Trades and Currency Crashes](https://www.nber.org/papers/w14473){:target="_blank"}" (NBER Working Paper 14473, 2008), on why currencies with high interest rates tend to fall suddenly and far. Galati, Heath and McGuire, "[Evidence of carry trade activity](https://www.bis.org/publ/qtrpdf/r_qt0709e.htm){:target="_blank"}" (BIS Quarterly Review, September 2007), on how large the positions were in the run-up to the first shakeout.

{% include ft-charts-script.html %}
