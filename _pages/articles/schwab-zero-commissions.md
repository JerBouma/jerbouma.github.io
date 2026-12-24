---
title: "Charles Schwab's Zero Commissions: The Rate Cuts Cost More"
seo_title: "Charles Schwab and Zero Commissions, 2019 to 2025"
date: 2034-07-18 15:00:00 +0200
last_modified_at: 2034-07-18
permalink: /articles/schwab-zero-commissions
excerpt: "In October 2019 Charles Schwab stopped charging for online trades, which earned it less than a tenth of its revenue. A year later its interest revenue was almost $300 million a quarter lower, while all its other revenue was slightly up."
description: "How Charles Schwab's move to zero commissions in October 2019 and the TD Ameritrade deal changed its revenue, net interest income, profit and share price to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Charles Schwab built its name on cheap share trading in the 1970s. In the autumn of 2019 it stopped charging for it altogether, and within eight weeks it had agreed to buy one of its largest rivals."
cover:
  image: /assets/images/articles/schwab-zero-commissions/cover.jpg
  alt: "The brass works and paper tape of an old Western Union stock ticker under a glass dome in a museum case."
  credit: "Stock ticker, Western Union, Oakland Museum of California, photo by Daderot, CC0 (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Stock_ticker,_Western_Union_-_Oakland_Museum_of_California_-_DSC05198.JPG"
  position: "50% 55%"
  creator: "Daderot"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 1 October 2019 Charles Schwab said that from the following Monday its clients would pay nothing to buy or sell US shares, exchange-traded funds and options online, down from $4.95 a trade. Its rivals were hit far harder than Schwab itself. TD Ameritrade lost about a quarter of its market value that day, its worst day since 1999, and E\*TRADE a sixth, while Schwab fell by almost a tenth.[^bbg] Both cut their own commissions to zero within days. Eight weeks later, on 25 November, Schwab agreed to buy TD Ameritrade in an all-stock deal worth about $26 billion.[^td]

Why would a broker give away the fee for a trade? Because by 2019 trades earned Schwab very little. Commissions brought in less than a tenth of its net revenues, while about three fifths came from interest on the cash that clients left in their accounts. In the year that followed, the free trades cost Schwab far less than the cuts in interest rates did. This goes beyond one company. For a broker that lives off its clients' cash, the interest rate matters more than the price of a trade. The figures are Schwab's yearly and quarterly accounts from 2014 to 2025 and its share price against E\*TRADE and the S&P 500 from the end of September 2019 to the end of 2025.

## Trades Brought In Less Than a Tenth

Schwab started as one of the first discount brokers after fixed commissions on the New York Stock Exchange ended on 1 May 1975, and for decades it competed on price. By the 2010s its money came mostly from somewhere else. Cash that clients do not invest is swept into Schwab's own bank, which lends it out or puts it in bonds and keeps the difference between what it earns and the little it pays the client. That difference is net interest revenue:

{% capture code_mix %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SCHW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# net revenues are revenue minus interest expense (gross profit in the statement), in billions of US dollars
net_revenue = income.loc["Gross Profit", "2014":"2025"] / 1e9
net_interest = income.loc["Net Interest Income", "2014":"2025"] / 1e9
fees_trading_other = net_revenue - net_interest

# share of net interest revenue in net revenues
share = net_interest / net_revenue

# trading revenue in 2018 and 2019: commissions plus principal transactions
segments = toolkit.get_revenue_product_segmentation()
trading = segments.loc[["Commissions", "Principal Transactions"], ["2018", "2019"]].sum() / 1e9
```
{% endcapture %}
{% include ft-chart.html id="szc-mix" src="/assets/data/article-charts.json" label="Net revenues of Charles Schwab, net interest revenue against fees, trading and other revenue, 2014 to 2025" code=code_mix mcp="What were the yearly gross profit and net interest income of Charles Schwab (SCHW) from 2014 to 2025, from FinancialModelingPrep?" %}

**In 2019 interest made up three fifths of Schwab's net revenues, against under two fifths in 2014.** As the Federal Reserve raised rates from the end of 2015, Schwab earned more on every dollar of client cash, and it pulled more of that cash onto its own balance sheet. Next to that, fees on funds and advice grew, but slowly.

Trading was the smallest part. In 2018, the last full year with commissions, trading revenue was about $760 million out of $10.1 billion of net revenues. Robinhood had offered free trades in its app since 2015, and price cuts had become a race among the large brokers. Seen from Schwab's accounts, giving up commissions meant giving up a small slice of revenue to win more accounts, and with them more cash on which to earn interest.

## The Price War Ended in a Takeover

The price cut was Schwab's, yet on the day investors sold its rivals far harder:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# autumn 2019: Schwab, E*TRADE and the S&P 500
autumn = Toolkit(["SCHW", "ETFC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-09-03", end_date="2019-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

close = autumn.get_historical_data()["Close"][["SCHW", "ETFC", "Benchmark"]]

# all = 100 on 30 September 2019, the last trading day before the zero commissions
rebased = close / close.loc["2019-09-30"] * 100

# 2019 to 2025: Schwab and the S&P 500, month-end closes
long = Toolkit(["SCHW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-09-03", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

long_close = long.get_historical_data()["Close"][["SCHW", "Benchmark"]]
long_close = long_close.loc["2019-09-30":]
month_end = long_close.groupby(long_close.index.asfreq("M")).last() / long_close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="szc-price" src="/assets/data/article-charts.json" label="Share price of Charles Schwab against E*TRADE and the S&P 500, 30 September 2019 = 100, autumn 2019 and to 2025" code=code_price mcp="What were the daily closing prices of Charles Schwab (SCHW) and the S&P 500 (^GSPC) from Yahoo Finance from 30 September 2019 to 31 December 2025, rebased to 100 on 30 September 2019?" %}

**Within seven weeks both Schwab and E\*TRADE had made up their loss, and Schwab's lead after that came from the takeover.** On 21 November, a few days before the deal was announced, Schwab's shares jumped 7% in a single day while E\*TRADE's fell by almost a tenth, so the gap in the chart is about the deal more than a verdict on free trades. The price cut that hurt all three ended with Schwab buying the rival whose shares had fallen most. TD Ameritrade's owners received 1.0837 Schwab shares for each of theirs. E\*TRADE agreed to sell itself to Morgan Stanley in February 2020, as part of [Morgan Stanley's turn to wealth management](/articles/morgan-stanley-wealth-management).

The deal was completed on 6 October 2020, and Schwab came out of it with about 28 million brokerage accounts and around $6 trillion of client assets.[^close] Its net revenues almost doubled from 2019 to 2022. That growth was paid for with shares, though: the number of Schwab shares rose by more than two fifths from 2019 to 2021, and its earnings per share rose by only about 6% over the same two years.

## Rate Cuts Cost Far More Than Free Trades

The Federal Reserve had cut its policy rate three times in the second half of 2019, and in March 2020, as the pandemic spread, it cut to near zero. For a firm earning most of its money on clients' cash, that was a bigger blow than any price war. Schwab's own quarters, up to the last one before TD Ameritrade joined, show which of the two cost more:

{% capture code_quarters %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SCHW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2020-09-30", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# per quarter, in billions of US dollars, before TD Ameritrade joined on 6 October 2020
net_revenue = income.loc["Gross Profit", "2018Q1":"2020Q3"] / 1e9
net_interest = income.loc["Net Interest Income", "2018Q1":"2020Q3"] / 1e9
fees_trading_other = net_revenue - net_interest
```
{% endcapture %}
{% include ft-chart.html id="szc-quarters" src="/assets/data/article-charts.json" label="Quarterly net revenues of Charles Schwab, net interest revenue against fees, trading and other revenue, 2018 to the third quarter of 2020" code=code_quarters mcp="What were the quarterly gross profit and net interest income of Charles Schwab (SCHW) from the first quarter of 2018 to the third quarter of 2020, from FinancialModelingPrep?" %}

**A year after the price cut, Schwab's fees, trading and other revenue were slightly higher than before it, while its net interest revenue was almost $300 million a quarter lower.** The free trades show up as a dip of about $70 million in the last quarter of 2019, which was made up by the third quarter of 2020, after millions of people stuck at home started trading. The interest Schwab earned kept falling with the rates. In the third quarter of 2020 its profit was a third lower than a year before.

My reading is that the bigger risk in Schwab's business was its tie to interest rates, which it does not control, and the price cut changed little about that. The data shows the timing of the two hits, not the cause of every dollar: the quarters of 2020 also include the brokerage accounts Schwab took over from USAA in May.

## Clients' Cash Was Also the Weak Spot

When rates rose again in 2022, the same link worked the other way, at first in Schwab's favour and then against it. Clients noticed that money market funds and Treasury bills paid far more than the cash in their accounts, and moved their money. Schwab had put much of that cash into bonds that had lost value as rates rose, so rather than sell them it borrowed from the Federal Home Loan Banks and sold certificates of deposit through other brokers, at far higher rates.[^k23] What it paid in interest jumped:

{% capture code_interest %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SCHW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# in billions of US dollars
interest = income.loc[["Interest Income", "Interest Expense"], "2014":"2025"] / 1e9
net_income = income.loc["Net Income", "2014":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="szc-interest" src="/assets/data/article-charts.json" label="Interest income, interest expense and net income of Charles Schwab, 2014 to 2025" code=code_interest mcp="What were the yearly interest income, interest expense and net income of Charles Schwab (SCHW) from 2014 to 2025, from FinancialModelingPrep?" %}

**Schwab's interest expense rose more than fourfold in 2023, to almost $7 billion, and its profit fell by about 30%.** In March of that year Silicon Valley Bank failed after its depositors fled, and investors looked for the next bank with large losses on its bonds. Schwab's shares lost about a third in three trading days. The fall showed how much of the business rested on cash it could not hold on to when rates paid more elsewhere.

Schwab began to pay back the extra borrowing in the second half of 2023. In 2025 Schwab's interest expense was a little over half what it had been in 2023, its net revenues reached $23.9 billion and its net income $8.4 billion, the most in these twelve years. Net interest revenue was still about half of net revenues. At the end of December 2025 the shares closed at $99.91, about 2.4 times their level before the price cut, slightly more than the S&P 500 had gained over the same six years.

## Then and Now: Interest Carried Robinhood Through the Slump

Robinhood, the app that had made free trades normal, went through the same change in a more extreme form. It earned most of its revenue from payment for order flow, the money market makers pay a broker to handle its clients' orders. It listed on Nasdaq on 29 July 2021, near the peak of the trading boom that followed the [GameStop short squeeze](/articles/gamestop-short-squeeze-2021). When trading fell away in 2022 and rates rose, interest on clients' cash and on margin loans took over:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HOOD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2024-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# total net revenues and net interest revenues, in billions of US dollars
revenue = income.loc["Revenue", "2019":"2024"] / 1e9
net_interest = income.loc["Net Interest Income", "2019":"2024"] / 1e9
transactions_and_other = revenue - net_interest
net_income = income.loc["Net Income", "2019":"2024"] / 1e9

# transaction-based revenues, mostly payment for order flow
segments = toolkit.get_revenue_product_segmentation()
```
{% endcapture %}
{% include ft-chart.html id="szc-then-now" src="/assets/data/article-charts.json" label="Revenue and net income of Robinhood, net interest revenue against transactions and other revenue, 2019 to 2024" code=code_then_now mcp="What were the yearly revenue, net interest income and net income of Robinhood (HOOD) from 2019 to 2024, from FinancialModelingPrep?" %}

**In 2023 interest made up about half of Robinhood's revenue, against a seventh in 2021.** It brought in more than the trades did that year, about $0.9 billion against less than $0.8 billion, as Robinhood's own annual report shows.[^hood] With that income its losses shrank. In 2024 trading picked up again and brought in more than interest once more, and Robinhood made a profit of $1.4 billion after three years of losses, with interest still more than a third of its revenue.

Schwab gave up commissions that hardly mattered to it, and Robinhood never charged them, yet both came to lean on their clients' cash, Schwab by design and Robinhood when trading fell away. For any broker that offers free trades, I would watch two things: the share of its revenue that comes from interest, and the gap between what it earns on clients' cash and what those clients could get elsewhere, which decides how long the cash stays.

[^bbg]: [John Gittelsohn and Annie Massa, "Schwab Triggers Online-Broker Bloodbath as Price War Deepens", Bloomberg, 1 October 2019 (via Yahoo Finance)](https://ca.finance.yahoo.com/news/charles-schwab-drop-online-stock-142058666.html){:target="_blank"}
[^td]: [Charles Schwab and TD Ameritrade, "The Charles Schwab Corporation to Acquire TD Ameritrade", press release, 25 November 2019 (SEC filing)](https://www.sec.gov/Archives/edgar/data/316709/000095010319015823/dp116190_ex9901.htm){:target="_blank"}
[^close]: [Charles Schwab, "Schwab Completes Acquisition of TD Ameritrade", press release, 6 October 2020 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1173431/000110465920112394/tm2031896d1_ex99-1.htm){:target="_blank"}
[^k23]: [Charles Schwab, annual report on Form 10-K for 2023, on clients moving cash to higher-yielding investments and supplemental funding (SEC filing)](https://www.sec.gov/Archives/edgar/data/316709/000031670924000018/schw-20231231.htm){:target="_blank"}
[^hood]: [Robinhood Markets, annual report on Form 10-K for 2023, net revenues by type (SEC filing)](https://www.sec.gov/Archives/edgar/data/1783879/000178387924000054/hood-20231231.htm){:target="_blank"}

### Data and method

**Source:** yearly income statements of Charles Schwab (SCHW) for 2014 to 2025 and quarterly ones for the first quarter of 2018 to the third quarter of 2020, revenue by product for 2018 and 2019, and yearly income statements and revenue by product of Robinhood Markets (HOOD) for 2019 to 2024, from FinancialModelingPrep. Daily closing prices of Schwab, E\*TRADE (ETFC) and the S&P 500 (^GSPC) from 3 September to 31 December 2019 from FinancialModelingPrep, and of Schwab and the S&P 500 from 3 September 2019 to 31 December 2025 from Yahoo Finance. The terms and dates of the deals are from the filings in the sources.

**How the series is built:** Schwab's net revenues are its total revenue minus interest expense, which is the gross profit line in this data and matches the net revenues Schwab reports. Net interest revenue is interest income minus interest expense; everything else (fees on funds and advice, trading revenue, and from October 2020 the fees TD Bank paid on swept cash) is grouped as fees, trading and other. Trading revenue in 2018 and 2019 is commissions plus principal transactions. Robinhood's revenue is its total net revenues; the rest after net interest revenue is mostly transaction-based revenue (payment for order flow) and Gold subscriptions. Prices leave out dividends.

**What I did to it:** the share prices are rebased to 100 on 30 September 2019, the last trading day before the price cut; the long tab uses month-end closes. Schwab closed at $41.83 on 30 September 2019 and $37.76 on 1 October (a fall of 9.7%); E\*TRADE fell 16.4% that day and the S&P 500 1.2%. On 20 November 2019 Schwab stood at 107.0, E\*TRADE at 105.0 and the S&P 500 at 104.4; on 21 November Schwab closed 7.3% higher at $48.03 and E\*TRADE stood at 95.2; on 25 November Schwab stood at 117.9, E\*TRADE at 100.5 and the S&P 500 at 105.3. Schwab closed at $76.20 on 8 March 2023 and $51.91 on 13 March (a fall of 31.9%), and at $99.91 on 31 December 2025, 238.8 against 230.0 for the S&P 500. Net interest revenue was 37.5% of net revenues in 2014, 60.8% in 2019 and 49.1% in 2025. Trading revenue was $0.76 billion in 2018 (7.5% of net revenues of $10.13 billion) and $0.62 billion in 2019 (5.8%). From the third quarter of 2019 to the third quarter of 2020 net interest revenue fell from $1.631 billion to $1.343 billion, all other net revenues rose from $1.080 billion to $1.105 billion (after $1.011 billion in the fourth quarter of 2019), and net income fell from $0.913 billion to $0.615 billion. Net revenues were $10.72 billion in 2019 and $20.76 billion in 2022; diluted shares rose from 1.32 billion to 1.90 billion and diluted earnings per share from $2.67 to $2.83 from 2019 to 2021. Interest expense was $1.54 billion in 2022, $6.68 billion in 2023 and $3.75 billion in 2025; net income $6.64 billion in 2022, $4.65 billion in 2023 and $8.42 billion in 2025. Robinhood's net interest revenue was 14.2% of revenue in 2021 and 49.3% in 2023 ($0.92 billion here, $929 million in its annual report, against transaction-based revenues of $785 million); its net income was $1.41 billion in 2024.

**Limits:** the quarters of 2020 include the USAA brokerage accounts Schwab took over on 26 May 2020, and the jump in trading during the pandemic, so the change in other revenue is not the effect of the price cut alone. TD Ameritrade is left out of the price chart because the price data under its old ticker belongs to another company, and its fall on 1 October 2019 is from Bloomberg's report. Net interest revenue depends on the size of clients' cash as well as on rates, and Schwab's own growth after 2020 came largely from the TD Ameritrade deal. That the rate cuts rather than the free trades drove the fall in profit in 2020 is my reading of the timing; the data shows when each part moved, not every cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Drechsler, Savov and Schnabl (2017), [*The Deposits Channel of Monetary Policy*](https://doi.org/10.1093/qje/qjx019){:target="_blank"}, Quarterly Journal of Economics, on why banks earn more on their deposits when rates rise while the deposits flow out; [Morgan Stanley's Turn to Wealth](/articles/morgan-stanley-wealth-management), on the bank that bought E\*TRADE; and [the GameStop short squeeze](/articles/gamestop-short-squeeze-2021), on the trading boom that ran through Robinhood.

{% include ft-charts-script.html %}
