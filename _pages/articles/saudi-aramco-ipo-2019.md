---
title: "Saudi Aramco's 2019 IPO: The Dividend Did the Work"
seo_title: "Saudi Aramco's 2019 IPO: Share Price, Dividends and Profits"
date: 2033-03-29 15:00:00 +0200
last_modified_at: 2033-03-29
permalink: /articles/saudi-aramco-ipo-2019
excerpt: "Saudi Aramco sold 1.5% of itself in December 2019 in the largest share sale the world had seen. By the end of 2025 its shares were about 10% below the offer price, while its dividends had turned that into a gain of about 18%."
description: "Saudi Aramco's 2019 IPO at SAR 32: the share price against the Saudi market, the $75 billion dividend kept through the 2020 oil crash, profits and debt to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For decades the Saudi state owned every share of the world's most profitable oil company. In 2019 it sold a sliver of it, mostly to its own citizens and banks, and promised them a large dividend."
cover:
  image: /assets/images/articles/saudi-aramco-ipo-2019/cover.jpg
  alt: "An aerial black and white photograph of a refinery on a flat, sandy coast, with rows of round storage tanks in the foreground, distillation towers and a plume of black smoke behind them, and the sea at the bottom left."
  credit: "Part of the new mainland refinery at Ras Tanura, Arabian American Oil Co. (Aramco), about 1949, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Ras_Tanura_refinary_01.jpg"
  position: "50% 45%"
  creator: "Arabian American Oil Co. (Aramco)"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the morning of 11 December 2019 shares of Saudi Aramco traded on the Saudi stock exchange in Riyadh for the first time. They rose by 10%, the most the exchange allows in a day, and closed at SAR 35.20, which valued the oil company at about $1.9 trillion.[^firstday] A week earlier Aramco had sold 1.5% of its shares at SAR 32 each, and with the extra shares it sold a month later, the sale raised $29.4 billion, the largest stock market listing in the world until then.[^greenshoe]

What did the buyers get for their money? Very little from the share price. At the end of 2025 the shares stood about 10% below the price of 2019, while the Saudi market as a whole had risen by about 30%. The dividend made up for it: with the payouts counted, an investor who bought in the listing was about 18% up. When a state sells a small part of a company it keeps control of, the buyers get a share of the profits and very little say, and Aramco shows how much then depends on the dividend. The figures are Aramco's yearly accounts from 2017 to 2025 and its share price against the Tadawul All Share Index from the listing to the end of 2025.

## A Smaller Sale Than Planned, Sold at Home

The listing was the idea of Crown Prince Mohammed bin Salman, who first spoke of it in 2016 as part of his plan to make Saudi Arabia less dependent on oil. The money would go to the Public Investment Fund, the state fund that was to build other industries. He named a value of $2 trillion for the company and spoke of selling about 5% of it.

That is not what happened. Many foreign fund managers thought $2 trillion was too much for a company whose profits follow the oil price, and whose owner decides how much oil it pumps. In September 2019 drones and missiles hit the oil plants at Abqaiq and Khurais and for a while knocked out more than half of the kingdom's output, a reminder of the risk that came with the shares.[^abqaiq] In the end Aramco sold 1.5% of its shares, almost all of them to Saudi institutions and private investors, and only on the exchange in Riyadh. At SAR 32 a share, the whole company was valued at about $1.7 trillion.

In its first days the market did reach the crown prince's number:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["2222.SR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-12-01", end_date="2025-12-31", benchmark_ticker="^TASI.SR", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["2222.SR", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# the prices are adjusted for the bonus shares of 2022 and 2023 (one new share for every ten held,
# each time), so the offer price of SAR 32 is 32 / 1.21 on the same basis
offer = 32 / 1.21

# Aramco = 100 at its offer price, the Tadawul All Share Index = 100 at its close on 10 December 2019
aramco = close["2222.SR"].loc["2019-12-11":] / offer * 100
tasi = close["Benchmark"].loc["2019-12-11":] / close.loc[:"2019-12-10", "Benchmark"].dropna().iloc[-1] * 100
to_2020 = aramco.loc[:"2020-12-31"], tasi.loc[:"2020-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="ara-price" src="/assets/data/article-charts.json" label="Share price of Saudi Aramco against the Tadawul All Share Index with the offer price of SAR 32 and the index on 10 December 2019 set to 100, 2019 to 2020 and 2019 to 2025" code=code_price mcp="What were the closing prices of Saudi Aramco (2222.SR) and the Tadawul All Share Index (^TASI.SR) on 10 and 11 December 2019, 16 March 2020, 16 May 2022 and at the end of each year from 2019 to 2025, from FinancialModelingPrep?" %}

**On 16 December 2019 Aramco closed at SAR 38, which made it worth just over $2 trillion.** It did not stay there. By the end of the month the shares were back at about SAR 35, and in March 2020 they fell below the offer price for the first time. With so few shares for sale and almost all buyers at home, my reading is that the early rise said more about who was buying than about what the company was worth.

## The Dividend Held When the Oil Price Fell

Three months after the listing came the hardest test Aramco could have had. In March 2020 talks between Saudi Arabia and Russia on cutting oil output broke down, Saudi Arabia answered by pumping more and cutting its prices, and at the same time the pandemic emptied the roads and the skies. Aramco's revenue fell by almost a third that year, and its shares were 13% below the offer price at their low in the middle of March.

What the investors had been promised was a dividend of $75 billion a year, and Aramco paid it in full. It did so even though the cash its business brought in after investment, known as free cash flow, was far smaller:

{% capture code_dividend %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["2222.SR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

cash_flow = toolkit.get_cash_flow_statement().T.astype(float)
balance = toolkit.get_balance_sheet_statement().T.astype(float)
cash_flow.index = cash_flow.index.astype(str)
balance.index = balance.index.astype(str)

# riyals to billions of dollars at the fixed rate of 3.75 riyals to the dollar, 2017 to 2025
free_cash_flow = cash_flow["Free Cash Flow"].loc["2017":"2025"] / 3.75 / 1e9
dividends_paid = -cash_flow["Dividends Paid"].loc["2017":"2025"] / 3.75 / 1e9
debt_and_cash = balance[["Total Debt", "Cash and Cash Equivalents"]].loc["2017":"2025"] / 3.75 / 1e9
```
{% endcapture %}
{% include ft-chart.html id="ara-dividend" src="/assets/data/article-charts.json" label="Free cash flow, dividends paid, total debt and cash of Saudi Aramco in billions of dollars, 2017 to 2025" code=code_dividend mcp="What were the free cash flow, dividends paid, total debt and cash of Saudi Aramco (2222.SR) in each year from 2017 to 2025, from FinancialModelingPrep?" %}

**In 2020 Aramco earned about $49 billion of free cash flow and paid out about $75 billion in dividends for the year.**[^results2020] The gap was borrowed. In the same year Aramco completed the purchase of 70% of SABIC, the Saudi chemicals company, from the Public Investment Fund for $69.1 billion, to be paid in instalments up to 2028.[^sabic] Together with SABIC's own debts, that is why Aramco's total debt tripled in 2020, to about $140 billion.

For the new shareholders that worked out well, as their dividend came through a very bad year for oil intact. It also shows who the dividend was really for. The Saudi state still owned about 98% of Aramco, so almost all of the money went to the state, and the purchase of SABIC moved more of Aramco's cash to the state's investment fund. Next to that, a company that borrows to pay its dividend in a bad year can only keep doing so if the good years come back.

## Profit Follows the Oil Price

They did come back, and quickly. Oil demand recovered in 2021, and in 2022 Russia's invasion of Ukraine pushed the oil price above $100 a barrel. In May 2022 Aramco passed Apple as the most valuable listed company in the world,[^apple] and its profit reached a record:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["2222.SR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# net income and revenue in billions of dollars, at 3.75 riyals to the dollar, 2017 to 2025
profit = income[["Net Income", "Revenue"]].loc["2017":"2025"] / 3.75 / 1e9
```
{% endcapture %}
{% include ft-chart.html id="ara-profit" src="/assets/data/article-charts.json" label="Net income and revenue of Saudi Aramco in billions of dollars, 2017 to 2025" code=code_profit mcp="What were the revenue and net income of Saudi Aramco (2222.SR) in each year from 2017 to 2025, from FinancialModelingPrep?" %}

**Aramco's profit more than tripled from 2020 to 2022, to about $160 billion, mostly because the oil price rose.** That is what a buyer of the shares really signs up for. Aramco pumps oil at a lower cost than almost any other company, so it makes money at nearly every oil price, but how much it makes depends on a price that neither the company nor its shareholders set. In 2022 the shares rose to about 46% above the offer price, a market value of about $2.5 trillion.

With the profits came larger dividends. From 2023 Aramco added a second dividend linked to its results, and in 2024 it paid out about $124 billion, far more than its free cash flow of about $85 billion. In June 2024 the state also sold another slice of the company, at a price close to that of 2019 once the bonus shares are taken into account.[^secondary] Oil prices were lower by then, and in 2025 Aramco cut the extra dividend, bringing the total back to about $85 billion.[^cut]

In 2025 Aramco earned about $93 billion, close to what it made in 2019. At the end of that year the company was worth about $1.5 trillion, a little less than at the offer price six years earlier.

## Then and Now: Porsche

Porsche AG, the sports car maker, was listed in Frankfurt on 29 September 2022. Its owner Volkswagen sold 12.5% of its shares, all of them preferred shares without a vote, at €82.50 each, for about €9.4 billion.[^porsche] As at Aramco, the buyers got a small part of a company that stayed under the control of one owner, and they paid for profits that looked secure at the time.

The shares rose for about eight months, and then fell far behind the market:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["P911.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-09-20", end_date="2025-12-31", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["P911.DE", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# Porsche = 100 at its offer price of 82.50 euros, the DAX = 100 at its close on 28 September 2022
porsche = close["P911.DE"].loc["2022-09-29":] / 82.5 * 100
dax = close["Benchmark"].loc["2022-09-29":] / close.loc[:"2022-09-28", "Benchmark"].dropna().iloc[-1] * 100
```
{% endcapture %}
{% include ft-chart.html id="ara-then-now" src="/assets/data/article-charts.json" label="Share price of Porsche AG against the DAX with the offer price of 82.50 euros and the DAX on 28 September 2022 set to 100, to 30 December 2025" code=code_then_now mcp="What were the closing prices of Porsche AG (P911.DE) and the DAX (^GDAXI) on 28 and 30 September 2022, 22 May 2023 and at the end of each year from 2022 to 2025, from FinancialModelingPrep?" %}

**At the end of 2025 Porsche's shares stood at €45.62, about 45% below the offer price, while the DAX had about doubled.** Its sales in China fell, and in 2025 Porsche earned less than a tenth of its profit of 2023. Unlike Porsche's buyers, those of Aramco had a dividend large enough to carry them through years in which the share price went nowhere.

For a share sale like these, the figures I would watch are the dividend against free cash flow, which shows whether the payout is earned or borrowed, and how much of the company its owner may still sell. For Aramco's investors of 2019 the dividend decided what they made, far more than the share price did.

[^firstday]: [Argaam, "Saudi Aramco's share closes 10% higher at SAR 35.20", 11 December 2019](https://www.argaam.com/en/article/articledetail/id/1334668){:target="_blank"}
[^greenshoe]: [Gulf News, "Aramco raises IPO to record $29.4 bln through greenshoe option", 12 January 2020](https://gulfnews.com/business/aramco-raises-ipo-to-record-294-bln-through-greenshoe-option-1.68959262){:target="_blank"}
[^abqaiq]: [Dawn (Reuters), "Attacks on Saudi oil facilities knock out half the kingdom's supply", 15 September 2019](https://www.dawn.com/news/1505344/attacks-on-saudi-oil-facilities-knock-out-half-the-kingdoms-supply){:target="_blank"}
[^results2020]: [Aramco, "Aramco announces full-year 2020 results", 21 March 2021](https://www.aramco.com/en/news-media/news/2020/aramco-announces-full-year-2020-results){:target="_blank"}
[^sabic]: [CNBC, "Saudi Aramco completes Sabic deal, extends payment window amid oil hit", 17 June 2020](https://www.cnbc.com/2020/06/17/saudi-aramco-completes-sabic-deal-extends-payment-window-amid-oil-hit.html){:target="_blank"}
[^apple]: [Argaam, "Saudi Aramco takes over Apple position as world's most valuable firm", 11 May 2022](https://www.argaam.com/en/article/articledetail/id/1558986){:target="_blank"}
[^secondary]: [Bloomberg Law, "Saudi haul from Aramco share sale finalized at $12.35 billion", 10 July 2024](https://news.bloomberglaw.com/capital-markets/saudi-haul-from-aramco-share-sale-finalized-at-12-35-billion){:target="_blank"}
[^cut]: [Aramco, "Aramco announces full-year 2024 results", 4 March 2025](https://www.aramco.com/en/news-media/news/2025/aramco-announces-full-year-2024-results){:target="_blank"}
[^porsche]: [Porsche AG, "Porsche enters a new era with successful IPO", 29 September 2022](https://newsroom.porsche.com/en/2022/company/porsche-ag-initial-public-offering-p911-frankfurt-stock-exchange-29830.html){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Saudi Aramco for 2017 to 2025, Porsche AG's net income for 2023 and 2025, and the daily closing prices of Aramco (2222.SR) and the Tadawul All Share Index (^TASI.SR) from 11 December 2019 to 31 December 2025 and of Porsche AG (P911.DE) and the DAX (^GDAXI) from 30 September 2022 to 30 December 2025, all from FinancialModelingPrep. The listing, the dividend pledge, the SABIC purchase, the share sale of 2024 and Porsche's listing follow the sources above. For the first days of trading I used closing prices, not the highs during the day.

**How the series is built:** Aramco reports in Saudi riyals and its fiscal year is the calendar year. I converted the riyals to dollars at 3.75, the rate at which the riyal has been pegged to the dollar since 1986. Free cash flow is the cash from operations minus capital spending; dividends are those paid in the year, so the dividend for the last quarter of a year is paid in the next. From the middle of 2020 the accounts include SABIC. The prices are adjusted for Aramco's bonus shares of 2022 and 2023, one new share for every ten held each time.

**What I did to it:** Aramco is set to 100 at its offer price, which is SAR 32 / 1.21 = SAR 26.45 on the adjusted basis, and the index at its close of 10 December 2019 (8,066). The closes quoted in the text (SAR 35.20 and SAR 38) are the prices as they were then, before the bonus shares. Market values are the price times 200 billion shares before the bonus shares, or 242 billion after them, converted at 3.75: about $1.71 trillion at the offer price, $2.03 trillion on 16 December 2019, $2.49 trillion on 16 May 2022 and $1.54 trillion on 31 December 2025. At the end of 2025 Aramco stood at 90.1 and the index at 130.1. The return with dividends, 18.1%, uses FinancialModelingPrep's dividend-adjusted closes. Aramco closed below its offer price on about 17% of the trading days to the end of 2025. Porsche is set to 100 at 82.50 euros and the DAX at its close of 28 September 2022; at the end of 2025 they stood at 55.3 and 201.0. Charts show the last close of each week plus a few highs.

**Limits:** the Tadawul All Share Index leaves out dividends, as does Aramco's line, but the DAX is a performance index that counts dividends as reinvested, so it flatters the DAX against Porsche; with its dividends Porsche was still about two fifths below its offer price. Aramco is the largest company in the Saudi index, so the index partly moves with it. A share price moves with oil and the market as much as with the company's own news, so the charts show how investors fared and not what caused each move.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Jay Ritter (1991), "[The Long-Run Performance of Initial Public Offerings](https://econpapers.repec.org/RePEc:bla:jfinan:v:46:y:1991:i:1:p:3-27){:target="_blank"}", Journal of Finance 46(1), on how the shares of newly listed companies did in the three years after their listing; and William Megginson and Jeffry Netter (2001), "[From State to Market: A Survey of Empirical Studies on Privatization](https://econpapers.repec.org/RePEc:aea:jeclit:v:39:y:2001:i:2:p:321-389){:target="_blank"}", Journal of Economic Literature 39(2), on what happens to companies and their shareholders when a state sells shares in them.

{% include ft-charts-script.html %}
