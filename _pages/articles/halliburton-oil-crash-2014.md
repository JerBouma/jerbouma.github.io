---
title: "Halliburton and the 2014 Oil Crash: Revenue Halved"
seo_title: "Halliburton and the 2014 Oil Price Crash, 2014 to 2016"
date: 2034-03-14 15:00:00 +0100
last_modified_at: 2034-03-14
permalink: /articles/halliburton-oil-crash-2014
excerpt: "When the oil price fell from 2014, the companies that drill for oil cut their spending by about three quarters, and Halliburton, which does much of the work on their wells, lost half its revenue in two years."
description: "Halliburton in the 2014 oil crash: producers cut spending by three quarters, its revenue halved by 2016 and the failed Baker Hughes deal cost it a $3.5 billion fee."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In the autumn of 2014 the largest fracking company in America agreed to buy one of its two biggest rivals. The oil price was already falling, and the customers of both were about to stop drilling."
cover:
  image: /assets/images/articles/halliburton-oil-crash-2014/cover.jpg
  alt: "A hydraulic fracturing site on a gravel pad among wooded hills, with red pump trucks, tanker trucks and a shipping container in the foreground."
  credit: "A hydraulic fracturing operation at a Marcellus Shale well, US Geological Survey, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Hydraulic_Fracturing_Marcellus_Shale.jpg"
  position: "50% 55%"
  creator: "US Geological Survey"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 17 November 2014 Halliburton agreed to buy Baker Hughes. The two Houston companies were the second and third largest oil services firms in the world, behind Schlumberger, and they do the work oil producers hire out: drilling, cementing a well and, above all, fracking, the pumping of water and sand into shale rock under such pressure that it cracks and lets the oil out. Halliburton offered cash and shares worth $34.6 billion.[^deal] The oil price had already fallen by about a quarter since the summer, and ten days later OPEC met in Vienna and decided to keep pumping as much as before.[^opec]

What does an oil crash do to the company that sells its services to the drillers? Halliburton's revenue halved in two years, because its customers cut their spending on new wells by about three quarters, and the merger it had agreed fell through and cost it $3.5 billion. The figures are Halliburton's yearly accounts from 2010 to 2025, the capital spending of five American oil producers, and its share price against the price of American crude and the S&P 500 from June 2014.

## Its Customers Stopped Drilling

An oil producer decides each year how much to spend on new wells, and much of the work on them is done by service companies. Halliburton is paid per job: for each well it fracks and each well it cements. When the price of a barrel fell from above $100 to around $30, as told in [the article on the 2014 oil price crash](/articles/oil-price-crash-2014), new wells stopped paying for themselves, and the producers stopped ordering them. Five large American producers show how fast that went, set against what Halliburton earned:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HAL", "COP", "EOG", "DVN", "APA", "OXY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
cash_flow = toolkit.get_cash_flow_statement()

revenue = income.loc["HAL"].loc["Revenue"] / 1e9

# capital spending of the five producers together, as a positive number
producers = ["COP", "EOG", "DVN", "APA", "OXY"]
capex = -cash_flow.xs("Capital Expenditure", level=1).loc[producers].sum() / 1e9
```
{% endcapture %}
{% include ft-chart.html id="hal-revenue" src="/assets/data/article-charts.json" label="Revenue of Halliburton and the capital spending of five US oil producers, 2010 to 2017 and 2010 to 2025" code=code_revenue mcp="What were the yearly revenue of Halliburton (HAL) and the capital expenditure of ConocoPhillips (COP), EOG Resources (EOG), Devon Energy (DVN), APA (APA) and Occidental Petroleum (OXY) from 2010 to 2025, from the statements of FinancialModelingPrep?" %}

**Between 2014 and 2016 the five producers cut their spending by about three quarters, and Halliburton's revenue fell by half, from $33 billion to $16 billion.** The company wrote in its annual report that 2016 "represented the sharpest and deepest industry decline in history", with the average number of rigs drilling in the United States down by nearly three quarters from its peak in November 2014.[^tenk] Halliburton's revenue fell less than its customers' budgets because it also works abroad, for national oil companies that kept more of their plans.

Halliburton cut its workforce to match. It employed more than 80,000 people at the end of 2014,[^tenk14] and about 50,000 two years later, roughly 40% fewer than at the start of 2015.[^tenk]

Revenue came back with the oil price from 2017, fell again in 2020, when the pandemic emptied the roads and the skies, and never returned to its peak. In 2025 Halliburton's revenue was $22.2 billion, about two thirds of what it was in 2014.

## The Baker Hughes Deal Cost $3.5 Billion and Bought Nothing

The merger needed the approval of competition authorities around the world, and with two of the three largest service companies combining, that was never going to be quick. Halliburton borrowed $7.5 billion in November 2015 to have the cash part ready, which is why its debt doubled that year while its cash grew by about the same amount.[^tenk] In April 2016 the US Justice Department sued to block the deal. On 30 April the two companies called it off, citing the regulators and an industry whose conditions had "severely damaged deal economics", and Halliburton paid Baker Hughes the agreed termination fee of $3.5 billion.[^tenk] It used its cash to pay back $2.5 billion of the notes it had issued for the deal. How much of each dollar of revenue Halliburton kept tells the rest:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HAL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

gross_margin = income.loc["Gross Profit"] / income.loc["Revenue"]
operating_margin = income.loc["Operating Income"] / income.loc["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="hal-margin" src="/assets/data/article-charts.json" label="Gross and operating margin of Halliburton, 2010 to 2025" code=code_margin mcp="What were the yearly gross margin and operating margin of Halliburton (HAL) from 2010 to 2025, based on the income statements of FinancialModelingPrep?" %}

**In 2016 Halliburton made an operating loss of $6.8 billion, and the failed merger accounted for about $4.1 billion of it.** Another $3.4 billion went on write-downs and other charges, for equipment and other assets that were worth less with so little work to do. Together the two were larger than the loss, so without them Halliburton would have made a small operating profit. The gross margin shows what the crash did to the ordinary business: out of every dollar of revenue, the part left after paying for the crews, the sand and the trucks fell from about 17 cents in 2014 to under 6 cents in 2016. With fewer wells to frack, every service company cut its prices to keep its fleet working.

Next to that, Halliburton kept paying its dividend through the whole downturn. Its operating margin, the share of revenue left after all operating costs and before interest and tax, was about 10% in 2025, against 15.5% in 2014.

## The Shares Recovered Before the Accounts Did

The share price had peaked in July 2014, a month after oil. On the day the Baker Hughes deal was announced it fell by a tenth, while Schlumberger's hardly moved, which suggests investors thought Halliburton was paying too much at a bad moment. From there it went down with the oil price, to a low on 20 January 2016, when it had lost more than three fifths of its value. Its path against the oil price and the wider market:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["HAL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["HAL", "Benchmark"]]
monthly = close.groupby(close.index.asfreq("M")).mean()

economics = Economics(start_date="2014-01-01", end_date="2025-12-31")

oil = economics.get_commodity_prices(commodity=["Crude oil WTI"])
monthly["WTI"] = oil["Crude oil WTI"]

# all = 100 in June 2014, the month the oil price peaked
rebased = monthly.loc["2014-06":] / monthly.loc["2014-06"] * 100
```
{% endcapture %}
{% include ft-chart.html id="hal-price" src="/assets/data/article-charts.json" label="Share price of Halliburton against WTI crude oil and the S&P 500, June 2014 = 100, to 2017 and to 2025" code=code_price mcp="What were the monthly average closing prices of Halliburton (HAL) and the S&P 500 (^GSPC) from Yahoo Finance and the monthly WTI crude oil price from the World Bank, from June 2014 to December 2025, each rebased to 100 in June 2014?" %}

**By December 2016 Halliburton's shares were back at about four fifths of their level of June 2014, while oil was still at half.** That was the year of its loss of almost $6 billion. My reading is that investors were looking ahead: the rig count had turned in May 2016, and that November OPEC agreed to cut its output for the first time in eight years. A service company earns its money from new wells, so its share price moves on how much drilling the next two years will bring rather than on the year just reported.

That recovery faded from 2017, as American producers came back with fewer rigs, each drilling more wells than before, and the pandemic of 2020 took the shares far below their low of 2016. In December 2025 Halliburton's shares averaged about two fifths of their level of June 2014, with WTI at just over half and the S&P 500 at three and a half times its level, all before dividends.

## Then and Now: Schlumberger Followed Its Customers Down in 2020

The same chain ran again at the largest service company of all. In the spring of 2020 the pandemic and a price war between Saudi Arabia and Russia sent oil down to levels not seen in two decades, and producers cut their budgets within weeks. Schlumberger, which works far more outside North America than Halliburton, wrote down $8.5 billion of goodwill and other assets in the first quarter and cut its dividend by 75%.[^slbq1] Three months later it booked another $3.7 billion of charges, including the cost of reducing its workforce by more than 21,000 people.[^slbq2] Its revenue went the way of its customers' budgets:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SLB", "COP", "EOG", "DVN", "APA", "OXY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2021-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
cash_flow = toolkit.get_cash_flow_statement()

revenue = income.loc["SLB"].loc["Revenue"] / 1e9

producers = ["COP", "EOG", "DVN", "APA", "OXY"]
capex = -cash_flow.xs("Capital Expenditure", level=1).loc[producers].sum() / 1e9
```
{% endcapture %}
{% include ft-chart.html id="hal-then-now" src="/assets/data/article-charts.json" label="Revenue of Schlumberger and the capital spending of five US oil producers, 2017 to 2021" code=code_then_now mcp="What were the yearly revenue of Schlumberger (SLB) and the capital expenditure of ConocoPhillips (COP), EOG Resources (EOG), Devon Energy (DVN), APA (APA) and Occidental Petroleum (OXY) from 2017 to 2021, from the statements of FinancialModelingPrep?" %}

**From 2019 to 2020 the five producers cut their spending by almost half, and Schlumberger's revenue fell by more than a quarter.** That is almost exactly what happened to Halliburton in the first year of its downturn, from 2014 to 2015, when the same five producers also cut by almost half and its revenue also fell by more than a quarter. Schlumberger's revenue slipped a little further in 2021, when the producers still held back. In both episodes the service company's revenue followed its customers' budgets down within the same year.

For a company like this I would read its customers before its own accounts: the capital spending plans that producers publish at the start of each year, the weekly count of rigs at work, and how much of the service company's revenue comes from short American shale jobs, which stop first, rather than from long projects abroad. Those show where its revenue is going a year before its own figures do.

[^deal]: [Halliburton, "Halliburton to Acquire Baker Hughes", press release of 17 November 2014, Form 8-K exhibit 99.1 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000045012/000119312514415370/d822472dex991.htm){:target="_blank"}
[^opec]: [OPEC, press release of 27 November 2014 on the 166th Meeting of the OPEC Conference](https://www.opec.org/pr-detail/84-27-nov-2014.html){:target="_blank"}
[^tenk14]: [Halliburton, annual report on Form 10-K for 2014 (SEC filing)](https://www.sec.gov/Archives/edgar/data/45012/000004501215000040/hal_12312014-10k.htm){:target="_blank"}
[^tenk]: [Halliburton, annual report on Form 10-K for 2016 (SEC filing)](https://www.sec.gov/Archives/edgar/data/45012/000004501217000047/hal_12312016-10k.htm){:target="_blank"}
[^slbq1]: [Schlumberger, first-quarter 2020 results, press release of 17 April 2020, Form 8-K exhibit 99 (SEC filing)](https://www.sec.gov/Archives/edgar/data/87347/000119312520109899/d905144dex99.htm){:target="_blank"}
[^slbq2]: [Schlumberger, second-quarter 2020 results, press release of 24 July 2020, Form 8-K exhibit 99 (SEC filing)](https://www.sec.gov/Archives/edgar/data/87347/000119312520198177/d55138dex99.htm){:target="_blank"}

### Data and method

**Source:** yearly income statements and cash flow statements of Halliburton (HAL) from 2010 to 2025, of Schlumberger (SLB) from 2017 to 2021 and of ConocoPhillips (COP), EOG Resources (EOG), Devon Energy (DVN), APA (APA) and Occidental Petroleum (OXY) from 2010 to 2025, from FinancialModelingPrep; daily closing prices of Halliburton, Schlumberger and the S&P 500 (^GSPC) from 2 January 2014 to 31 December 2025 from Yahoo Finance; monthly WTI crude oil prices from the World Bank's commodity price data. The terms of the Baker Hughes deal, its termination, the charges, the debt and the headcount are from Halliburton's press release and annual reports, Schlumberger's charges and dividend cut from its quarterly results, and OPEC's decision from its press release.

**How the series is built:** revenue, gross profit and operating income are as FinancialModelingPrep reports them; Halliburton counts its impairments and the Baker Hughes costs in operating income. The producers' capital spending is the capital expenditure line of their cash flow statements, added up. Devon's figure for 2014 includes about $6 billion for the Eagle Ford fields it bought from GeoSouthern Energy that year; without Devon the other four cut their spending by about 73% from 2014 to 2016, against 72% for all five. Prices leave out dividends.

**What I did to it:** the share prices are monthly averages of the daily closes and are rebased with WTI to 100 in June 2014. Halliburton's revenue was $32.87 billion in 2014, $15.89 billion in 2016 and $22.18 billion in 2025; the five producers spent $58.13 billion in 2014, $31.56 billion in 2015, $16.20 billion in 2016, $24.33 billion in 2019 and $13.15 billion in 2020, so 46% less in the first year of each downturn. Halliburton's revenue fell 28% from 2014 to 2015 and Schlumberger's 28% from 2019 to 2020. Halliburton's gross margin was 16.8% in 2014 and 5.5% in 2016, its operating margin 15.5% in 2014, -42.6% in 2016 and 10.2% in 2025; its operating loss in 2016 was $6.78 billion, with $4.1 billion of Baker Hughes costs and $3.4 billion of impairments and other charges, which leaves an operating profit of about $0.7 billion without them, against $2.2 billion of impairments and $0.3 billion of Baker Hughes costs in 2015. Its total debt was $7.78 billion at the end of 2014, $15.35 billion at the end of 2015 and $12.38 billion at the end of 2016, its cash $2.29 billion, $10.08 billion and $4.01 billion. On 17 November 2014 Halliburton closed 10.6% lower and Schlumberger 0.3% higher. Halliburton's close peaked at $74.02 on 23 July 2014 and reached its low of $28.48 on 20 January 2016. Against June 2014, Halliburton averaged 45.8 in January 2016, 79.8 in December 2016 and 41.3 in December 2025; WTI stood at 29.9, 49.4 and 55.0; the S&P 500 at 98.5, 115.4 and 352.0. Schlumberger's revenue was $32.92 billion in 2019, $23.60 billion in 2020 and $22.93 billion in 2021.

**Limits:** five producers are a small part of the customers of either company, and their spending covers their work outside the United States as well. Halliburton's results also depend on its pricing and on its international business, which the chart does not split out. That investors bought the shares in 2016 because they looked ahead to the rig count is my reading; the data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Lutz Kilian (2009), [*Not All Oil Price Shocks Are Alike: Disentangling Demand and Supply Shocks in the Crude Oil Market*](https://doi.org/10.1257/aer.99.3.1053){:target="_blank"}, American Economic Review 99(3); Christiane Baumeister and Lutz Kilian (2016), [*Understanding the Decline in the Price of Oil since June 2014*](https://doi.org/10.1086/684160){:target="_blank"}, Journal of the Association of Environmental and Resource Economists 3(1); and [Occidental's Anadarko deal](/articles/occidental-anadarko-bid-2019), a producer that borrowed for a large purchase a year before the oil price fell.

{% include ft-charts-script.html %}
