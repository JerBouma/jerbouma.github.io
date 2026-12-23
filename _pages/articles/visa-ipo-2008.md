---
title: "Visa's 2008 IPO: Shares Held While Banks Lost Three Quarters"
seo_title: "Visa's 2008 IPO: A Record Listing in the Banking Crisis"
date: 2034-04-25 15:00:00 +0200
last_modified_at: 2034-04-25
permalink: /articles/visa-ipo-2008
excerpt: "Visa listed in March 2008, days after the rescue of Bear Stearns. A year later an index of large US banks had lost three quarters of its value, while Visa's shares were close to where they started."
description: "Visa's 2008 IPO, the largest US listing of its time: where the $19 billion went, how revenue and margins held up in the recession and how the shares did to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For almost forty years Visa belonged to the banks that issued its cards. In March 2008, days after the rescue of Bear Stearns, those banks sold a large part of it to the public."
cover:
  image: /assets/images/articles/visa-ipo-2008/cover.jpg
  alt: "The front of the New York Stock Exchange on Wall Street, with a large American flag hanging between the columns under the carved pediment."
  credit: "New York Stock Exchange, Arnoldius, 1 April 2008, CC BY-SA 3.0 (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:NYC_NYSE.jpg"
  position: "50% 40%"
  creator: "Arnoldius"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

On Sunday 16 March 2008 JPMorgan agreed to buy Bear Stearns, with money from the Federal Reserve behind the deal, to keep the fifth largest investment bank in the United States from collapsing. Two days later, on the evening of 18 March, Visa sold 406 million shares at $44 each. It raised $17.9 billion, the largest initial public offering in American history at that point and far more than the previous record of AT&T Wireless in 2000.[^cbs] When the shares started trading on the New York Stock Exchange the next morning they rose by 28%.

Why would investors buy the largest US listing ever in the middle of a banking crisis? Because Visa earned its money from the banks without lending to anyone. It ran the network that moves card payments between banks, and earned a small fee on each one, while the banks lent the money and took the losses when cardholders did not pay. As the crisis deepened, that difference decided how the shares of Visa and of its old owners did. The figures are Visa's yearly accounts for the fiscal years to September 2008 to 2025 and its share price against the S&P 500 and an index of US banks from 2008 to 2025.

## The Banks Sold and Kept the Lawsuits

Until 2007 Visa was not a company in the usual sense. It was a set of associations owned by the thousands of banks that issued Visa cards, run for their benefit, with separate organisations for the United States, Canada, Europe and the rest of the world. In October 2007 all but Visa Europe were merged into one company, Visa Inc., and the banks received its shares. The listing turned part of those shares into cash, and Visa itself kept very little of it. Of the $19 billion it received after fees, more than two thirds went straight back to the banks to buy their shares, and the rest went to Visa Europe and into an account for lawsuits.[^k08] For banks that needed capital in 2008 that money came at the right moment.

That account, an escrow of $3 billion, was there because merchants had sued Visa, Mastercard and the largest banks over interchange, the fee a shop's bank pays the cardholder's bank on every purchase, which Visa sets. Under what Visa called its retrospective responsibility plan, the cost of these cases would be paid from the escrow, and the old US bank owners would carry it through their remaining shares, which would convert into fewer listed shares the more the escrow had to pay.[^k08]

The prospectus said it plainly: Visa did not issue cards, extend credit to cardholders or set the interest rates they paid.[^pro] Its one exposure to the banks' troubles was a guarantee that payments on its network would still be settled if a bank failed. Six months later, when Lehman Brothers failed, that sentence started to matter:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["V", "^BKX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-03-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["V", "Benchmark", "^BKX"]]
close = close.loc["2008-03-19":]

# all = 100 on 19 March 2008, Visa's first day of trading
rebased = close / close.iloc[0] * 100
month_end = rebased.groupby(rebased.index.asfreq("M")).last()
```
{% endcapture %}
{% include ft-chart.html id="vip-price" src="/assets/data/article-charts.json" label="Share price of Visa against the S&P 500 and the KBW Bank Index, 19 March 2008 = 100, to 2012 and to 2025" code=code_price mcp="What were the daily closing prices of Visa (V), the KBW Bank Index (^BKX) and the S&P 500 (^GSPC) from Yahoo Finance from 19 March 2008 to 31 December 2025, each rebased to 100 on 19 March 2008?" %}

**By the market's low on 9 March 2009 the KBW Bank Index had lost three quarters of its value since Visa's first day, the S&P 500 about half, and Visa only about a tenth.** Visa did not escape the panic. In the weeks after Lehman its shares fell as hard as the market, and in January 2009 they closed below the offering price of $44 on two days. Both times they were back above it the next day, and by the end of 2009 they were about half as high again as on the first day, while the banks were still about half below it. The buyers who paid $44 days after the Bear Stearns rescue did well, and the banks that sold to them got their cash in a year when banks were short of capital.

At the end of December 2025 Visa's shares stood at $351. Adjusted for later share splits that is about 25 times their first close, against about five times for the S&P 500 and about twice for the bank index, with dividends left out.

## Revenue Kept Growing in the Recession

Visa earns most of its revenue from three kinds of fees, all paid by the banks: a service fee on the value of payments made with its cards, a data processing fee on each transaction that runs over its network, and a fee on payments that cross a border. When people spend less, Visa earns less, but it doesn't lose money when they fail to pay their bills. In the recession of 2008 and 2009 that showed in its accounts:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["V"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# fiscal years to 30 September, from 2008, the first year after the reorganisation
revenue = income.loc["Revenue", "2008":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="vip-revenue" src="/assets/data/article-charts.json" label="Revenue of Visa per fiscal year, 2008 to 2012 and to 2025" code=code_revenue mcp="What was the yearly revenue of Visa (V) for the fiscal years 2008 to 2025, based on the income statements of FinancialModelingPrep?" %}

**In the year to September 2009, the worst of the recession, Visa's revenue grew by about 10%.** Spending on its cards barely grew. Visa reported that the value of payments on its credit cards fell, that debit cards made up for it, and that the growth came from more transactions on its network and from changes to its prices.[^k09] In other words, while the banks were writing off card loans, Visa could still charge them more. Next to that, payments were moving from cash and cheques to cards, debit cards in particular, which helped a network that earns on every swipe.

Revenue grew by more than a tenth a year in each of the three years after that. In the fiscal year to September 2025 it was $40 billion, about six times the first year after the listing, with Visa Europe in it since Visa bought it in 2016.

## Lawsuits Hid a Rising Margin

The operating margin, operating profit as a share of revenue, shows what is left of each dollar of revenue after running the business. For Visa the reported margin swings wildly in these years, because the lawsuits the banks had kept went through Visa's own accounts: the provisions for them were booked as costs, even though the escrow and the old owners paid for them. Taking the two large provisions out gives the margin of the business itself:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["V"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

revenue = income.loc["Revenue", "2008":"2025"]
operating_income = income.loc["Operating Income", "2008":"2025"]
margin = operating_income / revenue

# add back the litigation provisions in Visa's annual reports (millions of US dollars)
provisions = {"2008": 1470, "2009": 2, "2010": -45, "2011": 7, "2012": 4100}
without = {year: (operating_income[year] + amount * 1e6) / revenue[year] for year, amount in provisions.items()}
```
{% endcapture %}
{% include ft-chart.html id="vip-margin" src="/assets/data/article-charts.json" label="Operating margin of Visa per fiscal year, reported and without litigation provisions, 2008 to 2012 and to 2025" code=code_margin mcp="What were the yearly revenue and operating income of Visa (V) for the fiscal years 2008 to 2025, based on the income statements of FinancialModelingPrep, and what was the operating margin in each year?" %}

**Without the lawsuits, Visa's operating margin rose from about 43% in its first year as a listed company to about 60% four years later.** The reported figure was about 20% in both of those years, because of the provisions for a settlement with Discover in 2008 and for the merchants' class action over interchange in 2012, the second about $4 billion.[^k12] An investor who read only the reported profit would have missed that the business got more profitable in every year of the crisis.

The larger risk in these years was a new law. After the crisis Congress wrote a cap on debit card interchange into the Dodd-Frank Act, and from October 2011 the Federal Reserve limited it to 21 cents plus a small share of the payment for all but the smallest banks.[^fed] The fee went to the banks, not to Visa, but the same rules let merchants send debit payments over a second, competing network, and debit was the part of Visa that had carried it through the recession. Its shares fell by a tenth on the day after the Senate passed the amendment in May 2010, and by an eighth on the day the Federal Reserve published its proposal that December. When the final rule came out in June 2011 they rose by 15% in a day. The margin shows that the cap hardly touched Visa's own profit.

In the fiscal year to September 2025 Visa's reported operating margin was 60%, or about 66% without a new litigation provision of $2.5 billion.

## Then and Now: Intel Listed Mobileye in 2022

Fourteen years later another owner that needed cash sold part of a business into a falling market. In 2022, with the S&P 500 down by about a fifth for the year, Intel listed Mobileye, its maker of chips and software for driver assistance in cars. On 26 October 2022 Mobileye sold 41 million shares at $21. As with Visa, the money went mostly to the seller: of about $1 billion raised, Mobileye paid about $0.9 billion to Intel, against a debt it had taken on from Intel in a dividend before the listing.[^mbp] Intel kept about 99% of the votes. The shares rose by 38% on the first day:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MBLY", "INTC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-10-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["MBLY", "Benchmark", "INTC"]]
close = close.loc["2022-10-26":]

# all = 100 on 26 October 2022, Mobileye's first day of trading
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="vip-then-now" src="/assets/data/article-charts.json" label="Share price of Mobileye against the S&P 500 and Intel, 26 October 2022 = 100, to 31 December 2025" code=code_then_now mcp="What were the daily closing prices of Mobileye (MBLY), Intel (INTC) and the S&P 500 (^GSPC) from Yahoo Finance from 26 October 2022 to 31 December 2025, each rebased to 100 on 26 October 2022?" %}

**On 31 December 2025 Mobileye's shares closed at $10.44, about half the price at which Intel had sold them.** For more than a year the listing looked like Visa's: the shares beat the market and reached a record in February 2023. Then, on 4 January 2024, Mobileye said that the car parts makers it sells to had built up far more of its chips than they needed, and the shares fell by a quarter in a day. Revenue fell by a fifth in 2024 as those stocks were used up, and with a write-down of $2.7 billion on the value of the business Mobileye lost about $3 billion that year.[^mbk]

Both listings came in a bad market and both sent the money to the seller, so the timing and the terms were much the same. What decided how they ended was the business underneath. Visa's revenue did not depend on the crisis that was going on around it, while Mobileye's depended on car makers' orders, which turned against it a year after the listing. For a listing like these I would first read in the prospectus who gets the money and which risks the seller keeps, as the banks kept Visa's lawsuits. Next to that, I would look at whether the revenue rests on a fee for every payment or on a few large customers who can stop ordering.

[^cbs]: [CBS News, "Visa Raises $17.9B In Largest IPO Ever", 18 March 2008](https://www.cbsnews.com/news/visa-raises-179b-in-largest-ipo-ever){:target="_blank"}
[^pro]: [Visa, final prospectus of its initial public offering, 19 March 2008 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1403161/000119312508060989/d424b4.htm){:target="_blank"}
[^k08]: [Visa, annual report on Form 10-K for the fiscal year to 30 September 2008 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1403161/000119312508240384/d10k.htm){:target="_blank"}
[^k09]: [Visa, annual report on Form 10-K for the fiscal year to 30 September 2009 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1403161/000119312509239249/d10k.htm){:target="_blank"}
[^k12]: [Visa, annual report on Form 10-K for the fiscal year to 30 September 2012 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1403161/000138410812000011/v09301210-k.htm){:target="_blank"}
[^fed]: [Federal Reserve, final rule on debit card interchange fees and routing, press release of 29 June 2011](https://www.federalreserve.gov/newsevents/pressreleases/bcreg20110629a.htm){:target="_blank"}
[^mbp]: [Mobileye, annual report on Form 10-K for 2022 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1910139/000110465923030588/mbly-20221231x10k.htm){:target="_blank"}
[^mbk]: [Mobileye, annual report on Form 10-K for 2024 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1910139/000141057825000127/mbly-20241228x10k.htm){:target="_blank"}

### Data and method

**Source:** yearly income statements of Visa (V) for the fiscal years to 30 September 2008 to 2025, from FinancialModelingPrep; daily closing prices of Visa, the KBW Bank Index (^BKX) and the S&P 500 (^GSPC) from 19 March 2008 to 31 December 2025, and of Mobileye (MBLY) and Intel (INTC) from 26 October 2022 to 31 December 2025, from Yahoo Finance. The terms of the listings, the use of the proceeds, the litigation provisions and Mobileye's write-down are from the prospectus and annual reports in the sources, the debit fee cap from the Federal Reserve's release of 29 June 2011.

**How the series is built:** revenue is Visa's net operating revenue, after the incentives it pays to banks and merchants. The accounts start in fiscal 2008, the first year after the reorganisation of October 2007; the figures for earlier years cover only Visa U.S.A. and are left out. Visa's prices are adjusted for its four-for-one split of March 2015, so the offering price of $44 is $11 in the data and the first close of $56.50 is $14.13. Prices leave out dividends.

**What I did to it:** the share prices are rebased to 100 on each company's first day of trading; the long tab of the first chart uses month-end closes. The margin without litigation provisions adds back the provisions in Visa's annual reports: $1,470 million in 2008, $2 million in 2009, a release of $45 million in 2010, $7 million in 2011 and $4,100 million in 2012. Revenue was $6.26 billion in 2008, $6.91 billion in 2009 (up 10.3%), $10.42 billion in 2012 and $40.00 billion in 2025. The reported operating margin was 19.7% in 2008, 20.5% in 2012 and 60.0% in 2025; without the provisions it was 43.1% in 2008 and 59.9% in 2012, and 66.3% in 2025 without the provision of $2,533 million. On 9 March 2009 Visa stood at 88.1, the S&P 500 at 52.1 and the KBW Bank Index at 24.5 (19 March 2008 = 100); on 31 December 2009 at 154.8, 85.9 and 53.4; at the end of December 2025 at 2,483, 527 and 205. Visa closed below $44 on 20 and 26 January 2009, at a low of $42.42. It fell 9.9% on 14 May 2010 and 12.7% on 16 December 2010, and rose 15.0% on 29 June 2011. Mobileye closed at $28.97 on its first day, at its record of $47.02 on 15 February 2023, fell 24.5% on 4 January 2024 and stood at 36.0 on 31 December 2025, against 178.7 for the S&P 500 and 135.6 for Intel (26 October 2022 = 100). Its revenue was $2.08 billion in 2023 and $1.65 billion in 2024, and its net loss $3.09 billion in 2024, with a goodwill write-down of $2,695 million.

**Limits:** the accounts don't show what the debit fee cap or the recession did to Visa on their own, so their effect is read from the timing of the totals and the share price. The KBW Bank Index follows 24 large banks, which covers Visa's largest former owners but not the thousands of smaller ones. That the absence of credit risk explains most of the gap between Visa and the banks is my reading; the data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Jean-Charles Rochet and Jean Tirole (2003), [*Platform Competition in Two-Sided Markets*](https://doi.org/10.1162/154247603322493212){:target="_blank"}, Journal of the European Economic Association 1(4), on why card networks set the fees they do; Jay Ritter's [IPO data](https://site.warrington.ufl.edu/ritter/ipo-data/){:target="_blank"}, on how the first-day returns and later returns of US listings have varied over the years; and [American Express and Costco](/articles/american-express-costco-2015), a card company that does carry its customers' loans.

{% include ft-charts-script.html %}
