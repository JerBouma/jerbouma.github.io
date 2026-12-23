---
title: "Altria's Juul Investment: $12.8 Billion Gone in Four Years"
seo_title: "Altria's Juul Investment and Write-Downs, 2018 to 2023"
date: 2033-11-01 15:00:00 +0100
last_modified_at: 2033-11-01
permalink: /articles/altria-juul-investment
excerpt: "Altria paid $12.8 billion for a third of Juul in December 2018, with borrowed money. Four years later the stake was worth $250 million, and the debt was still there."
description: "How Altria's $12.8 billion Juul stake was written down to $250 million from 2018 to 2023, and what it did to Altria's profit, debt and share price."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "The maker of Marlboro in America bought into the e-cigarette that young people loved and that was meant to replace its cigarettes. Then the vaping backlash came."
cover:
  image: /assets/images/articles/altria-juul-investment/cover.jpg
  alt: "A pile of small e-cigarette pods in black with green, orange, red, pink and blue tops on a weathered wooden table."
  credit: "Juul pods, photo by Vaping360, 2018, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:JUUL_Labs_Vape_Electronic_Cigarette_Device_(28400749078).jpg"
  position: "50% 45%"
  creator: "Vaping360"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 20 December 2018 Altria, the company that sells Marlboro in the United States, paid $12.8 billion in cash for 35% of Juul Labs. Juul was a San Francisco start-up whose slim e-cigarette, on sale since 2015, had become the market leader in America within three years, and the price valued it at $38 billion. Altria's chief executive, Howard Willard, called it the biggest investment in its history toward reducing the harm of smoking.[^deal]

What happens when a cigarette company borrows to buy into the product that is meant to replace its cigarettes, and that product runs into trouble? Within four years Altria had written the stake down to $250 million, and in March 2023 it handed the shares back to Juul in exchange for a licence to some of its patents. The write-downs gave Altria its only yearly loss since at least 1985, while the cigarette business kept earning as much as before and the debt taken on for the deal stayed. The figures are Altria's accounts for 2015 to 2025 and its share price from December 2018 to December 2025.

## A Third of Juul, Paid With Borrowed Money

Americans had been smoking fewer cigarettes every year for decades. In 2019 alone Altria's cigarette shipments fell by about 7%, and the company kept its profit up by raising the price of a pack.[^tenk19] Juul looked like a way out. Its small pods of nicotine salts gave a hit close to that of a cigarette, and they came in flavours such as mango and crème brûlée. As part of the deal, Altria also agreed to give Juul shelf space next to Marlboro in shops and to put Juul's printed inserts in its cigarette packs.

The flavours were also the weak spot. Juul was very popular with teenagers, and a few months before the deal the head of the Food and Drug Administration had called vaping among young people an epidemic. Altria bought in anyway, with a loan:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

balance_sheet = toolkit.get_balance_sheet_statement()

total_debt = balance_sheet.loc["Total Debt", "2015":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="jul-debt" src="/assets/data/article-charts.json" label="Total debt of Altria, 2015 to 2025" code=code_debt mcp="What was the total debt of Altria (MO) at the end of each year from 2015 to 2025?" %}

**Altria's debt nearly doubled in one year, from about $14 billion to about $26 billion.** The loan was turned into bonds a few months later, and the yearly interest bill almost doubled with it. When a stake in a young company is paid for with debt, the interest has to be paid whatever happens to the stake. Next to that, Altria paid out most of its profit as dividends, which left little room to pay the debt back quickly.

## The Vaping Backlash of 2019

In the summer of 2019 hospitals across the United States began to see young people with serious lung damage after vaping. The Centers for Disease Control and Prevention later linked most of these cases to vaping products with THC, the active part of cannabis, bought from informal sellers, and to an additive in them called vitamin E acetate.[^cdc] In the autumn of 2019 that wasn't known yet, and many people blamed vaping as a whole. In September the Trump administration said it would ban flavoured e-cigarettes, and on 25 September Juul's chief executive stepped down. His successor came from Altria, and Juul stopped its broadcast, print and digital advertising in the United States. On the same day Altria and Philip Morris International, which had been one company until 2008, called off talks about merging again.[^merger]

Altria wrote down the stake, lowering its value in the accounts and booking the difference as a loss. It did so twice, when it reported its results that autumn and again in January, by $8.6 billion in total. The loss showed up in its profit:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2025-12-31")

income = toolkit.get_income_statement()

operating_profit = income.loc["Operating Income", "2018":"2025"]
net_income = income.loc["Net Income", "2018":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="jul-profit" src="/assets/data/article-charts.json" label="Operating profit and net income of Altria, 2018 to 2025" code=code_profit mcp="What were the yearly operating income and net income of Altria (MO) from 2018 to 2025?" %}

**In 2019 Altria made a net loss of $1.3 billion, its only yearly loss since at least 1985, while its operating profit, which leaves out the Juul loss, rose to more than $10 billion.** No cash left the company for Juul in 2019, as it had been paid a year earlier, and the cigarette business brought in about $8 billion of cash, as it had in 2018. The write-down did mean that one year after the deal, Altria itself put the value of its stake at about a third of what it had paid.

## Written Down to Almost Nothing

In April 2020 the Federal Trade Commission filed a complaint to undo the deal, arguing that the stake and the agreements that came with it restrained competition in e-cigarettes.[^tenk23] Altria wrote down another $2.6 billion that year. In June 2022 the government announced a plan to cut the nicotine in cigarettes. A day later the news broke that the Food and Drug Administration was ordering all of Juul's products off the American market, and Altria's shares fell 9%. Within weeks the order was put on hold. By the end of 2022 Altria valued the stake at $250 million.[^tenk22] On 3 March 2023 it handed its Juul shares back to the company in exchange for a licence to some of Juul's patents for heated tobacco, and in June the FTC dropped its case.

For the shareholders, the dividend softened the blow:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MO", "PM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-12-01", end_date="2025-12-31", benchmark_ticker="SPY")

prices = toolkit.get_historical_data()["Adj Close"]

# Altria, Philip Morris International and the S&P 500 fund (SPY), with dividends, = 100 at the close of 19 December 2018
rebased = prices.loc["2018-12-19":] / prices.loc["2018-12-19"] * 100
to_march_2023 = rebased.loc[:"2023-03-03"]
```
{% endcapture %}
{% include ft-chart.html id="jul-price" src="/assets/data/article-charts.json" label="Share price of Altria with dividends against Philip Morris International and the S&P 500, 19 December 2018 set to 100, to 3 March 2023 and to 31 December 2025" code=code_price mcp="What were the daily adjusted closing prices of Altria (MO), Philip Morris International (PM) and the SPDR S&P 500 ETF (SPY) from 19 December 2018 to 31 December 2025, rebased to 100 on 19 December 2018?" %}

**From the day before the deal to the day Altria gave back its Juul shares, Altria's own shares returned about 25% with dividends, against about 73% for both Philip Morris International and the S&P 500.** On price alone, Altria's shares were about 10% lower than before the deal. Juul was not the only weight on them: investors also worried about a ban on menthol cigarettes and the long decline of smoking, and the data can't say how much of the gap each one caused.

In 2025 Altria's revenue was about $20 billion, about the same as in 2018, and its debt was still about $26 billion. Juul's products were authorised by the Food and Drug Administration in July 2025, more than two years after Altria had given up its stake.[^fda]

Altria tried again in 2023 by buying another e-cigarette maker, NJOY, for about $2.9 billion, and in 2025 it wrote down $2.1 billion of that business after a trade ruling on patents stopped the import and sale of NJOY's main device. Altria's shares ended 2025 about 12% above their price on the day before the Juul deal, or almost twice as high with dividends.

## Then and Now: Amazon's Rivian Stake

Amazon also had a stake that for a while decided its bottom line. It invested in Rivian, a maker of electric pick-ups and delivery vans, in 2019. When Rivian listed its shares in November 2021, Amazon had to count its stake at market value. As Rivian's shares soared and then sank in 2022, the swings went straight into Amazon's net income:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AMZN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2023-12-31")

income = toolkit.get_income_statement()

operating_profit = income.loc["Operating Income", "2018":"2023"]
net_income = income.loc["Net Income", "2018":"2023"]
```
{% endcapture %}
{% include ft-chart.html id="jul-then-now" src="/assets/data/article-charts.json" label="Operating profit and net income of Amazon, 2018 to 2023" code=code_then_now mcp="What were the yearly operating income and net income of Amazon (AMZN) from 2018 to 2023?" %}

**In 2022 Amazon made a net loss of $2.7 billion, its first yearly loss since 2014, after a $12.7 billion loss on its Rivian shares.**[^amzn] Without that loss it would have made a profit before tax of about $7 billion, although its operating profit had also halved that year. The same stake had added $11.8 billion the year before, so most of the loss gave back an earlier gain. In 2023 Amazon's net income was back above $30 billion. Altria's write-downs, by contrast, were of money it had already paid out in cash, and had borrowed to do so.

For a company that holds a large stake in another, I would look at how the stake was paid for and at the value the company itself gives it in the accounts each quarter. At Altria that value fell by about two thirds in the first year, long before the shares were handed back.

[^deal]: [Altria Group, "Altria Makes $12.8 Billion Minority Investment in JUUL to Accelerate Harm Reduction and Drive Growth", 20 December 2018 (Form 8-K, Exhibit 99.1)](https://www.sec.gov/Archives/edgar/data/764180/000119312518353970/d660871dex991.htm){:target="_blank"}
[^tenk19]: [Altria Group, Form 10-K for the fiscal year 2019](https://www.sec.gov/Archives/edgar/data/764180/000076418020000018/a2019form10-kq4.htm){:target="_blank"}
[^cdc]: [Centers for Disease Control and Prevention, "Outbreak of Lung Injury Associated with the Use of E-Cigarette, or Vaping, Products", data to 18 February 2020 (archived)](https://archive.cdc.gov/www_cdc_gov/tobacco/basic_information/e-cigarettes/severe-lung-disease.html){:target="_blank"}
[^merger]: [Altria Group, "Altria and Philip Morris International End Merger Discussions", 25 September 2019 (Form 8-K, Exhibit 99.1)](https://www.sec.gov/Archives/edgar/data/764180/000119312519254165/d798944dex991.htm){:target="_blank"}
[^tenk23]: [Altria Group, Form 10-K for the fiscal year 2023, Note 19 Contingencies](https://www.sec.gov/Archives/edgar/data/764180/000076418024000018/mo-20231231.htm){:target="_blank"}
[^tenk22]: [Altria Group, Form 10-K for the fiscal year 2022, investment in JUUL](https://www.sec.gov/Archives/edgar/data/764180/000076418023000020/mo-20221231.htm){:target="_blank"}
[^fda]: [National Law Review, "Food and Drug Administration Authorizes JUUL Menthol, Tobacco Pod", July 2025](https://natlawreview.com/article/fda-authorizes-juul-labs-ends-products-us-market){:target="_blank"}
[^amzn]: [Amazon.com, "Amazon.com Announces Fourth Quarter Results", 2 February 2023 (Form 8-K, Exhibit 99.1)](https://www.sec.gov/Archives/edgar/data/1018724/000101872423000002/amzn-20221231xex991.htm){:target="_blank"}

### Data and method

**Source:** Altria's (MO) yearly balance sheets, income statements and cash flow statements for 2015 to 2025 and Amazon's (AMZN) income statements for 2018 to 2023; daily prices of Altria, Philip Morris International (PM) and the SPDR S&P 500 ETF (SPY) from 19 December 2018 to 31 December 2025; all from FinancialModelingPrep. The size and timing of the Juul write-downs, the transfer of the shares and the FTC case follow Altria's annual reports for 2019, 2022 and 2023 and the sources above; the NJOY purchase and its write-down of $2.128 billion in 2025 are from the [annual report for 2025](https://www.sec.gov/Archives/edgar/data/764180/000076418026000017/mo-20251231.htm){:target="_blank"}.

**How the series is built:** total debt is the provider's sum of short-term and long-term borrowing at the end of each year. Operating profit leaves out interest, tax and the results of Altria's stakes in other companies; net income includes them, so besides Juul it carries the write-downs of the stake in AB InBev in 2021 and 2022, the losses on the stake in Cronos and the gain of $2.7 billion in 2024 on handing the American rights to IQOS back to Philip Morris International. Cash from operations is from the cash flow statement. Income statements go back to 1985 for Altria. Adjusted prices include dividends, reinvested on the day they are paid.

**What I did to it:** prices are rebased to 100 on 19 December 2018, the last close before the deal was announced. With dividends, Altria returned 24.8% to 3 March 2023, Philip Morris International 72.5% and the S&P 500 fund 72.9%; to 31 December 2025 the figures were 96.4%, 220.2% and 203.5%. On price alone, Altria closed at $51.40 on 19 December 2018, $46.53 on 3 March 2023 (9.5% lower) and $57.66 on 31 December 2025 (12.2% higher). It fell 9.2% on 22 June 2022. The Juul write-downs were $4.5 billion and $4.1 billion in 2019, $2.6 billion in 2020 (less a gain of $0.1 billion later that year) and $1.455 billion in 2022, before tax, which took the stake from $12.8 billion to $250 million. Total debt was $13.89 billion at the end of 2017, $25.75 billion at the end of 2018 and $25.71 billion at the end of 2025. Net income was -$1.30 billion in 2019 and operating profit $10.33 billion; cash from operations was $8.39 billion in 2018 and $7.84 billion in 2019. Amazon's pre-tax result in 2022 was -$5.94 billion, or about $6.8 billion before the Rivian loss of $12.7 billion.

**Limits:** the share price moved for more reasons than Juul, among them the proposed menthol ban, the nicotine plan, the pandemic and the yearly fall in cigarette volumes, and the data can't separate them. The values of the Juul stake are Altria's own estimates, as Juul's shares were not traded.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** [Altria's annual report for 2022](https://www.sec.gov/Archives/edgar/data/764180/000076418023000020/mo-20221231.htm){:target="_blank"}, which explains how it valued the Juul stake each quarter and why that value fell.

{% include ft-charts-script.html %}
