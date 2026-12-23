---
title: "ASML's EUV Bet: Its Customers Paid to Build the Machine"
seo_title: "ASML and the EUV Bet: How One Machine Built a Monopoly"
date: 2029-06-26 15:00:00 +0200
last_modified_at: 2028-05-16
permalink: /articles/asml-euv-bet
excerpt: "In 2012 Intel, TSMC and Samsung paid €3.85 billion for a stake in ASML to get a machine that did not work yet. Revenue rose almost six times by 2023, and ASML became the only maker of EUV lithography machines."
description: "ASML's EUV bet from the 2012 customer co-investment to the first production machines: research spending, revenue, margins and the share price from 2005 to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For more than a decade ASML worked on a machine that printed chips with a light almost nobody could make bright enough. When the money and the patience ran short, its own customers paid for it."
cover:
  image: /assets/images/articles/asml-euv-bet/cover.jpg
  alt: "Close-up of a silicon wafer at an angle, with rows of identical chips that reflect red, yellow, green, blue and purple light."
  credit: "Silicon wafer, photo by Rob Bulmahn, May 2020, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:5C2A5953R_-_49913961083_%E2%80%93_Silicon_Wafer_20200519.jpg"
  position: "50% 50%"
  creator: "Rob Bulmahn"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On Monday 9 July 2012 ASML, a maker of chip machines from Veldhoven in the south of the Netherlands, announced that Intel would buy up to 15% of its shares and pay for part of its research. TSMC and Samsung followed within weeks. Together the three largest chip makers in the world paid €3.85 billion for 23% of the company and promised another €1.38 billion for its research over five years.[^ccip] What they wanted in return was a machine that did not work yet: a scanner that printed chips with extreme ultraviolet light, or EUV.

Why would customers pay for their supplier's research? Without EUV, the chips they planned for the next decade could not be made at a cost that paid off, and ASML could not carry the bill alone. It took another five years before the bet produced a machine that a factory could use, and by then ASML was the only company in the world that could sell one. The figures here are ASML's accounts from 2005, its share price in Amsterdam from 2010 and the AEX index.

## A Light Nobody Could Make Bright Enough

Chips are printed with light. A scanner shines light through a mask with the pattern of the chip and shrinks it onto a silicon wafer, layer after layer, and the shorter the wavelength of the light, the smaller the lines it can draw. In the 2000s the industry used light of 193 nanometres and squeezed ever finer patterns out of it with tricks such as printing the same layer two or four times. Each trick added steps, time and cost.

EUV light has a wavelength of 13.5 nanometres, about fourteen times shorter than that. The problem is that almost everything absorbs it, including air and glass. The machine has to work in a vacuum, with mirrors instead of lenses, made by Carl Zeiss in Germany, and the light itself is made by hitting tiny droplets of molten tin with a powerful laser, tens of thousands of times per second. ASML shipped its first two demonstration machines in 2006, to the research centre IMEC in Leuven and to a university laboratory in Albany, New York. They worked, but far too slowly: the light source was so weak that a machine could expose only a handful of wafers an hour, against well over a hundred on the older scanners.

Nikon and Canon, ASML's Japanese competitors, had stepped back from EUV, and ASML kept spending on it through the financial crisis of 2009, when chip makers stopped buying machines and its revenue fell by almost half:

{% capture code_rd %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ASML.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T

# research and development costs in billions of euros per year
research = income["Research and Development Expenses"] / 1e9
research.index = research.index.astype(str)
research = research.loc["2005":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="asml-rd" src="/assets/data/article-charts.json" label="Research and development spending of ASML in billions of euros per year, 2005 to 2023 and 2005 to 2025" code=code_rd mcp="What were the research and development expenses and the revenue of ASML (ASML.AS) in each year from 2005 to 2025?" %}

**ASML's research spending almost doubled between 2012 and 2014, to about €1 billion a year.** That was partly the money from Intel, TSMC and Samsung at work. Their money also paid for a second programme, the move to larger 450-millimetre wafers, which the industry later shelved. Research took about a sixth of ASML's revenue in those years, which is quite a lot for a company that still made almost all of its money on the older machines.

## Its Customers Paid for the Bet

The deal of 2012 was built so that ASML's other shareholders would not lose out. Intel paid €39.91 a share, and ASML handed the €3.85 billion it raised straight back to its existing shareholders in December 2012, in cash, while it combined every 100 shares into 77.[^ccip] So the customers paid for their stake and for the research, while the other shareholders got cash in return for giving up part of the company. The total number of shares stayed about the same. For the chip makers the stake was also a hedge: if EUV worked, part of the value would come back to them through the shares.

Next to that, ASML bought the suppliers it depended on. In October 2012 it agreed to buy Cymer, the San Diego company that made the light sources for its scanners, for about €1.95 billion, saying it wanted to speed up the work on EUV.[^cymer] In November 2016 it paid €1 billion for a quarter of Carl Zeiss SMT, the part of Zeiss that made its optics, to pay for the mirrors of the next generation of machines. Investors grew more convinced along the way:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of ASML and the AEX in Amsterdam, fetched two years at a time
parts = []
for year in range(2010, 2026, 2):
    daily = Toolkit(["ASML.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{min(year + 1, 2025)}-12-31", benchmark_ticker="^AEX", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(daily.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# 6 July 2012, the last close before the deal with Intel, set to 100
price = close.loc["2010-01-01":"2025-12-31"]
price = price / price.loc["2012-07-06"] * 100
```
{% endcapture %}
{% include ft-chart.html id="asml-price" src="/assets/data/article-charts.json" label="Daily closing price of ASML and the AEX in Amsterdam with 6 July 2012 set to 100, 2010 to 2023 and 2010 to 2025" code=code_price mcp="What were the closing prices of ASML (ASML.AS) and the AEX (^AEX) on 6 July 2012, 30 December 2016, 31 December 2019, 29 December 2023 and 31 December 2025?" %}

**By the end of 2016 ASML's shares were worth about twice as much as on the day before the Intel deal.** The AEX had risen by about half over the same years. At that point EUV had not yet earned ASML anything worth mentioning, so investors were paying for a machine they believed would come.

## The Machines Started Selling in 2017

The breakthrough was the light source. Year by year Cymer and ASML raised its power, and in 2017 ASML started shipping the NXE:3400B, the first EUV scanner fast enough for a chip factory. It shipped about ten of them that year. Samsung and TSMC put them into their production lines, and in October 2019 TSMC said that its first chips made with EUV had reached customers in high volume.[^tsmc]

Each of these machines is the size of a bus, ships in dozens of containers and costs far more than the scanners before it. Revenue followed once they were in the factories:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ASML.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T

# revenue in billions of euros per year
revenue = income["Revenue"] / 1e9
revenue.index = revenue.index.astype(str)
revenue = revenue.loc["2005":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="asml-revenue" src="/assets/data/article-charts.json" label="Revenue of ASML in billions of euros per year, 2005 to 2023 and 2005 to 2025" code=code_revenue mcp="What was the revenue of ASML (ASML.AS) in each year from 2005 to 2025?" %}

**Revenue rose almost six times between 2012 and 2023, to €27.6 billion.** Until 2016 it grew at the pace of the chip industry. From 2017 it rose much faster, because every chip maker that wanted to make the most advanced chips needed EUV machines and could buy them from only one place. The older scanners kept selling too, since a chip is printed in dozens of layers and only the finest ones need EUV.

In 2025 ASML's revenue was €32.7 billion, with a profit of €9.6 billion. At the end of December 2025 its shares closed at €921, about 17 times their level before the Intel deal, while the AEX had about tripled.

## Being the Only Supplier Showed in the Margins

A monopoly shows up first in what a company can charge. ASML's gross margin, the share of revenue left after the cost of the machines it sells, says how much room it has:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ASML.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

gross_margin = toolkit.ratios.get_gross_margin()
operating_margin = toolkit.ratios.get_operating_margin()
```
{% endcapture %}
{% include ft-chart.html id="asml-margin" src="/assets/data/article-charts.json" label="Gross and operating margin of ASML as a share of revenue, 2005 to 2025" code=code_margin mcp="What were the gross margin and the operating margin of ASML (ASML.AS) in each year from 2005 to 2025?" %}

**The gross margin stayed around 43% while the first EUV machines were sold, and rose to about 50% by 2023.** The first machines were expensive to build and did not yet run at full speed, so they earned less on every euro of sales than the older scanners. As production grew and the machines got faster, that changed. That is my reading of the timing. The accounts show the margins but not the price of each machine.

For an investor the lesson is how long the payoff took. ASML spent on EUV for well over a decade before it sold a machine that a factory could use, and its shareholders would have seen little of that in the earnings. The risk was carried in part by its customers, who had both the money and the strongest reason to want the machine to work.

## Then and Now: A Charity Paid for Vertex's Research

The same thing happened in medicine. Vertex Pharmaceuticals in Boston spent years on drugs for cystic fibrosis, an inherited disease of the lungs, and part of that research was paid for by the Cystic Fibrosis Foundation, a patient charity that received royalties on the drugs in return. Vertex's first such drug, Kalydeco, was approved in January 2012 but helped only a few percent of patients.[^kalydeco] In November 2014 the foundation sold its royalties to Royalty Pharma for $3.3 billion, before the broader drugs were ready.[^rp] On 21 October 2019 the US Food and Drug Administration approved Trikafta, a combination that worked for about nine in ten patients:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Vertex and the S&P 500, fetched two years at a time
parts = []
for year in range(2018, 2026, 2):
    daily = Toolkit(["VRTX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{year + 1}-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(daily.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# 18 October 2019, the last close before Trikafta was approved, set to 100
price = close.loc["2018-01-01":"2025-12-31"]
price = price / price.loc["2019-10-18"] * 100
```
{% endcapture %}
{% include ft-chart.html id="asml-then-now" src="/assets/data/article-charts.json" label="Daily closing price of Vertex Pharmaceuticals and the S&P 500 with 18 October 2019 set to 100, January 2018 to December 2025" code=code_then_now mcp="What were the closing prices of Vertex Pharmaceuticals (VRTX) and the S&P 500 (^GSPC) on 18 October 2019, 21 October 2019, 30 December 2022 and 31 December 2025, and what was its revenue in each year from 2014 to 2025?" %}

**Vertex's revenue almost tripled between 2019 and 2025, to $12 billion, but its shares beat the S&P 500 by far less.** Investors had seen Trikafta coming from the trial results, and much of the value was in the price before the approval. The shares rose 4% on the day and about three quarters by the summer of 2020, then fell back as the market waited for Vertex's next drugs. At the end of 2025 they were about 2.6 times their level before the approval, against 2.3 times for the S&P 500.

In both cases the people who needed the product most, or a charity acting for them, paid for part of the research and took part of the risk. ASML's shareholders were rewarded long after the deal, because EUV turned out to be the only way forward for the chip industry. Vertex's shareholders had priced in much of the success by the time it came. What I would watch in such a case is who else is paying for the research, and how much of the result the share price already assumes.

[^ccip]: [ASML, "ASML announces customer co-investment program aimed at accelerating innovation", 9 July 2012 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000937966/000119312512298069/d379366dex991.htm){:target="_blank"}; [ASML, "ASML issues shares to TSMC", 31 October 2012 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000937966/000119312512444096/d431549dex991.htm){:target="_blank"}
[^cymer]: [ASML, "ASML to acquire Cymer to accelerate development of EUV technology", 17 October 2012 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000937966/000119312512425701/d423300dex991.htm){:target="_blank"}
[^tsmc]: [TSMC, "TSMC's N7+ Technology is First EUV Process Delivering Customer Products to Market in High Volume", 7 October 2019](https://pr.tsmc.com/english/news/2010){:target="_blank"}
[^kalydeco]: [Vertex Pharmaceuticals, current report on Form 8-K on the approval of Kalydeco, 31 January 2012 (SEC filing)](https://www.sec.gov/Archives/edgar/data/875320/000110465912005497/a12-3903_18k.htm){:target="_blank"}
[^rp]: [Royalty Pharma, "Royalty Pharma Announces $3.3 Billion Royalty Transaction with Cystic Fibrosis Foundation Therapeutics", 19 November 2014](https://www.prnewswire.com/news-releases/royalty-pharma-announces-33-billion-royalty-transaction-with-cystic-fibrosis-foundation-therapeutics-283172211.html){:target="_blank"}

### Data and method

**Source:** the daily share prices of ASML (ticker ASML.AS) and the AEX (^AEX) in Amsterdam, of Vertex Pharmaceuticals (VRTX) and the S&P 500 (^GSPC), and the annual accounts of ASML from 2005 and Vertex from 2014, are from FinancialModelingPrep. The terms of the co-investment programme follow ASML's releases of 9 July and 31 October 2012 and TSMC's release of 5 August 2012; the Cymer deal ASML's release of 17 October 2012 (completed on 30 May 2013); the Zeiss stake ASML's announcement of 3 November 2016. TSMC's EUV production follows its release of 7 October 2019, and the Vertex facts its filing of 31 January 2012 and Royalty Pharma's release of 19 November 2014.

**How the series is built:** ASML reports in euros and its year ends in late December. Research and development is the cost as booked in the income statement; gross margin is revenue minus the cost of sales, operating margin is operating income, both as a share of revenue. Prices are adjusted for share splits and for the 77-for-100 share consolidation of December 2012, and leave out dividends and the €9.18 per share paid back that month.

**What I did to it:** prices are set to 100 at the last close before the news: 6 July 2012 for ASML and the AEX, 18 October 2019 for Vertex and the S&P 500. ASML closed at €52.57 (adjusted) on 6 July 2012, at 202.9 at the end of 2016 (the AEX at 155.9), at 1,296.7 at the end of 2023 and at 1,752.7 on 31 December 2025, when it closed at €921.40 (the AEX at 307.0). Its peak in the period was 1,906.4 on 12 July 2024. Research and development was €0.57 billion in 2012, €1.05 billion in 2014 and €3.72 billion in 2023; revenue €4.73 billion in 2012, €27.56 billion in 2023 and €32.67 billion in 2025; net income €9.61 billion in 2025. The gross margin was 41.7% in 2012, 43.4% in 2019, 50.2% in 2023 and 52.8% in 2025. Vertex rose 4.1% on 21 October 2019, stood at 172.0 on 20 July 2020 and at 257.3 on 31 December 2025 (the S&P 500 at 229.2); its revenue was $4.16 billion in 2019 and $12.0 billion in 2025.

**Limits:** the accounts do not split revenue or margins between EUV and the older machines, so the role of EUV in the growth after 2017 is read from the timing and ASML's own statements, not measured. Both share price lines leave out dividends, and the AEX and S&P 500 are price indices, so the comparisons are like for like but understate what a shareholder earned.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** ASML, "[ASML announces customer co-investment program aimed at accelerating innovation](https://www.sec.gov/Archives/edgar/data/0000937966/000119312512298069/d379366dex991.htm){:target="_blank"}" (2012), with the terms of the deal and the plan to return the money to shareholders. TSMC, "[TSMC and ASML Reach Agreement on Investment and Research](https://pr.tsmc.com/english/news/1734){:target="_blank"}" (2012), the second customer to join.

{% include ft-charts-script.html %}
