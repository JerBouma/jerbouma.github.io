---
title: "Wells Fargo's Fake Accounts: A Bank Not Allowed to Grow"
seo_title: "Wells Fargo Fake Accounts Scandal and the Fed's Asset Cap"
date: 2030-12-03 15:00:00 +0100
last_modified_at: 2031-10-28
permalink: /articles/wells-fargo-fake-accounts
excerpt: "The fines for Wells Fargo's fake accounts were small next to its profit. The Federal Reserve's cap on its size was not: it kept the bank at about $1.95 trillion for seven years while JPMorgan grew by three quarters."
description: "How Wells Fargo's fake accounts scandal of 2016 and the Fed's asset cap of 2018 to 2025 hit its size, profit and share price against JPMorgan and the S&P 500."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For years Wells Fargo was the bank other banks wanted to be: steady, profitable and good at selling its customers one more product. Then it turned out how some of those products had been sold."
cover:
  image: /assets/images/articles/wells-fargo-fake-accounts/cover.jpg
  alt: "A curved white stone bank building with columns on a San Francisco street corner, with tall office towers behind it."
  credit: "Wells Fargo branch at Market and Grant Streets, built as the Union Trust Bank in 1910, San Francisco, Carol M. Highsmith, public domain (Library of Congress, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Wells_Fargo_branch_at_Market_and_Grant_Streets,_built_as_the_Union_Trust_Bank_in_1910_in_San_Francisco,_California_LCCN2011634690.tif"
  position: "50% 60%"
  creator: "Carol M. Highsmith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 8 September 2016 three regulators fined Wells Fargo $185 million. Its branch staff had opened about 1.5 million deposit accounts and applied for about 565,000 credit cards in the names of customers who had never asked for them, often moving the customers' own money into the new accounts to make them look real.[^cfpb] The bank had already fired about 5,300 employees over it. Wells Fargo had built its name on selling each customer as many products as it could, and part of those sales had simply been made up.

What does a scandal like that cost a bank? The fines were small next to its profit, and so were the refunds. The real price came a year and a half later, when the Federal Reserve forbade Wells Fargo to grow any larger until it had fixed the way it was run. That took more than seven years, and in that time its largest rival, JPMorgan, grew by three quarters while Wells Fargo stood still. For anyone who reads a bank's accounts, the story shows how the largest cost of misconduct can be growth that never happens. No single year's profit or loss shows that. The figures are Wells Fargo's yearly accounts from 2010 to 2025, the quarterly balance sheets of Wells Fargo and JPMorgan from 2015 to 2025, and their share prices from 2016.

## The Fines Were Small Next to the Profit

Wells Fargo had long measured its branches by cross-selling: how many products each household had with the bank. Branch staff got daily sales goals, and the goals kept rising. An investigation by the bank's own independent directors later found that this created "extreme" pressure in some branches. It also found that the board only learned how many people had been fired for it from the settlements in September 2016.[^board] A wider review in August 2017 raised the count of accounts that may have been opened without permission to about 3.5 million.[^review]

Set against what the bank earned, the fines were hardly visible:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["WFC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# net income applicable to common stock in billions of dollars, 2010 to 2025
net_income = income["Net Income"].loc["2010":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="wfc-income" src="/assets/data/article-charts.json" label="Net income of Wells Fargo, 2010 to 2025" code=code_income mcp="What was the yearly net income of Wells Fargo (WFC) from 2010 to 2025, from FinancialModelingPrep?" %}

**In 2016 Wells Fargo earned about $20 billion for its shareholders, more than a hundred times the fines.** Its profit held up in the first years after the scandal broke. The sharpest fall came in 2020, when the pandemic made every bank set money aside for loans that might not be repaid, and there was a smaller drop in 2022. The year before had been lifted by large gains on venture capital investments and by money released from the reserve for bad loans. In 2022 both went the other way, and the bank also booked about $7 billion of operating losses, largely for lawsuits, regulators and paying back customers.[^q4] The scandal did cost the bank, first in its share price and later in its size.

## The Shares Fell Behind Its Rivals

The share price hardly moved on the day of the fines and only started to fall as the story grew. On 20 September 2016 the chief executive, John Stumpf, was questioned for hours by the Senate Banking Committee, and on 12 October he retired, with immediate effect. Tim Sloan, who had run the bank's corporate lending, took over:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["WFC", "JPM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-04", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["WFC", "JPM", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# all three = 100 at the close of 7 September 2016, the last before the fines
rebased = close / close.loc["2016-09-07"] * 100
to_2020 = rebased.loc[:"2020-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="wfc-price" src="/assets/data/article-charts.json" label="Share prices of Wells Fargo and JPMorgan against the S&P 500 with 7 September 2016 set to 100, 2016 to 2020 and 2016 to 2025" code=code_price mcp="What were the closing prices of Wells Fargo (WFC), JPMorgan (JPM) and the S&P 500 (^GSPC) on 7 September 2016, 12 October 2016, 2 February 2018, 5 February 2018, 31 December 2019 and 31 December 2025, from Yahoo Finance?" %}

**By the day Stumpf left, Wells Fargo's shares had lost almost a tenth, while JPMorgan's had not moved.** They recovered in 2017 with the rest of the banks, but on the first trading day after the Federal Reserve's decision of February 2018 they fell by about 9%. That was more than twice as much as the S&P 500, on a day when the whole market sold off. By the end of 2019 JPMorgan's shares had doubled from September 2016 and Wells Fargo's were less than a tenth higher.

That gap never closed. Wells Fargo's shares did not get back above their high of January 2018 until November 2024. At the end of 2025 they were close to their record and almost twice their level of September 2016. JPMorgan's were at almost five times their level of that month, and the S&P 500 at three times.

## The Fed Froze Its Size

On 2 February 2018, Janet Yellen's last day as chair of the Federal Reserve, the central bank ruled that Wells Fargo could not grow "any larger than its total asset size as of the end of 2017" until it had improved how its board and managers oversaw risk.[^fed18] That was about $1.95 trillion. It was the first time the Fed had capped the size of a whole bank. Wells Fargo could still take deposits and lend, but every new loan had to fit inside a balance sheet that could not get any bigger:

{% capture code_assets %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["WFC", "JPM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement()

# total assets at the end of each quarter in trillions of dollars, 2015 to 2025
assets = balance.xs("Total Assets", level=1).T.astype(float) / 1e12
assets.index = assets.index.astype(str)
assets = assets.loc["2015Q1":"2025Q4"]
```
{% endcapture %}
{% include ft-chart.html id="wfc-assets" src="/assets/data/article-charts.json" label="Total assets of Wells Fargo and JPMorgan at the end of each quarter, 2015 to 2025" code=code_assets mcp="What were the quarterly total assets of Wells Fargo (WFC) and JPMorgan (JPM) from 2015 to 2025, from FinancialModelingPrep?" %}

**From the end of 2017 to the end of 2024 Wells Fargo's balance sheet stayed at about $1.9 trillion, while JPMorgan's grew by about three fifths.** A bank earns on its assets, so a cap on its size is a cap on how much it can earn. Wells Fargo kept its profit up by cutting costs and steering away from business that took up a lot of room on the balance sheet, but it could not take the deposits and loans that came to the other large banks, especially in 2020, when companies drew on their credit lines and savers parked their money in banks.

Getting out of it took years. Sloan left in March 2019 after criticism from Congress, and Charles Scharf, who had run Bank of New York Mellon, took over that October. In February 2020 Wells Fargo agreed to pay $3 billion to settle the criminal and civil investigations of the Justice Department and the Securities and Exchange Commission into its sales practices.[^doj] The Fed lifted the cap on 3 June 2025, after it had assessed the bank's new controls and the outside reviews of them.[^fed25]

The balance sheet grew at once. At the end of 2025 Wells Fargo had about $2.15 trillion of assets, the first year-end well above the cap, and it earned about $20.5 billion for its shareholders that year, much the same as in 2016. JPMorgan had about $4.4 trillion of assets by then.

## Then and Now: TD Bank and Its American Cap

On 10 October 2024 TD Bank, Canada's second-largest bank, pleaded guilty in the United States to failing to stop money laundering through its American branches. It agreed to about $3 billion in penalties, and its American banks were capped at roughly their size at the end of September 2024, about $434 billion.[^td] Unlike Wells Fargo's, the cap left out TD's Canadian business, which was most of the bank.

TD's shares in Toronto against the Canadian market, from the day before the plea:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["TD.TO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2024-01-02", end_date="2025-12-31", benchmark_ticker="^GSPTSE", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["TD.TO", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at the close of 9 October 2024, the last before the guilty plea
rebased = close.loc["2024-10-09":"2025-12-31"] / close.loc["2024-10-09"] * 100
```
{% endcapture %}
{% include ft-chart.html id="wfc-then-now" src="/assets/data/article-charts.json" label="Share price of TD Bank against the S&P/TSX Composite with 9 October 2024 set to 100, to 31 December 2025" code=code_then_now mcp="What were the closing prices of TD Bank (TD.TO) and the S&P/TSX Composite (^GSPTSE) on 9 October 2024, 11 October 2024, 6 December 2024 and 31 December 2025, from Yahoo Finance?" %}

**TD's shares lost a tenth on the day of the plea and the day after and were still lower at the end of 2024, but by the end of 2025 they were about half above their level before it, ahead of the Canadian market.** The cap stopped the growth of one part of the bank, and TD turned that into a plan: it shrank some of its American loans, sold its stake in the broker Charles Schwab and put more weight on Canada. A cap on a whole bank, as at Wells Fargo, leaves no such way out.

For a bank in trouble with its regulators, the figures I would watch are its total assets against its rivals', what share of the bank the restriction covers, and how long the regulator takes to lift it. Set against those, the fines are usually a small part of the cost.

[^cfpb]: [Consumer Financial Protection Bureau, "Consumer Financial Protection Bureau Fines Wells Fargo $100 Million for Widespread Illegal Practice of Secretly Opening Unauthorized Accounts", 8 September 2016](https://www.consumerfinance.gov/about-us/newsroom/consumer-financial-protection-bureau-fines-wells-fargo-100-million-widespread-illegal-practice-secretly-opening-unauthorized-accounts/){:target="_blank"}
[^board]: [Independent Directors of the Board of Wells Fargo & Company, "Sales Practices Investigation Report", 10 April 2017](https://assets.documentcloud.org/documents/3549312/Board-Report.pdf){:target="_blank"}
[^review]: [Wells Fargo, "Wells Fargo Reports Completion of Expanded Third-Party Review of Retail Banking Accounts", exhibit to Form 8-K, 31 August 2017](https://www.sec.gov/Archives/edgar/data/0000072971/000007297117000428/wfcexhibit99108312017.htm){:target="_blank"}
[^q4]: [Wells Fargo, fourth quarter 2022 results, 13 January 2023](https://www.rns-pdf.londonstockexchange.com/rns/7242M_1-2023-1-13.pdf){:target="_blank"}
[^fed18]: [Federal Reserve Board, "Responding to widespread consumer abuses and compliance breakdowns by Wells Fargo, Federal Reserve restricts Wells' growth until firm improves governance and controls", 2 February 2018](https://www.federalreserve.gov/newsevents/pressreleases/enforcement20180202a.htm){:target="_blank"}
[^doj]: [US Department of Justice, "Wells Fargo Agrees to Pay $3 Billion to Resolve Criminal and Civil Investigations into Sales Practices Involving the Opening of Millions of Accounts without Customer Authorization", 21 February 2020](https://www.justice.gov/archives/opa/pr/wells-fargo-agrees-pay-3-billion-resolve-criminal-and-civil-investigations-sales-practices){:target="_blank"}
[^fed25]: [Federal Reserve Board, "Federal Reserve announces Wells Fargo is no longer subject to the asset growth restriction from the Board's 2018 enforcement action against the bank", 3 June 2025](https://www.federalreserve.gov/newsevents/pressreleases/enforcement20250603a.htm){:target="_blank"}
[^td]: [Bloomberg Law, "TD to Pay $3.1 Billion in Money Laundering Case, Face Asset Cap", 10 October 2024](https://news.bloomberglaw.com/banking-law/td-will-plead-guilty-to-money-laundering-charges-in-nj-court){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Wells Fargo (ticker WFC) for 2010 to 2025 and the quarterly balance sheets of Wells Fargo and JPMorgan Chase (JPM) for 2015 to 2025 are from FinancialModelingPrep. Daily closing prices of Wells Fargo and JPMorgan from 4 January 2016 and of the S&P 500 (^GSPC), and of TD Bank's Toronto listing (TD.TO) and the S&P/TSX Composite (^GSPTSE) from 2 January 2024, all to 31 December 2025, are from Yahoo Finance. The fines, the account counts, the asset cap and the settlements follow the regulators' releases and the sources above.

**How the series is built:** both banks' fiscal years are calendar years. Net income is net income applicable to common stock, after the dividends on preferred shares, so it is a little lower than the headline net income in Wells Fargo's results. Total assets are as reported on the last day of each quarter; the Fed measured the cap on a quarterly average.

**What I did to it:** prices are set to 100 at the last close before each event: 7 September 2016 for Wells Fargo and JPMorgan and 9 October 2024 for TD. The longer price chart shows the last close of each week; the numbers in the text come from daily closes. Against 7 September 2016, Wells Fargo closed at 91.1 and JPMorgan at 101.4 on 12 October 2016; on 5 February 2018 Wells Fargo fell 9.2%, JPMorgan 4.8% and the S&P 500 4.1%. At the end of 2019 Wells Fargo stood at 108, JPMorgan at 208 and the S&P 500 at 148; at the end of 2025 they stood at 187, 480 and 313, when Wells Fargo closed at $93.20 against a record close of $95.30 on 24 December 2025. Wells Fargo first closed above its January 2018 high on 6 November 2024. Net income applicable to common stock was $20.37 billion in 2016, $1.79 billion in 2020 and $20.53 billion in 2025. Wells Fargo's total assets were $1.952 trillion at the end of 2017, $1.930 trillion at the end of 2024 and $2.149 trillion at the end of 2025; JPMorgan's were $2.534 trillion, $4.003 trillion and $4.425 trillion. TD closed at C$87.11 on 9 October 2024, 10% lower two days later, at 84 on 6 December 2024 and at 149 (C$129.36) on 31 December 2025, against 131 for the S&P/TSX.

**Limits:** the accounts show what Wells Fargo earned, not what it might have earned without the cap, so the cost of the cap can't be read from them. Net income of 2016 to 2020 also carries the fines, refunds and legal costs of the scandal and 2020 the pandemic. The share prices leave out dividends, and Wells Fargo cut its dividend in 2020. TD's shares also moved with its Canadian business, the sale of its Schwab stake and Canadian interest rates, which can't be separated from the cap in the share price.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** the [Sales Practices Investigation Report](https://assets.documentcloud.org/documents/3549312/Board-Report.pdf){:target="_blank"} of Wells Fargo's independent directors (2017), on how the sales goals and the bank's structure let the problem grow; and the Federal Reserve's [consent order of 2 February 2018](https://www.federalreserve.gov/newsevents/pressreleases/enforcement20180202a.htm){:target="_blank"}, which sets out the conditions for lifting the cap.

{% include ft-charts-script.html %}
