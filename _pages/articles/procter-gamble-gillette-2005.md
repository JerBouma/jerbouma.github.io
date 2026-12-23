---
title: "Procter & Gamble and Gillette: Bigger, but Not Faster"
seo_title: "Procter & Gamble Buys Gillette: The 2005 Merger and Its Results"
date: 2029-03-13 15:00:00 +0100
last_modified_at: 2028-03-07
permalink: /articles/procter-gamble-gillette-2005
excerpt: "In 2005 Procter & Gamble agreed to buy Gillette for shares worth about $57 billion. Its sales grew by almost half in three years and then stopped growing, and in 2019 it wrote down Gillette's shaving business by $8 billion."
description: "Procter & Gamble's 2005 merger with Gillette: a $57 billion deal paid in shares, $89 billion of goodwill and brands, flat sales and an $8 billion write-down."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "The maker of Tide and Pampers bought the maker of razors, toothbrushes and batteries, and it paid in its own shares. The deal made P&G far bigger, and it lived with the price it paid for the next twenty years."
cover:
  image: /assets/images/articles/procter-gamble-gillette-2005/cover.jpg
  alt: "A chrome safety razor and a shaving brush with an ivory-coloured handle on a polished metal stand, against a white background."
  credit: "Shaving set, photo by Evan-Amos, 2010, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Shaving-Set.jpg"
  position: "50% 40%"
  creator: "Evan-Amos"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 28 January 2005 Procter & Gamble said it would buy Gillette, the Boston company behind the best-selling razors and blades, Oral-B toothbrushes, Braun shavers and Duracell batteries. It would pay with its own shares, 0.975 of a P&G share for every Gillette share, which valued Gillette at about $57 billion. It was the largest purchase in P&G's history. Warren Buffett, whose Berkshire Hathaway was Gillette's largest shareholder, said it would create "the greatest consumer products company in the world".[^deal]

What did P&G get for its money? It got a larger company that kept more of every dollar of sales as profit. Its sales grew by almost half in three years and then hardly at all for the next seventeen. Big consumer-goods mergers are usually sold on two promises, more sales and lower costs, and this one shows how differently the two can turn out. The figures are P&G's share prices and annual accounts for the fiscal years to June 1995 to 2025, against the S&P 500.

## Two Giants Facing the Same Customer

By 2005 the customers that mattered most to P&G were the big retail chains. Walmart alone sold a large part of everything P&G made in America, and the big chains had started to sell their own cheaper versions of detergent, nappies and shampoo next to the brands. A. G. Lafley, P&G's chief executive since 2000, wanted the company to be so large and so full of brands that no shop could do without it.

Gillette's shareholders were offered 18% more than their shares had been worth the evening before. P&G's own shareholders, who were paying for it, were less pleased:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Procter & Gamble and the S&P 500, fetched two years at a time
parts = []
for start, end in [("2004-01-01", "2005-12-31"), ("2006-01-01", "2007-12-31")]:
    toolkit = Toolkit(["PG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)

# 27 January 2005, the last close before the deal, set to 100
price = close.loc["2004-07-01":"2007-12-31"]
price = price / price.loc["2005-01-27"] * 100
```
{% endcapture %}
{% include ft-chart.html id="pgg-price" src="/assets/data/article-charts.json" label="Daily closing price of Procter & Gamble and the S&P 500 with 27 January 2005 set to 100, July 2004 to December 2007 and to December 2025" code=code_price mcp="What were the closing prices of Procter & Gamble (PG) and the S&P 500 (^GSPC) on 27 January 2005, 28 January 2005, 3 October 2005, 31 December 2007 and 31 December 2025?" %}

**P&G's shares lost about 2% on the day, and by the end of 2007 they had done better than the market.** The regulators took most of 2005 to look at the deal. In America the Federal Trade Commission, which guards competition, let it through once P&G agreed to sell a battery toothbrush and Gillette a deodorant and a teeth whitener. Otherwise brands that had competed with each other would have ended up with the same owner.[^ftc] Gillette became part of P&G on 1 October 2005.

## Paying in Shares Filled the Balance Sheet With Brands

P&G paid with new shares, which left each old share with a smaller part of the company. It said right away that it would buy back $18 to $22 billion of its own shares over the next year and a half to undo part of that.[^deal] Even after those buybacks it had about a quarter more shares in fiscal 2007 than two years before. Its total debt had also gone from about $24 billion to $38 billion in the year Gillette came in.

What it bought, in accounting terms, was mostly things it could not touch:

{% capture code_goodwill %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["PG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T
balance.index = balance.index.astype(str)

# billions of dollars at the end of each fiscal year (30 June)
assets = pd.DataFrame({
    "Goodwill and other intangibles": balance["Goodwill and Intangible Assets"] / 1e9,
    "Total assets": balance["Total Assets"] / 1e9,
}).loc["1998":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="pgg-goodwill" src="/assets/data/article-charts.json" label="Goodwill and other intangible assets and total assets of Procter & Gamble in billions of dollars, fiscal 1998 to 2025" code=code_goodwill mcp="What were the goodwill and intangible assets and the total assets of Procter & Gamble (PG) at the end of each fiscal year from 1998 to 2025?" %}

**Goodwill and brands on P&G's balance sheet went from $24 billion to $89 billion in one year.** Goodwill is the part of a price that a buyer pays above the value of what it can count, and brands are valued as if they would keep earning for a very long time. Unlike a factory, neither is written off bit by bit each year. Once a year the company has to check whether they are still worth what it paid, and when they are not, the loss comes all at once.

## Sales Grew by Half, Then Stopped

The first years did what the deal had promised. Gillette's products went through P&G's sales force into far more shops in far more countries, and P&G's revenue grew in every year up to the financial crisis:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["PG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T
income.index = income.index.astype(str)

# revenue in billions of dollars per fiscal year to 30 June
revenue = income.loc["1995":"2025", "Revenue"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="pgg-revenue" src="/assets/data/article-charts.json" label="Revenue of Procter & Gamble in billions of dollars per fiscal year, 1995 to 2010 and 1995 to 2025" code=code_revenue mcp="What was the revenue of Procter & Gamble (PG) in each fiscal year from 1995 to 2025?" %}

**From the fiscal year to June 2005 to the one to June 2008, revenue rose from $57 billion to $82 billion.** Most of that was simply Gillette's sales added to P&G's. After 2008 sales stopped growing, and for a few years they even fell. Part of that was a stronger dollar, which made sales abroad worth less, and part was P&G itself: from 2014 it sold or spun off about a hundred brands it no longer wanted, among them its pet food and a large group of beauty brands. Duracell went to Buffett's Berkshire Hathaway in 2016, in exchange for the P&G shares Berkshire had received for Gillette.[^duracell]

In the fiscal year to June 2025 P&G's revenue was $84.3 billion, a little more than in 2008. Measured by sales, P&G hardly grew after its first years with Gillette. The profit it made on those sales did grow, though. The share price did less well than the market: by the end of 2025 it was about two and a half times what it had been before the deal, while the S&P 500 was almost six times as high, both without dividends.

## The Margins Held, the Razors Did Not

Next to the extra sales, the deal was meant to save money: one sales force instead of two, fewer factories and warehouses, and more weight in talks with suppliers and retailers. Within three years P&G was keeping more of every dollar of sales as profit:

{% capture code_margins %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["PG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T
income.index = income.index.astype(str)

# gross profit and operating income as a share of revenue
margins = pd.DataFrame({
    "Gross margin": income["Gross Profit"] / income["Revenue"],
    "Operating margin": income["Operating Income"] / income["Revenue"],
}).loc["1995":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="pgg-margins" src="/assets/data/article-charts.json" label="Gross margin and operating margin of Procter & Gamble, fiscal 1995 to 2025" code=code_margins mcp="What were the gross margin and operating margin of Procter & Gamble (PG) in each fiscal year from 1995 to 2025?" %}

The operating margin, the part of sales left as profit after the costs of running the business, went from about 18.5% in the last year before Gillette to almost 21% three years later, and it stayed around 20% until 2011. After that it dipped whenever P&G wrote down (lowered on its books) the value of brands it had bought. Gillette had been worth so much because of shaving. Gillette sold the razor handle cheaply and then, for years, the blades at a high price. That model came under pressure in the 2010s. Men shaved less often, and new firms such as Dollar Shave Club sold blades by post for far less.

In July 2019 P&G wrote down the goodwill and the brand value of Gillette's shaving business by about $8 billion after tax. It said most of that came from currencies that had fallen against the dollar since the price was set in 2005, and the rest from a shrinking market for blades and from cheaper competitors.[^impairment] **Fourteen years after the deal, P&G wrote off about a seventh of what it had paid for Gillette.** The shares rose on the day, because the write-down cost no cash and the rest of the business was doing well. In the fiscal year to June 2025 the operating margin was 24.3%, the highest in figures that go back to fiscal 1986, further than the chart shows.

## Then and Now: Kraft Heinz Wrote Off Its Brands

Ten years after Gillette, Kraft and Heinz merged in July 2015 in a deal put together by Berkshire Hathaway and the Brazilian investment firm 3G Capital. It was the same kind of deal: two food companies full of old brands, joined to cut costs and to face the same retailers. It filled the new company's balance sheet with goodwill and brand value, even more than Gillette had filled P&G's. 3G cut costs hard, and for a while the shares rose. Then sales of processed cheese and cold meats started to fall:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Kraft Heinz and the S&P 500, fetched two years at a time
parts = []
for start, end in [("2015-07-06", "2017-07-05"), ("2017-07-06", "2019-07-05"), ("2019-07-06", "2019-12-31")]:
    toolkit = Toolkit(["KHC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)

# first trading day of the merged company, 6 July 2015, set to 100
price = close.loc["2015-07-06":"2019-12-31"]
price = price / price.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="pgg-then-now" src="/assets/data/article-charts.json" label="Daily closing price of Kraft Heinz and the S&P 500 with 6 July 2015 set to 100, to 31 December 2019" code=code_then_now mcp="What were the closing prices of Kraft Heinz (KHC) and the S&P 500 (^GSPC) on 6 July 2015, 17 February 2017, 21 February 2019, 22 February 2019 and 31 December 2019?" %}

In February 2019 Kraft Heinz wrote down the goodwill and brand value of Kraft and Oscar Mayer by $15.4 billion, cut its dividend and said the SEC, America's market regulator, was looking into how it had accounted for what it bought from suppliers.[^kraft] **The shares lost 27% in a day, and by the end of 2019 they were worth less than half of what they had been when the merged company first traded.** The S&P 500 had risen by more than half in the same years.

P&G came off far better than Kraft Heinz. My reading is that it kept spending on its brands where Kraft Heinz mostly cut, though the data shows the outcome and not the cause. In both cases the merger made a larger company with lower costs, and at P&G that showed in the margins within a few years. Neither deal made people buy more razors or ketchup, and the test of the price came much later, in a write-down. What I would watch is goodwill and brands as a share of total assets against the growth of sales: when that share stays high and sales stay flat, the price paid is likely too high.

[^deal]: [Procter & Gamble and Gillette, joint press release on the merger agreement, 28 January 2005 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000080424/000091412105000257/pr705153-ex99_1.txt){:target="_blank"}
[^ftc]: [Federal Trade Commission, The Procter & Gamble Company and The Gillette Company, in the matter of (case 051-0115)](https://www.ftc.gov/legal-library/browse/cases-proceedings/0510115-procter-gamble-company-gillette-company-matter){:target="_blank"}
[^duracell]: [Berkshire Hathaway, annual report on Form 10-K for 2016](https://www.sec.gov/Archives/edgar/data/0001067983/000119312517056969/d303001d10k.htm){:target="_blank"}
[^impairment]: [Procter & Gamble, results for the fourth quarter of fiscal 2019, 30 July 2019 (SEC filing)](https://www.sec.gov/Archives/edgar/data/80424/000008042419000044/fy1819q4amj8-kexhibit991.htm){:target="_blank"}
[^kraft]: [NBC News, "Kraft Heinz shares tank 20 percent after SEC probe and $15 billion write-down", 21 February 2019](https://www.nbcnews.com/business/business-news/kraft-heinz-shares-tank-20-percent-after-sec-probe-15-n974396){:target="_blank"}

### Data and method

**Source:** the share prices and annual accounts of Procter & Gamble (ticker PG) and the share prices of Kraft Heinz (KHC) are from FinancialModelingPrep, the S&P 500 from S&P Dow Jones Indices through the same provider. The terms of the deal follow the joint press release of January 2005, the conditions the Federal Trade Commission's case file, and the write-down P&G's results for the fourth quarter of fiscal 2019.

**How the series is built:** P&G's fiscal year ends on 30 June, so fiscal 2006 holds nine months of Gillette and fiscal 2007 is the first full year. Prices are adjusted for share splits and leave out dividends. Goodwill and other intangible assets are one figure in the data up to fiscal 2005 and two separate ones from fiscal 2006, so the chart adds them up in every year.

**What I did to it:** prices are set to 100 at the last close before the announcement (27 January 2005, $55.32) and, for Kraft Heinz, at its first close on 6 July 2015. P&G closed 2.1% lower on 28 January 2005 and was 32.7% higher at the end of 2007, against 25.0% for the S&P 500. On 31 December 2025 the two stood at 259 and 583. Goodwill and other intangibles were $24.2 billion at the end of fiscal 2005 and $89.0 billion a year later, total assets $61.5 billion and $135.7 billion, equity $18.5 billion and $62.9 billion, and total debt $24.3 billion and $38.1 billion. The diluted share count averaged 2.74 billion in fiscal 2005, 3.40 billion in fiscal 2007 and 2.45 billion in fiscal 2025. The operating margin was 18.5% in fiscal 2005, 20.7% in fiscal 2008, 8.1% in fiscal 2019 and 24.3% in fiscal 2025. Kraft Heinz closed 27.5% lower on 22 February 2019 and ended 2019 at 44, against 156 for the S&P 500.

**Limits:** Gillette's own shares stopped trading in 2005, so the returns of the people who sold it can't be followed in the data, and P&G no longer reports Gillette's figures as a whole, so its sales after the deal can't be separated from P&G's. Neither price line includes dividends, which matter a lot for a company like P&G over twenty years. Revenue after 2014 is lowered by the brands P&G sold, so it understates what the remaining business did.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Sara Moeller, Frederik Schlingemann and René Stulz, "[Wealth Destruction on a Massive Scale? A Study of Acquiring-Firm Returns in the Recent Merger Wave](https://doi.org/10.1111/j.1540-6261.2005.00745.x){:target="_blank"}", Journal of Finance (2005), on what large deals did to the buyers' shareholders. Gregor Andrade, Mark Mitchell and Erik Stafford, "[New Evidence and Perspectives on Mergers](https://www.aeaweb.org/articles?id=10.1257/jep.15.2.103){:target="_blank"}", Journal of Economic Perspectives (2001), on why mergers come in waves and who gains from them.

{% include ft-charts-script.html %}
