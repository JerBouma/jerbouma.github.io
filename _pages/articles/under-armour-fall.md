---
title: "Under Armour's Fall: 26 Quarters of Growth, Then a Loss"
seo_title: "Under Armour's Fall: Revenue Growth, Margins and Shares, 2015 to 2021"
date: 2033-12-13 15:00:00 +0100
last_modified_at: 2033-12-13
permalink: /articles/under-armour-fall
excerpt: "Under Armour's revenue grew by more than 20% a year in 26 quarters in a row. The SEC later found that $408 million of orders had been shipped early to meet analysts' forecasts, and the shares fell by a quarter on the day the run ended."
description: "How Under Armour's streak of 20% revenue growth ended in 2017, what pulled-forward orders, margins and the SEC case did to the company and its shares, and Celsius in 2024."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For six years Under Armour was the sportswear company that grew faster than everyone else, and its investors came to count on it. Keeping that promise every quarter turned out to be the hard part."
cover:
  image: /assets/images/articles/under-armour-fall/cover.jpg
  alt: "A three-storey red-brick former factory building with large windows and a parking lot in front, under a clear blue sky."
  credit: "The former Procter & Gamble building at Locust Point, Baltimore, part of Under Armour's head office, Smallbones, 2012, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:PnG_Locust_Point_Baltimore.JPG"
  position: "50% 55%"
  creator: "Smallbones"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 31 January 2017 Under Armour told investors that its sales in the last three months of 2016 had grown by about 12%. For most companies that would have been a good quarter. For Under Armour it ended a run of 26 quarters in a row in which revenue had grown by more than 20%, a run it had pointed to again and again in its results. The same day it announced that its finance chief would leave, and the shares lost a quarter of their value by the close.[^fortune]

What had the streak hidden? Part of the answer came four years later, when the Securities and Exchange Commission found that Under Armour had asked shops to take orders early, quarter after quarter, so that its sales would meet what analysts expected. Growth taken from the next quarter is hard to see from outside, and it shows up in the accounts only once it stops. The figures are Under Armour's quarterly and yearly accounts from 2005 and its share price against the S&P 500 from its listing in November 2005 to the end of 2025.

## Twenty-Six Quarters Above 20%

Kevin Plank started Under Armour in 1996 with a tight synthetic shirt that kept football players drier than cotton. By the time it listed its shares in 2005 it sold clothes, then shoes, to athletes and to the much larger group of people who wanted to look like them. Revenue passed $1 billion in 2010 and reached almost $4 billion in 2015.

Investors watched the growth rate above all, and for six years it hardly wavered:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UAA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-01-01", end_date="2019-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# growth on the same quarter a year earlier
revenue = income.loc["Revenue"]
growth = revenue.pct_change(4).loc["2010Q1":"2019Q4"]

# revenue by year: calendar years to 2021, then years to March ("2024" is the year to March 2025)
toolkit_yearly = Toolkit(["UAA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income_yearly = toolkit_yearly.get_income_statement()

revenue_yearly = income_yearly.loc["Revenue"].loc["2005":"2024"]
```
{% endcapture %}
{% include ft-chart.html id="uaf-growth" src="/assets/data/article-charts.json" label="Revenue growth of Under Armour by quarter, 2010 to 2019, and revenue by year, 2005 to the year to March 2025" code=code_growth mcp="What was the quarterly revenue of Under Armour (UAA) from 2008 to 2019 and its growth on the same quarter a year earlier, and its yearly revenue from 2005 to the fiscal year to March 2025, from the income statements of FinancialModelingPrep?" %}

**After six years above 20%, Under Armour's growth halved in a single quarter at the end of 2016, and it only got back there in the rebound after the lockdowns of 2020.** In 2017 sales rose by 3%.

Sales hardly grew after that. In the year to March 2025 its revenue was about $5.2 billion, a tenth lower than the year before and about where it had been in 2018.

## Orders Moved Forward to Meet the Forecasts

By the middle of 2015 the company's own forecasts showed that sales in North America, its largest market, would fall short of what analysts expected. According to the SEC, Under Armour then asked wholesale customers to take shipments in the current quarter of goods they had already ordered for the next one, sometimes with a discount or more time to pay. It did this for six quarters in a row, from the third quarter of 2015 to the end of 2016, for about $408 million of orders in all.[^sec]

Without those early shipments, the SEC found, the streak would already have broken at the end of 2015. In the autumn of 2016 a senior executive said of one large order that the customer "doesn't want any of that product in December but we are shipping it", adding: "If we were a privately held company, we would not ship that product to them in December." In December 2016 a senior executive decided to limit further early shipments, saying the company had "been living in this bubble for a while". Some were reversed, but the shoe orders still went out early.[^order]

Each order moved forward was a sale missing from the next quarter, so the habit got more expensive the longer it ran. That is why the end came so suddenly. The SEC did not find that the sales were booked against the accounting rules. Its case was that Under Armour explained its growth with the strength of its brand and its new products, without saying how much of it came from orders borrowed from the next quarter.

## Too Much Stock, Then a First Loss

Once the early shipments stopped, the goods stayed in Under Armour's own warehouses. Its stock of unsold goods rose by about a quarter in 2017 while sales rose by 3%, and the company said that clearing it had cost it on the gross margin. The margins showed it:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UAA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-01-01", end_date="2022-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

gross_margin = (income.loc["Gross Profit"] / income.loc["Revenue"]).loc["2008":"2021"]
operating_margin = (income.loc["Operating Income"] / income.loc["Revenue"]).loc["2008":"2021"]
```
{% endcapture %}
{% include ft-chart.html id="uaf-margins" src="/assets/data/article-charts.json" label="Gross and operating margin of Under Armour, 2008 to 2021" code=code_margins mcp="What were the yearly gross margin and operating margin of Under Armour (UAA) for each year from 2008 through 2021, with data up to 31 December 2022, from the income statements of FinancialModelingPrep?" %}

**Under Armour's operating margin fell from about 11% of revenue in 2014 to about 3% in 2017, even before the costs of its restructuring, and the company made its first loss since it listed.** The gross margin, what is left of each dollar of sales after the cost of the goods, slipped by almost four points. My reading of the rest is that the company's costs had been set for one still growing by a fifth a year, with shops of its own, sponsorship deals and staff. A restructuring plan to cut them cost about $124 million in 2017 on top, which is in the loss but not in this margin.

The margin stayed low for three years, and in 2020 the pandemic closed shops and pushed the company to a loss of about $550 million. It recovered in 2021, as shops reopened, but it did not stay there.

## The Shares Fell Twice

The market had paid for the streak, and the shares reached their record on 17 September 2015, in the quarter the early shipments began. By the time the streak ended they had lost more than half of that:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UAA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-11-18", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["UAA", "Benchmark"]].dropna()

# both = 100 at the close of 31 December 2014
to_2021 = close.loc["2014-12-31":"2021-12-31"]
rebased = to_2021 / to_2021.iloc[0] * 100

# both = 100 at the close of the first day of trading, 18 November 2005
rebased_full = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="uaf-price" src="/assets/data/article-charts.json" label="Share price of Under Armour against the S&P 500, 2015 to 2021 and 2005 to 2025" code=code_price mcp="What were the daily closing prices of Under Armour (UAA) and the S&P 500 (^GSPC) from 18 November 2005 to 31 December 2025, from Yahoo Finance, rebased to 100 on 31 December 2014?" %}

**By the end of January 2017 Under Armour's shares were almost 60% below their record, while the S&P 500 had risen.** Much of that came on two days: in October 2016, when the company first said growth would slow, and on the day the streak ended. The second fall came almost three years later. On Sunday 3 November 2019 The Wall Street Journal reported that the SEC and the Justice Department were looking into whether Under Armour had moved sales between quarters. On the next trading day the company also lowered its forecast for the year, and the shares fell by almost a fifth.[^wsj] Plank had already said he would hand the chief executive's job to Patrik Frisk at the start of 2020.

The SEC settled with the company in May 2021: Under Armour paid $9 million without admitting or denying the findings.[^sec] The shareholders who had sued over the same years cost far more. In 2024 the company agreed to pay $434 million to settle their class action, which helped make the year to March 2025 a loss of about $200 million.[^settle] On 31 December 2025 the shares closed at about $5, a tenth of the 2015 record. A shareholder from the first day of trading still had about half as much again as they started with, while the S&P 500 had grown more than five times over in the same twenty years.

## Then and Now: Celsius and Its Distributor

Celsius, an American energy drink company, had a growth story of its own. In 2022 it signed a distribution deal with PepsiCo, and in 2023 its revenue roughly doubled in every quarter. Celsius booked a sale when PepsiCo bought its drinks, and PepsiCo decided how many of them it wanted to hold. In the third quarter of 2024 PepsiCo decided to keep less Celsius in its warehouses, and Celsius's revenue fell by almost a third, even though, the company said, sales in shops had grown.[^celsius]

The shares had already turned before the numbers did:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CELH"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-12-29", end_date="2024-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["CELH", "Benchmark"]].dropna()

# both = 100 at the close of 29 December 2023
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="uaf-then-now" src="/assets/data/article-charts.json" label="Share price of Celsius against the S&P 500, 29 December 2023 = 100, 2024" code=code_then_now mcp="What were the daily closing prices of Celsius (CELH) and the S&P 500 (^GSPC) from 29 December 2023 to 31 December 2024, from Yahoo Finance, rebased to 100 on 29 December 2023?" %}

**From its record in March 2024 to the end of that year, Celsius lost almost three quarters of its value, while the S&P 500 rose by almost a quarter over the year.** Investors had seen the slowdown in the first half, and the fall of revenue confirmed it.

In both cases revenue measured what the company shipped to the next link in the chain. Under Armour chose the timing itself and didn't tell investors, while at Celsius the distributor decided it, and the company said so when its sales fell. For a company that sells through wholesalers or distributors, I would read the growth in the accounts next to what the end customer buys: sales in shops where the company reports them, and the stock its customers hold.

[^fortune]: [Fortune, "Under Armour Earnings: Share Plummet on Weak Sales, Growth Forecasts", 31 January 2017](https://fortune.com/2017/01/31/under-armour-sales-soften/){:target="_blank"}
[^sec]: [SEC, "SEC Charges Under Armour Inc. With Disclosure Failures", press release 2021-78, 3 May 2021](https://www.sec.gov/news/press-release/2021-78){:target="_blank"}
[^order]: [SEC, order in the matter of Under Armour, Inc., File No. 3-20278, 3 May 2021](https://www.sec.gov/litigation/admin/2021/33-10940.pdf){:target="_blank"}
[^wsj]: [CNBC, "Under Armour faces federal investigation over accounting practices", 3 November 2019](https://www.cnbc.com/2019/11/03/under-armour-is-the-subject-of-a-federal-accounting-probe-wsj-reports.html){:target="_blank"}
[^settle]: [Under Armour, Form 8-K of 20 June 2024 on the settlement of the shareholder class action](https://www.sec.gov/Archives/edgar/data/1336917/000133691724000097/ua-20240620.htm){:target="_blank"}
[^celsius]: [Celsius Holdings, "Celsius Holdings Reports Third Quarter 2024 Financial Results", 6 November 2024](https://ir.celsiusholdingsinc.com/news/news-details/2024/Celsius-Holdings-Reports-Third-Quarter-2024-Financial-Results/default.aspx){:target="_blank"}

### Data and method

**Source:** Under Armour's (UAA) quarterly income statements from 2008 to 2019 and its yearly income statements and balance sheets from 2005 to the year to March 2025, and Celsius's (CELH) quarterly income statements for 2022 to 2024, from FinancialModelingPrep; daily closing prices of Under Armour's class A shares from 18 November 2005 to 31 December 2025, of Celsius in 2024 and of the S&P 500 (^GSPC), from Yahoo Finance. The pulled-forward orders and the quotes are from the SEC's order of 3 May 2021.

**How the series is built:** quarterly growth compares each quarter's revenue with the same quarter a year earlier. Under Armour moved the end of its fiscal year from 31 December to 31 March in 2022, so the yearly data runs in calendar years to 2021 and then in years from April to March, and the quarter from January to March 2022 falls between them. Gross margin is gross profit over revenue and operating margin operating income over revenue. In this data operating income leaves out the restructuring and impairment charges, which net income includes: it is $151 million for 2017, where Under Armour reported $28 million after $124 million of such charges. Prices are adjusted for the share split of April 2012 and for the class C shares distributed to class A holders in April 2016, and leave out dividends.

**What I did to it:** prices are rebased to 100 on 31 December 2014 and on 18 November 2005 for Under Armour and on 29 December 2023 for Celsius; the longer Under Armour tab shows the close of each week on a log scale. Revenue growth was 24.4% in the second quarter of 2010, 22.2% in the third quarter of 2016 and 11.7% in the fourth. Revenue was $1.06 billion in 2010, $3.96 billion in 2015, $4.83 billion in 2016, $4.98 billion in 2017 and $5.17 billion in the year to March 2025, 9.3% less than the year before. Inventory was $917 million at the end of 2016 and $1,159 million at the end of 2017. The gross margin was 48.7% in 2014 and 44.8% in 2017, the operating margin 11.5% and 3.0%. Net income was -$48 million in 2017, -$549 million in 2020 and -$201 million in the year to March 2025. The shares closed at $52.05 on 17 September 2015, fell 13.2% on 25 October 2016, 25.7% on 31 January 2017 (to $21.49, 58.7% below the record) and 18.9% on 4 November 2019, and closed at $4.97 on 31 December 2025, 90.5% below the record. Against 18 November 2005, Under Armour stood at 157 and the S&P 500 at 548 on 31 December 2025. Celsius closed at $96.11 on 13 March 2024 and $26.34 on 31 December 2024 (72.6% lower), when the S&P 500 stood at 123 against 29 December 2023; its revenue fell 30.9% in the third quarter of 2024.

**Limits:** the accounts don't show the pulled-forward orders; their size comes only from the SEC, which gives them for the six quarters it looked at. The figures show when the growth stopped, not how much of the later slowdown was the pulled-forward orders and how much a change in what people wanted to wear.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Messod D. Beneish (1999), [*The Detection of Earnings Manipulation*](https://doi.org/10.2469/faj.v55.n5.2296){:target="_blank"}, Financial Analysts Journal 55(5), on the signs in the accounts, such as receivables that grow faster than sales, that tend to come before such cases; and [the test of his score on SEC cases](/articles/beneish-m-score-test), which flagged Under Armour.

{% include ft-charts-script.html %}
