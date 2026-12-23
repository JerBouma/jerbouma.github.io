---
title: "Gap and Fast Fashion: Overtaken by Zara, Then Standing Still"
seo_title: "Gap vs Inditex (Zara): Revenue, Margins and Shares, 2001-2025"
date: 2030-10-01 15:00:00 +0200
last_modified_at: 2031-07-08
permalink: /articles/gap-inditex-fast-fashion
excerpt: "Gap took in about $15 billion in 2002 and about the same in 2025. Inditex, the owner of Zara, passed it in 2008 by getting new clothes into its shops within weeks, and by 2025 it was about three times Gap's size."
description: "How Inditex's quick-response model overtook Gap: revenue, operating margins and share prices from 2001 to 2025, and H&M after its unsold stock of 2018."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Gap made jeans, khakis and white T-shirts into a uniform for millions of Americans by planning its clothes months ahead. A chain from the north-west of Spain showed what a retailer could do if it waited to see what sold."
cover:
  image: /assets/images/articles/gap-inditex-fast-fashion/cover.jpg
  alt: "A dressmaker's form with a tape measure around its neck stands against a white brick wall next to a rail of shirts and jackets on wooden hangers, in greens, greys, browns and yellows."
  credit: "Clothes rack, UNIFORM Studio, 2009, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Clothes_rack.jpg"
  position: "60% 45%"
  creator: "UNIFORM Studio"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 21 May 2002 Mickey Drexler said he would retire as chief executive of Gap Inc. He had joined in 1983, when Gap was a chain of jeans shops, and made it one of the best-known clothing brands in America, with Banana Republic above it and Old Navy, opened in 1994, below it. The next day Gap's shares fell by about a seventh. Sales at its stores open for at least a year had been falling for more than two years.[^drexler] Almost exactly a year before, a Spanish company that few American shoppers had heard of had sold its first shares on the Madrid stock exchange: Inditex, the owner of Zara.

What happens to a retailer that plans its clothes months ahead when a rival can get a new design into its shops within weeks? In Gap's case the revenue stopped growing. It took in about $15 billion in 2002 and about the same in 2025, while Inditex passed it in 2008 and ended up about three times its size. For anyone reading a retailer's accounts, the speed of its supply chain matters because it affects how much is sold at full price, and that shows up in the margin, the part of each sale kept as profit. The figures are Gap's yearly accounts from 1985, Inditex's from 2004, and both companies' share prices from Inditex's first day of trading in May 2001 to the end of 2025.

## Gap Grew Twentyfold, Then Stopped

Don and Doris Fisher opened the first Gap in San Francisco in 1969 to sell Levi's jeans and records. Under Drexler it sold its own clothes instead: plain, well-made basics in many colours, the same in every store and backed by advertising on television and in magazines. Each new chain added another layer of shoppers, and for most of two decades the revenue rose every year:

{% capture code_gap_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GAP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2026-06-30", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# revenue in billions of dollars, fiscal years 1985 to 2025 (2025 is the year to January 2026)
revenue = income["Revenue"].loc["1985":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="gif-gap-revenue" src="/assets/data/article-charts.json" label="Revenue of Gap Inc., fiscal years 1985 to 2025" code=code_gap_revenue mcp="What was the yearly revenue of Gap Inc. (GAP) for each fiscal year from 1985 to 2025, from FinancialModelingPrep?" %}

**Gap's revenue went from under $1 billion in 1985 to almost $14 billion in 2000, and in the 25 years after that it never got much past $16 billion.** The growth had come from opening stores. By 2000 there was a Gap or an Old Navy in almost every American mall, and when the shoppers who came in bought less, there was nowhere left to grow. In 2001 Gap made a small loss.

The board brought in Paul Pressler from Disney in September 2002. He cut costs and the profits came back, but the sales did not, and he left in January 2007. His successors tried new store formats, new designers and new chief executives, and the revenue stayed where it was.

## Zara Made Less, Closer to Home

Amancio Ortega opened the first Zara in A Coruña in 1975. His company's designers in Arteixo, just outside the city, watched what sold in the shops each day and made small batches of each design. About half of its clothes came from factories in Spain, Portugal, Morocco and other countries close to its warehouses, and new designs reached the shops twice a week.[^proximity] A style that didn't sell was dropped, and one that did was made again within weeks. Gap, like most clothing chains, bought most of its clothes from factories in Asia, ordered months before they reached the stores.

Year after year, Inditex's sales closed in on Gap's:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit
import pandas as pd

toolkit = Toolkit(["GAP", "ITX.MC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-01-01", end_date="2026-06-30", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
revenue = income.xs("Revenue", level=1).T.astype(float).loc["2004":"2025"]
revenue.index = revenue.index.astype(str)

# Inditex reports in euros: convert at the average euro-dollar rate of each fiscal year (February to January)
currency = Toolkit(["EURUSD=X"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-01-01", end_date="2026-01-31", convert_currency=False, enforce_source="YahooFinance")

rate = currency.get_historical_data()["Close"]["EURUSD=X"].dropna()
rate.index = pd.to_datetime(rate.index.astype(str))
rate = rate.groupby((rate.index - pd.DateOffset(months=1)).year.astype(str)).mean()

# revenue in billions of dollars, fiscal years 2004 to 2025
revenue_usd = pd.DataFrame({"Gap": revenue["GAP"], "Inditex": revenue["ITX.MC"] * rate.loc[revenue.index]}) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="gif-revenue" src="/assets/data/article-charts.json" label="Revenue of Gap and Inditex in dollars, fiscal years 2004 to 2025" code=code_revenue mcp="What was the yearly revenue of Gap (GAP) and of Inditex (ITX.MC) for each fiscal year from 2004 to 2025, from FinancialModelingPrep?" %}

**In 2008 Inditex's revenue passed Gap's, and by 2025 it was about three times as large.** Newspapers reported the moment in August 2008, when Inditex's sales for the first quarter of its year came out just ahead of Gap's and made it the largest clothing retailer in the world.[^passes] In the financial crisis that followed, Gap's sales fell and Inditex's kept growing.

## Selling at Full Price Paid for the Speed

The operating margin, operating profit as a share of revenue, shows how much of each dollar of sales is left after paying for the clothes, the staff, the shops and the advertising. Making clothes in Spain or Portugal costs more than making them in Asia. Inditex still kept more of each sale:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GAP", "ITX.MC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-01-01", end_date="2026-06-30", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
operating = income.xs("Operating Income", level=1).T.astype(float)
revenue = income.xs("Revenue", level=1).T.astype(float)

# operating income as a share of revenue, fiscal years 2004 to 2025
operating_margin = (operating / revenue).loc["2004":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="gif-margin" src="/assets/data/article-charts.json" label="Operating margin of Gap and Inditex, fiscal years 2004 to 2025" code=code_margin mcp="What was the operating margin, operating income divided by revenue, of Gap (GAP) and Inditex (ITX.MC) in each fiscal year from 2004 to 2025, from FinancialModelingPrep?" %}

**From 2004 to 2019 Inditex kept about 17 cents of every euro of sales as operating profit, and Gap about 10 cents of every dollar.** A chain that makes more of what is already selling has less left over at the end of a season, so fewer clothes end up on the sale rail at a third off. That is my reading of the difference between the two margins: the accounts show the margins, not how many clothes each company sold at a discount.

The pandemic shut the shops of both companies in the spring of 2020, and both margins fell. Inditex's came back above its old level. In fiscal 2025, the year to January 2026, Gap had revenue of about $15 billion and an operating margin of about 7%, while Inditex had revenue of about €40 billion, about $45 billion, and a margin of about 20%.

## The Shares Went Opposite Ways

The share prices showed the same split from the first year. Inditex's rose while Gap's were still falling:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GAP", "ITX.MC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2001-05-24", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["GAP", "ITX.MC", "Benchmark"]].dropna()

# all = 100 at the close of 24 May 2001, Inditex's first day of trading, each in its own currency
rebased = close / close.iloc[0] * 100
to_2008 = rebased.loc[:"2008-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="gif-price" src="/assets/data/article-charts.json" label="Share prices of Gap and Inditex against the S&P 500 from 24 May 2001, to 2008 and to 2025" code=code_price mcp="What were the closing prices of Gap (GAP), Inditex (ITX.MC) and the S&P 500 (^GSPC) at the end of each year from 2001 to 2025, from Yahoo Finance?" %}

**From Inditex's first day of trading to the end of 2025, Gap's shares lost about a fifth of their value, while Inditex's rose about fifteenfold.** By the day Drexler's departure was announced, Gap's shares had already lost more than half of their value since Inditex listed. In March 2020, when the pandemic closed its stores, they fell to about a fifth of that starting level. At the end of 2025 they stood at about half their record of February 2000.

Inditex's investors were paying for growth that came without much borrowing. In every year from 2004 to 2018 it held more cash than debt, and it paid for its new shops out of the cash the old ones made.

## Then and Now: H&M and Its Unsold Clothes

H&M of Sweden is the other large European fashion chain, and for years it grew almost as fast as Inditex. It also sells new styles quickly, but it buys most of its clothes from factories in Asia, further from its shops. On 27 March 2018 it reported its lowest first-quarter profit in 16 years and a record pile of unsold clothes worth more than $4 billion, and warned that it would have to cut prices to clear them.[^hm]

{% capture code_hm %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HM-B.ST"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-03-26", end_date="2025-12-31", benchmark_ticker="^OMX", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["HM-B.ST", "Benchmark"]].dropna()

# both = 100 at the close of 26 March 2018, the day before the first-quarter report
rebased = close / close.iloc[0] * 100

statements = Toolkit(["HM-B.ST"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2026-06-30", convert_currency=False, enforce_source="FinancialModelingPrep")

income = statements.get_income_statement().T.astype(float)
balance = statements.get_balance_sheet_statement().T.astype(float)

# unsold stock at the end of each fiscal year and operating income, both as a share of revenue, 2010 to 2025
unsold_stock = (balance["Inventory"] / income["Revenue"]).loc["2010":"2025"]
operating_margin = (income["Operating Income"] / income["Revenue"]).loc["2010":"2025"]
```
{% endcapture %}

For about three years after that report the shares mostly kept up with the Stockholm market, and from the summer of 2021 they fell behind:

{% include ft-chart.html id="gif-hm" src="/assets/data/article-charts.json" label="H&M's share price against the OMX Stockholm from 26 March 2018 to 30 December 2025, and its unsold stock and operating margin, fiscal years 2010 to 2025" code=code_hm mcp="What were the closing prices of H&M (HM-B.ST) and the OMX Stockholm All-Share index (^OMX) at the end of each year from 2018 to 2025, and H&M's inventory and operating income as a share of revenue for fiscal 2010 to 2025?" %}

**From the day before that report to the end of 2025, H&M's shares rose by about half, while the Stockholm market almost doubled.** Behind that was a slow change in H&M's accounts. H&M's unsold stock at the end of the year grew from about a tenth of its yearly sales in 2010 to about a fifth in 2020, and its operating margin fell from more than 20% to single figures. In 2025 the margin was about 8%.

All three companies sell clothes that go out of fashion within months, and the slower ones have to decide further ahead how much of each to make. Anyone following a clothing retailer can watch its stock of unsold goods compared with its sales, sales at stores open for more than a year, and its gross margin (what is left of sales after paying for the goods), which falls when it has to discount.

[^drexler]: ["Gap shares drop after CEO resigns", The Irish Times, 22 May 2002](https://www.irishtimes.com/news/gap-shares-drop-after-ceo-resigns-1.424181){:target="_blank"}
[^proximity]: [Fiona McCann, "How to win the retail race in style", The Irish Times, 16 August 2008](https://www.irishtimes.com/news/how-to-win-the-retail-race-in-style-1.931251){:target="_blank"}
[^passes]: [Lisa Berwin, "Zara takes global fashion top spot", Retail Week, 13 August 2008](https://retail-week.com/zara-takes-global-fashion-top-spot/1796609.article){:target="_blank"}
[^hm]: ["H&M first-quarter profit at 16-year low as unsold garments pile up", Bloomberg in The Irish Times, 27 March 2018](https://www.irishtimes.com/business/retail-and-services/h-m-first-quarter-profit-at-16-year-low-as-unsold-garments-pile-up-1.3441741){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Gap Inc. for fiscal 1985 to 2025, of Inditex for fiscal 2004 to 2025 and of H&M for fiscal 2010 to 2025 are from FinancialModelingPrep. Daily closing prices of Gap, Inditex, H&M, the S&P 500 (^GSPC) and the OMX Stockholm All-Share index (^OMX), and the daily euro-dollar rate, are from Yahoo Finance, from 24 May 2001 (H&M from 26 March 2018) to 31 December 2025. Gap's ticker was GPS for most of the period; the data uses GAP. The dates of the events follow the sources above.

**How the series is built:** Gap and Inditex end their fiscal year around 31 January, and each year is labelled by the calendar year it mostly covers, so 2025 is the year to January 2026. H&M's year ends on 30 November. Inditex's yearly accounts in the data start with fiscal 2004. The yearly Gap statement for fiscal 2008 repeats the figures of 2009 for gross profit, operating income and net income; I replaced those with the sum of Gap's four quarters of fiscal 2008, which gives revenue of $14.53 billion, operating income of $1.55 billion and net income of $0.97 billion. Operating margin is operating income divided by revenue, with write-downs included.

**What I did to it:** Inditex's revenue is converted to dollars at the average daily euro-dollar rate of each fiscal year, February to January. The share prices are set to 100 at the close of 24 May 2001 (Gap, Inditex and the S&P 500, each in its own currency) and 26 March 2018 (H&M and the OMX Stockholm). The long price charts show the last close of each week; the numbers in the text come from daily closes. Gap's revenue was $0.65 billion in 1985, $13.67 billion in 2000, $14.45 billion in 2002, a high of $16.67 billion in 2021 and $15.37 billion in 2025. Inditex's revenue was $15.22 billion in 2008 against Gap's $14.53 billion, and €39.86 billion or $45.52 billion in 2025. The operating margin averaged 17.2% for Inditex and 10.2% for Gap from 2004 to 2019, and was 20.2% and 7.3% in 2025. Gap closed at $32.30 on 24 May 2001, $13.55 on 22 May 2002 (42.0), $7.22 on 20 March 2020 (22.4) and $25.60 on 31 December 2025 (79.3), 51.6% below its record close of $52.88 on 3 February 2000. Inditex ended 2025 at 1,561.5 and the S&P 500 at 529.4. H&M ended 2025 at 146.0 and the OMX Stockholm at 192.6; H&M's unsold stock was 10.6% of revenue in 2010 and 20.4% in 2020, and its operating margin 22.7% in 2010 and 8.1% in 2025.

**Limits:** none of the price lines includes dividends, and Inditex paid out a large share of its profit, so its line falls furthest short of what a shareholder earned. The three share prices are each in their own currency, so the comparison of Inditex with Gap mixes in the move of the euro against the dollar. The data has no store counts, markdowns or sales at stores open for more than a year, so those come from the sources.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Pankaj Ghemawat and José Luis Nueno (2003), ["ZARA: Fast Fashion"](https://www.hbs.edu/faculty/Pages/item.aspx?num=29832){:target="_blank"}, Harvard Business School case 703-497, on how Inditex's design, production and shops work together; and Felipe Caro and Jérémie Gallien (2010), ["Inventory Management of a Fast-Fashion Retail Network"](https://doi.org/10.1287/opre.1090.0698){:target="_blank"}, *Operations Research* 58(2), 257-273, on how Zara decides how many of each garment to send to each shop.

{% include ft-charts-script.html %}
