---
title: "Exxon and Mobil's 1999 Merger: Bought When Oil Was $10"
seo_title: "Exxon and Mobil Merger of 1999: Oil at $10 and What Followed"
date: 2028-03-21 15:00:00 +0100
last_modified_at: 2028-03-21
permalink: /articles/exxon-mobil-merger-1999
excerpt: "Exxon agreed to buy Mobil in December 1998, the month oil fell below $10 a barrel. Two years later ExxonMobil earned $17.7 billion, more than the two had earned together before, and in 2008 it made the largest profit an American company had reported."
description: "The Exxon and Mobil merger of 1999 in numbers: agreed with Brent at $9.80, a share price that hardly moved, and net income of $17.7 billion in 2000 and $45.2 billion in 2008."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Two halves of John D. Rockefeller's old Standard Oil came back together at the worst moment the oil industry had seen in more than a decade. The timing turned out to be the best part of the deal."
cover:
  image: /assets/images/articles/exxon-mobil-merger-1999/cover.jpg
  alt: "Grey distillation towers, pipes and red steel walkways of an oil refinery, with steam rising at the bottom of the picture."
  credit: "Part of Exxon's oil refinery on the New Jersey Turnpike at Linden, photo by Ike Vern for the EPA's Documerica project, July 1973, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:PART_OF_EXXON_OIL_REFINERY_ON_THE_NEW_JERSEY_TURNPIKE_AT_LINDEN_-_NARA_-_552003.jpg"
  position: "50% 45%"
  creator: "Ike Vern"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 1 December 1998 Exxon and Mobil signed an agreement to merge. Exxon would give 1.32015 of its own shares for every Mobil share, so that Exxon's shareholders would own about 70% of the new company and Mobil's about 30%. Lee Raymond, Exxon's chairman, would run it, and the two companies promised to save about $2.8 billion a year before tax.[^deal] Members of Congress called it the largest industrial merger in history, worth nearly $80 billion.[^hearing] It also brought together two parts of the Standard Oil trust that the Supreme Court had broken up in 1911: Exxon had been Standard Oil of New Jersey, Mobil Standard Oil of New York.

Why would the two largest American oil companies merge at a moment when oil was cheaper than it had been in twelve years? Cheap oil was the reason. Low prices squeezed both companies, and joining them was the quickest way to cut costs without waiting for the price to come back. When it did come back, a year later, all of the higher price went to a company that had already become leaner. The figures here are Exxon's share prices from 1998, ExxonMobil's annual results from 1997, which were restated as if the two had always been one company, and the World Bank's monthly price of Brent crude oil.

## Oil Had Fallen to $10 a Barrel

In 1997 a currency crisis spread through Thailand, Indonesia and South Korea, and the economies of East Asia, which had been the fastest-growing buyers of oil, suddenly needed far less of it. OPEC had just agreed to pump more. The result was a glut, and through 1998 the oil price fell month after month:

{% capture code_oil %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1996-01-01", end_date="2001-12-31")

# monthly average price of Brent crude oil in dollars per barrel
brent = economics.get_commodity_prices(commodity="Crude oil Brent")
brent = brent.loc["1996-01":"2001-12"]
```
{% endcapture %}
{% include ft-chart.html id="xmm-oil" src="/assets/data/article-charts.json" label="Monthly price of Brent crude oil in dollars per barrel, January 1996 to December 2001" code=code_oil mcp="What was the monthly price of Brent crude oil from January 1996 to December 2001 in the World Bank commodity price data, and in which month was it lowest?" %}

**In December 1998, the month Exxon and Mobil signed, Brent averaged $9.80 a barrel, its lowest since the summer of 1986.** Every oil company's profits went down with it. In the summer of 1998 BP had agreed to buy Amoco, and the other large companies were looking for partners of their own.

A low price is a strange time to buy an oil company. The usual worry for a buyer is paying too much at the top, and here the seller's assets were valued at the bottom. Exxon paid in shares, however, and its own shares had fallen with the oil price too, so in a way both sides sold cheap and bought cheap at the same time. What the merger really offered was a cost cut that did not depend on the oil price at all: one head office, fewer overlapping refineries and petrol stations, and one research budget instead of two.

## Investors Took It Calmly, Regulators Took a Year

The companies confirmed on the Friday after Thanksgiving that they were in talks, and signed the following Tuesday. Exxon's shares, the buyer's, did what buyers' shares usually do on the day:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Exxon (ExxonMobil) and the S&P 500, fetched two years at a time
parts = []
for start, end in [("1998-01-01", "1999-12-31"), ("2000-01-01", "2001-12-31")]:
    toolkit = Toolkit(["XOM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)

# 25 November 1998, the last close before the talks were confirmed, set to 100
price = close.loc["1998-07-01":"2001-12-31"]
price = price / price.loc["1998-11-25"] * 100
```
{% endcapture %}
{% include ft-chart.html id="xmm-price" src="/assets/data/article-charts.json" label="Daily closing price of Exxon (ExxonMobil) and the S&P 500 with 25 November 1998 set to 100, July 1998 to December 2001 and to December 2025" code=code_price mcp="What were the closing prices of Exxon Mobil (XOM) and the S&P 500 (^GSPC) on 25 November 1998, 30 November 1998, 1 December 1998, 30 November 1999, 31 December 2001, 31 December 2007 and 31 December 2025?" %}

**On the day the agreement was signed, Exxon's shares fell 4.5%.** Most of that only undid the rise of the days before, when the talks were first reported. A year later, when the merger closed, Exxon's shares were about 9% higher than before the talks, while the S&P 500 had risen more, carried by the technology stocks of 1999.

The regulators took almost a year. The Federal Trade Commission found that in parts of the country the two brands competed head to head for drivers, and that together they could raise petrol prices. It cleared the merger on 30 November 1999 on the condition that the company sell all Exxon petrol stations from New York to Maine, all Mobil stations from New Jersey to Virginia, and Exxon's refinery at Benicia in California, among other things.[^ftc] The next day the shares of Exxon Mobil Corporation started trading.

The deal was booked as a pooling of interests, an accounting method that America allowed until 2001. Under it the two balance sheets were simply added up, as if the companies had always been one, so no goodwill was created and none could ever be written down. Most large deals since then have left goodwill on the buyer's balance sheet for decades, which can be written down when the deal disappoints. ExxonMobil never carried that risk from this one.

## Profits Rose With the Oil Price

Through 1999 OPEC cut its output, Asia recovered faster than expected, and by the end of the year Brent was above $25 again, more than two and a half times its low. That higher price arrived at a company that was busy closing offices and selling overlapping businesses:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["XOM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T
income.index = income.index.astype(str)

# net income in billions of dollars per year, from 1997 (restated for the merger)
net_income = income.loc["1997":"2025", "Net Income"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="xmm-income" src="/assets/data/article-charts.json" label="Net income of ExxonMobil in billions of dollars per year, 1997 to 2008 and 1997 to 2025" code=code_income mcp="What was the net income of Exxon Mobil (XOM) in each year from 1997 to 2025?" %}

**In 2000, its first full year, ExxonMobil earned $17.7 billion, more than twice what Exxon and Mobil had earned together in 1998.** Most of that was the oil price. The cost savings helped too: on the day the merger closed, the company said they would likely be larger than the $2.8 billion it had promised a year before.[^close] In 2008, with oil at its peak that summer, it earned $45.2 billion, at the time the largest yearly profit any American company had reported.[^record]

For shareholders those were very good years. At the end of 2007 Exxon's share price was about two and a half times what it had been before the talks, while the S&P 500 was only a quarter higher, both without dividends. Merged oil companies are only as profitable as the oil price allows, though, and the longer view shows that. Profits fell by half when oil fell in 2015, and in 2020, when the pandemic emptied the roads, ExxonMobil made a loss of more than $22 billion, most of it from writing down oil and gas fields.

In 2025 ExxonMobil earned $28.8 billion on revenue of $324 billion. At the end of December 2025 its share price stood about 3.3 times where it had been before the talks in 1998, behind the S&P 500, which was about 5.8 times higher, both without dividends. Exxon's own spill in Alaska ten years before the merger is a story of its own, in [the article on the Exxon Valdez](/articles/exxon-valdez-1989).

## Then and Now: Occidental Bought Just Before the Fall

Exxon bought at the bottom of the oil price and paid with shares. Twenty years later Occidental Petroleum did close to the opposite. In the spring of 2019 it won a bidding war with Chevron for Anadarko, an American oil and gas producer, and completed the purchase that August in a deal valued at $55 billion including Anadarko's debt.[^oxy] It paid mostly in cash, which it borrowed, and with $10 billion from Warren Buffett's Berkshire Hathaway in preferred shares. Brent was then around $60 a barrel. Within a year it was far lower:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["OXY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-05-01", end_date="2020-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"].dropna()
close.index = close.index.astype(str)

# 8 May 2019, the last close before Anadarko accepted the offer, set to 100
price = close.loc["2019-05-08":"2020-12-31"]
price = price / price.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="xmm-then-now" src="/assets/data/article-charts.json" label="Daily closing price of Occidental Petroleum and the S&P 500 with 8 May 2019 set to 100, to 31 December 2020" code=code_then_now mcp="What were the closing prices of Occidental Petroleum (OXY) and the S&P 500 (^GSPC) on 8 May 2019, 8 August 2019, 6 March 2020, 9 March 2020 and 31 December 2020?" %}

In March 2020 the pandemic and a price war between Saudi Arabia and Russia hit at the same time, and Occidental's shares lost more than half of their value in a single day. A day later it cut its dividend for the first time in decades, from 79 cents a quarter to 11 cents.[^oxydiv] **At the end of 2020 Occidental's shares were worth less than a third of what they had been before the deal, while the S&P 500 had risen by almost a third.** Its debt had gone from about $10 billion to $40 billion in the year of the purchase.

Both deals rested on the same idea. Nobody controls the oil price, so the thing an oil company can control is its size and what it costs to run. What separated them was the oil price at the moment of the deal and how it was paid for. Exxon paid in shares at the bottom, so a rising price lifted everything at once. Occidental borrowed at a higher price, so a falling one hit a company that had to keep paying its lenders. What I would watch in any oil merger is the price of oil at the time of the deal against its average of the years before, and how much of the price was paid with debt.

[^deal]: [Exxon and Mobil, "Exxon and Mobil sign merger agreement", press release of 1 December 1998, in Exxon's Form 8-K (SEC filing)](https://www.sec.gov/Archives/edgar/data/34088/0000950103-98-001038.txt){:target="_blank"}
[^close]: [Exxon Mobil, press release on the completion of the merger, 30 November 1999, in its Form 8-K (SEC filing)](https://www.sec.gov/Archives/edgar/data/34088/0000950103-99-001045.txt){:target="_blank"}
[^hearing]: [US House of Representatives, Subcommittee on Energy and Power, hearing "The Exxon-Mobil Merger", 10 and 11 March 1999](https://www.govinfo.gov/content/pkg/CHRG-106hhrg55637/html/CHRG-106hhrg55637.htm){:target="_blank"}
[^ftc]: [Federal Trade Commission, Exxon Corporation and Mobil Corporation, analysis of the proposed consent order, November 1999](https://www.ftc.gov/sites/default/files/documents/cases/1999/11/exxonmobilana.pdf){:target="_blank"}
[^record]: [Exxon Mobil, 2008 financial and operating review (SEC filing)](https://www.sec.gov/Archives/edgar/data/34088/000095013409006406/d66829exv99.htm){:target="_blank"}
[^oxy]: [World Oil, "Occidental completes acquisition of Anadarko", 8 August 2019](https://www.worldoil.com/news/2019/8/8/occidental-completes-acquisition-of-anadarko){:target="_blank"}
[^oxydiv]: [Occidental Petroleum, quarterly report on Form 10-Q for the first quarter of 2020 (SEC filing)](https://www.sec.gov/Archives/edgar/data/797468/000079746820000010/oxy-20200331.htm){:target="_blank"}

### Data and method

**Source:** the share prices and annual accounts of Exxon and ExxonMobil (ticker XOM) and the share prices of Occidental Petroleum (OXY) are from FinancialModelingPrep, the S&P 500 from S&P Dow Jones Indices through the same provider, and the monthly price of Brent crude oil from the World Bank's commodity price data (the Pink Sheet). The terms of the deal follow the press release of 1 December 1998, the conditions the Federal Trade Commission's analysis of its consent order, the completion and the accounting method ExxonMobil's annual report on Form 10-K for 1999.

**How the series is built:** the merger was accounted for as a pooling of interests, so ExxonMobil's own reports restate 1997 and 1998 as if the two companies had always been one. The data has those restated results for 1997 and 1998 (net income of $11.7 billion and $8.0 billion) but Exxon's results alone for earlier years, so the net income chart starts in 1997. Revenue in the data is not on the same basis across the merger, which is why the article uses net income. Prices are adjusted for share splits and leave out dividends.

**What I did to it:** prices are set to 100 at the last close before the talks were confirmed (25 November 1998) and, for Occidental, at the last close before Anadarko accepted its offer (8 May 2019). Exxon stood at 103.2 on 30 November 1998 and 98.5 on 1 December, at 109.1 when the merger closed on 30 November 1999 against 117.0 for the S&P 500, at 257.8 at the end of 2007 against 123.7, and at 331.2 on 31 December 2025 against 576.8. Brent averaged $9.80 in December 1998, $24.60 in November 1999 and $69.10 in 2025. Net income was $7.9 billion in 1999, $17.7 billion in 2000, $45.2 billion in 2008, -$22.4 billion in 2020 and $28.8 billion in 2025, on revenue of $323.9 billion in 2025. Occidental fell 53.4% on 9 March 2020, reached 14.7 on 28 October 2020 and ended 2020 at 28.7, against 130.4 for the S&P 500. Its total debt was $10.3 billion at the end of 2018 and $40.0 billion at the end of 2019.

**Limits:** Mobil's own shares stopped trading in 1999, so the return of the people who sold it can't be followed in the data. Neither price line includes dividends, which were a large part of the return on an oil company over these years. The data shows when profits rose, not how much of the rise came from the merger and how much from the oil price, and ExxonMobil did not report the savings in a way that can be checked against its accounts.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Gregor Andrade, Mark Mitchell and Erik Stafford, "[New Evidence and Perspectives on Mergers](https://www.aeaweb.org/articles?id=10.1257/jep.15.2.103){:target="_blank"}", Journal of Economic Perspectives (2001), on why mergers come in waves within one industry. Sara Moeller, Frederik Schlingemann and René Stulz, "[Wealth Destruction on a Massive Scale? A Study of Acquiring-Firm Returns in the Recent Merger Wave](https://doi.org/10.1111/j.1540-6261.2005.00745.x){:target="_blank"}", Journal of Finance (2005), on what the large deals of the late 1990s did to the buyers' shareholders.

{% include ft-charts-script.html %}
