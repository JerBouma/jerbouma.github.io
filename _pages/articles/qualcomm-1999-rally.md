---
title: "Qualcomm's 1999 Rally: A 27-Fold Year and a 20-Year Wait"
seo_title: "Qualcomm's 1999 Stock Rally: 2,600% in One Year and After"
date: 2029-12-11 15:00:00 +0100
last_modified_at: 2028-09-05
permalink: /articles/qualcomm-1999-rally
excerpt: "Qualcomm's share price rose about 27 times in 1999, the largest gain in the S&P 500. Its sales grew about fourteenfold over the next 25 years, and the price still needed until November 2019 to pass its record of January 2000."
description: "Qualcomm's 1999 stock rally of about 2,600%: the Ericsson deal, the sale of its phone business, the crash of 2000 to 2002 and 20 years back to the record."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In 1999 Qualcomm decided to stop making phones and network equipment and to keep the patents behind them. Investors paid as if every phone of the next decade would pay it a royalty."
cover:
  image: /assets/images/articles/qualcomm-1999-rally/cover.jpg
  alt: "The opened case of a cdmaOne mobile phone from around 1999, with gold-coloured metal shielding on the left and a green circuit board full of small chips on the right."
  credit: "Samsung CDMA Phone, Steve Jurvetson, CC BY 2.0, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Samsung_CDMA_Phone.jpg"
  position: "50% 50%"
  creator: "Steve Jurvetson"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 29 December 1999 Walter Piecyk, an analyst at PaineWebber, started covering Qualcomm with a price target, the price he expected the shares to reach, of $1,000. That was before the shares were split four-for-one that week. He expected the company to collect as much as $20 billion in royalties on its mobile phone technology, and that day its shares rose by almost a third. Qualcomm was already the best performer in the S&P 500 that year.[^cnn99] By the last trading day of 1999 its share price was about 27 times where it had started the year.

What did investors buy at that price, and did the business ever earn it? The business itself did well. Its sales grew about fourteenfold over the next 25 years, and phone makers kept paying royalties on its patents all that time. Yet the share price fell almost 90% in two and a half years, and only passed its record of January 2000 in November 2019. The figures here are Qualcomm's accounts from fiscal 1995 and its share price from 1995, set against the S&P 500.

## Investors Paid for the Patents

Qualcomm was founded in San Diego in 1985, and its engineers worked out how to make CDMA practical. CDMA lets many phones share the same radio signal by giving each call its own code. For most of the 1990s it did everything itself: it designed the chips, made the phones, built the network equipment and licensed its patents to everyone else who wanted to use CDMA. It was also fighting Ericsson, the Swedish maker of network equipment, in court over those patents and over which standard the next generation of mobile networks would use.

In March 1999 the two companies settled. They agreed to license each other's patents, with royalties on every CDMA phone either of them sold, and to back one world standard for the third generation of CDMA networks. As part of the deal Ericsson bought Qualcomm's network equipment business.[^ericsson] For investors this answered the big question about the company: the next generation of phones, whatever their maker, would pay Qualcomm. The share price through that year:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["QCOM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-03", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

history = toolkit.get_historical_data()
close = history["Close"][["QCOM", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# 31 December 1998 set to 100
price = close.loc["1998-12-31":] / close.loc["1998-12-31"] * 100

# the record, the low after it and the first close above the record
record = close.loc["1999-01-01":"2000-12-31", "QCOM"].idxmax()
low = close.loc[record:"2003-12-31", "QCOM"].idxmin()
back = close.loc[record:, "QCOM"].gt(close.loc[record, "QCOM"]).idxmax()
```
{% endcapture %}
{% include ft-chart.html id="qcm-price" src="/assets/data/article-charts.json" label="Share price of Qualcomm and the S&P 500, 31 December 1998 = 100, 1999 to 2002 and 1999 to 2025" code=code_price mcp="What were the closing prices of Qualcomm (QCOM) and the S&P 500 (^GSPC) on 31 December 1998, 31 December 1999, 3 January 2000, 5 August 2002, 7 November 2019 and 31 December 2025, from Yahoo Finance?" %}

Over the same year the S&P 500 rose by about a fifth, and on the first trading day of 2000 Qualcomm set a record that would stand for almost 20 years. **At the end of 1999 a buyer paid about 450 times what Qualcomm had earned per share in the previous four quarters.** That price-to-earnings ratio, the share price divided by a year's earnings per share, meant buyers were paying for profits many years out, on the assumption that the royalties of the next generation of phones would come to Qualcomm.

## Fewer Sales, Higher Margins

In December 1999 Qualcomm agreed to sell its phone business to Kyocera of Japan, with its manufacturing equipment, the stock of phones and the customer contracts. Kyocera would keep buying most of its chips from Qualcomm and keep paying royalties.[^kyocera] That left Qualcomm with two businesses: designing the chips that sat inside other companies' phones, and licensing its patents. Both cost far less to deliver than a phone does, and the accounts soon showed it:

{% capture code_quarters %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["QCOM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1997-01-01", end_date="2003-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# revenue in billions of dollars and gross margin in % per quarter; "1999Q4" is the fiscal quarter that ended in December 1999
quarters = pd.DataFrame({"Revenue": income["Revenue"] / 1e9, "Gross margin": income["Gross Profit"] / income["Revenue"] * 100}).loc["1997Q1":"2003Q4"]
```
{% endcapture %}
{% include ft-chart.html id="qcm-quarters" src="/assets/data/article-charts.json" label="Quarterly revenue and gross margin of Qualcomm, quarters ended March 1997 to December 2003" code=code_quarters mcp="What were the quarterly revenue and gross profit of Qualcomm (QCOM) from 1997 to 2003?" %}

Gross margin is what is left of each dollar of sales after the direct cost of what was sold. For a phone maker that cost is most of the price, and for a patent licence it is almost nothing. **Qualcomm's gross margin went from about 30% in 1998 to about 60% from the middle of 2000.** Revenue per quarter fell by about a third once the phones were gone. That was the plan, even if the headline figures looked worse for it.

That part of the 1999 bet turned out right. Qualcomm became a company that took a cut of a whole industry's sales without having to build most of the products, and its gross margin has stayed above half of its sales in every fiscal year since.

## The Price Fell Faster Than the Business

From the first days of 2000 the price went the other way. During 2000 the dot-com bubble burst, technology shares fell across the board, and the market began to ask how fast the new networks would really come. In June 2000 China Unicom, which had taken a licence from Qualcomm that February, said it would wait for a later version of the technology rather than build a CDMA network straight away. By then the shares had lost almost two thirds of their value since January.[^china] They ended 2000 at less than half the record, and kept falling with the rest of the technology market until August 2002:

{% capture code_years %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["QCOM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# revenue and net income in billions of dollars per fiscal year (to late September)
years = pd.DataFrame({"Revenue": income["Revenue"], "Net income": income["Net Income"]}).loc["1995":"2025"] / 1e9

# diluted earnings per share
eps = income["Net Income"] / income["Weighted Average Shares Diluted"]
```
{% endcapture %}
{% include ft-chart.html id="qcm-years" src="/assets/data/article-charts.json" label="Revenue and net income of Qualcomm, fiscal 1995 to 2005 and 1995 to 2025" code=code_years mcp="What were the revenue and net income of Qualcomm (QCOM) in each fiscal year from 1995 to 2025?" %}

At the low the price was about 87% below the record, against a fall of about 43% for the S&P 500. Fiscal 2001 even ended with a loss, because money Qualcomm had put into other wireless companies had to be written down. The business underneath kept going all the same. Phone makers kept paying royalties, more and more of them bought Qualcomm's chips, and from fiscal 2002 sales grew again, every year until fiscal 2008.

**Qualcomm's revenue grew from about $3 billion in fiscal 2000 to about $44 billion in fiscal 2025, and its share price first closed above the record of January 2000 on 7 November 2019.** That is almost 20 years of a growing, highly profitable business spent catching up with one year of buying. A shareholder who reinvested the dividends was back at the record in March 2014.

At the end of December 2025 Qualcomm's share price was about 1.9 times the record of January 2000. The S&P 500 had risen to about 4.7 times its level of that day over the same years. The same thing happened to [Cisco after the dot-com peak](/articles/cisco-dot-com-bubble), where the wait was even longer, and to [the Nasdaq as a whole](/articles/dot-com-bubble-2000).

## Then and Now: Moderna After Its Vaccine

Moderna, which makes medicines from messenger RNA, had its own one-year rally two decades later. Until 2020 it had almost no sales and had never made a profit. Its vaccine against COVID-19 was the second to be cleared for use in the United States, on 18 December 2020,[^fda] and that year its share price rose more than fivefold. By its record of 9 August 2021 it was about 25 times where it had been at the end of 2019:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["MRNA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-02", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["MRNA", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# 31 December 2019 set to 100
price = close.loc["2019-12-31":] / close.loc["2019-12-31"] * 100

# revenue and net income in billions of dollars per year
statements = Toolkit(["MRNA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
income = statements.get_income_statement().T.astype(float)
income.index = income.index.astype(str)
years = pd.DataFrame({"Revenue": income["Revenue"], "Net income": income["Net Income"]}).loc["2019":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="qcm-then-now" src="/assets/data/article-charts.json" label="Share price of Moderna and the S&P 500, 31 December 2019 = 100, 2019 to 2025, and its revenue and net income, 2019 to 2025" code=code_then_now mcp="What were the closing prices of Moderna (MRNA) and the S&P 500 (^GSPC) on 31 December 2019, 31 December 2020, 9 August 2021, 20 November 2025 and 31 December 2025, and the revenue and net income of Moderna in each year from 2019 to 2025?" %}

At the record the price was about 60 times what Moderna had earned in the previous four quarters, far less than Qualcomm's 450. Much more profit was also on its way, as Moderna earned about $12 billion over 2021 as a whole. **Moderna's sales fell from about $19 billion in 2022 to about $2 billion in 2025, and its share price ended 2025 about 94% below the record.** As the pandemic faded, far fewer people and governments bought the vaccine, and Moderna had nothing of the same size to replace it.

Qualcomm's investors were right about a stream of income that would last for decades, and paid for 20 years of it in advance. Moderna's investors paid for income that turned out to be a one-off. What I would watch in both cases is where the revenue comes from: how much of it comes from sales that repeat every year, such as Qualcomm's royalty on each new phone, and how much from a single event, such as the pandemic orders for Moderna's vaccine, set against what the share price assumes.

[^cnn99]: [CNNfn, "Techs rally behind Qualcomm, Egghead.com", 29 December 1999 (archived copy)](https://web.archive.org/web/20041209033534/http://money.cnn.com/1999/12/29/markets/techwrap/){:target="_blank"}
[^ericsson]: [Qualcomm, "Ericsson and Qualcomm Reach Global CDMA Resolution", 24 March 1999](https://www.qualcomm.com/news/releases/1999/03/ericsson-and-qualcomm-reach-global-cdma-resolution){:target="_blank"}
[^kyocera]: [Qualcomm, "Qualcomm and Kyocera Sign Agreement for Terrestrial CDMA Phone Business", 22 December 1999](https://www.qualcomm.com/news/releases/1999/12/qualcomm-and-kyocera-sign-agreement-terrestrial-cdma-phone-business){:target="_blank"}
[^china]: [CNNfn, "China snubs Qualcomm", 5 June 2000 (archived copy)](https://web.archive.org/web/20050430015812/http://money.cnn.com/2000/06/05/technology/qualcomm/index.htm){:target="_blank"}
[^fda]: [NPR, "Moderna's COVID-19 Vaccine Becomes 2nd To Earn FDA Authorization", 18 December 2020](https://www.npr.org/sections/coronavirus-live-updates/2020/12/18/947948227/modernas-covid-19-vaccine-becomes-2nd-to-earn-fda-authorization){:target="_blank"}
[^fy25]: [Qualcomm, results for the fourth quarter and fiscal 2025, 5 November 2025 (exhibit 99.1, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/804328/000080432825000084/qcom092825erex991.htm){:target="_blank"}

### Data and method

**Source:** the annual and quarterly accounts of Qualcomm (ticker QCOM) from fiscal 1995 and the annual accounts of Moderna (MRNA) from 2019 are from FinancialModelingPrep. Daily closing prices of Qualcomm and the S&P 500 (^GSPC) from 3 January 1995, and of Moderna from 2 January 2019, are from Yahoo Finance. The events follow Qualcomm's press releases of 24 March and 22 December 1999, CNNfn's reports of 29 December 1999 and 5 June 2000, Qualcomm's results release for fiscal 2025 and NPR on the vaccine authorisation.

**How the series is built:** Qualcomm's fiscal year ends on the last Sunday of September. FinancialModelingPrep labels its quarters by calendar quarter, so "1999Q4" is the quarter to 26 December 1999 (revenue of $1.12 billion, as in Qualcomm's own filing); the chart labels each quarter by the month it ended. Gross margin is gross profit divided by revenue. Share prices are closing prices adjusted for Qualcomm's share splits of 1999 and 2004, without dividends; the dividend-reinvested date uses Yahoo Finance's adjusted close.

**What I did to it:** prices are set to 100 on 31 December 1998 for Qualcomm and on 31 December 2019 for Moderna. Qualcomm closed 1999 at 27.19 times its close of 31 December 1998 (a rise of 2,619%), against 1.20 times for the S&P 500, and set its record on 3 January 2000 ($89.66 after splits). On 5 June 2000 the price was 62.5% below the record. Its price-to-earnings ratio at the end of 1999 is the close of 31 December 1999 divided by the diluted earnings per share of the four quarters to December 1999 ($0.197), about 447. Quarterly revenue fell from $1.12 billion in the quarter to December 1999 to $0.73 billion in the quarter to March 2000; gross margin was 31.7% in the quarter to December 1998, 42.1% a year later and 61.5% in the quarter to June 2000. At the end of 2000 the price was 54.2% below the record, and at the low of 5 August 2002 86.8% below, while the S&P 500 was 42.6% lower. Revenue was $3.20 billion in fiscal 2000 and $44.28 billion in fiscal 2025; net income was $0.67 billion, -$0.55 billion in fiscal 2001 and $5.54 billion in fiscal 2025. The first close above the record was $89.98 on 7 November 2019; with dividends reinvested it was 18 March 2014. The close of 31 December 2025 was $171.05, 1.91 times the record (3.08 times with dividends reinvested, against 4.70 times for the S&P 500). Moderna rose 5.34 times in 2020 and was 24.8 times its close of 31 December 2019 at its record of 9 August 2021 ($484.47), 60.5 times its diluted earnings per share of the four quarters to June 2021 (17.1 times those of 2021 as a whole). Its revenue was $17.7 billion in 2021, $18.9 billion in 2022 and $1.9 billion in 2025; net income $12.2 billion in 2021 and -$2.8 billion in 2025. Its low was 95.4% below the record on 20 November 2025, and it ended 2025 at 6.1% of the record.

**Limits:** one-off items move single years of net income: write-downs of investments and loans in fiscal 2001, a tax charge after the US tax reform of December 2017 in fiscal 2018, and a non-cash tax charge of about $5.7 billion on deferred tax assets in fiscal 2025.[^fy25]

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Qualcomm's [Form 10-K for fiscal 2000](https://www.sec.gov/Archives/edgar/data/0000804328/000091205700047095/a2029329z10-k.txt){:target="_blank"}, the first annual report after the sale of its network equipment and phone businesses, on how the company described its licensing and chip model.

{% include ft-charts-script.html %}
