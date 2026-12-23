---
title: "Nestlé's Long Compounding: Shares Up 15 Times in 30 Years"
seo_title: "Nestlé Long-Term Returns: Share Price and Dividends, 1991 to 2020"
date: 2029-06-05 15:00:00 +0200
last_modified_at: 2028-05-02
permalink: /articles/nestle-compounding-1990-2020
excerpt: "From the end of 1990 to the end of 2020 Nestlé's share price rose about 15-fold, twice as much as the Swiss market, while its sales in francs grew by less than a fifth from 1998. Wider margins, fewer shares and a dividend that went up every year did the rest."
description: "Nestlé's long-term returns from 1991 to 2020: shares up about 15-fold against 7.7 times for the SMI, a rising dividend, buybacks and margins, and the fall after 2022."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Nestlé sells coffee, chocolate, baby food and pet food in almost every country, and for thirty years its shares rarely made the news. That quiet was the point, until the early 2020s."
cover:
  image: /assets/images/articles/nestle-compounding-1990-2020/cover.jpg
  alt: "Nestlé's glass headquarters building on the shore of Lake Geneva in Vevey, behind trees and a rocky quay, with vineyards on the hill above, in 1999."
  credit: "Vevey, quay on Lake Geneva with the Nestlé head office, photo by Christian Boss, 1999, CC BY 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Vevey,_Quaianlage_am_Genfersee,_mit_Geb%C3%A4ude_der_Nestl%C3%A9-Hauptverwaltung,_im_Hintergrund_die_Weinberge.jpg"
  position: "50% 50%"
  creator: "Christian Boss"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

Nestlé is run from a glass building on the shore of Lake Geneva in Vevey, a small Swiss town where Henri Nestlé sold his first infant cereal in the 1860s. By 1990 the company had grown into the world's largest food maker largely by buying others, such as the American milk company Carnation in 1985 and the British chocolate maker Rowntree, the owner of KitKat, in 1988. The French water company Perrier followed in 1992. Nestlé sold Nescafé, Maggi soups, chocolate and baby milk in more than a hundred countries, and its shares were a fixture of every Swiss pension fund.

Owning a company like that sounds dull, but for thirty years it paid well. From the end of 1990 to the end of 2020 Nestlé's share price rose about 15-fold, roughly twice as much as the Swiss stock market. It did so even though from 1998 its sales in Swiss francs grew by less than a fifth. A company that hardly grows can still do well for its owners when it keeps more of each sale, pays out what it earns and buys back its own shares. The figures come from Nestlé's share prices in Zurich from 1990 and its annual accounts from 1998 to 2025, against the Swiss Market Index.

## A Steady Climb Past the Swiss Market

Through the 1990s Nestlé was run by Helmut Maucher, the German manager who had made the big purchases, and from 1997 by Peter Brabeck-Letmathe, an Austrian who had started at the company as an ice cream salesman. Brabeck wanted Nestlé to be more than a food company and spoke of "nutrition, health and wellness". In 2001 he bought the American pet food maker Ralston Purina for about $10 billion, and pet food became one of Nestlé's most profitable lines.

None of this moved the shares much on any single day. They climbed year after year, and they fell less than the market when the market fell:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Nestlé and the SMI, fetched two years at a time
parts = []
for year in range(1990, 2026, 2):
    toolkit = Toolkit(["NESN.SW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{year + 1}-12-31", benchmark_ticker="^SSMI", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)

# last close of 1990 set to 100
price = close.loc["1990-12-31":"2025-12-31"]
price = price / price.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="nes-price" src="/assets/data/article-charts.json" label="Daily closing price of Nestlé and the SMI with 31 December 1990 set to 100, 1991 to 2020 and 1991 to 2025, log scale" code=code_price mcp="What were the closing prices of Nestlé (NESN.SW) and the Swiss Market Index (^SSMI) on 31 December 1990, 29 December 2000, 9 March 2009, 30 December 2020 and 30 December 2025?" %}

**Over the thirty years Nestlé's price rose about 9% a year, against about 7% for the Swiss market.** In the 1990s the market was in fact ahead, carried by the banks and the drug makers. The difference came in the bad years. When the dot-com bubble burst after 2000, and again in the financial crisis of 2008, the Swiss index fell much further than Nestlé. In the crisis it lost more than half from its peak, and Nestlé over the same months just over a quarter. People keep buying coffee and pet food in a recession, and a share that loses less in the falls needs a smaller recovery to stay ahead.

## Sales Stood Still, Margins Widened

Little of the rise came from selling more. Nestlé reports in Swiss francs, but it makes almost all of its sales abroad, and the franc got stronger against nearly every currency Nestlé earns in. Sales that grew in dollars, euros and reais were worth fewer francs each year. In 2010, under Paul Bulcke, a Belgian who had taken over from Brabeck in 2008, Nestlé also sold the rest of its stake in the eye-care company Alcon to the drug maker Novartis, a deal that brought it $28 billion in cash and took a business with billions in sales out of its accounts.[^alcon]

Measured in francs, the company barely grew for a quarter of a century:

{% capture code_margins %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["NESN.SW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T
income.index = income.index.astype(str)

# revenue in billions of Swiss francs and operating income as a share of revenue
money = pd.DataFrame({
    "Revenue": income["Revenue"] / 1e9,
    "Operating margin": income["Operating Income"] / income["Revenue"],
}).loc["1998":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="nes-margins" src="/assets/data/article-charts.json" label="Revenue of Nestlé in billions of Swiss francs and its operating margin, 1998 to 2025" code=code_margins mcp="What were the revenue and the operating margin of Nestlé (NESN.SW) in each year from 1998 to 2025?" %}

Revenue was about 72 billion francs in 1998 and 85 billion in 2020. Over the same years Nestlé kept a growing part of each franc it sold as operating profit, the profit from the business itself before interest and tax: about a tenth in 1998, about a sixth in 2020. Part of that came from selling or closing slow businesses, part from cutting costs across factories and countries, and part from moving towards coffee capsules, pet food and specialised nutrition, which earn more than soup or frozen meals.

**With sales flat, a wider margin was the first source of Nestlé's growth in profit.** That only goes so far, because a margin can't keep doubling. It also dipped in years when Nestlé paid for restructuring or wrote down businesses it had bought, as in 2014 and 2017.

## Every Year a Higher Dividend

The second source of the return was what Nestlé did with its cash. It raised its dividend every year in the data, through the dot-com crash, the financial crisis and the pandemic, and it bought back its own shares on a large scale, most of all with the money from Alcon:

{% capture code_cash %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["NESN.SW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

cash = toolkit.get_cash_flow_statement().T
cash.index = cash.index.astype(str)
balance = toolkit.get_balance_sheet_statement().T
balance.index = balance.index.astype(str)

# billions of Swiss francs per year: cash paid out, free cash flow and debt
paid = pd.DataFrame({
    "Dividends": -cash["Common Dividends Paid"] / 1e9,
    "Buybacks": -cash["Common Stock Purchased"] / 1e9,
    "Free cash flow": cash["Free Cash Flow"] / 1e9,
    "Total debt": balance["Total Debt"] / 1e9,
}).loc["1998":"2025"]

# dividend per share paid in each calendar year
dividends = []
for year in range(2002, 2026, 2):
    toolkit = Toolkit(["NESN.SW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{year + 1}-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
    dividends.append(toolkit.get_historical_data()["Dividends"]["NESN.SW"])
dividends = pd.concat(dividends)
dividends.index = dividends.index.astype(str)
per_share = dividends[dividends > 0].groupby(lambda day: day[:4]).sum()
```
{% endcapture %}
{% include ft-chart.html id="nes-cash" src="/assets/data/article-charts.json" label="Dividend per share of Nestlé from 2002 to 2025, dividends and buybacks, free cash flow and total debt in billions of Swiss francs, 1998 to 2025" code=code_cash mcp="What were the dividends paid, the common stock purchased, the free cash flow and the total debt of Nestlé (NESN.SW) in each year from 1998 to 2025?" %}

The dividend per share more than quadrupled, from 0.64 francs in 2002 to 2.70 in 2020, adjusted for the ten-for-one share split of 2008. Buybacks cut the number of shares by about a third between 2005 and 2025, so each remaining share owns a larger slice of the same company. At Nestlé the buybacks were larger than the dividends in several years. My earlier piece on [what the dividend yield leaves out](/articles/buyback-yield-history) looks at buybacks across the whole American market.

**With the dividends put back into the shares, an investor turned one franc at the end of 2001 into five by the end of 2020.** On the price alone it was three. The data has no dividends before 2002, so this part of the story starts there. Even so, it shows that for a company like Nestlé the cash it paid out mattered as much as the rise in its price.

## An Outsider, an Activist and a Pile of Debt

In January 2017 Mark Schneider, the German who had run the healthcare group Fresenius, became Nestlé's chief executive, the first from outside the company since 1922. Six months later the American hedge fund Third Point, run by Daniel Loeb, said it had bought a stake of about $3.5 billion and asked Nestlé to sell its holding in L'Oréal, take on more debt and buy back more shares.[^loeb] The shares rose about 4% on the next trading day, and within days Nestlé announced a buyback of up to 20 billion francs.

Until 2016 the dividends and buybacks, added up over the years, had been close to what the business earned in cash. From then on Nestlé paid out more than it took in. From 2017 to 2025 it spent about 122 billion francs on dividends and buybacks, against about 90 billion of free cash flow, the cash left after running and investing in the business. The rest was borrowed. Total debt roughly doubled between the end of 2017 and the end of 2025, and shareholders' equity on the balance sheet fell by about half.

For a few years it worked. Interest rates were close to zero, investors wanted steady companies, and Nestlé's shares rose to a record in the first days of 2022. By then inflation had come back. Nestlé raised its prices to cover the higher cost of coffee, cocoa and energy, and in several markets people bought less. In July 2024 it cut its forecast for the year, and in August Schneider was replaced by Laurent Freixe, a Nestlé manager of long standing.[^outlook] A year later Freixe was dismissed over an undisclosed relationship with an employee who reported to him.[^freixe]

At the end of 2025 Nestlé's shares were about two fifths below the record of early 2022 and a quarter below their level at the end of 2020, while the Swiss market had risen by about a quarter over the same five years. Its revenue in francs for 2025 was a little higher than for 2020, and its operating margin was clearly lower.

## Then and Now: Diageo Lost Its Premium

Diageo, the British maker of Johnnie Walker, Guinness and Smirnoff, had the same reputation as Nestlé, with brands that people buy in good years and bad. Spirits sold well during the pandemic, and its shares reached a record around the turn of 2022. Then sales slowed. Distributors in Latin America had bought far more than they could sell, and in November 2023 Diageo warned that sales in the region would fall by more than a fifth:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Diageo and the FTSE 100, fetched two years at a time
parts = []
for year in range(2020, 2026, 2):
    toolkit = Toolkit(["DGE.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{year + 1}-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)

# 31 December 2021 set to 100
price = close.loc["2020-01-01":"2025-12-31"]
price = price / price.loc["2021-12-31"] * 100
```
{% endcapture %}
{% include ft-chart.html id="nes-then-now" src="/assets/data/article-charts.json" label="Daily closing price of Diageo and the FTSE 100 with 31 December 2021 set to 100, January 2020 to December 2025" code=code_then_now mcp="What were the closing prices of Diageo (DGE.L) and the FTSE 100 (^FTSE) on 31 December 2021, 9 November 2023, 10 November 2023, 16 July 2025 and 31 December 2025?" %}

**Diageo's shares lost about 12% on the day of the warning, and by the end of 2025 they were worth about 40% of their level at the end of 2021.** In July 2025 its chief executive, Debra Crew, stepped down with immediate effect.[^diageo] Over the same four years the FTSE 100 rose by about a third. Diageo's operating margin was about 30% in the financial years to June 2018 and June 2024, and 21% in the year to June 2025. In each of the three years to June 2024 its dividends and buybacks were larger than its free cash flow.

For decades a slow-growing company can return far more than its sales suggest, through wider margins, buybacks and a rising dividend, and investors pay a high price for that steadiness. My reading is that once the margin stopped widening and part of the payout was borrowed, investors in both companies were no longer willing to pay that high price, though the data shows the timing and not the cause. What I would watch is the payout against free cash flow, and how much of the growth in sales comes from higher prices rather than more goods sold. At Nestlé, dividends and buybacks were larger than free cash flow in every year from 2017 to 2024, and that began years before the shares started to fall. For a longer view of what a large deal does to a consumer company like this, see [how Procter & Gamble's purchase of Gillette worked out](/articles/procter-gamble-gillette-2005).

[^alcon]: [Novartis and Nestlé, "Novartis Completes Purchase from Nestlé of Majority Interest in Alcon", 26 August 2010 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1167379/000116737910000144/acl6k0826novartisex991.htm){:target="_blank"}
[^loeb]: [CNBC, "Daniel Loeb's Third Point buys stake in Nestle, advises selling its L'Oreal holding", 25 June 2017](https://www.cnbc.com/2017/06/25/daniel-loebs-third-point-buys-stake-in-nestle-advises-selling-its-loreal-holding.html){:target="_blank"}
[^outlook]: [Reuters via The Star, "Nestle lowers full-year guidance on quicker-than-expected price fall", 25 July 2024](https://www.thestar.com.my/business/business-news/2024/07/25/nestle-lowers-full-year-guidance-on-quicker-than-expected-price-fall){:target="_blank"}
[^freixe]: [Gulf News, "Nestle fires CEO Laurent Freixe over undisclosed relationship with subordinate", 1 September 2025](https://gulfnews.com/business/markets/nestle-fires-ceo-laurent-freixe-over-undisclosed-relationship-with-subordinate-1.500253274){:target="_blank"}
[^diageo]: [Diageo, announcement on its chief executive, 16 July 2025 (SEC filing)](https://www.sec.gov/Archives/edgar/data/835403/000165495425008127/a3368r.htm){:target="_blank"}

### Data and method

**Source:** the share prices and annual accounts of Nestlé (ticker NESN.SW, Zurich) and the share prices of Diageo (DGE.L, London) are from FinancialModelingPrep, the Swiss Market Index from SIX and the FTSE 100 from FTSE Russell through the same provider. Diageo's operating profit and dividends are from its annual figures filed with the SEC, and its net sales, buybacks and free cash flow from FinancialModelingPrep. Its operating margin is operating profit over net sales. The Alcon sale follows the companies' joint statement of August 2010, the Third Point stake CNBC's report of June 2017.

**How the series is built:** prices are adjusted for share splits (ten-for-one in 2001 and in 2008) and leave out dividends. The SMI and the FTSE 100 are price indices, also without dividends. Nestlé's financial year ends on 31 December. The data has dividend payments from April 2002 on, so the return with dividends starts at the last close of 2001. The revenue figures for 2008 to 2010 are the ones Nestlé restated later.

**What I did to it:** prices are set to 100 at the last close of 1990 (Nestlé 6.99 francs adjusted for the later splits, the SMI 1,383) and, for Diageo, at 31 December 2021. On 30 December 2020 Nestlé stood at 1,492 and the SMI at 774, a yearly rise of 9.4% and 7.1%. On 30 December 2025 they stood at 1,127 and 959. Nestlé's record close in the data was 129.50 francs on 4 January 2022. With dividends reinvested on the day they were paid, Nestlé returned 5.0 times the money from 28 December 2001 to 30 December 2020, against 3.0 times on price alone and 1.7 times for the SMI. Operating margin is operating income over revenue: 9.9% in 1998, 17.5% in 2020 and 13.7% in 2025. Dividends and buybacks are the lines of the cash flow statement, and free cash flow is cash from operations minus capital spending. The average diluted share count was 4.00 billion in 2005, 2.85 billion in 2020 and 2.58 billion in 2025. Diageo closed 12.2% lower on 10 November 2023 and ended 2025 at 39.7, against 134.5 for the FTSE 100.

**Limits:** the prices before 1998 can't be set against Nestlé's accounts, which in this data start in 1998, and the dividends before 2002 are missing, so the thirty-year comparison is on price alone and understates what a Nestlé shareholder earned. Revenue in francs mixes what Nestlé sold with what currencies did, and the data has no split between volume and price, so the fall in volumes after 2022 rests on Nestlé's own statements.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Eugene Fama and Kenneth French, "[Disappearing Dividends: Changing Firm Characteristics or Lower Propensity to Pay?](https://doi.org/10.1016/S0304-405X%2801%2900038-1){:target="_blank"}", Journal of Financial Economics (2001), on which companies keep paying dividends. Gustavo Grullon and Roni Michaely, "[Dividends, Share Repurchases, and the Substitution Hypothesis](https://doi.org/10.1111/1540-6261.00474){:target="_blank"}", Journal of Finance (2002), on how buybacks took over part of the role of dividends.

{% include ft-charts-script.html %}
