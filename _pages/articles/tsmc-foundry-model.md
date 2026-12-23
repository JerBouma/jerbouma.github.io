---
title: "TSMC's Foundry Model: Chips for Others Outgrew Intel"
seo_title: "TSMC and the Foundry Model: Revenue, Margins and Capex, 1997 to 2024"
date: 2032-11-16 15:00:00 +0100
last_modified_at: 2033-07-12
permalink: /articles/tsmc-foundry-model
excerpt: "TSMC only makes chips that other companies design. It put a large share of its revenue, usually a third or more, back into factories, grew its revenue about 65 times between 1997 and 2024 and passed Intel's in 2022."
description: "How TSMC's foundry model worked, 1997 to 2024: revenue, margins and capital spending of the chip factory for others, its pass of Intel and GlobalFoundries."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "TSMC was set up to make chips that other companies design, and never to sell a chip of its own. It took decades of building factories, through good years and bad, before the company behind that modest idea outgrew the chip makers that designed and made their own."
cover:
  image: /assets/images/articles/tsmc-foundry-model/cover.jpg
  alt: "The grey and white buildings of TSMC's Fab 18 in Tainan behind a strip of trees, with a green field in the foreground and a cloudy sky."
  credit: "TSMC Fab 18 and fields, 4300streetcar, May 2025, cropped, CC BY 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:TSMC_Fab_18_and_fields_May_2025.jpg"
  position: "50% 40%"
  creator: "4300streetcar"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

In 1987 the government of Taiwan asked Morris Chang, who had spent most of his career at Texas Instruments and then ran Taiwan's industrial research institute, to start a chip company. He set up Taiwan Semiconductor Manufacturing Company in Hsinchu with money from a government fund, the Dutch electronics company Philips and a group of Taiwanese firms.[^start] Its plan was unusual for the time. TSMC would make chips that other companies had designed, and it would never sell a chip under its own name, so that no customer had to worry about handing its designs to a rival.

How did a company that only makes other people's chips grow bigger than Intel, the company that designed and made the chips in most of the world's computers? It kept putting a large share of its revenue, usually a third or more, back into new factories, and it didn't stop in bad years. Meanwhile, the companies without factories of their own grew into its customers. In 2022 its revenue passed Intel's. In a business like this you pay for a factory years before it brings in its first sale, so the timing of the spending counts as much as the amount. I use TSMC's yearly accounts from 1997 to 2025, Intel's from 2006, and TSMC's share price on the Taiwan stock exchange from 1999.

## A Factory for Companies That Had None

A factory for the most advanced chips costs billions of dollars and is out of date within a few years. In the 1980s every serious chip company had to own one, and that kept out the many small firms that could design a chip but could never pay for a factory. TSMC offered them a way in. Next to that, it took the factory risk off the books of the designers, who could spend their money on engineers instead. Nvidia, founded in 1993, and Qualcomm grew up as such "fabless" companies, and in 2009 AMD sold its own factories to become one as well.

TSMC's revenue grew with its customers:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["2330.TW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1996-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# yearly revenue of TSMC in billions of Taiwan dollars, 1997 to 2024 and 1997 to 2025
revenue = income["Revenue"].loc["1997":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="tsm-revenue" src="/assets/data/article-charts.json" label="Revenue of TSMC in billions of Taiwan dollars, 1997 to 2024 and 1997 to 2025" code=code_revenue mcp="What was the yearly revenue of Taiwan Semiconductor Manufacturing (2330.TW) in Taiwan dollars from 1997 to 2025, from FinancialModelingPrep?" %}

**TSMC's revenue in 2024 was about 65 times what it had been in 1997, close to 2.9 trillion Taiwan dollars.** It fell in only a handful of years, each time when the whole chip market shrank. The growth came from two directions. More of the world's chips were designed by companies without factories, and the companies that did have factories found it ever harder to keep up with the cost of the newest ones.

## The 2001 Slump Showed What a Factory Costs

In this model, TSMC carried the risk. When the dot-com boom ended in 2001, orders for chips dried up, and TSMC's revenue fell by about a fifth. The company still had to run the factories it had paid for, full or not, and write off their cost year by year.

The margins showed the cost within the year:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["2330.TW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1996-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

gross_margin = toolkit.ratios.get_gross_margin()
operating_margin = toolkit.ratios.get_operating_margin()

# yearly gross and operating margin of TSMC, 1997 to 2025
margins = {"Gross margin": gross_margin.loc[:, "1997":"2025"].T, "Operating margin": operating_margin.loc[:, "1997":"2025"].T}
```
{% endcapture %}
{% include ft-chart.html id="tsm-margin" src="/assets/data/article-charts.json" label="Gross and operating margin of TSMC, 1997 to 2024 and 1997 to 2025" code=code_margin mcp="What were the yearly gross margin and operating margin of Taiwan Semiconductor Manufacturing (2330.TW) from 1997 to 2025?" %}

The operating margin is the share of revenue left as profit after the cost of making the chips and the running costs of the company. The gross margin takes off only the cost of making the chips. **In 2001 TSMC's operating margin fell from 37% to 6%.** A business with high fixed costs, which stay much the same however much it sells, earns a great deal when its factories are full and very little when they are not, and TSMC had just spent more than ever on new ones. It recovered quickly, and from 2004 the margin stayed above 30% in every year, including the financial crisis of 2008 and 2009.

Both margins were highest in 2025, the last year in the data. TSMC kept about half of its revenue as operating profit and 60% as gross profit.

## In the 2009 Crisis, TSMC Built More

In the financial crisis TSMC first cut back like everyone else, and in 2008 it spent less than a fifth of its revenue on factories and machines, the least of any year in the data. In June 2009 Morris Chang, then 77, took back the job of chief executive, which he had handed over four years earlier.[^ceo] Then came the largest building programme in the company's history up to that point:

{% capture code_capex %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["2330.TW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1996-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
cash_flow = toolkit.get_cash_flow_statement().T.astype(float)
income.index = income.index.astype(str)
cash_flow.index = cash_flow.index.astype(str)

# capital spending as a share of revenue, 1997 to 2025 (2003 has no figure in the data)
capex_share = -cash_flow["Capital Expenditure"].loc["1997":"2025"] / income["Revenue"].loc["1997":"2025"]
capex_share.loc["2003"] = None
```
{% endcapture %}
{% include ft-chart.html id="tsm-capex" src="/assets/data/article-charts.json" label="Capital spending of TSMC as a share of revenue, 1997 to 2025" code=code_capex mcp="What were the yearly capital expenditure and revenue of Taiwan Semiconductor Manufacturing (2330.TW) from 1997 to 2025, and capital expenditure as a share of revenue?" %}

**In 2010 TSMC spent more than twice as much on factories as in 2009, about 45% of its revenue, and it kept close to half until 2013.** Part of that was simply demand coming back, as revenue rose by two fifths in 2010, so I wouldn't credit one man's return for all of it. Still, the company chose to build ahead of its customers' orders when the industry was only just out of a crisis. Those factories made the chips for the smartphone boom that followed, when the makers of phone processors needed the most advanced production they could get, and few other places offered it.

TSMC paid for it out of its own cash. In every year from 2001 for which the data has a figure, the cash its business brought in was more than it spent on factories, so a downturn never forced it to stop building.

## Revenue Passed Intel's in 2022

Intel took the opposite route: it designed its own chips and made them in its own factories, and for most of these years it was far larger than TSMC. How it fell behind on the newest production is told in [Intel's manufacturing decline](/articles/intel-manufacturing-decline). Measured in dollars, TSMC in the end overtook Intel:

{% capture code_intel %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TSM", "INTC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31", convert_currency=True, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
cash_flow = toolkit.get_cash_flow_statement()

# revenue and capital spending of TSMC and Intel in billions of US dollars, 2006 to 2025
revenue = income.loc[(slice(None), "Revenue"), "2006":"2025"].T / 1e9
capex = -cash_flow.loc[(slice(None), "Capital Expenditure"), "2006":"2025"].T / 1e9
```
{% endcapture %}
{% include ft-chart.html id="tsm-intel" src="/assets/data/article-charts.json" label="Revenue and capital spending of TSMC and Intel in billions of US dollars, 2006 to 2025" code=code_intel mcp="What were the yearly revenue and capital expenditure of TSMC (TSM) and Intel (INTC) in US dollars from 2006 to 2025?" %}

**In 2022 TSMC's revenue of about $76 billion passed Intel's $63 billion for the first time.** It had spent more than Intel on factories in every year since 2020. Making chips for nearly everyone let TSMC spread the cost of each new factory over far more chips than any single chip company could sell by itself. By 2025 its revenue was more than twice Intel's.

Making things for others doesn't usually pay this well. Foxconn assembles phones and computers for others too, and [kept 2 to 3 cents of every dollar of sales as operating profit](/articles/foxconn-apple-supply-chain), because many companies can assemble a phone. Very few can make the most advanced chips, and in my reading that is where TSMC's margin came from.

## The Shares Left Taiwan's Market Far Behind

Investors took some time to see that. TSMC's shares lost about two thirds of their value between early 2000 and the autumn of 2002, as the dot-com bust hit every chip company. After that, the gap with the rest of the Taiwanese market kept widening:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["2330.TW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-05-05", end_date="2025-12-31", benchmark_ticker="^TWII", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["2330.TW", "Benchmark"]].astype(float).dropna()

# TSMC and the TAIEX = 100 at their closes on 5 May 1999, the first in the data
rebased = close / close.iloc[0] * 100
to_2024 = rebased.loc[:"2024-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="tsm-price" src="/assets/data/article-charts.json" label="Share price of TSMC against the TAIEX, 5 May 1999 set to 100, to 2024 and to 2025" code=code_price mcp="What were the closing prices of Taiwan Semiconductor Manufacturing (2330.TW) and the TAIEX (^TWII) on 5 May 1999, 31 December 2024 and 31 December 2025, from FinancialModelingPrep?" %}

**From May 1999 to the end of 2024 TSMC's share price rose to about 33 times its starting level, and the TAIEX, Taiwan's main index, to about 3 times.** The real gap is even larger, because TSMC became so large that it makes up a big part of the index itself. At the end of 2025 the shares stood at about 47 times their level of May 1999.

## Then and Now: GlobalFoundries Left the Race

GlobalFoundries has the same business model as TSMC, on a much smaller scale. It began in 2009 with the factories AMD sold off, owned by Mubadala, an investment fund of the government of Abu Dhabi, and it grew into one of the larger foundries. In August 2018 it stopped work on its 7 nanometer process, the next generation of the most advanced chips, saying that too few customers needed it to make it pay.[^gf] AMD moved its newest chips to TSMC. GlobalFoundries went on with older, more specialised processes, for cars, radios and power chips, and in October 2021 it listed its shares in New York at $47.[^ipo]

A few years after it stepped back from the newest chips, it began to sell its chips for more than they cost to make:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GFS", "TSM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2025-12-31", convert_currency=True, enforce_source="FinancialModelingPrep")

gross_margin = toolkit.ratios.get_gross_margin()
cash_flow = toolkit.get_cash_flow_statement()

# gross margin and capital spending (billions of US dollars) of GlobalFoundries and TSMC, 2018 to 2025
gross_margin = gross_margin.loc[:, "2018":"2025"].T
capex = -cash_flow.loc[(slice(None), "Capital Expenditure"), "2018":"2025"].T / 1e9
```
{% endcapture %}
{% include ft-chart.html id="tsm-then-now" src="/assets/data/article-charts.json" label="Gross margin and capital spending of GlobalFoundries and TSMC, 2018 to 2025" code=code_then_now mcp="What were the yearly gross margin and capital expenditure in US dollars of GlobalFoundries (GFS) and TSMC (TSM) from 2018 to 2025?" %}

**GlobalFoundries went from a gross loss in 2018 to a gross margin of about a quarter of revenue from 2022, while TSMC's margin never fell below 45% in those years.** In 2025 TSMC spent about $41 billion on factories, six times GlobalFoundries' entire revenue. On 31 December 2025 GlobalFoundries' shares closed a quarter below the price of its listing. For a chip factory I would watch capital spending as a share of revenue together with the gross margin. When both stay high, the foundry is in the race for the newest chips. GlobalFoundries shows what happens when the spending stops: a smaller market, and a margin less than half of TSMC's.

[^start]: [TechInsights, Dick James, "A Trip Down TSMC Memory Lane, Part 1"](https://www.techinsights.com/blog/trip-down-tsmc-memory-lane-part-1){:target="_blank"}
[^ceo]: [TSMC, "TSMC Board of Directors Unanimously Re-elects Dr. Morris Chang as Chairman", Form 6-K, 11 June 2009](https://www.sec.gov/Archives/edgar/data/0001046179/000095012309013137/h03425e6vk.htm){:target="_blank"}
[^gf]: [IEEE Spectrum, Samuel K. Moore, "GlobalFoundries Halts 7-Nanometer Chip Development", 28 August 2018](https://spectrum.ieee.org/globalfoundries-halts-7nm-chip-development){:target="_blank"}
[^ipo]: [Bloomberg, "GlobalFoundries, Mubadala Raise $2.6 Billion in U.S. IPO", 28 October 2021](https://uk.finance.yahoo.com/news/globalfoundries-mubadala-raise-2-6-233721900.html){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Taiwan Semiconductor Manufacturing (2330.TW, and its New York listing TSM for the figures in US dollars) for 1997 to 2025, of Intel (INTC) for 2006 to 2025 and of GlobalFoundries (GFS) for 2018 to 2025, and the daily closing prices of TSMC and the TAIEX (^TWII) from 5 May 1999 to 31 December 2025 and of GlobalFoundries from 28 October 2021, all from FinancialModelingPrep. The founding of TSMC, Morris Chang's return as chief executive and the history of GlobalFoundries follow the sources above; Chang's earlier term as chief executive ran from 1998 to 2005, according to TSMC's annual reports.

**How the series is built:** TSMC reports in Taiwan dollars for years to 31 December; the US dollar figures are converted at the exchange rate of each year, which the data has from 2006. Intel's year ends on the last Saturday of December. Revenue more than doubled in 2000, when TSMC took over the Taiwanese chipmakers WSMC and TSMC-Acer. Taiwanese companies have booked employee bonuses as a cost since 2008, so the margins before 2008 are slightly flattered. Capital spending is the cash paid for property, plant and equipment in the year, from the cash flow statement; the data has no figure for 2003, which is left blank. Share prices are adjusted for splits and dividends paid in shares and leave out cash dividends.

**What I did to it:** revenue is shown in billions of Taiwan dollars: 44.1 in 1997, 130.2 in 2001 (166.2 in 2000), 2,894 in 2024 (65.7 times 1997) and 3,809 in 2025. The operating margin was 36.9% in 2000, 6.3% in 2001, 45.7% in 2024 and 50.8% in 2025; the gross margin 59.9% in 2025. Capital spending was 17.8% of revenue in 2008 (59.2 billion Taiwan dollars), 29.7% in 2009 (87.8 billion), 44.6% in 2010 (186.9 billion) and 48.6% in 2013. In US dollars TSMC's revenue was $76.1 billion in 2022 against Intel's $63.1 billion, and $122.6 billion against $52.9 billion in 2025; its capital spending was $17.7 billion against $14.5 billion in 2020. The share prices are set to 100 at their closes on 5 May 1999, the first in the data; TSMC stood at 3,265 and the TAIEX at 304 on 31 December 2024, and at 4,707 and 383 on 31 December 2025. TSMC's highest close of 2000 was on 11 February and its low on 8 October 2002, 68% lower. GlobalFoundries' gross margin was -7.3% in 2018 and 24.9% in 2025, its revenue $6.8 billion in 2025 against TSMC's capital spending of $41.3 billion, and its close $34.92 on 31 December 2025. The price chart shows the last close of each week.

**Limits:** the accounts show the spending and the margins, not the decisions behind them, so the link between Chang's return and the building of 2010 is my reading of the timing. TSMC's revenue is not split by customer here, and the margins are those of the whole company. FinancialModelingPrep's figures for capital spending differ between the Taipei and New York listings in some years, such as 1999 and 2010. The figures in Taiwan dollars come from the Taipei listing and those in US dollars from the New York one.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([ratios docs](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Morris Chang's [oral history](https://archive.computerhistory.org/resources/access/text/2013/05/102658129-05-01-acc.pdf){:target="_blank"}, interviewed by Alan Patterson for the Computer History Museum on 24 August 2007, on why he started a foundry and how its first customers were won; and Clair Brown and Greg Linden (2009), [*Chips and Change: How Crisis Reshapes the Semiconductor Industry*](https://ideas.repec.org/b/mtp/titles/0262516829.html){:target="_blank"}, MIT Press, on how the industry's downturns and rising factory costs changed who designs chips and who makes them.

{% include ft-charts-script.html %}
