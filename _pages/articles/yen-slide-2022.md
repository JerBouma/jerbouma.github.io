---
title: "The 2022 Yen Slide and Japan's First Intervention Since 1998"
seo_title: "Yen 2022 Intervention: Why Japan Bought Yen at 145 and 152"
date: 2036-08-12 15:00:00 +0200
last_modified_at: 2036-08-12
permalink: /articles/yen-slide-2022
excerpt: "In 2022 the Federal Reserve raised rates seven times while the Bank of Japan kept its rate below zero. The yen fell to its weakest against the dollar since 1990, and in September Japan bought yen for the first time in 24 years."
description: "The 2022 yen slide explained: how the gap between US and Japanese interest rates pushed the yen to 152 per dollar and why Japan intervened in September and October 2022."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 2022 almost every central bank raised interest rates to fight inflation. Japan's did not, and the price of that choice showed up in the yen."
cover:
  image: /assets/images/articles/yen-slide-2022/cover.jpg
  alt: "The grey, six-storey building of Japan's Ministry of Finance in Kasumigaseki, Tokyo, with a stone entrance of three arches, trees and a wide road in front of it under a clear blue sky."
  credit: "Ministry of Finance, Tokyo, Boubloub, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Tokyo_MOF.jpg"
  position: "50% 55%"
  creator: "Boubloub"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On the afternoon of 22 September 2022, a few hours after the Bank of Japan had once again left its interest rate below zero, Japan's Ministry of Finance said it had stepped into the currency market. It sold dollars from its reserves and bought yen, about ¥2.8 trillion of them in a single day.[^mof] Japan had not bought its own currency since June 1998, in the middle of the Asian financial crisis. For more than twenty years the problem had been the opposite one, a yen that was too strong for Japanese exporters.

Why did the yen fall so far in 2022? Because the United States raised interest rates faster than at any time since the early 1980s while Japan kept its rate at -0.1%, and money moved to where it earned more. The yen ended up at its weakest against the dollar since 1990, and Japan spent more than ¥9 trillion that autumn to slow the fall. It also shows how far a currency can move when two central banks go in opposite directions, and how little a government can do about that with its reserves alone. I follow it in the daily exchange rates and policy rates of the Bank for International Settlements, 2021 to 2025, and the real exchange rates of the Global Macro Database since 1970.

## The Fed Raised Rates and the Bank of Japan Did Not

By the start of 2022 prices in the United States were rising at the fastest pace in four decades, and in March the Federal Reserve began to raise its rate. It did so in steps of three quarters of a point from June onwards, a size it had not used since 1994, and on 21 September it took the rate to between 3% and 3.25%.[^fomc] Most other central banks did the same. The Bank of Japan, led by Haruhiko Kuroda, went the other way. Japan had spent most of thirty years fighting prices that did not rise at all, inflation there was lower, and Kuroda saw the price rises of 2022 as an import of dear energy and food that would pass. He kept the policy rate at -0.1% and kept buying government bonds to hold the 10-year yield close to zero (see [Japan's yield curve control](/articles/yield-curve-control-japan)):

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2021-01-01", end_date="2025-12-31")

rates = economics.get_central_bank_policy_rate(countries=["United States", "Japan"], period="daily")
rates_2021_to_2023 = rates.loc["2021-01-01":"2023-12-31"]
rates_2021_to_2025 = rates.loc["2021-01-01":"2025-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="ys22-rates" src="/assets/data/article-charts.json" label="Policy rates of the Federal Reserve and the Bank of Japan, daily from 2021 to 2023 and from 2021 to 2025" code=code_rates mcp="According to the Bank for International Settlements, what were the daily central bank policy rates of the United States and Japan from January 2021 to December 2025?" %}

**By the end of 2022 a dollar deposit paid about 4.5 percentage points more than a yen deposit.**

That gap moved the currency. A pension fund, a bank or a trader who borrowed in yen at close to nothing and put the money in dollars earned the difference every year, as long as the yen did not rise. Japanese households and insurers looking for a return did much the same by buying foreign bonds. All of it meant selling yen. The gap narrowed only slowly afterwards: in March 2024 Japan left negative rates behind and the Fed began to cut that autumn, but in December 2025 the two rates were still about 2.9 percentage points apart, at 3.5% to 3.75% in the United States and 0.75% in Japan.

## The Yen Fell to Its Weakest Since 1990

At the end of 2021 a dollar cost about 115 yen. Next to the rate gap, Japan had an energy bill to pay: it imports almost all of its oil and gas, prices had jumped after Russia invaded Ukraine in February 2022, and the country ran a large trade deficit, so importers had to sell yen for dollars as well. The slide was fast and nearly steady through the spring and summer:

{% capture code_yen %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2021-01-01", end_date="2025-12-31")

yen = economics.get_exchange_rates(countries="Japan", period="daily")
yen_2021_to_2023 = yen.loc["2021-01-01":"2023-12-31"]
yen_2021_to_2025 = yen.loc["2021-01-01":"2025-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="ys22-yen" src="/assets/data/article-charts.json" label="Japanese yen per US dollar, daily from 2021 to 2023 and from 2021 to 2025" code=code_yen mcp="According to the Bank for International Settlements, how many Japanese yen did one US dollar buy on each trading day from January 2021 to December 2025?" %}

**On 21 October 2022 a dollar cost almost 152 yen, a third more than at the start of the year and the most since the summer of 1990.**

The first intervention in September worked for about a day. The yen kept falling, and on 21 October, a Friday evening in Tokyo, Japan bought again, this time for about ¥5.6 trillion, and once more on the Monday after.[^mof] The yen turned for other reasons. In November US inflation came in lower than expected and markets started to bet that the Fed would slow down. On 20 December the Bank of Japan surprised markets by letting the 10-year yield rise to 0.5%, double the old limit, which markets read as the first step away from its ultra-low rates.[^boj2022] By mid-January 2023 a dollar was back below 130 yen.

The recovery did not last, because the rate gap did not close. The yen fell again through 2023 and 2024, and on the last day of 2025 a dollar cost about 157 yen, weaker than at the low point of October 2022.

## In Real Terms the Yen Was the Cheapest in Half a Century

Against the dollar alone the yen had been weaker before, in the 1980s. A fairer measure is the real effective exchange rate: the yen against the currencies of all of Japan's trading partners, weighted by how much Japan trades with each and corrected for inflation. It answers how cheap Japanese goods, wages and hotel rooms are for the rest of the world. Japan's prices had hardly risen for decades while prices elsewhere did, so the weak yen of 2022 went on top of thirty years of falling behind:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")

real_yen = economics.get_real_effective_exchange_rate(countries="Japan")
```
{% endcapture %}
{% include ft-chart.html id="ys22-real" src="/assets/data/article-charts.json" label="Real effective exchange rate of the Japanese yen, yearly from 1970 to 2025, with 2015 at 100" code=code_real mcp="According to the Global Macro Database, what was the real effective exchange rate of Japan in each year from 1970 to 2025, with 2015 at 100?" %}

**In 2022 the yen was worth less in real terms than in any year since 1970, less than half of what it was worth at its peak in 1995.**

For exporters such as Toyota this was good news, because every dollar of sales abroad turned into more yen. Japanese households paid for it. Fuel, food and anything else bought abroad became dearer, and by the end of the year inflation in Japan was the highest in about four decades, while wages hardly moved. Foreign tourists, who came back once Japan reopened its borders in October 2022, found the country cheaper than they remembered. The yen went on falling in real terms after 2022 and was lower still in 2025.

## Then and Now: Japan Bought Yen Again in 2024, and the Rate Gap Decided

The same thing happened again two years later. In March 2024 the Bank of Japan had ended eight years of negative rates, but its rate was still no higher than 0.1%, while the Fed held its own at 5.25% to 5.5%. On 29 April, a public holiday in Japan, the yen slid past 160 per dollar, and the Ministry of Finance bought yen that day and again on 1 May, for about ¥9.8 trillion in total, a record. When the yen weakened past 161 in early July it bought another ¥5.5 trillion.[^mof2024] Measured from the first day of buying, the two episodes look alike:

{% capture code_then %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2022-01-01", end_date="2024-12-31")

yen = economics.get_exchange_rates(countries="Japan", period="daily")["Japan"].dropna()
yen.index = yen.index.astype(str)

# 60 trading days before to 120 after the first day of yen buying, day 0 = that day
windows = {}
for label, day in [("2022 (from 22 September)", "2022-09-22"), ("2024 (from 29 April)", "2024-04-29")]:
    position = yen.index.get_loc(day)
    windows[label] = yen.iloc[position - 60 : position + 121].reset_index(drop=True)

around_intervention = pd.DataFrame(windows)
around_intervention.index = range(-60, 121)
```
{% endcapture %}
{% include ft-chart.html id="ys22-then" src="/assets/data/article-charts.json" label="Japanese yen per US dollar from 60 trading days before to 120 after the first intervention, 2022 and 2024" code=code_then mcp="According to the Bank for International Settlements, how many Japanese yen did one US dollar buy on each trading day from July 2022 to March 2023 and from January 2024 to October 2024?" %}

**Both times the yen turned for good only when the rate gap began to narrow.**

In 2024 the turn came at the end of July. On 31 July the Bank of Japan raised its rate to 0.25%, and two days later weak US job figures made a Fed cut look close. Traders who had borrowed in yen rushed to buy it back, and on 5 August the Japanese stock market had its worst day since 1987 (see [the 2008 yen carry trade unwind](/articles/yen-carry-trade-unwind-2008)). By the middle of September a dollar cost about 140 yen. The interventions bought time and punished the traders who bet on a further fall, but they did not decide where the yen went. That is my reading; the chart shows the timing, not the cause. For a currency under this kind of pressure, the series I would watch are the gap between the two policy rates and what markets expect it to be a year ahead. Japan's reserves of over a trillion dollars let it intervene many times, but not change that gap.

[^mof]: [Ministry of Finance of Japan, Foreign exchange intervention operations, daily data since 1991 (CSV)](https://www.mof.go.jp/english/policy/international_policy/reference/feio/foreign_exchange_intervention_operations.csv){:target="_blank"}
[^fomc]: [Federal Reserve, FOMC statement of 21 September 2022](https://www.federalreserve.gov/newsevents/pressreleases/monetary20220921a.htm){:target="_blank"}
[^boj2022]: [Bank of Japan, Statement on Monetary Policy, 20 December 2022](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2022/k221220a.pdf){:target="_blank"}
[^mof2024]: [Ministry of Finance of Japan, Foreign exchange intervention operations, April to June 2024](https://www.mof.go.jp/english/policy/international_policy/reference/feio/quarter/2024_2Qe.html){:target="_blank"}; [July to September 2024](https://www.mof.go.jp/english/policy/international_policy/reference/feio/quarter/2024_3Qe.html){:target="_blank"}

### Data and method

**Source:** the daily yen per US dollar and the daily policy rates of the Federal Reserve and the Bank of Japan, 2021 to 2025, are from the Bank for International Settlements. The yearly real effective exchange rate of Japan, 1970 to 2025 with 2015 = 100, is from the Global Macro Database. The amounts and dates of the interventions are from the Ministry of Finance of Japan.

**How the series is built:** the BIS publishes one exchange rate per day, so the highs within a day are not in it. For the Federal Reserve it shows the midpoint of the target range. The real effective exchange rate weighs the yen against the currencies of Japan's trading partners by their share of trade and corrects for the difference in inflation.

**What I did to it:** nothing to the exchange rates and policy rates other than cutting them to the periods shown. For the comparison of 2022 and 2024 I counted trading days in the BIS series from the first day of yen buying, 22 September 2022 and 29 April 2024, and took 60 days before and 120 after. 1 May 2024 has no rate in the series, so that intervention falls between two points.

**Limits:** the policy rate is only part of the gap that matters to investors; expected rates and longer bond yields matter as well, and the BIS series does not show them. The real effective rate is yearly, so it does not show the low of October 2022 within the year. That the rate gap drove the yen is the common reading, but the data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the exchange rates and policy rates of the Bank for International Settlements and the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Bank of Japan, "[Statement on Monetary Policy, 20 December 2022](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2022/k221220a.pdf){:target="_blank"}", the decision that widened the band of the 10-year yield and set off the recovery of the yen. Federal Reserve, "[FOMC statement of 21 September 2022](https://www.federalreserve.gov/newsevents/pressreleases/monetary20220921a.htm){:target="_blank"}", the third rise of three quarters of a point, which came the night before Japan's first intervention.

{% include ft-charts-script.html %}
