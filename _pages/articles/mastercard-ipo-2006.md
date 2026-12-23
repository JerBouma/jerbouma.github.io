---
title: "Mastercard After Its IPO: Revenue Tripled, Costs Did Not"
seo_title: "Mastercard After Its 2006 IPO: Margins and Share Price"
date: 2034-05-16 15:00:00 +0200
last_modified_at: 2034-05-16
permalink: /articles/mastercard-ipo-2006
excerpt: "Mastercard listed in May 2006 at $39 a share. Over the next ten years its revenue tripled while its costs did not even double, the operating margin went from about a fifth to more than half and the shares rose 22-fold."
description: "Mastercard's 2006 IPO: why the banks gave up control, how revenue, costs and the operating margin moved from 2006 to 2016, and how the shares did to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For forty years Mastercard was run by the banks that issued its cards. In 2006 they handed it to outside shareholders, partly to get it out of the line of fire of the lawsuits over card fees."
cover:
  image: /assets/images/articles/mastercard-ipo-2006/cover.jpg
  alt: "The trading floor of the New York Stock Exchange seen from above, with traders between the trading posts, screens hanging from steel frames and American flags."
  credit: "New York Stock Exchange trading floor on Wall Street, Carol M. Highsmith, public domain (Library of Congress, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:New_York_Stock_Exchange_trading_floor_on_Wall_Street,_New_York,_New_York_LCCN2011634218.tif"
  position: "50% 50%"
  creator: "Carol M. Highsmith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 25 May 2006 Mastercard's shares started trading on the New York Stock Exchange. The company had sold 61.5 million of them at $39 each, about $2.4 billion in total, and most of the money went straight back to the banks that had owned it until then.[^pro] Those banks also gave up their votes. After the listing they held 44% of the shares in a class without voting rights, the new shareholders held most of the votes and a newly founded charity, the MasterCard Foundation, received a tenth of the company.

What did the buyers get for $39 a share? A network that earned a fee every time someone paid with a Mastercard, with costs that hardly grew when the number of payments did. Over the next ten years revenue more than tripled, the operating margin rose from about a fifth to more than half and the shares rose 22-fold. That is the reason to look at this listing: it shows what happens to the profit of a business when revenue grows much faster than costs. The figures are Mastercard's yearly accounts for 2002 to 2025 and its share price against the S&P 500 from 2006 to 2025.

## The Banks Gave Up Control to Escape the Lawsuits

Mastercard began in 1966 as an association of banks, the Interbank Card Association, set up to compete with the card that Bank of America had started a few years before. For decades it was owned and run by the banks that issued its cards, and that was the problem by the early 2000s. Mastercard sets interchange, the fee a shop's bank pays the cardholder's bank on every card payment. When an association of banks sets a fee that goes to those same banks, merchants and regulators see a cartel. Mastercard had just paid to settle a case brought by US merchants led by Wal-Mart, and more were coming.

The prospectus named that exposure to antitrust litigation among its risks and described the new board as an answer to "perceived conflicts of interest".[^pro] Next to that, the new structure ended Mastercard's right to ask its member banks for money to pay for major litigation settlements, which meant the shareholders now carried that risk.[^k06] Whoever bought the shares bought the lawsuits as well.

## The Shares Rose 22-Fold in Ten Years

The first day already showed how much demand there was for the shares. They closed at $46, 18% above the offering price, and by the end of 2006 they had doubled from there. For the next ten years they did far better than the market:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-05-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["MA", "Benchmark"]]
close = close.loc["2006-05-25":]

# both = 100 on 25 May 2006, Mastercard's first day of trading
rebased = close / close.iloc[0] * 100
month_end = rebased.groupby(rebased.index.asfreq("M")).last()
```
{% endcapture %}
{% include ft-chart.html id="mci-price" src="/assets/data/article-charts.json" label="Share price of Mastercard against the S&P 500, 25 May 2006 = 100, to 2016 and to 2025" code=code_price mcp="What were the daily closing prices of Mastercard (MA) and the S&P 500 (^GSPC) from Yahoo Finance from 25 May 2006 to 31 December 2025, each rebased to 100 on 25 May 2006?" %}

**By the end of 2016 Mastercard's shares were worth about 22 times their first close, against less than twice for the S&P 500.** The financial crisis was the one real setback. From their peak in June 2008 to their low in January 2009 the shares lost almost two thirds, as investors feared that people would stop spending and that the banks that paid Mastercard's fees would fail. Even at the end of 2008 they were still three times as high as on the first day, while the S&P 500 had lost almost a third.

At the end of December 2025 Mastercard's shares stood at $571, which, adjusted for its ten-for-one split of January 2014, is about 124 times the first close. The S&P 500 rose about five times over the same years. Both figures leave out dividends.

## Revenue Tripled While Costs Did Not Double

Mastercard earns its revenue from the banks that issue its cards and the banks that serve the shops. It charges them a fee on the value of the payments, a fee for each transaction it processes and a higher fee on payments that cross a border. Unlike the banks, it lends nothing and takes no loss when a cardholder doesn't pay. Card payments were taking the place of cash and cheques all through these years, and Mastercard's revenue grew in every one of them:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2002-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

revenue = income.loc["Revenue", "2002":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="mci-revenue" src="/assets/data/article-charts.json" label="Revenue of Mastercard per year, 2002 to 2016 and to 2025" code=code_revenue mcp="What was the yearly revenue of Mastercard (MA) from 2002 to 2025, based on the income statements of FinancialModelingPrep?" %}

**Revenue went from $3.3 billion in 2006 to $10.8 billion in 2016, more than three times as much.** Even in 2009, the worst year of the recession, it still grew a little. Running the network did not cost three times as much, and that is where the value was. Processing a billion more payments takes more computers and some more staff, but the network, the brand and the rules were already there. Leaving out the lawsuits and the gift to the foundation, Mastercard's costs did not even double over the same ten years.

In 2025 Mastercard's revenue was $32.8 billion, ten times as much as in the year of the listing. The one year it fell was 2020, when the pandemic stopped most travel and with it the payments that cross a border.

## The Margin Went From a Fifth to More Than Half

The operating margin, operating profit as a share of revenue, shows how much of each dollar of revenue is left after running the business. For Mastercard the reported margin jumps around in these years because of a few large one-off charges, mostly settlements of lawsuits. Adding those back gives the margin of the network itself:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2002-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

revenue = income.loc["Revenue", "2002":"2025"]
operating_income = income.loc["Operating Income", "2002":"2025"]
margin = operating_income / revenue

# add back the litigation settlements and the 2006 foundation gift in Mastercard's annual reports (millions of US dollars)
charges = {"2003": 763, "2004": 22, "2005": 75, "2006": 440, "2007": 3, "2008": 2483, "2009": 7, "2010": 5, "2011": 770, "2012": 20, "2013": 95, "2014": 0, "2015": 61, "2016": 117}
without = {year: (operating_income[year] + amount * 1e6) / revenue[year] for year, amount in charges.items()}
```
{% endcapture %}
{% include ft-chart.html id="mci-margin" src="/assets/data/article-charts.json" label="Operating margin of Mastercard per year, reported and without one-off charges, 2002 to 2016 and to 2025" code=code_margin mcp="What were the yearly revenue and operating income of Mastercard (MA) from 2002 to 2025, based on the income statements of FinancialModelingPrep, and what was the operating margin in each year?" %}

**Without the one-off charges Mastercard's operating margin rose from about 20% in 2006 to about 54% in 2016.** The largest charge came in 2008. American Express had sued Visa, Mastercard and the largest banks for keeping banks from issuing its cards, and Discover had brought a similar case. Mastercard settled both that year, for up to $1.8 billion with American Express and $863 million with Discover, and made a loss on paper.[^k08] Under the old structure the banks would have paid for that. Now it came out of the shareholders' profit, and they could afford it because the network itself was earning more on every dollar of revenue each year.

To me this is the main lesson of the listing. Investors in 2006 worried about the lawsuits, and the lawsuits did cost billions. However, revenue grew faster than costs year after year, so a growing part of every dollar of fees was profit, and over ten years that mattered far more for the shares.

In 2025 Mastercard's reported operating margin was 58%, a little higher than in 2016, so most of the rise came in the first ten years after the listing.

## Then and Now: Adyen's Margin Fell and Its Shares Lost Two Fifths in a Day

Twelve years later another payments company listed and was priced on the same idea. Adyen, a Dutch company that processes card payments for large online and high-street retailers, listed on Euronext Amsterdam on 13 June 2018, with its shares priced at €240.[^ady] They closed the first day at €455, almost twice the offering price. Investors were paying for growth with a high margin, and for three years they got it. Then, in the summer of 2023, the margin fell:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ADYEN.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-06-01", end_date="2025-12-31", benchmark_ticker="^AEX", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["ADYEN.AS", "Benchmark"]]
close = close.loc["2018-06-13":]

# both = 100 on 13 June 2018, Adyen's first day of trading
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="mci-then-now" src="/assets/data/article-charts.json" label="Share price of Adyen against the AEX, 13 June 2018 = 100, to 31 December 2025" code=code_then_now mcp="What were the daily closing prices of Adyen (ADYEN.AS) and the AEX index (^AEX) from Yahoo Finance from 13 June 2018 to 31 December 2025, each rebased to 100 on 13 June 2018?" %}

**On 17 August 2023, the day of its half-year results, Adyen's shares fell by 39%.** Revenue had grown by about a fifth, which for most companies would be good news. However, Adyen had hired far more staff and its profit before interest, tax and depreciation had fallen by a tenth, so its margin had dropped to 43%.[^h23] Next to that, customers in North America were cutting costs and sent part of their payments to cheaper processors.[^cnbc] By the end of the day the shares were about two thirds below their record of August 2021. On 31 December 2025 they closed at €1,375, about three times their first close, against an AEX that had risen by about two thirds.

The two listings show the same thing from opposite sides. A payments company that grows its revenue faster than its costs turns a growing part of each extra payment into profit, and its shares can rise far more than its revenue, as Mastercard's did. When costs grow faster for a while, as Adyen's did, the margin shows it first and the shares fall hardest on the day it does. For a company like this I would look at costs next to revenue growth, and at the margin before anything else in the results.

[^pro]: [MasterCard Incorporated, final prospectus of its initial public offering, 24 May 2006 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1141391/000119312506119247/d424b4.htm){:target="_blank"}
[^k06]: [MasterCard Incorporated, annual report on Form 10-K for 2006 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1141391/000119312507042384/d10k.htm){:target="_blank"}
[^k08]: [MasterCard Incorporated, annual report on Form 10-K for 2008 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1141391/000119312509033062/d10k.htm){:target="_blank"}
[^ady]: [Adyen, "Adyen IPO priced at EUR 240 per share", 12 June 2018](https://www.adyen.com/press-and-media/adyen-ipo-priced-at-240-per-share){:target="_blank"}
[^h23]: [Adyen, "Adyen publishes H1 2023 financial results", 17 August 2023](https://www.adyen.com/press-and-media/adyen-publishes-h1-2023-financial-results){:target="_blank"}
[^cnbc]: [CNBC, "Europe's Stripe rival Adyen saw $20 billion wiped off its value in a single day. Here's what's going on", 21 August 2023](https://www.cnbc.com/2023/08/21/adyen-europes-fintech-darling-faces-big-challenges.html){:target="_blank"}

### Data and method

**Source:** yearly income statements of Mastercard (MA) for 2002 to 2025, from FinancialModelingPrep; daily closing prices of Mastercard and the S&P 500 (^GSPC) from 25 May 2006 to 31 December 2025, and of Adyen (ADYEN.AS) and the AEX (^AEX) from 13 June 2018 to 31 December 2025, from Yahoo Finance. The terms of the listing, the ownership after it, the litigation settlements and the gift to the MasterCard Foundation are from the prospectus and annual reports in the sources; Adyen's offering price and half-year figures are from its press releases.

**How the series is built:** revenue is Mastercard's net revenue, after the rebates and incentives it pays to banks and merchants. The accounts start in 2002, the year MasterCard International merged with Europay International. Mastercard's prices are adjusted for its ten-for-one split of 21 January 2014, so the offering price of $39 is $3.90 in the data and the first close of $46.00 is $4.60. Prices leave out dividends.

**What I did to it:** the share prices are rebased to 100 on each company's first day of trading; the long tab of the first chart uses month-end closes. The margin without one-off charges adds back, in millions of US dollars, the legal settlements of $763 in 2003, $22 in 2004, $75 in 2005, $25 in 2006, $3 in 2007, $2,483 in 2008, $7 in 2009, $5 in 2010, $770 in 2011, $20 in 2012, $95 in 2013, none in 2014, $61 in 2015 and $117 in 2016, and the charitable contributions to the MasterCard Foundation of $415 in 2006. Costs without these charges were $2.66 billion in 2006 and $4.90 billion in 2016, 1.84 times as much, against revenue of $3.33 billion and $10.78 billion, 3.24 times as much. Revenue was $5.10 billion in 2009 (up 2.2%), $15.30 billion in 2020 (down 9.4%) and $32.79 billion in 2025. The reported operating margin was 6.9% in 2006, -10.7% in 2008, 53.5% in 2016 and 57.6% in 2025; without the charges 20.1% in 2006, 39.0% in 2008 and 54.5% in 2016. With 25 May 2006 = 100, Mastercard stood at 214 at the end of 2006, 696 at its peak of 2 June 2008, 259 at its low of 20 January 2009, 311 at the end of 2008 (S&P 500: 71), 2,245 at the end of 2016 (S&P 500: 176) and 12,410 at the end of 2025 (S&P 500: 538). Adyen closed at €455 on its first day, 89.6% above the offering price, reached its record of €2,766 on 24 August 2021, fell 39.0% on 17 August 2023 to €898 and stood at 302 on 31 December 2025, against 169 for the AEX (13 June 2018 = 100).

**Limits:** the starting year matters. Measured from 2007, when the margin without charges was 27.3%, the rise to 2016 is smaller, but the margin still doubled. The litigation provisions Mastercard booked after 2016 are left in the reported margin. That the gap between revenue and cost growth explains most of the share price gain is my reading; earnings per share also rose because Mastercard bought back about a fifth of its shares between 2006 and 2016.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Jean-Charles Rochet and Jean Tirole (2003), [*Platform Competition in Two-Sided Markets*](https://doi.org/10.1162/154247603322493212){:target="_blank"}, Journal of the European Economic Association 1(4), on why card networks set the fees they do; [Visa's 2008 IPO](/articles/visa-ipo-2008), the listing of the larger network two years later; and [American Express and Costco](/articles/american-express-costco-2015), a card company that does carry its customers' loans.

{% include ft-charts-script.html %}
