---
title: "Apple's 2019 China Warning: One Market Took the Whole Fall"
seo_title: "Apple's 2019 China Revenue Warning: iPhone Sales, Shares and Services"
date: 2033-02-08 15:00:00 +0100
last_modified_at: 2033-10-04
permalink: /articles/apple-china-warning-2019
excerpt: "On 2 January 2019 Apple cut its sales forecast for the holiday quarter, and its shares fell 10% the next day. Revenue in Greater China fell by more than the company's total revenue did, while services kept growing."
description: "Apple's China warning of January 2019: how a fall in iPhone sales in Greater China cut revenue, took 10% off the shares in a day, and what services did next."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Two months after telling investors that China was not a worry, Apple wrote to them that it was. The letter showed how much of the world's most valuable company rested on one product in one country."
cover:
  image: /assets/images/articles/apple-china-warning-2019/cover.jpg
  alt: "The top of an iPhone XS Max with a dark screen and its notch, leaning against a grey stone step."
  credit: "iPhone XS Max, Markus Kniebes, 2018, cropped, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:IPhone_XS_Max.jpg"
  position: "50% 40%"
  creator: "Markus Kniebes"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

After the market closed on 2 January 2019, Tim Cook sent a letter to Apple's shareholders. The company now expected revenue of about $84 billion for the three months to 29 December, its holiday quarter, against the $89 billion to $93 billion it had promised in November. He blamed the iPhone, and above all the iPhone in Greater China, where the economy had slowed more than Apple had foreseen and the trade dispute with the United States weighed on buyers.[^letter] It was the first time since the iPhone came out in 2007 that Apple had cut its forecast before a quarter was reported, and the next day its shares fell 10%.[^settle]

How much did China weigh on that quarter? Apple's revenue in Greater China fell by almost $5 billion compared with a year earlier. That is more than the company's total revenue fell, because revenue in the rest of the world grew slightly. A company that sells one product in large numbers in a few big markets can lose a large part of its growth in one quarter when one of those markets turns. The figures are Apple's quarterly revenue by region and its yearly revenue by product from 2015 to 2025, and its share price against the S&P 500 from July 2018 to the end of 2025.

## Two Months Earlier, China Was Not the Worry

The warning came after a strong autumn. In August 2018 Apple had become the first American company worth $1 trillion, and in September it launched three new iPhones, the XS, the XS Max and the cheaper XR. When it reported its results on 1 November 2018 it expected $89 billion to $93 billion of revenue for the holiday quarter, a little less than analysts had hoped for.[^q4]

Two other things from that evening stayed with investors. Apple said it would stop reporting how many iPhones, iPads and Macs it sold, as the number of units in a quarter said little about the strength of its business, in the words of its finance chief Luca Maestri.[^units] And on the call with analysts Tim Cook named Brazil, India, Russia and Turkey as markets where sales were under pressure, adding: "I would not put China in that category."[^settle]

Shareholders later sued over that sentence, arguing that Apple already knew demand in China was falling. Apple denied it and in March 2024 settled the case for $490 million, to avoid the cost of going on.[^settle] The shares fell 7% the day after the results, and kept falling with the rest of the market through November and December.

## China Lost More Than the Whole Shortfall

Greater China is Apple's name for mainland China, Hong Kong and Taiwan, at the time about a fifth of its sales. In the year before the warning it had been one of Apple's fastest-growing regions. Then, in the holiday quarter, it turned:

{% capture code_china %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", quarterly=True)

regions = toolkit.get_revenue_geographic_segmentation()
income = toolkit.get_income_statement()

# Greater China against the rest of the world, change on the same quarter a year earlier
china = regions.loc["Greater China"]
rest = income.loc["Revenue"].reindex(china.index) - china
change = (china / china.shift(4) - 1).to_frame("Greater China")
change["Rest of the world"] = rest / rest.shift(4) - 1
change = change.loc["2017Q1":"2019Q4"]

# revenue in Greater China per fiscal year, 2015 to 2025
yearly = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31")
china_yearly = yearly.get_revenue_geographic_segmentation().loc["Greater China"].loc["2015":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="acw-china" src="/assets/data/article-charts.json" label="Apple's revenue in Greater China and the rest of the world, change on a year earlier, 2017 to 2019, and Greater China by fiscal year, 2015 to 2025" code=code_china mcp="What was Apple's (AAPL) quarterly revenue by region and its total quarterly revenue from 2016 to 2019, and its yearly revenue in Greater China from fiscal 2015 to 2025?" %}

**In the holiday quarter of 2018 Apple's revenue in Greater China fell by more than a quarter, while in the rest of the world it grew by 1%.** In dollars, China lost $4.8 billion and the whole company $4.0 billion, so without China Apple would have reported a small rise. Cook's letter pointed the same way: lower iPhone revenue, mainly in Greater China, accounted for all of the shortfall against the forecast.[^letter]

Cook also gave other reasons. Fewer people replaced their iPhone, as the new models cost more, subsidies from phone companies had fallen away and Apple had cut the price of a new battery for older phones the year before. A strong dollar made iPhones dearer abroad. Those reasons applied everywhere, yet revenue outside China, taken together, still grew. My reading is that the economy there and local rivals such as Huawei did most of the damage, but the accounts only show where sales fell.

China came back. After the iPhone 12 came out in the autumn of 2020, sales there climbed to a record $74 billion in the financial year to September 2022. It fell again after that, and in the year to September 2025 it was $64 billion, about a sixth of Apple's revenue, against a fifth in 2018.

## A Tenth of the Company Gone in a Day

The shares had already fallen a long way before the letter. They reached a record on 3 October 2018, and by the last day of the year they were a third lower, against a fall of about a seventh for the S&P 500, the index of the 500 largest American companies. Then came the letter:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-06-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"][["AAPL", "Benchmark"]]

# Apple and the S&P 500 = 100 at Apple's record close of 3 October 2018
close = close.loc["2018-07-02":"2025-12-31"].dropna()
rebased = close / close.loc["2018-10-03"] * 100
to_2019 = rebased.loc[:"2019-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="acw-price" src="/assets/data/article-charts.json" label="Share price of Apple against the S&P 500, 3 October 2018 set to 100, 2018 to 2019 and 2018 to 2025" code=code_price mcp="What were the daily closing prices of Apple (AAPL) and the S&P 500 (^GSPC) from 2 July 2018 to 31 December 2019, rebased to 100 on 3 October 2018?" %}

**On 3 January 2019 Apple's shares had their worst day in almost six years and closed 39% below their October record.** That one day took about $74 billion off the value of the company.[^settle] The S&P 500 lost 2.5% that day, partly because of Apple.

The fall did not last. Apple's shares rose by 86% in 2019 and closed above their October record for the first time on 11 October 2019, a year after it was set. Revenue and net income both fell in fiscal 2019, so the recovery came from investors paying more for each dollar of profit. My reading is that the growth in services is a large part of why.

By the end of 2025 the shares were worth almost five times their record of October 2018, while the S&P 500 had a little more than doubled.

## Services Grew While the iPhone Shrank

In the fiscal year that included the warning, which ended in September 2019, iPhone revenue fell by 14%. Services grew by 16% to $46 billion. Services are mostly what Apple earns from people who already own its devices: the App Store, iCloud, Apple Music, AppleCare and payments, plus the money Google pays to be the default search engine on the iPhone:

{% capture code_mix %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31")

products = toolkit.get_revenue_product_segmentation()

# revenue from the iPhone and from services per fiscal year, in billions of US dollars
mix = products.loc[["iPhone", "Service"], "2015":"2025"].T / 1e9
to_2019 = mix.loc["2015":"2019"]
```
{% endcapture %}
{% include ft-chart.html id="acw-mix" src="/assets/data/article-charts.json" label="Apple's revenue from the iPhone and from services, fiscal 2015 to 2019 and 2015 to 2025" code=code_mix mcp="What was Apple's (AAPL) yearly revenue from the iPhone and from services from fiscal 2015 to 2025?" %}

Services were still small next to the iPhone, but Apple kept far more of each dollar they brought in. In fiscal 2019 its gross profit, what is left after the direct costs, was almost two thirds of services revenue, against about a third for the devices it sold.[^tenk] Every dollar that moved from hardware to services added to the profit margin, and services grew from people who already had an iPhone, whether or not they bought a new one that year. By no longer reporting how many phones it sold, Apple pointed investors to what those phones kept earning after they were bought.

**In fiscal 2025 services brought in $109 billion, about a quarter of Apple's revenue, against a seventh in 2018.** The iPhone still made up half of revenue, and its sales were back above their level of 2018. Over the same years, while services took a larger share, the share of all its revenue that Apple kept as gross profit rose from 38% to 47%.

## Then and Now: Estée Lauder and the Shoppers of Hainan

China slowed again after the pandemic, and in 2023 another American company found out how much it depended on Chinese buyers. Estée Lauder, the maker of Clinique, MAC and La Mer, sold much of its make-up and skin care to Chinese travellers in duty-free shops, in South Korea and on the Chinese island of Hainan. On 1 November 2023 it cut its forecast for the year, as those shoppers came back more slowly than it had expected, and its shares fell 19% that day:[^el]

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["EL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"][["EL", "Benchmark"]]
income = toolkit.get_income_statement()

# Estée Lauder and the S&P 500 = 100 at their close of 31 October 2023, the day before the warning
close = close.loc["2023-01-03":"2025-12-31"].dropna()
rebased = close / close.loc["2023-10-31"] * 100

# operating profit per fiscal year to 30 June, in billions of US dollars
operating_profit = income.loc["Operating Income", "2019":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="acw-then-now" src="/assets/data/article-charts.json" label="Share price of Estée Lauder against the S&P 500 from 31 October 2023, and its operating profit for fiscal 2019 to 2025" code=code_then_now mcp="What were the closing prices of Estée Lauder (EL) and the S&P 500 (^GSPC) on 31 October 2023, 1 November 2023 and 31 December 2025, and Estée Lauder's yearly operating income from fiscal 2019 to 2025?" %}

**At the end of 2025 Estée Lauder's shares were still about a fifth below their level of the day before its warning, while the S&P 500 had risen by almost two thirds.** Its profit had already halved in the year to June 2023, before the warning, and in the year to June 2025 it lost money on its operations, after writing down the value of some of its brands and paying to cut jobs. So China was not the only cause.

The difference is in what the two companies had left when Chinese buyers held back. Apple's sales elsewhere still grew, and its services kept earning from the phones people already owned. Estée Lauder had built much of its growth on one channel, the duty-free shops, and had little to fall back on. For a company that sells a lot in China I would watch its revenue there next to the rest of the world, quarter by quarter, and how much of its profit doesn't depend on customers buying something new.

[^letter]: [Apple, "Letter from Tim Cook to Apple investors", 2 January 2019](https://www.apple.com/newsroom/2019/01/letter-from-tim-cook-to-apple-investors/){:target="_blank"}
[^q4]: [Apple, "Apple Reports Fourth Quarter Results", 1 November 2018](https://www.apple.com/newsroom/2018/11/apple-reports-fourth-quarter-results/){:target="_blank"}
[^units]: [Fortune, "Apple Will Stop Disclosing How Many iPhones, iPads, and Macs It Sells Each Quarter", 1 November 2018](https://fortune.com/2018/11/01/apple-stop-disclosing-iphones-ipads-macs-sells-quarter/){:target="_blank"}
[^settle]: [CNBC, "Apple reaches $490 million settlement over Tim Cook's China sales comments", 15 March 2024](https://www.cnbc.com/2024/03/15/apple-reaches-490-million-settlement-over-tim-cooks-china-sales-comments-.html){:target="_blank"}
[^tenk]: [Apple, Form 10-K for the fiscal year ended 28 September 2019](https://www.sec.gov/Archives/edgar/data/320193/000032019319000119/a10-k20199282019.htm){:target="_blank"}
[^el]: [RTÉ (Reuters), "Estee Lauder, Canada Goose slash annual targets as China recovery falters", 1 November 2023](https://www.rte.ie/news/business/2023/1101/1414080-estee-lauder-canada-goose-cut-forecasts){:target="_blank"}

### Data and method

**Source:** Apple's (AAPL) quarterly revenue by region and quarterly income statements for 2016 to 2025, its yearly revenue by region and by product for fiscal 2015 to 2025, and its daily closing prices with those of the S&P 500 (^GSPC) from 2 July 2018 to 31 December 2025; Estée Lauder's (EL) daily closing prices from 2023 to 2025 and its yearly accounts for fiscal 2019 to 2025; all from FinancialModelingPrep. The guidance, the letter, the end of unit reporting, the settlement, the gross margins of services and devices and Estée Lauder's forecast follow the sources above.

**How the series is built:** Apple's fiscal year ends on the last Saturday of September, and its first quarter covers October to December; the quarters on the chart are named by the month they end in, so Dec 2018 is the quarter to 29 December 2018. Greater China is mainland China, Hong Kong and Taiwan. From fiscal 2019 Apple books part of the price of a device as services revenue, for features such as Maps and Siri, and in its 2019 annual report it restated fiscal 2018 to $39.7 billion of services and $164.9 billion of iPhone revenue; the chart keeps the figures as first reported for 2015 to 2018. Estée Lauder's fiscal year ends on 30 June. Share prices are adjusted for splits and leave out dividends.

**What I did to it:** the rest of the world is Apple's total revenue minus Greater China, and both are compared with the same quarter a year earlier. In the quarter to 29 December 2018 revenue was $84.3 billion against $88.3 billion a year before; Greater China $13.2 billion against $18.0 billion (-26.7%), the rest of the world $71.1 billion against $70.3 billion (+1.1%). Greater China was $51.9 billion in fiscal 2018 (19.6% of revenue), $74.2 billion in fiscal 2022 and $64.4 billion in fiscal 2025 (15.5%). The prices are set to 100 at Apple's record close of 3 October 2018. On 3 January 2019 Apple closed 9.95% lower and the S&P 500 2.48% lower; from 3 October 2018 to 3 January 2019 Apple fell 38.7% and the index 16.3%; on 31 December 2025 they stood at 468.6 and 234.0. In 2019 Apple's shares rose 86.1%. The fall of 3 January 2019 was Apple's largest one-day fall since 24 January 2013. On the restated basis, services grew 16.5% in fiscal 2019 and iPhone revenue fell 13.6%; as first reported, 24.5% and 14.6%. Services were 14.0% of revenue in fiscal 2018 as first reported and 26.2% in fiscal 2025, the iPhone 50.4% in fiscal 2025, and the gross margin 38.3% in fiscal 2018, 37.8% in fiscal 2019 and 46.9% in fiscal 2025. Estée Lauder closed 18.9% lower on 1 November 2023; on 31 December 2025 it stood at 81.3 and the S&P 500 at 163.2, with 31 October 2023 as 100. Its operating profit was $3.17 billion in fiscal 2022, $1.51 billion in fiscal 2023 and a loss of $0.79 billion in fiscal 2025. The long price tabs show the last close of each week.

**Limits:** revenue by region shows where sales fell, not why; Apple doesn't report iPhone revenue by region, so the fall in China can't be split into phones and other products. The gross margins of services and devices come from Apple's own split of its costs. Estée Lauder's figures include write-downs and restructuring costs that have little to do with China.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Apple's [annual report for fiscal 2019](https://www.sec.gov/Archives/edgar/data/320193/000032019319000119/a10-k20199282019.htm){:target="_blank"}, with the restated split of revenue between products and services and their separate gross margins; and Jason Dedrick, Kenneth L. Kraemer and Greg Linden (2010), "[Who profits from innovation in global value chains?: a study of the iPod and notebook PCs](https://doi.org/10.1093/icc/dtp032){:target="_blank"}", Industrial and Corporate Change 19(1), on how much of the price of an Apple product the brand keeps.

{% include ft-charts-script.html %}
