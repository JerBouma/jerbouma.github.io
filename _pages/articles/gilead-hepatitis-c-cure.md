---
title: "Gilead's Hepatitis C Cure: Sales Fell 85% in Four Years"
seo_title: "Gilead's Hepatitis C Cure, 2011 to 2025"
date: 2034-10-31 15:00:00 +0100
last_modified_at: 2034-10-31
permalink: /articles/gilead-hepatitis-c-cure
excerpt: "Gilead's hepatitis C pills cured more than nine in ten patients and tripled its revenue in two years. Then its hepatitis C sales fell 85% in four years, and the shares halved while the S&P 500 rose."
description: "How Gilead's hepatitis C cure tripled its revenue by 2015, then sales fell from $19.1 billion to $2.9 billion by 2019 and the shares halved while the S&P 500 rose."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Gilead bought a small company with one promising molecule and turned it into a cure for a disease that ruins the liver. Each patient it cured was one it would never sell to again."
cover:
  image: /assets/images/articles/gilead-hepatitis-c-cure/cover.jpg
  alt: "A colourised electron micrograph of a single round hepatitis C virus particle, glowing red and orange against a dark blue background."
  credit: "Hepatitis C virion, micrograph by Maria Teresa Catanese and Charles M. Rice (The Rockefeller University), colourised by NIAID, CC BY 2.0 (NIH Image Gallery, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:HepatitisC.jpg"
  position: "50% 50%"
  creator: "NIAID"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 6 December 2013 the US Food and Drug Administration approved Sovaldi, a pill from Gilead Sciences for chronic hepatitis C. Hepatitis C is a virus that slowly damages the liver, and the treatments until then meant months of interferon injections with harsh side effects and a good chance of failing. Sovaldi was the first medicine that could treat some patients without them.[^fda] Gilead's hepatitis C pills went on to cure more than nine in ten of the patients who took them, and within two years they made more money than the rest of the company together.

What happens to a company when its best product cures the disease it treats? For Gilead, revenue nearly tripled between 2013 and 2015, and then its hepatitis C sales fell by 85% in four years, from $19.1 billion to $2.9 billion. A medicine for a chronic disease sells again every month, while a cure sells once per patient, so the faster it works, the faster it runs out of patients. On top of that, competition from AbbVie pushed down the price Gilead got for each treatment. The figures are Gilead's yearly accounts from 2005 to 2025, its sales by medicine from 2013 to 2017, and its share price against the S&P 500 from the end of 2011 to the end of 2025.

## Gilead Paid $11 Billion for a Pill Still in Testing

Gilead was an HIV company. Its pills, such as Truvada and Atripla, turned HIV into a disease people could live with for decades, and patients took them every day. On 21 November 2011 it announced that it would buy Pharmasset, a company from New Jersey with no product on the market, for $137 a share in cash, about $11 billion. That was 89% more than Pharmasset's shares had closed at on the trading day before.[^deal] What Gilead paid for was one molecule in late testing, then called PSI-7977, which would become sofosbuvir and later Sovaldi.

Investors did not like the price at first. Gilead's shares fell 9% on the day of the announcement, in a market that fell about 2%. Over the next three and a half years they left the market far behind:

{% capture code_run %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GILD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2011-11-01", end_date="2015-06-23", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["GILD", "Benchmark"]]

# both = 100 on 18 November 2011, the last close before the Pharmasset deal
close = close.loc["2011-11-18":"2015-06-23"]
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="hcv-run" src="/assets/data/article-charts.json" label="Share price of Gilead Sciences against the S&P 500, 18 November 2011 = 100, to 23 June 2015" code=code_run mcp="What were the daily closing prices of Gilead Sciences (GILD) and the S&P 500 (^GSPC) from Yahoo Finance from 18 November 2011 to 23 June 2015, rebased to 100 on 18 November 2011?" %}

**From the day before the deal to its peak on 23 June 2015, Gilead's share price rose about six times, against less than double for the S&P 500.** Most of that rise came before Sovaldi sold a single pill. By the day of the approval the shares already stood at almost four times their level before the deal, because the test results had shown that the medicine worked, and investors could count the patients who were waiting for it.

## The First Pill Cost $1,000

Gilead set the price of Sovaldi at $84,000 for a 12-week course, about $1,000 a pill. Pharmasset, in a filing two weeks after the deal was announced, had projected about $36,000 per treatment in the United States. An investigation by two US senators, Ron Wyden and Charles Grassley, later concluded that Gilead's pricing was driven by revenue and that the company had played down warnings about what the price would do to patients' access.[^senate] Many insurers and state health programmes rationed the medicine, often to the patients whose livers were already badly damaged.

Even with those limits, the sales came in very fast:

{% capture code_sales %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GILD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2017-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

products = toolkit.get_revenue_product_segmentation()

# hepatitis C sales in billions of US dollars, per medicine
hepatitis_c = products.loc[["Sovaldi", "Harvoni", "Epclusa", "Vosevi"], "2013":"2017"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="hcv-sales" src="/assets/data/article-charts.json" label="Hepatitis C sales of Gilead Sciences by medicine, 2013 to 2017" code=code_sales mcp="What were the yearly sales of Sovaldi, Harvoni, Epclusa and Vosevi of Gilead Sciences (GILD) from 2013 to 2017, from FinancialModelingPrep?" %}

**Gilead's hepatitis C medicines sold $12.4 billion in 2014, their first full year, and $19.1 billion in 2015.** Most of 2015 was Harvoni, approved in October 2014, which combined sofosbuvir with a second medicine in one pill. Gilead was selling, all at once, to the patients who had waited years for a treatment they could bear, and that wave could only come once. Gilead wrote in its annual report that the number of new patients starting treatment had been falling since the spring of 2015, and that patient starts were what drove its hepatitis C revenue in the first place.[^k16]

## Every Patient Cured Was One Fewer to Treat

From 2016 two things pushed the sales down together. The first was the cure itself. A patient with HIV takes a Gilead pill for life, while a patient with hepatitis C took one for twelve weeks and was done, and every cure also left one fewer person who could pass the virus on. The second was competition. AbbVie launched its own hepatitis C medicines at the end of 2014 and a newer one, Mavyret, in 2017, and Gilead had to give insurers ever larger discounts to keep its pills on their lists of covered medicines. Gilead's hepatitis C sales fell to $3.7 billion in 2018 and $2.9 billion in 2019, and that last fall was mostly lower prices.[^k19]

Gilead's revenue took most of that loss:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GILD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# revenue in billions of US dollars, calendar years
revenue = income.loc["Revenue", "2005":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="hcv-revenue" src="/assets/data/article-charts.json" label="Revenue of Gilead Sciences, 2010 to 2019 and 2005 to 2025" code=code_revenue mcp="What was the yearly revenue of Gilead Sciences (GILD) from 2005 to 2025, from FinancialModelingPrep?" %}

**Gilead's revenue fell from $32.6 billion in 2015 to $22.4 billion in 2019, almost a third less.** The rest of the company kept growing under it. Without hepatitis C, Gilead sold about $13.5 billion in 2015 and about $17 billion in 2017, most of it from newer HIV pills. So the cure brought Gilead the largest profits in its history, and the business that carried the company afterwards was the old one, where patients take a pill every day.

In 2025 Gilead's revenue was $29.4 billion, still below its level of 2015.

## The Profit Went Back to Shareholders

Pharmasset had worked out that a pill would cost about a dollar to make, and Gilead sold it for $1,000. That leaves an unusual amount of profit. In 2015 Gilead kept more than half of its revenue as net income:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GILD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2019-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
cash_flow = toolkit.get_cash_flow_statement()

# net income and share buybacks in billions of US dollars
net_income = income.loc["Net Income", "2010":"2019"] / 1e9
buybacks = -cash_flow.loc["Common Stock Purchased", "2010":"2019"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="hcv-profit" src="/assets/data/article-charts.json" label="Net income of Gilead Sciences, 2010 to 2019" code=code_profit mcp="What were the yearly net income and the common stock purchased of Gilead Sciences (GILD) from 2010 to 2019, from FinancialModelingPrep?" %}

**Gilead's net income rose from $3.1 billion in 2013 to $18.1 billion in 2015, about six times as much.** Much of that cash went straight back to shareholders. From 2014 to 2016 Gilead bought back about $26 billion of its own shares, and it paid its first dividend in 2015. Buying back shares at the top of a business that was about to shrink turned out to be expensive. In 2016 alone Gilead paid about $89 a share on average, and at the end of 2018 the shares closed at about $63.

Much of the low profit of 2017 is a one-off tax charge of about $5.8 billion, from the US tax reform of December 2017 on profits held abroad, which is why it fell further than the sales did. In the same year Gilead paid about $12 billion for Kite Pharma, a maker of cell therapies for cancer, its first large step away from viruses.

## The Shares Halved While the Market Rose

Investors saw the fall coming before the accounts did. At the end of 2015 Gilead's shares traded at about 8.5 times that year's earnings per share, a low multiple for a company that had just raised its profit by half, which means investors already expected those earnings to shrink. They were right, and the shares fell further:

{% capture code_peak %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GILD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["GILD", "Benchmark"]]

# both = 100 on 23 June 2015, Gilead's peak
rebased = close / close.loc["2015-06-23"] * 100
```
{% endcapture %}
{% include ft-chart.html id="hcv-peak" src="/assets/data/article-charts.json" label="Share price of Gilead Sciences against the S&P 500, 23 June 2015 = 100, 2015 to 2019 and 2015 to 2025" code=code_peak mcp="What were the daily closing prices of Gilead Sciences (GILD) and the S&P 500 (^GSPC) from Yahoo Finance from 2 January 2015 to 31 December 2025, rebased to 100 on 23 June 2015?" %}

**By 24 December 2018 Gilead's shares had lost half their value since the peak, while the S&P 500 was about a tenth higher.** The fall took three and a half years, which is what a business running out of patients looks like from the outside. Year after year Gilead reported fewer new patients and lower prices, and each time investors lowered what they expected the medicines to earn after that.

Gilead's shares first closed above their price of 23 June 2015 again in October 2025, and in December 2025 they closed at $122.74, almost exactly where they had peaked, while the S&P 500 had more than tripled. Those prices leave out the dividends Gilead paid every quarter from 2015, so its shareholders did better than the price alone.

## Then and Now: Pfizer Lost Two Fifths of Its Revenue in a Year

Pfizer went through something similar a few years later, with a different kind of demand that ran out. Its COVID-19 vaccine, developed with BioNTech and authorised at the end of 2020, and its COVID-19 pill Paxlovid sold more than $56 billion together in 2022. In 2023, once governments stopped ordering in bulk, they sold about $12.5 billion.[^pfe] Those sales came down almost as fast as they had gone up:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

statements = Toolkit(["PFE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2024-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# revenue in billions of US dollars
revenue = statements.get_income_statement().loc["Revenue", "2019":"2024"] / 1e9

# share price against the S&P 500, = 100 on 31 December 2019
toolkit = Toolkit(["PFE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-12-01", end_date="2024-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["PFE", "Benchmark"]]
close = close.loc["2019-12-31":]
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="hcv-pfizer" src="/assets/data/article-charts.json" label="Revenue of Pfizer from 2019 to 2024, and its share price against the S&P 500 from 31 December 2019 to 31 December 2024" code=code_then_now mcp="What was the yearly revenue of Pfizer (PFE) from 2019 to 2024 from FinancialModelingPrep, and what were the daily closing prices of Pfizer (PFE) and the S&P 500 (^GSPC) from Yahoo Finance from 31 December 2019 to 31 December 2024, rebased to 100 on 31 December 2019?" %}

**Pfizer's revenue fell 41% in 2023, and from their peak in December 2021 to the end of 2024 its shares lost 57%, while the S&P 500 rose about a quarter.** Like Gilead, Pfizer's shares peaked a year before its revenue did. And like Gilead with Kite, Pfizer used the cash to buy its way into cancer medicines: in December 2023 it completed the purchase of Seagen for $229 a share, more than $40 billion.

Put next to each other, the two cases say the same thing. When a medicine's sales depend on a pool of patients that shrinks, the share price follows the size of that pool and how fast it empties, and the record sales of one year say little about the next. Goldman Sachs asked in 2018 whether curing patients is a sustainable business model, and used Gilead as its example.[^goldman] For a company like this I would watch the number of new patients starting treatment and the net price per treatment. Next to that, how much of its revenue comes from medicines that patients keep taking, which for Gilead were its HIV pills.

[^fda]: [US Food and Drug Administration, "FDA approves Sovaldi for chronic hepatitis C", 6 December 2013 (Internet Archive)](https://web.archive.org/web/20150107135424/http://www.fda.gov/NewsEvents/Newsroom/PressAnnouncements/ucm377888.htm){:target="_blank"}
[^deal]: [Gilead Sciences and Pharmasset, "Gilead Sciences to acquire Pharmasset, Inc. for $11 billion", 21 November 2011 (SEC filing)](https://www.sec.gov/Archives/edgar/data/882095/000119312511317733/d259746dex991.htm){:target="_blank"}
[^senate]: [US Senate Committee on Finance, staff report of Ron Wyden and Charles E. Grassley, "The Price of Sovaldi and Its Impact on the U.S. Health Care System", December 2015 (Internet Archive)](https://web.archive.org/web/20171206064843/https://www.finance.senate.gov/imo/media/doc/1%20The%20Price%20of%20Sovaldi%20and%20Its%20Impact%20on%20the%20U.S.%20Health%20Care%20System%20(Full%20Report).pdf){:target="_blank"}
[^k16]: [Gilead Sciences, annual report on Form 10-K for 2016 (SEC filing)](https://www.sec.gov/Archives/edgar/data/882095/000088209517000006/a2016form10-k.htm){:target="_blank"}
[^k19]: [Gilead Sciences, annual report on Form 10-K for 2019, with the hepatitis C sales of 2017 to 2019 (SEC filing)](https://www.sec.gov/Archives/edgar/data/882095/000088209520000006/a2019form10-k.htm){:target="_blank"}
[^pfe]: [Pfizer, annual report on Form 10-K for 2023, with the sales of Comirnaty and Paxlovid and the purchase of Seagen (SEC filing)](https://www.sec.gov/Archives/edgar/data/78003/000007800324000039/pfe-20231231.htm){:target="_blank"}
[^goldman]: [CNBC, "Goldman asks: 'Is curing patients a sustainable business model?'", 11 April 2018](https://www.cnbc.com/2018/04/11/goldman-asks-is-curing-patients-a-sustainable-business-model.html){:target="_blank"}

### Data and method

**Source:** yearly income and cash flow statements of Gilead Sciences (GILD) for 2005 to 2025 and its sales by product for 2013 to 2017, and yearly income statements of Pfizer (PFE) for 2019 to 2024, from FinancialModelingPrep. Daily closing prices of Gilead and the S&P 500 (^GSPC) from 18 November 2011 to 31 December 2025, and of Pfizer and the S&P 500 from 31 December 2019 to 31 December 2024, from Yahoo Finance. Gilead's hepatitis C sales of 2018 and 2019 are from its annual report for 2019, and Pfizer's sales of Comirnaty and Paxlovid from its annual report for 2023, because FinancialModelingPrep has no sales by product for these years.

**How the series is built:** revenue, net income and share buybacks are as reported, in US dollars. Hepatitis C sales are the sum of Sovaldi, Harvoni, Epclusa and Vosevi. Prices are adjusted for share splits and leave dividends out.

**What I did to it:** the price charts are rebased to 100 on a fixed day, 18 November 2011, 23 June 2015 and 31 December 2019, and use month-end closes, except the first tab of the chart from the peak, which is daily. Gilead closed at $19.94 on 18 November 2011 and at $18.13 on 21 November 2011, a fall of 9.1%, while the S&P 500 fell 1.9%; it closed at $73.99 on 6 December 2013 (3.7 times its level before the deal) and at $122.21 on 23 June 2015 (6.1 times, against 1.75 times for the S&P 500). Hepatitis C sales were $12.41 billion in 2014, $19.14 billion in 2015, $14.83 billion in 2016 and $9.14 billion in 2017; Gilead's annual report gives $3.69 billion for 2018 and $2.94 billion for 2019, 85% less than in 2015. Revenue was $11.20 billion in 2013, $32.64 billion in 2015, $22.45 billion in 2019 (31.2% less than in 2015) and $29.44 billion in 2025; revenue without hepatitis C was $13.50 billion in 2015 and $16.97 billion in 2017. Net income was $3.08 billion in 2013 and $18.11 billion in 2015, a net margin of 55.5%; share buybacks were $5.35 billion in 2014, $10.00 billion in 2015 and $11.00 billion in 2016, the last for 123 million shares (about $89 a share, from Gilead's annual report), against a close of $62.55 at the end of 2018. Dividends were paid from 2015, $1.87 billion that year. At the end of 2015 the shares closed at $101.19, 8.5 times the diluted earnings per share of $11.91. The low after the peak to the end of 2019 was $60.54 on 24 December 2018, 50.5% below the peak, when the S&P 500 stood 10.7% above its level of 23 June 2015; the lowest close after the peak was $56.65 on 30 December 2020. The first close above $122.21 was on 17 October 2025, and on 31 December 2025 the shares closed at $122.74 (100.4 on the 23 June 2015 = 100 base, against 322.3 for the S&P 500). Pfizer's revenue was $101.18 billion in 2022 and $59.55 billion in 2023 (41.1% less); its shares closed at $61.25 on 16 December 2021 and 56.7% lower at the end of 2024, while the S&P 500 rose 26.0% over the same days. Comirnaty sold $37.6 billion and Paxlovid $18.9 billion in 2022, and $11.2 billion and $1.3 billion in 2023.

**Limits:** FinancialModelingPrep has Gilead's sales by product only up to 2017, so the split between hepatitis C and the rest of the company after that comes from Gilead's own filings. The annual reports name both fewer patient starts and lower net prices as causes of the fall, but do not split it between the two for every year; that the cure itself emptied the pool of patients is the reading of Gilead and of the analysts quoted here, and the data shows the size and timing of the fall, not its exact causes. The share prices leave out dividends.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** the Senate Finance Committee's report on [the price of Sovaldi](https://web.archive.org/web/20171206064843/https://www.finance.senate.gov/imo/media/doc/1%20The%20Price%20of%20Sovaldi%20and%20Its%20Impact%20on%20the%20U.S.%20Health%20Care%20System%20(Full%20Report).pdf){:target="_blank"}, with Gilead's internal pricing documents; [Eli Lilly's Prozac patent expiry](/articles/eli-lilly-prozac-patent), on a drug maker that lost its best-known medicine to copies; and [Moderna and its COVID-19 vaccine](/articles/moderna-covid-vaccine), on another company whose sales rose and fell with one wave of patients.

{% include ft-charts-script.html %}
