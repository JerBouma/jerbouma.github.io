---
title: "Switzerland's Negative Interest Rates of the 1970s"
seo_title: "Switzerland's 1970s Negative Rates: Why the Franc Kept Rising"
date: 2035-03-27 15:00:00 +0200
last_modified_at: 2035-03-27
permalink: /articles/swiss-negative-rates-1970s
excerpt: "In the 1970s Switzerland charged foreigners up to 10% a quarter for holding new francs. The franc rose anyway, to three times its 1970 value against the dollar by 1978, until the central bank put a floor under the D-mark."
description: "Switzerland's negative interest rates of the 1970s: why foreigners were charged for holding francs, why the franc kept rising, and what finally stopped it in 1978."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "As the dollar lost its anchor in the early 1970s, money from all over the world went looking for a safe place. Switzerland tried to turn it away by making foreigners pay to keep their francs in a Swiss bank."
cover:
  image: /assets/images/articles/swiss-negative-rates-1970s/cover.jpg
  alt: "Fritz Leutwiler, chairman of the Swiss National Bank, in a dark pinstriped suit and dotted tie, sitting in a tan leather chair in front of a wood-panelled wall."
  credit: "Fritz Leutwiler, chairman of the Swiss National Bank, Comet Photo AG (Zürich), 1983, ETH-Bibliothek Zürich, CC BY-SA 4.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:ETH-BIB-Dr._Fritz_Leutwiler,_Pr%C3%A4sident_Schweizerische_Nationalbank-Com_LC1500-0644-001.tiff"
  position: "50% 70%"
  creator: "Comet Photo AG (Zürich)"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On 4 July 1972 the Swiss government told its banks to stop paying interest on the francs that foreigners kept with them, and to charge a commission on any new money that foreigners brought in.[^chron] For foreigners, a new deposit in a Swiss bank now cost money to hold. It was a negative interest rate in all but name, about forty years before central banks in Europe and Japan made the term common.

Why would a country charge savers for keeping their money in it? Because that money was pushing up the franc faster than Swiss exporters could live with, and the charge did not stop it. A dollar bought about 4.3 francs in 1970 and fewer than 1.5 in September 1978, with the charge in place for most of those years. What finally turned the franc was a promise by the Swiss National Bank (SNB) to buy foreign currency on a large scale, paid for with new francs, until the D-mark was back above a set price. That matters because it is about the clearest test of whether a fee on foreign money can hold a currency down when the central bank's own policy points the other way. I follow it in the Bank for International Settlements' daily exchange rates and the Global Macro Database's consumer prices, 1965 to 1985.

## A Fee on Foreign Money

Under the Bretton Woods system of fixed exchange rates, the SNB had to buy every dollar offered to it at the official price. In 1971 the system came apart: the franc was revalued in May, the United States stopped swapping dollars for gold in August, and in December the Smithsonian Agreement set new parities that did not hold for long.[^chron] Each wave of doubt about the dollar sent money into francs, and every dollar the SNB bought was paid for with newly created francs. Swiss money grew explosively in 1971, and with it the pressure on prices.[^rich]

The rules of 1972 were the defence of a country that still had a fixed exchange rate. Next to the ban on interest and the charge on new foreign deposits, foreigners were barred from buying Swiss property and banks had to keep extra reserves against foreign money.[^chron] They did not hold the peg. On 23 January 1973 the SNB stopped buying dollars, and the franc floated:

{% capture code_franc %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")

# daily, 1970 to 1980
franc = economics.get_exchange_rates(countries=["Switzerland"], period="daily")
franc = franc.loc["1970":"1980"]

# monthly averages, 1970 to 2025
franc_monthly = economics.get_exchange_rates(countries=["Switzerland"], period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="snr-franc" src="/assets/data/article-charts.json" label="Swiss francs per US dollar, daily 1970 to 1980 and monthly 1970 to 2025" code=code_franc mcp="Using the BIS exchange rates, how many Swiss francs did a US dollar buy each day from 1970 to 1980, what was the lowest point in 1978, and what was the monthly average in each month up to December 2025?" %}

**A dollar bought about a third as many francs on 26 September 1978 as at the end of 1970.**

Part of that is the dollar's own fall: from 1974 American inflation ran above Swiss inflation, and from 1976 far above it, so the franc had to rise to keep the two price levels in line. In 1978, however, the franc rose far faster than prices could explain, and a dollar lost about a quarter of its value in francs in nine months.[^rich] The dollar recovered in the early 1980s, but in December 2025 it bought 0.80 francs on average, less than a fifth of what it bought in 1970.

## The Charge Grew and the Franc Kept Rising

The charge changed shape several times. The rules of 1972 were dropped in October 1974 and replaced a month later by a new decree against the inflow of foreign money. In January 1975 the ban on interest was extended to all francs held by foreigners and the charge on new deposits was raised. In February 1978 the amount a foreigner could add before paying the charge was cut, and by 1979 the charge stood at 10% a quarter.[^chron] On paper, a foreigner who parked new money in a Swiss bank lost a tenth of it every three months.

It hardly showed in the exchange rate. Georg Rich of the SNB looked back on these years in 2001 and wrote that the restrictions on foreign money "appeared to have little effect on the exchange rate so long as the SNB was determined to stick to its monetary targets."[^rich] From 1975 the SNB had set itself a target for the growth of the money supply, and it largely held to it. As long as francs stayed scarce, a fee on one way of holding them did not change the bet that they would be worth more next year.

The strong franc did bring Swiss inflation down. Inflation is the rise in the average level of consumer prices over a year:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1985-12-31")

inflation = economics.get_inflation_rate(countries=["Switzerland", "United States"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="snr-inflation" src="/assets/data/article-charts.json" label="Inflation in Switzerland and the United States, 1965 to 1985" code=code_inflation mcp="Using the Global Macro Database, what was the yearly inflation rate of Switzerland and the United States from 1965 to 1985?" %}

**Swiss inflation fell from almost 10% in 1974 to 1% in 1978.**

Imports became cheaper in francs, and the tight money supply did the rest. By 1978 the problem had turned around. With the franc still rising, Swiss watches and machines were getting dearer for the rest of the world, and the SNB could no longer rule out a recession with falling prices. Interest rates were already close to zero, so cutting them was not much of an option.[^rich]

## A Floor Under the D-Mark Worked Where the Charge Had Not

Germany was Switzerland's largest trading partner, and in 1978 the franc rose against the D-mark too, so the problem was more than a weak dollar:

{% capture code_mark %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1976-01-01", end_date="1980-12-31")

rates = economics.get_exchange_rates(countries=["Switzerland", "Germany"], period="daily")

# francs per 100 D-marks: the BIS shows the D-mark before 1999 converted to euros
mark = rates["Switzerland"] / (rates["Germany"] * 1.95583) * 100
```
{% endcapture %}
{% include ft-chart.html id="snr-mark" src="/assets/data/article-charts.json" label="Swiss francs per 100 D-marks, daily, 1976 to 1980" code=code_mark mcp="Using the BIS daily exchange rates of Switzerland and Germany, how many Swiss francs did 100 D-marks cost each day from 1976 to 1980, using 1.95583 marks per euro, and what was the low in September 1978?" %}

**In late September 1978, 100 D-marks cost about 75 francs. The SNB promised to keep them well above 80.**

On 1 October 1978 the SNB set an exchange-rate target for the first time since the franc had floated.[^chron] It would buy foreign currency until 100 marks cost well above 80 francs, and for the time being it gave up its money target.[^rich] Where the charge had asked foreigners to stay away, the promise told them the SNB would supply the francs they wanted at that price. The franc turned within days, and the mark did not fall below 80 francs again in these years.

Defending the floor meant buying foreign money on a large scale, and the Swiss money supply jumped. Short-term rates between banks fell to zero and even a little below in early 1979, this time without any rule behind it.[^rich] The charge on foreign money was no longer needed. It was cut to 2.5% a quarter in November 1979, suspended the same month and abolished in August 1980.[^chron]

The francs created in 1978 were hard to take back, and by 1981 Swiss inflation was back at 6.5%. In Rich's words, the SNB "was successful in defusing the exchange rate problems," but "it could not prevent a resurgence of inflation."[^rich]

## Then and Now: Brazil Taxed Foreign Money in 2009

The same fight came back three decades later in Brazil. After the crisis of 2008, low interest rates in the United States and Europe sent money looking for yield in emerging markets, and Brazil, with its high interest rates, drew a large share. Its finance minister, Guido Mantega, coined the term "currency wars" for it. From 19 October 2009 Brazil charged a tax of 2% on foreign money going into its shares and bonds, and in October 2010 it raised the tax on bonds to 6%. On 26 July 2011 it added a tax on bets on the real through currency derivatives:[^cg]

{% capture code_brazil %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2014-12-31")

real = economics.get_exchange_rates(countries=["Brazil"], period="daily")
```
{% endcapture %}
{% include ft-chart.html id="snr-brazil" src="/assets/data/article-charts.json" label="Brazilian reais per US dollar, daily, 2008 to 2014" code=code_brazil mcp="Using the BIS exchange rates, how many Brazilian reais did a US dollar buy each day from 2008 to 2014, and when was the real strongest?" %}

**Almost two years after the first tax, a dollar bought 1.53 reais in July 2011, against 1.71 when the tax began.**

Marcos Chamon and Márcio Garcia studied Brazil's measures and found that those taken from late 2009 to the middle of 2011 opened a gap between prices in Brazil and abroad, but did not change the exchange rate in a way they could measure. The real did weaken strongly after the tax on derivatives, and the authors give part of that to an interest rate cut that markets had not expected.[^cg] The euro crisis pulled money out of emerging markets in the same months. Brazil dropped the tax on shares in December 2011 and the one on bonds in June 2013, by then because the real was falling too fast.

Switzerland went back to charging for francs in 2015, this time through the policy rate itself. From January the SNB charged 0.75% a year on the deposits banks held with it above an exemption, after it gave up its floor under the euro ([the franc's 2015 unpegging](/articles/swiss-franc-unpeg-2015)).[^snb15] In both countries a fee on foreign money did little while the rest of policy kept the currency attractive. In Switzerland the turn came with the promise to supply francs, and in Brazil with a tax on currency bets together with a surprise cut in interest rates. For a similar case, I would watch the central bank's foreign reserves and money supply before the size of the fee.

[^chron]: [Swiss National Bank, Monetary and currency chronicle (Geld- und währungspolitische Chronik)](https://www.snb.ch/en/the-snb/organisation/history/geld-und-waehrungspolitische-chronik){:target="_blank"}
[^rich]: [Georg Rich, Monetary Policy Under Low Interest Rates: The Experience of Switzerland in the late 1970s, Swiss National Bank, 11 April 2001](https://www.snb.ch/en/mmr/speeches/id/ref_20010411_ri){:target="_blank"}
[^cg]: [Marcos Chamon and Márcio Garcia, Capital Controls in Brazil: Effective?, Journal of International Money and Finance, 2016](https://econpapers.repec.org/RePEc:eee:jimfin:v:61:y:2016:i:c:p:163-187){:target="_blank"}
[^snb15]: [Swiss National Bank, Swiss National Bank discontinues minimum exchange rate and lowers interest rate to -0.75%, 15 January 2015](https://www.snb.ch/en/publications/communication/press-releases/2015/pre_20150115){:target="_blank"}

### Data and method

**Source:** the Bank for International Settlements' bilateral exchange rates against the US dollar, daily, for Switzerland and Germany from 1970 to 1980 and for Brazil from 2008 to 2014, and monthly for Switzerland from 1970 to 2025; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for yearly consumer price inflation of Switzerland and the United States, 1965 to 1985.

**How the series is built:** the exchange rates are francs (or reais) per dollar as reported to the BIS, with the monthly series the average of each month. Before 1999 the BIS shows the D-mark converted to euros at the fixed rate of 1.95583 marks per euro. Inflation is the change in the yearly average of consumer prices.

**What I did to it:** I computed the francs per 100 D-marks as the francs per dollar divided by the D-marks per dollar, after converting the BIS series back to marks. The dates of the Swiss measures come from the SNB's chronicle and those of Brazil's taxes from Chamon and Garcia's table of measures. The long franc series ends in December 2025.

**Limits:** the charge applied to the growth of foreigners' franc deposits above an allowance, and its rate and allowance changed several times, so no single number describes it. I left out the rates of 1972 and 1974, for which I found no primary source. The exchange rate shows what happened while the rules were in force, not what would have happened without them, and the reasons for the small effect come from the sources cited, not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Georg Rich, "[Monetary Policy Under Low Interest Rates: The Experience of Switzerland in the late 1970s](https://www.snb.ch/en/mmr/speeches/id/ref_20010411_ri){:target="_blank"}" (Swiss National Bank, 2001), on the D-mark target of 1978 and the inflation that followed. Marcos Chamon and Márcio Garcia, "[Capital Controls in Brazil: Effective?](https://ideas.repec.org/a/eee/jimfin/v61y2016icp163-187.html){:target="_blank"}" (Journal of International Money and Finance, 2016), on how much Brazil's taxes on foreign money moved the real.

{% include ft-charts-script.html %}
