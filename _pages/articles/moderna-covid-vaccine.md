---
title: "Moderna's Vaccine Boom: $18 Billion in Sales, Then Losses"
seo_title: "Moderna's COVID Vaccine: Revenue, Profits and Shares"
date: 2031-11-04 15:00:00 +0100
last_modified_at: 2032-06-29
permalink: /articles/moderna-covid-vaccine
excerpt: "Moderna went from a company without a product to about $18 billion of sales a year with its COVID-19 vaccine, and back to about $2 billion by 2025. What it did with the two years of profit decided what was left."
description: "Moderna from its 2018 listing through the COVID-19 vaccine, the 2021 and 2022 profits, the buybacks, the research spending and the losses after: revenue, margins, cash and share price to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For ten years Moderna had spent money on a technology that had never produced an approved medicine. Then a virus gave it one customer after another, all at once, and the question became what to do with the money."
cover:
  image: /assets/images/articles/moderna-covid-vaccine/cover.jpg
  alt: "Syringes with blue and orange caps lie on a white paper sheet on a table, ready for a vaccination session."
  credit: "Frederick Mass Vaccination Site, photo by Joe Andrucyk (Maryland GovPics), cropped, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Frederick_Mass_Vaccination_Site_-_51132782149.jpg"
  position: "50% 35%"
  creator: "Joe Andrucyk, Maryland GovPics"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 18 December 2020 the US Food and Drug Administration allowed Moderna's vaccine against COVID-19 to be used in an emergency, a week after it had done the same for the vaccine of Pfizer and BioNTech.[^eua] Moderna, a company from Cambridge, Massachusetts, had been founded ten years earlier to make medicines from messenger RNA, a molecule that tells the body's own cells which protein to make. It had listed on Nasdaq two years before, at $23 a share, without a single product for sale. The US government alone had ordered 200 million doses by the day of the approval, and governments around the world were queueing for more.

What does a company do with a windfall it knows will not last? Moderna earned about $20 billion in 2021 and 2022 together, and then lost about $11 billion over the next three years as the pandemic faded. It used the money to buy back its own shares and to more than double its spending on research, in the hope of finding the next product before the cash ran out. The figures are Moderna's accounts for 2016 to 2025 and its share price from its first day of trading in December 2018 to the end of 2025.

## From No Product to $18 Billion a Year

Before the pandemic Moderna's revenue came from research grants and from partners such as Merck and AstraZeneca, who paid for joint work on medicines that were years away from approval. In 2019 that was about $60 million, and the company lost more than eight times as much. Then the US government paid up to $1.5 billion in August 2020 for its first 100 million doses, months before anyone knew whether the vaccine worked.[^ows] Once it did, the orders turned into sales:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MRNA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

# revenue in billions of dollars per quarter
revenue = toolkit.get_income_statement().loc["Revenue"].astype(float) / 1e9

yearly = Toolkit(["MRNA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

# revenue in billions of dollars per year
yearly_revenue = yearly.get_income_statement().loc["Revenue"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="mrn-revenue" src="/assets/data/article-charts.json" label="Revenue of Moderna in billions of US dollars, by quarter 2019 to 2025 and by year 2016 to 2025" code=code_revenue mcp="What was the quarterly revenue of Moderna (MRNA) from 2019 to 2025, and its yearly revenue from 2016 to 2025, from FinancialModelingPrep?" %}

**In 2022 Moderna sold for about $19 billion, more than three hundred times its revenue of 2019.** The best quarter was the last one of 2021, when countries ordered booster doses as the Omicron variant spread. In early 2022 Moderna said it had signed orders worth about $19 billion for that year, so the second year of the windfall was known well in advance.[^fy21]

The third year was far less certain. By 2023 most people in rich countries had been vaccinated or infected, or both, governments stopped buying in bulk, and Moderna had to sell its vaccine one pharmacy at a time, as a yearly shot that fewer people wanted. Its revenue fell by almost two thirds in 2023 and kept falling. In 2025 it was about $2 billion, including its second product, a vaccine against RSV that went on sale in 2024.

## The Margin Went With the Orders

Gross margin is the share of revenue left after the cost of making what was sold. A vaccine made in bulk for governments that pay in advance has a high one, and in 2021 Moderna kept about 85 cents of every dollar of sales. Within two years it kept less than a third:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MRNA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# net income in billions of dollars, and the gross margin in % of revenue
net_income = income.loc["Net Income"].astype(float) / 1e9
gross_margin = income.loc["Gross Profit"].astype(float) / income.loc["Revenue"].astype(float) * 100
```
{% endcapture %}
{% include ft-chart.html id="mrn-profit" src="/assets/data/article-charts.json" label="Net income of Moderna in billions of US dollars, 2016 to 2025, and its gross margin, 2021 to 2025" code=code_profit mcp="What were the net income and the gross margin of Moderna (MRNA) in each year from 2016 to 2025, from FinancialModelingPrep?" %}

**Moderna earned about $20 billion in 2021 and 2022, almost ten times what it had lost from 2016 to 2020.** The margin fell because the factories had been built and contracted for pandemic volumes. When the orders shrank, Moderna was left with doses nobody would buy and with plants it no longer needed. In the third quarter of 2023 alone it wrote off $1.3 billion of vaccine it could no longer sell, and paid half a billion dollars to end its contracts with outside manufacturers.[^q3]

That quarter was its worst, a loss of $3.6 billion, and 2023 as a whole lost about $4.7 billion. The losses went on after the write-offs were done, at about $3.6 billion in 2024 and $2.8 billion in 2025, because the costs that remained were mostly research, which did not shrink with the sales.

## It Spent the Money on Research and Its Own Shares

In August 2021, with the cash coming in, Moderna's board allowed it to buy back $1 billion of its own shares. That was used up by January 2022, and a new $3 billion programme followed, to return what the company called excess capital to its shareholders.[^fy21] At the same time it hired scientists and started trials of vaccines against flu, RSV and other viruses, and of treatments against cancer:

{% capture code_spending %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MRNA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
cash_flow = toolkit.get_cash_flow_statement()
balance = toolkit.get_balance_sheet_statement()

# billions of dollars per year
research = income.loc["Research and Development Expenses"].astype(float) / 1e9
buybacks = -cash_flow.loc["Common Stock Purchased"].astype(float) / 1e9
cash_and_investments = (balance.loc["Cash and Short Term Investments"].astype(float) + balance.loc["Long Term Investments"].astype(float)) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="mrn-spending" src="/assets/data/article-charts.json" label="Research spending, buybacks and cash and investments of Moderna in billions of US dollars, 2019 to 2025" code=code_spending mcp="What were the research and development expenses, the cash spent on share repurchases and the cash and investments of Moderna (MRNA) in each year from 2019 to 2025, from FinancialModelingPrep?" %}

**Over 2021 to 2025 Moderna spent about $18 billion on research, almost as much as it had earned in its two good years.** Research spending rose from about $2 billion in 2021 to almost $5 billion in 2023, the year sales collapsed. That was a deliberate choice. Moderna bet that its technology could make many more medicines, and the vaccine money gave it the chance to prove that.

The buybacks came to about $5 billion between 2021 and 2023, most of it in 2022, a year in which the shares never closed below $117. At the end of 2025 they were $29. The number of shares hardly changed either, because Moderna kept issuing new ones to its staff. Cash and investments peaked at about $18 billion at the end of 2022, and by the end of 2025 less than half of it was left.

## The Shares Gave Back Almost All of It

The share price moved with the vaccine at every step. It rose fivefold in 2020, as the trial results came in, and kept rising through the summer of 2021 as the orders for boosters grew. At its record on 9 August 2021 a Moderna share was worth about 26 times its first day's close, and the company close to $200 billion:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MRNA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-12-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["MRNA", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 7 December 2018, Moderna's first day of trading
rebased = close.loc["2018-12-07":].dropna()
rebased = rebased / rebased.iloc[0] * 100
to_2021 = rebased.loc[:"2021-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="mrn-price" src="/assets/data/article-charts.json" label="Share price of Moderna against the S&P 500, 7 December 2018 = 100, 2018 to 2021 and 2018 to 2025" code=code_price mcp="What were the closing prices of Moderna (MRNA) and the S&P 500 (^GSPC) on 7 December 2018, 18 December 2020, 9 August 2021, 30 December 2022 and 31 December 2025, from FinancialModelingPrep?" %}

**From its record to the end of 2025 Moderna's share price fell by about 94%.** Investors had priced in far more than two good years. They paid for a company that would keep selling a vaccine every year and follow it with others. Each set of results that showed lower orders took a piece of that away, and by the end of 2025 little was left of what the pandemic had added.

In 2025 Moderna had revenue of about $1.9 billion and a loss of $2.8 billion. On 31 December 2025 a share closed at $29.49, about one and a half times its first day's close, which valued the company at about $11.5 billion. The S&P 500 had more than doubled since that first day. My reading is that the price of 2021 assumed the vaccine money would keep coming, although the data shows the timing and not the cause.

## Then and Now: ZIM Paid Its Windfall Out

The pandemic gave a second kind of company a windfall it knew would not last. When people stuck at home bought goods instead of services, the ports jammed and the price of shipping a container from Asia rose many times over. ZIM, an Israeli container line, listed in New York at $15 a share in January 2021, right at the start of it.[^zimipo] Unlike Moderna, it paid most of the money straight back to its shareholders. In March 2022 alone it declared a dividend of $17 a share, more than its listing price:[^zim21]

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ZIM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2023-12-31", enforce_source="FinancialModelingPrep")

# billions of dollars per year
net_income = toolkit.get_income_statement().loc["Net Income"].astype(float) / 1e9
dividends_paid = -toolkit.get_cash_flow_statement().loc["Dividends Paid"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="mrn-then-now" src="/assets/data/article-charts.json" label="Net income and dividends paid of ZIM in billions of US dollars, 2019 to 2023" code=code_then_now mcp="What were the net income and the dividends paid of ZIM Integrated Shipping Services (ZIM) in each year from 2019 to 2023, and its closing price on 29 December 2023, from FinancialModelingPrep?" %}

**ZIM earned about $9 billion in 2021 and 2022 and paid out about half of it, $38 a share by April 2023.** Then freight rates fell back, and in 2023 ZIM lost about $2.7 billion, most of it a write-down of about $2 billion on the value of its assets.[^zim23] At the end of 2023 its shares closed below $10. A shareholder from the listing had seen the price fall by a third, but had received more than twice the listing price in cash.

Moderna kept its windfall to look for its next product. ZIM, a shipping line with no new product to look for, handed most of its windfall back. Both knew the money was a one-off. When a company reports a boom like this, the series I would watch is its cash flow statement, which shows where the windfall goes, set against the revenue that is left once the orders stop.

[^eua]: [Moderna, "Moderna Announces FDA Authorization of Moderna COVID-19 Vaccine in U.S.", 18 December 2020 (exhibit 99.1, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/1682852/000119312520322279/d20652dex991.htm){:target="_blank"}
[^ows]: [Moderna, "Moderna Announces Supply Agreement with U.S. Government for Initial 100 Million Doses of mRNA Vaccine Against COVID-19 (mRNA-1273)", 11 August 2020 (exhibit 99.1, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/1682852/000119312520216923/d45471dex991.htm){:target="_blank"}
[^fy21]: [Moderna, "Moderna Reports Fourth Quarter and Fiscal Year 2021 Financial Results and Provides Business Updates", 24 February 2022 (exhibit 99.1, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/1682852/000119312522051058/d318366dex991.htm){:target="_blank"}
[^q3]: [Moderna, results for the third quarter of 2023, 2 November 2023 (exhibit 99.1, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/1682852/000168285223000038/exhibit9912023q3pressrelea.htm){:target="_blank"}
[^zimipo]: [ZIM Integrated Shipping Services, prospectus for its initial public offering, 28 January 2021](https://www.sec.gov/Archives/edgar/data/1654126/000110465921009381/tm2031687-15_424b4.htm){:target="_blank"}
[^zim21]: [ZIM Integrated Shipping Services, "ZIM Reports Record Financial Results for the Fourth Quarter and Full Year 2021", 9 March 2022 (exhibit 99.1, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/1654126/000110465922031818/tm228727d1_ex99-1.htm){:target="_blank"}
[^zim23]: [ZIM Integrated Shipping Services, "ZIM Reports Financial Results for the Fourth Quarter and the Full Year of 2023", 13 March 2024 (exhibit 99.1, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/1654126/000117891324000917/exhibit_99-1.htm){:target="_blank"}

### Data and method

**Source:** Moderna's (MRNA) quarterly and yearly accounts for 2016 to 2025 and its daily closing prices from 7 December 2018 to 31 December 2025, with the S&P 500 (^GSPC), are from FinancialModelingPrep, as are the yearly accounts of ZIM Integrated Shipping Services (ZIM) for 2019 to 2023 and its prices and dividends to 29 December 2023. The listing prices, the US supply agreement, the approval, the buyback programmes, the 2023 write-downs and ZIM's dividends and impairment follow the company filings above.

**How the series is built:** Moderna's financial year is the calendar year. Revenue is as FinancialModelingPrep reports it: $17.7 billion for 2021, where Moderna's own release gives $18.5 billion including grant and other revenue. Gross margin is revenue minus the cost of sales, as a share of revenue. Buybacks are the cash paid for its own shares in each year. Cash and investments is cash, short-term investments and long-term investments at the end of the year. ZIM's dividends paid are the cash paid out in each year, so the $17 dividend declared in March 2022 counts in 2022.

**What I did to it:** Moderna's revenue was $0.06 billion in 2019, $0.80 billion in 2020, $17.74 billion in 2021, $18.88 billion in 2022, $6.85 billion in 2023 and $1.94 billion in 2025; its record quarter was October to December 2021 at $6.95 billion. Net income was $12.20 billion in 2021 and $8.36 billion in 2022 ($20.56 billion together), against losses of $2.16 billion over 2016 to 2020, and -$4.71 billion, -$3.56 billion and -$2.82 billion in 2023 to 2025 (-$11.10 billion). Gross margin was 85.2% in 2021, 71.3% in 2022, 31.5% in 2023 and 55.3% in 2025. Research spending was $1.99 billion in 2021 and $4.85 billion in 2023, $17.81 billion over 2021 to 2025. Buybacks were $0.86 billion in 2021, $3.33 billion in 2022 and $1.15 billion in 2023 ($5.34 billion); the average number of shares was 403 million in 2021 and 389 million in 2025. Cash and investments were $18.26 billion at the end of 2022 and $8.14 billion at the end of 2025. The share prices are set to 100 at the close of 7 December 2018 ($18.60 for Moderna and 2,633.08 for the S&P 500): Moderna stood at 2,604.7 at its record close of 9 August 2021 ($484.47) and 158.5 on 31 December 2025 ($29.49), the S&P 500 at 260.0; its lowest close of 2022 was $117.13. The market values are the closing price times the average number of shares of that year, about $195 billion at the record and $11.5 billion at the end of 2025. ZIM's net income was $4.64 billion in 2021, $4.62 billion in 2022 and -$2.70 billion in 2023; it paid $0.54 billion, $3.30 billion and $0.77 billion in dividends in those years ($4.61 billion), and $38.45 a share from August 2021 to April 2023. It closed at $9.87 on 29 December 2023. The long price tab shows the last close of each week.

**Limits:** the accounts are those FinancialModelingPrep reports, and Moderna's own totals can differ by the grant and other revenue. Prices are without dividends, which matters for ZIM and not for Moderna, which paid none. A share price moves with the market and with interest rates as much as with the company, so the charts show the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Moderna's [prospectus for its initial public offering](https://www.sec.gov/Archives/edgar/data/1682852/000119312518344982/d611137d424b4.htm){:target="_blank"} of December 2018, which describes the company before it had a product, and its [results for 2023](https://www.sec.gov/Archives/edgar/data/1682852/000168285224000010/exhibit9912023q4pressrelea.htm){:target="_blank"}, on the resizing of its manufacturing.

{% include ft-charts-script.html %}
