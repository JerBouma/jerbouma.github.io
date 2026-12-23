---
title: "IBM Sells Its PCs to Lenovo: Less Revenue, a Better Margin"
seo_title: "IBM's PC Sale to Lenovo in 2004: Revenue, Margins and Shares"
date: 2030-05-28 15:00:00 +0200
last_modified_at: 2031-01-21
permalink: /articles/ibm-pc-sale-lenovo-2004
excerpt: "In December 2004 IBM sold the personal computer business it had started in 1981 to Lenovo of China. IBM lost about $5 billion of revenue in a year, and its gross margin went from 37% to 40%."
description: "IBM's sale of its PC business to Lenovo in 2004: why IBM left the product it created, what it did to IBM's revenue, gross margin and shares, and what Lenovo got."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "IBM put the personal computer on office desks in 1981. Twenty-three years later it sold the business to a Chinese company that few people outside China had heard of."
cover:
  image: /assets/images/articles/ibm-pc-sale-lenovo-2004/cover.jpg
  alt: "The green-brown circuit board of an IBM 5150 personal computer from 1984 against a black background, with rows of black memory chips on the right, the processor and support chips in the middle and five long expansion slots on the left."
  credit: "IBM 5150 motherboard from 1984, photo by Oligopolism, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Ibm5150mobo1984black.jpg"
  position: "50% 50%"
  creator: "Oligopolism"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On the evening of 7 December 2004 in New York, the morning of 8 December in Beijing, IBM agreed to sell its personal computer business to Lenovo, the largest PC maker in China. Lenovo paid $650 million in cash and $600 million in its own shares, which made IBM the owner of almost a fifth of Lenovo. Lenovo also took on about $500 million of IBM's liabilities, meaning bills and other obligations it would now have to pay.[^8k] The ThinkPad laptops and the ThinkCentre desktops went with it.

Why would a company give up the product it is best known for? The PC had become a business that made money for IBM's suppliers and rivals, while IBM itself lost money on it. In 2005, the year the PCs left, IBM's revenue fell by about a twentieth, and the share of revenue it kept after direct costs went up. For anyone reading a company's accounts it is a clear case of a business getting smaller and more profitable at the same time. I use the yearly accounts of IBM from 1999 and of Lenovo from its fiscal year to March 2002, both to 2025. Next to that, I follow the share prices of both companies from the day of the deal to the end of 2010.

## IBM Made the PC and Others Made the Money

IBM launched its Personal Computer on 12 August 1981.[^chm] To get it to market quickly, it built the machine from parts anyone could buy: a processor from Intel and an operating system from a small company called Microsoft. That made the design easy to copy. Within a few years Compaq, Dell and many others sold machines that ran the same software for less, and Intel and Microsoft earned on every one of them. IBM was left with a product that sold in large numbers and earned little.

Inside IBM the PCs were hidden in the hardware group, next to far more profitable servers, so investors never saw what the PCs earned. A filing for the sale did show it: from the start of 2001 to the middle of 2004 the PC business lost close to a billion dollars before tax.[^losses] The company as a whole made a solid profit in those years:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IBM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# revenue and net income in billions of dollars, 1999 to 2008
revenue = income["Revenue"].loc["1999":"2008"] / 1e9
net_income = income["Net Income"].loc["1999":"2008"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="ipc-revenue" src="/assets/data/article-charts.json" label="Revenue and net income of IBM per year, 1999 to 2008, in billions of dollars" code=code_revenue mcp="What were the revenue and net income of IBM in each year from 1999 to 2008?" %}

**IBM's revenue fell by about $5 billion in 2005, the year the PCs left, and its profit still went up.** Revenue went from $96 billion to $91 billion, although IBM kept the PCs for the first four months of the year. The PCs had brought in close to a tenth of IBM's sales and lost money on them. With that business gone, the rest of the company could grow from a smaller base.

## Lenovo Grew Almost Five Times in a Year

Until then Lenovo sold its computers almost only in China. With the deal it got the ThinkPad brand and IBM's customers in large companies and governments around the world. Yang Yuanqing of Lenovo became chairman and Stephen Ward, who had run IBM's PC business, chief executive. Some members of the US Congress worried about a Chinese company buying a part of IBM, and a US committee that reviews foreign takeovers on national security grounds looked at the deal before it cleared it in March 2005.[^cfius] The sale was completed on 1 May 2005, and Lenovo became the third-largest PC maker in the world.[^close]

What Lenovo bought is easy to see in its accounts. Its fiscal year ends in March, so its first year with the IBM business ran from April 2005 to March 2006:

{% capture code_lenovo %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["0992.HK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# Lenovo's fiscal year ends on 31 March: the Toolkit labels the year to March 2006 as 2005
income.index = [str(int(year) + 1) for year in income.index.astype(str)]

# revenue and operating income in billions of dollars, years to March 2002 to 2025
revenue = income["Revenue"].loc["2002":"2025"] / 1e9
operating_income = income["Operating Income"].loc["2002":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="ipc-lenovo" src="/assets/data/article-charts.json" label="Revenue and operating income of Lenovo per fiscal year to March, 2002 to 2012, and revenue to 2025, in billions of dollars" code=code_lenovo mcp="What were the revenue and operating income of Lenovo (0992.HK) in each fiscal year from 2001 to 2024?" %}

**Lenovo's revenue went from about $3 billion to $13 billion in a year, and its operating profit fell.** The extra $10 billion of sales brought no extra profit, and IBM had been living with a business like that for years. Lenovo's own investors were not convinced at first: by the end of December 2004 its shares had lost about an eighth of their value.

Lenovo did make the business work, at a scale IBM never wanted. In its fiscal year to March 2025 it sold $69 billion worth of computers, phones, servers and services, about as much as IBM's revenue in 2025.

## IBM's Margin Rose Once the PCs Were Gone

The gross margin is the share of revenue left after the direct cost of the goods and services sold. It is what a company has to pay for research, sales, administration and profit. A PC maker buys most of its parts from others, so its gross margin is low. Software costs little to deliver once it is written, and services sell the know-how of skilled people, so IBM's margins on both are much higher:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IBM", "0992.HK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# gross profit as a share of revenue per year
ibm_gross_margin = (income.loc[("IBM", "Gross Profit")] / income.loc[("IBM", "Revenue")]).loc["1999":"2025"]

# Lenovo's year to March 2006 is labelled 2005 in the data, next to IBM's calendar 2005
lenovo_gross_margin = (income.loc[("0992.HK", "Gross Profit")] / income.loc[("0992.HK", "Revenue")]).loc["2005":"2011"]
```
{% endcapture %}
{% include ft-chart.html id="ipc-margin" src="/assets/data/article-charts.json" label="Gross margin of IBM per year, 1999 to 2008 and 1999 to 2025, and of IBM and Lenovo, 2005 to 2011" code=code_margin mcp="What was the gross margin of IBM and of Lenovo (0992.HK) in each fiscal year from 1999 to 2025?" %}

**IBM's gross margin went from 37% in 2004 to 40% in 2005 and kept rising.** In Lenovo's first year with the PCs its own gross margin was 14%. The sale was not the only reason, since IBM also kept moving towards software and services. But removing a large business with such a low margin lifts the average of what remains almost by itself.

IBM went down the same road twice more. In 2014 it sold its x86 servers, the ones built on Intel-type chips, to Lenovo as well, and in 2021 it split off Kyndryl, the part of its services that ran other companies' computer systems. In 2025 IBM's gross margin was 58%. Its revenue was lower than in 1999, but far more was left over from each dollar of it.

## Investors Waited for the Profits

On the day of the deal the market hardly reacted. Four months later IBM warned that its first-quarter profit would be lower than expected, because customers in Europe and Japan had put off deals in the last weeks of March.[^q1] That warning, not the PC sale, sent its shares down:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IBM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-12-07", end_date="2010-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["IBM", "Benchmark"]].dropna()

# both = 100 at the close of 7 December 2004, the day the sale was announced in New York
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="ipc-price" src="/assets/data/article-charts.json" label="Share prices of IBM against the S&P 500 and of Lenovo against the Hang Seng, 7 December 2004 to 31 December 2010" code=code_price mcp="What were the closing prices of IBM and the S&P 500 (^GSPC) on 7 December 2004, 29 April 2005, 31 December 2008 and 31 December 2010, from Yahoo Finance?" %}

**By the end of April 2005 IBM's shares were about a fifth lower than on the day of the deal.** They stayed behind the market until 2008. In the financial crisis of that year, when Lehman Brothers collapsed and the S&P 500 lost more than a third, IBM fell far less, and its profit kept growing. By the end of 2010 its shares were worth about half as much again as in December 2004, while the S&P 500 was less than a tenth higher.

That investors waited for the profits is my reading of the timing. The data shows that IBM's profit and share price rose after the PCs left. It cannot show how much of that came from the sale, from the growth of software and services, or from the company buying back its own shares with the cash it earned.

## Then and Now: Philips Left the Light Bulb

Philips started in 1891 in Eindhoven as a maker of light bulbs. In May 2016 it listed its lighting business on the stock exchange in Amsterdam, as Philips Lighting, at €20 a share.[^ipo] The lighting business was renamed Signify in 2018, and in September 2019 Philips sold its last shares in it.[^signify] What was left was a company of hospital equipment and personal care products:

{% capture code_philips %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["PHIA.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2019-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# revenue in billions of euros and gross margin, 2014 to 2019
revenue = income["Revenue"].loc["2014":"2019"] / 1e9
gross_margin = (income["Gross Profit"] / income["Revenue"]).loc["2014":"2019"]

# daily share price against the AEX, both = 100 at the close of 26 May 2016
prices = Toolkit(["PHIA.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-05-26", end_date="2019-12-31", benchmark_ticker="^AEX", convert_currency=False, enforce_source="YahooFinance")
close = prices.get_historical_data()["Close"][["PHIA.AS", "Benchmark"]].dropna()
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="ipc-philips" src="/assets/data/article-charts.json" label="Revenue and gross margin of Philips per year, 2014 to 2019, and its share price against the AEX from 26 May 2016 to 31 December 2019" code=code_philips mcp="What were the revenue and gross margin of Philips (PHIA.AS) in each year from 2014 to 2019, and its closing price and that of the AEX (^AEX) on 26 May 2016 and 31 December 2019?" %}

**Without lighting, Philips's revenue fell by more than a quarter and its gross margin rose from 43% in 2016 to 47% in 2018.** From the day before the listing to the end of 2019 its shares rose about four fifths, against about a third for the AEX.

Both companies gave up a product they were known for once others could make it just as well and for less. For a company that sells such a business, a professional would watch the gross margin of what is left, the revenue that goes with the sale, what the buyer pays for it, and whether the cash it frees up goes into the businesses that remain or back to shareholders.

[^8k]: [IBM, Form 8-K on the agreement with Lenovo, 7 December 2004 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000051143/000110465904038729/a04-14476_18k.htm){:target="_blank"}
[^chm]: [Computer History Museum, "August 12: IBM Introduces Personal Computer", This Day in History](https://www.computerhistory.org/tdih/August/12/){:target="_blank"}
[^losses]: [NBC News, "IBM PC unit has lost money for past 3.5 years", 31 December 2004](https://www.nbcnews.com/id/wbna6772928){:target="_blank"}
[^cfius]: [eWeek, "U.S. Committee Clears IBM-Lenovo Deal", March 2005](https://www.eweek.com/pc-hardware/u-s-committee-clears-ibm-lenovo-deal/){:target="_blank"}
[^close]: [Lenovo, "Lenovo Completes Acquisition of IBM's Personal Computing Division", press release, 1 May 2005](https://news.lenovo.com/pressroom/press-releases/lenovo-completes-acquisition-ibms-personal-computing-division/){:target="_blank"}
[^q1]: [The Register, "IBM spooks market with dismal Q1", 15 April 2005](https://www.theregister.com/2005/04/15/ibm_q1_2005/){:target="_blank"}
[^ipo]: [Philips, "Philips Lighting IPO priced at €20.00 per ordinary share", press release, 26 May 2016](https://www.philips.com/a-w/about/news/archive/standard/news/press/2016/20160526-philips-lighting-ipo-priced-at-eur-20-per-ordinary-share.html){:target="_blank"}
[^signify]: [Philips, "Royal Philips sells its remaining shares in Signify for total proceeds of approximately EUR 357 million", press release, 19 September 2019](https://www.philips.com/a-w/about/news/archive/standard/news/press/2019/20190919-royal-philips-sells-its-remaining-shares-in-signify-for-total-proceeds-of-approximately-eur-357-million.html){:target="_blank"}

### Data and method

**Source:** the yearly accounts of IBM (ticker IBM) for 1999 to 2025, of Lenovo (0992.HK) for its fiscal years to March 2002 to 2025 and of Philips (PHIA.AS) for 2014 to 2019 are from FinancialModelingPrep. Daily closing prices of IBM and the S&P 500 (^GSPC) and of Lenovo and the Hang Seng (^HSI) from 7 December 2004 to 31 December 2010, and of Philips and the AEX (^AEX) from 26 May 2016 to 31 December 2019, are from Yahoo Finance. The terms of the sale follow IBM's Form 8-K of 7 December 2004 and Lenovo's press release of 1 May 2005; the losses of the PC business follow IBM's quarterly filing as reported on 31 December 2004.

**How the series is built:** IBM's and Philips's years end on 31 December, Lenovo's on 31 March. The Toolkit labels Lenovo's year to March 2006 as 2005; I label each Lenovo year by the March it ends in. Gross margin is gross profit divided by revenue, and operating income is revenue minus the cost of sales and the running costs, before interest and tax. IBM's figures are as first reported, so 2004 still holds the whole PC business and 2005 four months of it. Philips's revenue for 2014 to 2016 includes lighting and from 2017 it does not.

**What I did to it:** the share prices are set to 100 at the close of 7 December 2004 (IBM and Lenovo) and 26 May 2016 (Philips), each with its market index on the same day. IBM's revenue was $96.29 billion in 2004 and $91.13 billion in 2005, its net income $7.48 billion and $7.93 billion, and its gross margin 36.9% in 2004, 40.1% in 2005, 44.1% in 2008 and 58.2% in 2025, on revenue of $67.54 billion. Lenovo's revenue was $2.89 billion in the year to March 2005, $13.28 billion in the year to March 2006 and $69.08 billion in the year to March 2025; its operating income $146 million and $112 million in the first two of those years, and its gross margin 14.0% in the year to March 2006. The PC business lost $397 million before tax in 2001, $171 million in 2002, $258 million in 2003 and $139 million in the first half of 2004. IBM's shares closed 29 April 2005 at 79.5 and the end of 2010 at 152.7, against 98.3 and 106.8 for the S&P 500; Lenovo's ended 2004 at 86.9 and 2010 at 186.2, against 100.0 and 161.8 for the Hang Seng. Philips's revenue was €24.52 billion in 2016 and €17.78 billion in 2017, its gross margin 43.3% in 2016 and 47.2% in 2018, and its shares ended 2019 at 181.0 against 134.6 for the AEX.

**Limits:** FinancialModelingPrep's figures can differ a little from the companies' own presentation; its gross profit for Lenovo before the year to March 2006 does not match Lenovo's reports, so the Lenovo margin starts in that year. IBM did not report its PC business on its own. "Close to a tenth of IBM's sales" is a rough figure: the Form 8-K put the PC revenue of IBM and Lenovo together at about $12 billion in 2003, about $3 billion of it Lenovo's. The share price lines are without dividends and say nothing about what caused a move. Philips had a large recall of breathing devices in June 2021, after the period shown here.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Clayton M. Christensen (1997), *The Innovator's Dilemma*, Harvard Business School Press, on why leading companies leave the low end of a market to newcomers; Louis V. Gerstner Jr. (2002), *Who Says Elephants Can't Dance?*, HarperBusiness, IBM's turn to services from the inside; and Paul Carroll (1993), *Big Blues: The Unmaking of IBM*, Crown, on how IBM lost control of the PC to Intel and Microsoft.

{% include ft-charts-script.html %}
