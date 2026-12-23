---
title: "Kraft Heinz's $143 Billion Bid: Unilever Borrowed to Say No"
seo_title: "Unilever and the 2017 Kraft Heinz Bid: Buybacks and Debt"
date: 2032-02-17 15:00:00 +0100
last_modified_at: 2032-10-12
permalink: /articles/unilever-kraft-heinz-bid-2017
excerpt: "Kraft Heinz offered about $143 billion for Unilever in February 2017 and walked away two days later. To keep investors on its side, Unilever paid out about €19.5 billion in two years and its debt rose by half."
description: "Unilever and the Kraft Heinz bid of 2017: the rejected $143 billion offer, the margin target, buybacks paid with debt, and both share prices to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "The owners of Kraft Heinz were known for cutting costs at the companies they bought. When Unilever turned them down, it had to show its shareholders it could do much of the same on its own."
cover:
  image: /assets/images/articles/unilever-kraft-heinz-bid-2017/cover.jpg
  alt: "A black and white view over a bay with a large brick factory with arched windows and a tall chimney, a timber wharf with sailing ships and cranes, and a hill with houses behind it."
  credit: "Lever Brothers Factory, Balmain, c.1900 to c.1910, Graeme Andrews Working Harbour Collection, City of Sydney Archives, CC BY 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Lever_Brothers_Factory,_Balmain,_c.1900_-_c.1910_(Graeme_Andrews_Working_Harbour_Collection,_City_of_Sydney_Archives).jpg"
  position: "50% 55%"
  creator: "Graeme Andrews"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

On Friday 17 February 2017 the American food company Kraft Heinz said that it had made an offer for Unilever, the Anglo-Dutch maker of Dove soap, Knorr soups and Hellmann's mayonnaise. It offered $50 for each Unilever share, partly in cash and partly in its own shares. That valued Unilever at about $143 billion. Unilever said that the offer "fundamentally undervalues" the company and that it saw "no merit, either financial or strategic" in it.[^offer] Two days later, on the Sunday, the two companies said that Kraft Heinz had withdrawn.[^withdraw]

What does a bid that lasts a weekend do to the company that turns it down? For Unilever it meant two years of doing much of what the bidder had wanted to do. It raised its margin (the share of its sales left as profit), sold a business that was shrinking and paid its shareholders far more than the cash it brought in, partly with borrowed money. Once a bidder has put a number on a company, its managers have to show that they can get there themselves, and that has a cost. I use Unilever's accounts from 2010 to 2025, and compare its share price from January 2017 to the end of 2025 with those of Kraft Heinz and the FTSE 100, the index of the largest companies listed in London.

## An Offer That Lasted a Weekend

Unilever was formed in 1929, when the British soap maker Lever Brothers merged with the Dutch margarine maker Margarine Unie. It kept two parent companies, one in London and one in Rotterdam, and sold its products in almost every country in the world. Paul Polman, its chief executive since 2009, had stopped giving quarterly profit forecasts and spoke about running the company for the long term and for society as much as for its shareholders.

Kraft Heinz was run very differently. It was formed in 2015 by Berkshire Hathaway, Warren Buffett's company, and 3G Capital, a Brazilian investment firm known for zero-based budgeting: every cost has to be justified again from zero each year. In 2016 Kraft Heinz kept about 21 cents of operating profit from every dollar of sales, Unilever about 15 cents. In effect the bid was an offer to close that gap at Unilever, and investors kept believing in part of it even after the bid was gone:

{% capture code_bid %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ULVR.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-12-01", end_date="2017-06-30", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["ULVR.L", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 16 February 2017, the day before the offer became public
rebased = close.loc["2017-01-03":"2017-06-30"]
rebased = rebased / rebased.loc["2017-02-16"] * 100
```
{% endcapture %}
{% include ft-chart.html id="ukh-bid" src="/assets/data/article-charts.json" label="Share price of Unilever against the FTSE 100, 16 February 2017 = 100, January to June 2017" code=code_bid mcp="What were the daily closing prices of Unilever (ULVR.L) and the FTSE 100 (^FTSE) from 3 January to 30 June 2017?" %}

**Unilever's shares rose about 13% on the day of the offer, and by the end of June 2017 they were about a quarter higher than before it, while the FTSE 100 had hardly moved.** On the Monday after Kraft Heinz withdrew, the shares gave back about half of the first day's jump. Two days later Unilever said it would review its options, because "the events of the last week have highlighted the need to capture more quickly the value we see in Unilever",[^review] and the shares rose again.

My reading is that investors no longer priced Unilever only on its own plans. They also priced what a buyer might do with it, and the chance that a buyer would come back. The data shows the timing, not what each investor was thinking.

## Unilever Promised the Bidder's Margin

The review was finished on 6 April 2017. Its main promise was a higher operating margin, which is what is left of each euro of sales after the costs of making, selling and running the business. Unilever set itself a target of 20% by 2020 for its 'underlying' margin, its own measure that leaves out restructuring costs. The margin in its accounts, which includes those costs, was about 15% in 2016.

Unilever also announced a buyback of €5 billion, meaning it would buy its own shares from investors, raised its dividend by 12% and said it would sell its spreads business, the margarines such as Flora and Stork that went back to the start of the company. It would also review its structure of two parent companies.[^plan] In December 2017 it agreed to sell the spreads business to KKR, the American investment firm, for about €6.8 billion.[^kkr]

Because it leaves those costs out, the underlying margin is higher than the one in the accounts, the reported margin. The reported margin moved in the right direction, but by less than the target asked:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ULVR.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().astype(float)

# operating income as a share of revenue, 2010 to 2025
operating_margin = income.loc["Operating Income"] / income.loc["Revenue"]
operating_margin = operating_margin.loc["2010":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="ukh-margin" src="/assets/data/article-charts.json" label="Operating margin of Unilever, 2010 to 2025" code=code_margin mcp="What was the yearly operating margin of Unilever (ULVR.L) from 2010 to 2025?" %}

**Unilever's reported operating margin rose from about 15% in 2016 to about 17% in 2019.** The jump in 2018 came from the gain on selling the spreads business and did not last. On its own underlying measure Unilever came close to 20%, but it did not reach it in 2020, the year the pandemic hit.

Part of the reason lay in the nature of the business. A company that sells soap and stock cubes in almost every country has to keep spending on advertising and on its sales staff to keep its brands on the shelves, and there is only so much cost to cut before sales suffer. In 2025, counted without the ice cream business that it split off that year, Unilever's reported operating margin was about 18%.

## Paid For With Borrowed Money

The quickest way to keep shareholders on side, after they had seen what a buyer would pay, was to give them cash. Free cash flow, the cash the business brings in after paying for factories and equipment, was about €6 billion a year. Unilever paid out far more than that in the two years after the offer:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ULVR.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2011-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

cash_flow = toolkit.get_cash_flow_statement().astype(float)
balance_sheet = toolkit.get_balance_sheet_statement().astype(float)

# cash paid to shareholders and total debt in billions of euros, 2012 to 2025
dividends = -cash_flow.loc["Dividends Paid", "2012":"2025"] / 1e9
buybacks = -cash_flow.loc["Common Stock Purchased", "2012":"2025"] / 1e9
total_debt = balance_sheet.loc["Total Debt", "2012":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="ukh-cash" src="/assets/data/article-charts.json" label="Cash paid to shareholders and debt of Unilever in billions of euros, 2012 to 2025" code=code_cash mcp="What were the yearly dividends paid, share buybacks and total debt of Unilever (ULVR.L) from 2012 to 2025, in euros, from FinancialModelingPrep?" %}

**In 2017 and 2018 Unilever paid its shareholders about €19.5 billion in dividends and buybacks, against about €12.4 billion of free cash flow.** The money from the spreads sale paid for part of the difference, and borrowing paid for the rest. Unilever's debt went from about €16 billion at the end of 2016 to about €25 billion two years later, and it never went back to where it was.

Next to that, the review of the two parent companies ran into trouble. In March 2018 Unilever proposed to keep only the Dutch one, with its head office in Rotterdam. British shareholders opposed it, because they would have had to hold Dutch shares and Unilever would have dropped out of the FTSE 100. In October 2018 Unilever dropped the plan.[^rotterdam]

## The Target Did Better Than the Bidder

Kraft Heinz meanwhile found that cutting costs had a limit too. Its sales were not growing, and in February 2019 it wrote down the value of its Kraft and Oscar Mayer brands by $15.4 billion, admitting in its accounts that they were worth that much less. It also cut its dividend and said that the US Securities and Exchange Commission, the financial regulator, was looking into its accounting. Its shares fell about 27% the next day. By then the two companies had gone opposite ways:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ULVR.L", "KHC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-12-01", end_date="2025-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["ULVR.L", "KHC", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# all three set to 100 at their close on 16 February 2017, the day before the offer became public
rebased = close.loc["2017-02-16":].dropna()
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="ukh-price" src="/assets/data/article-charts.json" label="Share prices of Unilever and Kraft Heinz against the FTSE 100, 16 February 2017 = 100" code=code_price mcp="What were the daily closing prices of Unilever (ULVR.L), Kraft Heinz (KHC) and the FTSE 100 (^FTSE) from 16 February 2017 to 31 December 2025?" %}

**By the end of 2019 Unilever's shares were about 30% above their level before the offer, while those of Kraft Heinz had lost almost two thirds.** Had Unilever accepted, its shareholders would have been paid partly in Kraft Heinz shares. The data can't say how Unilever would have done under Kraft Heinz's owners, only that the bidder's own business did far worse than the company it had wanted to buy.

The years after were less kind to Unilever. Polman had stepped down at the end of 2018. Unilever moved to a single parent company in London in 2020, and in 2022 it made a large offer of its own, for a health products business of GSK, which was turned down. In December 2025 it split off its ice cream business into a separate company.

On 31 December 2025 Unilever's shares were about 36% above their level before the offer, almost exactly what the FTSE 100 had gained over the same years. Counting the ice cream shares that its shareholders received, they had done a few percent better. Kraft Heinz's shares were about 72% lower. These prices leave out dividends, which both companies paid every year.

## Then and Now: Anglo American Kept Part of BHP's Premium

Anglo American, the London-listed mining company, went through the same thing in 2024. On 25 April it confirmed that BHP, the largest mining company in the world, had made a takeover proposal. Anglo turned it down, and did the same with the higher proposals that followed. On 14 May, under that pressure, it set out a plan of its own. It would sell De Beers, its diamond business, or split it off as a separate company. It would also split off its platinum business and sell the mines that produce coal for steelmaking, while it weighed what to do with nickel.[^anglo] On 29 May BHP said that it would not make a firm offer.[^bhp] The shares followed much the same path as Unilever's:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAL.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2024-03-01", end_date="2024-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["AAL.L", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 24 April 2024, the day before the approach became public
rebased = close.loc["2024-04-02":"2024-12-31"].dropna()
rebased = rebased / rebased.loc["2024-04-24"] * 100
```
{% endcapture %}
{% include ft-chart.html id="ukh-then-now" src="/assets/data/article-charts.json" label="Share price of Anglo American against the FTSE 100, 24 April 2024 = 100, April to December 2024" code=code_then_now mcp="What were the daily closing prices of Anglo American (AAL.L) and the FTSE 100 (^FTSE) from 2 April to 31 December 2024?" %}

**Anglo American's shares rose about 16% on the day the approach became public, and at the end of 2024 they were still about 7% above their level before it.** The FTSE 100 was about 2% higher over the same months. As at Unilever, part of the gain stayed after the bidder had gone, and the company had committed itself to a plan that looked a lot like what the bidder wanted to do.

After a company turns down a bid, I would watch how its share price compares with the price before the bid, and how it pays for the promises it made to keep its shareholders on board. At Unilever the cost of those promises showed up on the balance sheet for years after the bidder had gone.

[^offer]: [Fortune, "Kraft Heinz says Unilever rejected its offer to merge", 17 February 2017](https://fortune.com/2017/02/17/kraft-heinz-says-unilever-rejected-its-offer-to-merge/){:target="_blank"}
[^withdraw]: [Unilever and Kraft Heinz, joint statement of 19 February 2017, filed with the US Securities and Exchange Commission](https://www.sec.gov/Archives/edgar/data/217410/000165495417001206/a2457x.htm){:target="_blank"}
[^review]: [CNBC (Reuters), "Fresh from fending off Kraft, Unilever to review strategy", 22 February 2017](https://www.cnbc.com/2017/02/22/fresh-from-fending-off-kraft-unilever-to-review-strategy.html){:target="_blank"}
[^plan]: [Fortune, "Unilever: Keeping Shareholders Happy After Turning Down Kraft", 6 April 2017](https://fortune.com/2017/04/06/unilever-kraft-heinz-shareholders-buyback-dividend/){:target="_blank"}
[^kkr]: [Unilever, "Unilever to sell Spreads to KKR for EUR 6.825 bn", notice of 15 December 2017, filed with the US Securities and Exchange Commission](https://www.sec.gov/Archives/edgar/data/0000110390/000165495417011690/a5656z.htm){:target="_blank"}
[^rotterdam]: [DutchNews.nl, "Unilever ditches plan to move to Rotterdam after shareholder pressure", 5 October 2018](https://www.dutchnews.nl/2018/10/unilever-ditches-plan-to-move-to-rotterdam-after-shareholder-pressure/){:target="_blank"}
[^anglo]: [CNBC, "Anglo American to spin off De Beers as BHP takeover pressure mounts", 14 May 2024](https://www.cnbc.com/2024/05/14/anglo-american-to-spin-off-de-beers-as-bhp-takeover-pressure-mounts.html){:target="_blank"}
[^bhp]: [Anglo American, "Anglo American response to Rule 2.8 announcement from BHP", 29 May 2024](https://www.angloamerican.com/media/press-releases/2024/29-05-2024a){:target="_blank"}

### Data and method

**Source:** Unilever's (ULVR.L) yearly accounts for 2010 to 2025 and its daily closing prices from 3 January 2017 to 31 December 2025, with Kraft Heinz (KHC) and the FTSE 100 (^FTSE), are from FinancialModelingPrep, as are Anglo American's (AAL.L) daily closing prices from 2 April to 31 December 2024. The offer, the review, the spreads sale, the head office plan and the Anglo American events follow the sources above.

**How the series is built:** Unilever reports in euros and its financial year is the calendar year. The figures for 2025 are for Unilever without its ice cream business, which it demerged in December 2025, so revenue fell from €60.8 billion in 2024 to €50.5 billion. Operating margin is reported operating income divided by revenue. Buybacks and dividends are the cash paid in each year, from the cash flow statement; free cash flow is cash from operations minus capital spending. Prices are without dividends, in each company's own currency and as adjusted by FinancialModelingPrep for changes in the number of shares, including Unilever's consolidation of eight new shares for every nine in December 2025; they leave out the shares of the ice cream business that Unilever's shareholders received at the same time. Kraft Heinz's write-down was announced on 21 February 2019 after the close in New York, so its shares reacted on 22 February.

**What I did to it:** every price series is set to 100 at the last close before the bid or approach became public (16 February 2017 and 24 April 2024). Unilever rose 13.4% on 17 February 2017 (FTSE 100 +0.3%), fell 6.6% on 20 February and rose 5.7% on 22 February; on 30 June 2017 it stood at 124.1 and the FTSE 100 at 100.5. The operating margin was 14.8% in 2016, 16.7% in 2017, 24.8% in 2018, 16.8% in 2019, 16.4% in 2020 and 17.9% in 2025. Dividends and buybacks were €9.14 billion in 2017 and €10.35 billion in 2018, against free cash flow of €6.37 billion and €5.99 billion. Total debt was €16.34 billion at the end of 2016, €23.83 billion at the end of 2017 and €24.88 billion at the end of 2018. On 31 December 2019 Unilever stood at 130.0 and Kraft Heinz at 36.8; on 31 December 2025 Unilever at 136.0, Kraft Heinz at 27.8 and the FTSE 100 at 136.5. Kraft Heinz fell 27.5% on 22 February 2019. Anglo American rose 16.1% on 25 April 2024 and stood at 107.2 on 31 December 2024, with the FTSE 100 at 101.6. The long price chart shows the last close of each week.

**Limits:** the accounts are those FinancialModelingPrep reports, restated in some years and not in others, and the reported margin differs from Unilever's underlying measure, which its target was set in. Prices are without dividends, so a shareholder's total return was higher than the price alone shows. A share price moves with the market, currencies and interest rates as much as with a bid, so the charts show the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Michael Bradley, Anand Desai and E. Han Kim (1983), ["The rationale behind interfirm tender offers: Information or synergy?"](https://doi.org/10.1016/0304-405X(83)90010-7){:target="_blank"}, Journal of Financial Economics, on what happens to the share price of targets whose takeover fails, and Michael Jensen (1986), ["Agency Costs of Free Cash Flow, Corporate Finance, and Takeovers"](https://doi.org/10.2139/ssrn.99580){:target="_blank"}, American Economic Review, on why the threat of a takeover pushes managers to pay out cash.

{% include ft-charts-script.html %}
