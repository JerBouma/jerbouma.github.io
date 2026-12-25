---
title: "The Dollar Crisis of 1978 and the Carter Bonds"
seo_title: "The 1978 Dollar Crisis: Carter Bonds and the November Rescue"
date: 2035-04-24 15:00:00 +0200
last_modified_at: 2035-04-24
permalink: /articles/dollar-crisis-1978
excerpt: "From January 1977 to October 1978 the dollar lost about a quarter of its value against the D-mark and two-fifths against the Swiss franc and the yen. A rescue package on 1 November 1978 lifted it about 7% against the mark in two days."
description: "The dollar crisis of 1977-1978: why the dollar fell against the D-mark, franc and yen, and how the rescue of November 1978 and the Carter bonds turned it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For much of 1977 Washington was content to see the dollar fall, as long as it helped American exporters. By the autumn of 1978 the fall had become a problem of its own."
cover:
  image: /assets/images/articles/dollar-crisis-1978/cover.jpg
  alt: "Black and white photograph of President Jimmy Carter in an armchair in the Oval Office, talking with four advisers seated on a striped sofa and chairs around a low table with flowers."
  credit: "Jimmy Carter meeting with Charles Schultze, Michael Blumenthal, Hamilton Jordan and James Schlesinger in the Oval Office, 4 April 1978, White House Staff Photographers, public domain (National Archives, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Jimmy_Carter_meeting_with_Charles_Schultz,_Michael_Blumenthal,_Hamilton_Jordan_and_James_Schlesinger_in_the_oval_office._-_NARA_-_178739.tif"
  position: "50% 45%"
  creator: "White House Staff Photographers"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At nine in the morning of 1 November 1978, Jimmy Carter walked into the White House briefing room and told reporters that the fall of the dollar was "clearly not warranted by the fundamental economic situation."[^carter] The Federal Reserve raised its discount rate by a full point, to 9.5%, effective at once. The Treasury had lined up $30 billion in D-marks, yen and Swiss francs to buy dollars with, and it would borrow part of that money abroad, in those currencies.

How did the world's reserve currency get to the point where the president had to defend it in person? For much of 1977 Washington had been content to let it fall, because a cheaper dollar was supposed to shrink the trade deficit. The fall instead pushed up the prices Americans paid for imports, and in the last days of October 1978 it turned into a run. The rescue stopped the run within two days. Against the yen and the franc the dollar never went back to its lows of 1978, but against the D-mark it fell further in 1979, and a lasting turn took a new chairman at the Fed. I follow it in the Bank for International Settlements' daily exchange rates and policy rates and the Global Macro Database's consumer prices, 1970 to 1985.

## Washington Was Content to Let the Dollar Fall

When Carter took office in January 1977, Americans were buying more from abroad than they sold, and the oil bill was large, so the trade and current accounts moved into heavy deficit. The administration's answer was to press Germany and Japan to grow faster themselves, and in the meantime to let the exchange rate do part of the work. By the summer, Treasury officials wrote in an internal memo that there was "a general perception that we are 'talking the dollar down,' at least against the DM and the yen."[^solomon]

The markets had a second reason to sell dollars. Inflation is the rise in the average level of consumer prices over a year, and in the United States it was rising again while it fell in the countries whose currencies people were buying:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="1985-12-31")

inflation = economics.get_inflation_rate(countries=["United States", "Germany", "Switzerland", "Japan"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="dcr-inflation" src="/assets/data/article-charts.json" label="Inflation in the United States, Germany, Switzerland and Japan, 1970 to 1985" code=code_inflation mcp="Using the Global Macro Database, what was the yearly inflation rate of the United States, Germany, Switzerland and Japan from 1970 to 1985?" %}

**In 1978 American prices rose almost three times as fast as German ones.**

A currency whose prices rise faster has to lose value against the others over time, or its goods become too expensive abroad. So part of the dollar's fall was simply the price gap catching up. What turned it into a crisis was doubt about whether Washington would act to stop it. In January 1978 the Treasury and the Bundesbank agreed on a swap of marks for dollars to support the currency, and the dollar steadied for a few weeks.[^frus] Then the fall resumed, and that March G. William Miller, a businessman, took over the Federal Reserve from Arthur Burns.

## By October 1978 the Dollar Had Lost Two-Fifths Against the Franc and the Yen

The fall picked up speed in the summer of 1978. On 24 October Carter announced an anti-inflation program on television, with voluntary limits on wage and price rises and a smaller budget deficit. Markets were not convinced. In the words of Charles Schultze, the chairman of his Council of Economic Advisers, "the value of the dollar in exchange markets slid dramatically in the days following the October 24 announcement":[^jec]

{% capture code_dollar %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1976-01-01", end_date="2025-12-31")

rates = economics.get_exchange_rates(countries=["Germany", "Switzerland", "Japan"], period="daily")

# the BIS shows the D-mark before 1999 converted to euros
rates["Germany"] = rates["Germany"] * 1.95583

# daily, 1976 to 1980, 3 January 1977 = 100
daily = rates.loc["1976":"1980"]
daily = daily / daily.loc["1977-01-03"] * 100

# monthly averages, 1977 to 2025, January 1977 = 100
rates.index = rates.index.to_timestamp()
monthly = rates.loc["1977":"2025"].resample("ME").mean()
monthly = monthly / monthly.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="dcr-dollar" src="/assets/data/article-charts.json" label="What a dollar bought in D-marks, Swiss francs and yen, daily 1976 to 1980 and monthly 1977 to 2025" code=code_dollar mcp="Using the BIS exchange rates, how many D-marks (euros times 1.95583), Swiss francs and yen did a US dollar buy each day from 1976 to 1980, and what was the monthly average of each from January 1977 to December 2025?" %}

**On the last day of October 1978 a dollar bought about 40% fewer francs and yen than at the start of 1977, and about a quarter fewer D-marks.**

For Americans it meant dearer Volkswagens, Sony televisions and imported steel. Michael Blumenthal, the Treasury secretary, later told Congress that the fall had "added at least 1 percentage point to the rate of inflation and possibly more."[^jec] That was the vicious circle the rescue was meant to break: higher inflation weakened the dollar, and a weaker dollar raised inflation.

High American interest rates in the early 1980s carried the dollar back above its 1977 level against the mark and the franc for a few years, though never against the yen, and after the [Plaza Accord](/articles/plaza-accord-1985) of 1985 it fell again. In December 2025 it bought on average about a third as many Swiss francs as in January 1977, and a little more than half as many yen.

## One Morning in November Turned the Dollar

The package of 1 November had three parts. The discount rate, the rate at which the Fed lends to banks, went from 8.5% to 9.5%, and banks had to hold an extra 2% in reserves against large deposits.[^carter] The $30 billion came from larger swap lines with the Bundesbank, the Bank of Japan and the Swiss National Bank, from a drawing on the International Monetary Fund, from sales of the Fund's special drawing rights, and from up to $10 billion of Treasury bonds in foreign currencies.[^jec] Next to that, the Treasury would sell more of its gold. Short-term rates in the United States were already rising, and from that morning they rose for the dollar's sake:

{% capture code_rescue %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1976-01-01", end_date="1980-12-31")

policy_rate = economics.get_central_bank_policy_rate(countries=["United States"], period="daily")

rates = economics.get_exchange_rates(countries=["Germany", "Switzerland", "Japan"], period="daily")
rates["Germany"] = rates["Germany"] * 1.95583

# September 1978 to January 1979, 31 October 1978 = 100
autumn = rates.loc["1978-09-01":"1979-01-31"]
autumn = autumn / autumn.loc["1978-10-31"] * 100
```
{% endcapture %}
{% include ft-chart.html id="dcr-rescue" src="/assets/data/article-charts.json" label="Federal funds rate, daily 1976 to 1980, and what a dollar bought in D-marks, Swiss francs and yen, September 1978 to January 1979" code=code_rescue mcp="Using the BIS data, what was the US central bank policy rate each day from 1976 to 1980, and how many D-marks, Swiss francs and yen did a dollar buy each day from September 1978 to January 1979?" %}

**In two days the dollar rose about 7% against the D-mark and 8% against the Swiss franc.**

The bonds in foreign currencies became known as Carter bonds. The first, for 2.5 to 3 billion marks, went on sale in Germany in the middle of December, and a Swiss franc issue was planned for January 1979.[^jec] By borrowing in marks and francs, the United States took on the exchange-rate risk itself. If the dollar kept falling, it would have to repay more in dollars. For foreign holders that was a sign the government meant to defend the currency.

By the end of January 1979 the dollar bought about 14% more francs and yen than on the day before the rescue. Against the yen it kept rising through 1979, and against the franc it never fell back to its low of September 1978. Against the mark it did fall further. In 1979 the second oil shock pushed American inflation above 11%, and in the first days of 1980 a dollar bought fewer marks than at the worst of 1978. The lasting turn came after Paul Volcker took over the Fed in August 1979 and, in October, put the money supply ahead of interest rates ([the Volcker shock](/articles/volcker-shock-1979)). The rescue showed that a rate rise and a large war chest could stop a run. My reading is that it could not take the place of lower inflation, which only much higher rates delivered.

## Then and Now: Japan Bought Yen in 2022

In 2022 the problem was the same, with the roles turned around. The Federal Reserve raised its rate faster than at any time since the early 1980s to fight inflation, while the Bank of Japan kept its rate below zero. Money moved to where it earned more, and the yen fell. On 22 September 2022 Japan's Ministry of Finance bought yen in the market for the first time since 1998, and it did so again, on a larger scale, on 21 and 24 October:[^mof]

{% capture code_yen %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2021-01-01", end_date="2023-12-31")

yen = economics.get_exchange_rates(countries=["Japan"], period="daily")

policy_rates = economics.get_central_bank_policy_rate(countries=["United States", "Japan"], period="daily")
```
{% endcapture %}
{% include ft-chart.html id="dcr-yen" src="/assets/data/article-charts.json" label="Yen per US dollar and the policy rates of the Federal Reserve and the Bank of Japan, daily, 2021 to 2023" code=code_yen mcp="Using the BIS data, how many yen did a US dollar buy each day from 2021 to 2023, and what were the policy rates of the Federal Reserve and the Bank of Japan over those years?" %}

**A dollar bought about a third more yen on 21 October 2022 than at the start of that year.**

Each intervention moved the yen for a few days. What turned it was news from the United States: on 10 November figures showed American inflation slowing, markets began to expect fewer rate rises from the Fed, and by early February 2023 a dollar bought fewer than 130 yen. The gap between the two policy rates stayed, and the yen weakened again, and by the autumn of 2023 it was close to its low of 2022.

In 1978 the country with the weak currency moved its own rate. In 2022 Japan spent its reserves while the Bank of Japan held its rate where it was, and the turn came from the other side of the gap. In both cases buying the currency bought time, and what decided the rate in the end was the gap in interest rates and inflation. For a similar case, I would watch that gap before the size of the intervention.

[^carter]: [Jimmy Carter, Value of the Dollar in Domestic and International Markets: Remarks Announcing Measures To Strengthen the Dollar, 1 November 1978, The American Presidency Project](https://www.presidency.ucsb.edu/documents/value-the-dollar-domestic-and-international-markets-remarks-announcing-measures-strengthen){:target="_blank"}
[^solomon]: [Memorandum from Anthony Solomon to Michael Blumenthal, Exchange Rates and U.S. Exchange Market Policy, 26 July 1977, Foreign Relations of the United States, 1977–1980, Volume III](https://history.state.gov/historicaldocuments/frus1977-80v03/d46){:target="_blank"}
[^frus]: [Foreign Relations of the United States, 1977–1980, Volume III, Editorial Note on the dollar in December 1977 and January 1978](https://history.state.gov/historicaldocuments/frus1977-80v03/d94){:target="_blank"}
[^jec]: [Joint Economic Committee, The Dollar Rescue Operations and Their Domestic Implications, hearings of 14 and 15 December 1978](https://fraser.stlouisfed.org/title/dollar-rescue-operations-domestic-implications-6059){:target="_blank"}
[^mof]: [Ministry of Finance Japan, Foreign Exchange Intervention Operations](https://www.mof.go.jp/english/policy/international_policy/reference/feio/index.html){:target="_blank"}

### Data and method

**Source:** the Bank for International Settlements' bilateral exchange rates against the US dollar, daily, for Germany, Switzerland and Japan from 1976 to 2025, and its central bank policy rates for the United States and Japan, daily, 1976 to 1980 and 2021 to 2023; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for yearly consumer price inflation, 1970 to 1985.

**How the series is built:** the exchange rates are units of each currency per dollar as reported to the BIS. Before 1999 the BIS shows the D-mark converted to euros at the fixed rate of 1.95583 marks per euro. The American policy rate is the federal funds rate in the 1970s and the midpoint of the Fed's target range in the 2020s. Inflation is the change in the yearly average of consumer prices.

**What I did to it:** I multiplied the German series by 1.95583 to get D-marks per dollar, and after 1998 the same line is the euro counted in marks. I rebased the daily rates to 3 January 1977 and to 31 October 1978, and the monthly averages to January 1977. The long series ends in December 2025. The parts of the rescue package, the bond issues and the sizes of Japan's interventions come from the sources cited.

**Limits:** the BIS has no exchange rate for 1 November 1978 itself, so the move on the day of the rescue is measured from 31 October to 2 November. The exchange rates show what happened after each measure, not what would have happened without it, and the reasons given for the turns are those of the sources and my own reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** the Joint Economic Committee's hearings, "[The Dollar Rescue Operations and Their Domestic Implications](https://fraser.stlouisfed.org/title/dollar-rescue-operations-domestic-implications-6059){:target="_blank"}" (1978), with the testimony of Blumenthal and Schultze on the package. The Foreign Relations of the United States volume on [international monetary and trade policy, 1977 to 1980](https://history.state.gov/historicaldocuments/frus1977-80v03){:target="_blank"}, for the internal Treasury memos on the dollar.

{% include ft-charts-script.html %}
