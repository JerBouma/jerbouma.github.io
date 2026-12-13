---
title: "Exxon Valdez: The Shares Fell 6% and Were Back in a Month"
seo_title: "Exxon Valdez 1989: What the Oil Spill Did to Exxon's Stock"
date: 2027-03-23 15:00:00 +0100
last_modified_at: 2027-03-23
permalink: /articles/exxon-valdez-1989
excerpt: "Exxon's shares were unchanged on the first trading day after the Exxon Valdez spill of 24 March 1989 and never more than 6.2% lower, while the spill cost $1.68 billion after tax, a third of the year's profit."
description: "The Exxon Valdez oil spill of 1989 in numbers: Exxon's shares fell at most 6.2% and were back in 20 trading days, while 1989 net income fell 33% to $3.51 billion."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "The Exxon Valdez spill cost Exxon a third of a year's profit and took almost two decades to settle in court. The share price put a smaller number on it, and it did so within a month."
key_points:
  - "Exxon's shares closed unchanged on 27 March 1989, the first trading day after the spill, and their lowest close, on 11 April, was 6.2% below the level of 23 March, about $3.5 billion of market value."
  - "Net income fell 33% in 1989 to $3.51 billion, and the Valdez provision of $1.68 billion after tax explains almost all of that fall: operating income was 3.9% lower."
  - "The legal bill ran until 25 June 2008, when the Supreme Court cut a punitive award of $5 billion to $507.5 million, and with dividends reinvested Exxon trailed the S&P 500 by 5.7% at the end of 1994."
cover:
  image: /assets/images/articles/exxon-valdez-1989/cover.jpg
  alt: "Aerial view of the grounded tanker Exxon Valdez with a second tanker moored alongside, surrounded by a grey sheen of oil and a line of floating boom on the water."
  credit: "Aerial view of the Exxon Valdez oil spill, Exxon Valdez Oil Spill Trustee Council, 1989, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Exxon_Valdez_Aerial.jpg"
  position: "50% 50%"
  creator: "Exxon Valdez Oil Spill Trustee Council"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Exxon's shares closed at the same price on 27 March 1989 as on 23 March. In between, just after midnight on Good Friday, 24 March, the tanker Exxon Valdez had run onto Bligh Reef in Prince William Sound, Alaska, and spilled about 11 million gallons of crude oil into the sound.

What did the spill cost Exxon's shareholders? Less than the accounts suggest. The shares were never more than 6.2% below their level of 23 March and were back there after 20 trading days. In the same year the spill took $1.68 billion after tax off the profit, which is a third of it, and the legal side ran until 2008. After an environmental disaster, investors have to put a price on a bill that nobody can add up yet, and Exxon shows how they did that in 1989. I follow the company through its daily share price against the S&P 500 from 1988 to 1994, its annual statements for 1985 to 1994, and the press reports, filings and court rulings of those years.

## The Shares Did Not Move on the First Day

The New York Stock Exchange was closed on Good Friday, so investors had the long weekend to read about the spill before they could trade. On Monday 27 March the shares closed at the price of the Thursday before, while the S&P 500 was 0.6% higher. The share price and the index in the months after, both set to 100 on 23 March:

{% capture code_spill %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["XOM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-01", end_date="1989-06-30", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

history = toolkit.get_historical_data()
prices = history["Close"]
prices.index = prices.index.astype(str)

# both set to 100 on the last close before the spill, 24 March 1989 was Good Friday
rebased = prices.loc["1989-03-01":] / prices.loc["1989-03-23"] * 100
lowest = rebased["XOM"].loc["1989-03-23":].agg(["min", "idxmin"])
first_close_back = rebased.loc["1989-03-28":][rebased.loc["1989-03-28":, "XOM"] >= 100].index[0]

# shares traded per day, in the shares that exist after the splits of 1997 and 2001
volume = history["Volume"]["XOM"]
volume.index = volume.index.astype(str)
busiest_day = volume.loc["1989-03-27":"1989-04-07"].max() / volume.loc["1989-01-03":"1989-03-23"].median()

# market value lost at the low: 1,281 million shares of 1989, four shares after the splits of 1997 and 2001
value_lost = (prices.loc["1989-03-23", "XOM"] - prices.loc["1989-04-11", "XOM"]) * 4 * 1_281_000_000
```
{% endcapture %}
{% include ft-chart.html id="xv-spill" src="/assets/data/article-charts.json" label="Share price of Exxon and the S&P 500, daily closing prices with 23 March 1989 set to 100, and shares of Exxon traded per day, 1 March to 30 June 1989" code=code_spill mcp="What were the daily closing prices and the daily volume of Exxon (XOM) and the S&P 500 (^GSPC) from 1 March to 30 June 1989, and how far below its close of 23 March 1989 did Exxon close at its lowest?" %}

**The lowest close came on 11 April 1989, 6.2% below 23 March, while the S&P 500 was 3.3% higher.** At about 1.28 billion shares and $44.52 a share, that fall took roughly $3.5 billion off a market value of $57 billion. Trading barely changed, and the busiest day of the first two weeks saw 1.7 times the volume of a median day between January and the spill. The shares slid slowly over 12 trading days, without a rush to sell.

The shares closed above their level of 23 March again on 21 April, after 20 trading days. Compared with the index it looks worse, because the S&P 500 kept rising and by 8 June the shares were 13.1% behind it.

The rest of the industry did well in these weeks. Patten and Nance (1998) found that the shares of 25 other oil companies did better than the market in the 15 trading days after the spill. My reading is that investors saw a cost for Exxon and a supply problem for the whole industry, which supports the oil price Exxon sells at. The prices show the timing, not the cause.

## The Spill Took a Third of the Profit of 1989

The cost came through in the accounts over the rest of the year. In July Exxon wrote off $850 million after tax in the second quarter, [according to UPI](https://www.upi.com/Archives/1989/07/25/Exxon-to-write-off-nearly-400-million-in-spill-costs/5038617342400/){:target="_blank"}, which left a quarterly profit of about $160 million. In early 1990 it added $300 million more, and the provision for the year came to $1.68 billion. The profit of the company before and after, with the line where the spill shows up:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["XOM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="1994-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Operating Income", "Total Other Income Expenses", "Income Before Tax", "Net Income"], "1985":"1994"] / 1e9

change_in_1989 = income["1989"] / income["1988"] - 1
net_income_without_provision = income.loc["Net Income", "1989"] + 1.68
```
{% endcapture %}
{% include ft-chart.html id="xv-profit" src="/assets/data/article-charts.json" label="Operating income, other income and expenses, and net income of Exxon per year in billions of US dollars, 1985 to 1994" code=code_profit mcp="What were the revenue, operating income, total other income and expenses, income before tax and net income of Exxon (XOM) in each year from 1985 to 1994?" %}

**Net income fell 33% in 1989, to $3.51 billion from $5.26 billion, and the Valdez provision of $1.68 billion after tax accounts for almost all of that fall.** Add it back and 1989 comes to $5.19 billion, close to 1988. Operating income, the result of the business before the items below it, was 3.9% lower. The spill sits in the line of other income and expenses, which went from a gain of $0.1 billion in 1988 to a cost of $3.0 billion.

Next to that, the company kept paying shareholders more. In the third quarter of 1989 Exxon raised the dividend by 5 cents to 60 cents a share, and in 1990 net income was back at $4.94 billion. The market had valued the shares on what the oil business earned year after year, and the accounts showed that this had not changed.

Compared with the low of 11 April, the provision was about half of the $3.5 billion the shares had lost. A provision is a best guess, though, and this one left out the claims in court, which were the hardest part to count.

## The Legal Bill Ran for Nineteen Years

The criminal and civil cases of the governments were settled first. On 8 October 1991 a federal judge in Anchorage [accepted Exxon's guilty plea and a settlement](https://www.upi.com/Archives/1991/10/08/Exxon-pleads-guilty-judge-accepts-1-billion-settlement/7997686894400/){:target="_blank"} of about $1 billion: $900 million in civil damages to the United States and Alaska over ten years, $100 million in restitution and a fine of $25 million. Exxon's lawyer told the court that the settlement, the clean-up and the payments to fishermen came to about $3.5 billion, which he said was roughly Exxon's earnings in 1989.

The claims of fishermen and others went to a jury. On 16 September 1994 it awarded $5 billion in punitive damages, almost a year's profit for Exxon, which had earned $5.28 billion in 1993. Exxon's total return against the S&P 500 total return index over the years from 1988 to 1994, both set to 100 on 23 March 1989:

{% capture code_years %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["XOM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1988-01-01", end_date="1994-12-31", benchmark_ticker="^SP500TR", enforce_source="FinancialModelingPrep")

history = toolkit.get_historical_data()

# Exxon with dividends reinvested (Adj Close) against the S&P 500 total return index
total = history["Adj Close"]
total.index = total.index.astype(str)
rebased = total / total.loc["1989-03-23"] * 100

# the return of Exxon divided by that of the index: below 100 means Exxon did worse since 23 March 1989
relative = rebased["XOM"] / rebased["Benchmark"] * 100

lowest = relative.loc["1989-03-23":].agg(["min", "idxmin"])
highest = relative.loc["1989-03-23":].agg(["max", "idxmax"])

# the day of the punitive damages verdict, 16 September 1994
verdict_day = history["Close"]["XOM"].pct_change().loc["1994-09-16"]

# the same ratio to the end of 2025, on Yahoo Finance prices
longer = Toolkit(["XOM"], start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker="^SP500TR", enforce_source="YahooFinance")
long_total = longer.get_historical_data()["Adj Close"][["XOM", "Benchmark"]].dropna()
long_total.index = long_total.index.astype(str)
long_rebased = long_total / long_total.loc["1989-03-23"] * 100
long_relative = long_rebased["XOM"] / long_rebased["Benchmark"] * 100
month_ends = long_relative.groupby(long_relative.index.str[:7]).last()
```
{% endcapture %}
{% include ft-chart.html id="xv-years" src="/assets/data/article-charts.json" label="Total return of Exxon and the S&P 500, daily with dividends reinvested and 23 March 1989 set to 100, 4 January 1988 to 30 December 1994, and the return of Exxon divided by that of the index, also at month ends to December 2025" code=code_years mcp="Using Yahoo Finance, what were the daily adjusted closing prices of Exxon (XOM) and the daily closes of the S&P 500 Total Return index (^SP500TR) from 4 January 1988 to 31 December 2025 when 23 March 1989 is set to 100, and how far was Exxon ahead of or behind the index at the end of 1994, 2008 and 2025?" %}

**The shares rose 1.2% on the day of the verdict, while the S&P 500 fell 0.8%.** According to the [Deseret News](https://www.deseret.com/1994/9/17/19131402/exxon-ordered-to-pay-5-billion-in-damages/){:target="_blank"}, they rose $1.50 within minutes of the award, after weeks in which the trial had pushed them down. Exxon took no charge for the verdict in 1994 and appealed. On 22 December 2006 the Ninth Circuit Court of Appeals cut the award to $2.5 billion, and on 25 June 2008 the [Supreme Court](https://www.law.cornell.edu/supct/html/07-219.ZO.html){:target="_blank"} capped it at the compensatory damages of $507.5 million.

From 1988 to 1994 the spill is hard to find in the second tab. With dividends reinvested, Exxon was furthest behind the index on 1 September 1989, at 18.4% below the ratio of 23 March, and furthest ahead on 24 September 1990, 10.2% above it, after Iraq's invasion of Kuwait on 2 August had driven up the oil price. At the end of 1994 Exxon had returned 79.7% since the day before the spill and the index 90.6%, which leaves Exxon 5.7% behind. The oil price moved Exxon's shares far more than the spill did in these years.

In the third tab the same ratio runs on. Exxon has been ExxonMobil since 1999, and at the end of 2008, when the index had a very bad year, it was 178.5% ahead of the S&P 500. That lead did not last. By December 2025, with dividends reinvested, Exxon had grown 37.7 times since 23 March 1989 and the index 50.4 times, which left Exxon 25.2% behind.

## Then and Now: Vale Lost a Quarter in a Day

On 25 January 2019 a tailings dam of the mining company Vale collapsed at its Córrego do Feijão mine near Brumadinho, in the Brazilian state of Minas Gerais. Vale's annual report counts 270 people dead or presumed dead. As with Exxon, the exchange was closed on the day, a public holiday in the city of São Paulo. Two days later, on Sunday 27 January, Vale's board suspended dividends and share buybacks. The shares against the Ibovespa, and the profit of the years around it:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["VALE3.SA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2020-12-31", benchmark_ticker="^BVSP", convert_currency=False, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on the last close in Sao Paulo before the dam failed
rebased = prices / prices.loc["2019-01-24"] * 100
first_close_back = rebased.loc["2019-01-28":][rebased.loc["2019-01-28":, "VALE3.SA"] >= 100].index[0]

# Vale reports in US dollars
income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Operating Income", "Net Income"], "2016":"2020"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="xv-then-now" src="/assets/data/article-charts.json" label="Share price of Vale and the Ibovespa, daily closing prices with 24 January 2019 set to 100, January 2019 to December 2020, and operating income and net income of Vale per year in billions of US dollars, 2016 to 2020" code=code_then_now mcp="What were the daily closing prices of Vale (VALE3.SA) in Brazilian reais and of the Ibovespa (^BVSP) from 2 January 2019 to 30 December 2020, how far did Vale fall between 24 and 28 January 2019, and what were its operating income and net income in US dollars in each year from 2016 to 2020?" %}

**Vale's shares closed 24.6% lower on 28 January 2019 than on 24 January, with the Ibovespa down 2.3%, and they were back at their level of 24 January on 17 January 2020, after 242 trading days.** Exxon had needed 20 trading days and never lost more than 6.2%.

The accounts show the difference in size. Vale booked $7.4 billion of costs for Brumadinho in 2019 and made a net loss of $1.68 billion, against a profit of $6.86 billion in 2018. Exxon's provision had been a third of a year's profit, and Vale's was more than a whole year. Vale also stopped paying shareholders, where Exxon raised its dividend. Vale resumed dividends in July 2020, and on 4 February 2021 it signed a settlement with the state of Minas Gerais worth R$37.7 billion.

From these two cases, I would read three things before the share price after an environmental disaster: the first provision against a normal year's profit, whether the dividend is kept, and how much of the bill is left to the courts. The first two were known within months in both cases. The third took nineteen years at Exxon, and on 16 September 1994 the shares rose on a verdict of $5 billion that the appeals courts cut to about a tenth by 2008. My reading is that investors expected that outcome, which the share price can suggest but not prove. However, none of the three tells you what the shares are worth.

### Data and method

**Source:** the daily closing prices of Exxon and the S&P 500 from 1985 to 1994, Exxon's prices with dividends and the S&P 500 Total Return index from 1988 to 1994, the prices of Vale and the Ibovespa for 2019 and 2020, and the annual income statements of Exxon for 1985 to 1994 and of Vale for 2016 to 2020, all from FinancialModelingPrep, and Exxon's adjusted prices and the S&P 500 Total Return index from 1988 to 2025 from Yahoo Finance. The Valdez provision of $1.68 billion and the dividends of 1989 come from the financial summary in [Exxon's annual report for 1993](https://investor.exxonmobil.com/sec-filings/all-sec-filings/content/0000950131-94-000308/EX-13.txt){:target="_blank"}, the provision of early 1990 from the [Oil & Gas Journal of 5 March 1990](https://www.ogj.com/general-interest/hse/article/17213920/exxon-bp-grapple-with-oil-spill-problems){:target="_blank"}, the dividend increase from [UPI of 23 October 1989](https://www.upi.com/Archives/1989/10/23/Exxon-earnings-drop-94-percent/2515625118400/){:target="_blank"}, and the lack of a charge in 1994 from [Exxon's annual report for 1994](https://investor.exxonmobil.com/sec-filings/all-sec-filings/content/0000950109-95-000647/EX-13.txt){:target="_blank"}. The spill volume is [NOAA's](https://response.restoration.noaa.gov/exxonvaldez){:target="_blank"}, and the court steps are taken from the Supreme Court's opinion and [a commentary on the Ninth Circuit's decision](https://supreme.findlaw.com/legal-commentary/the-federal-appeals-court-decision-setting-the-final-damages-amount-for-the-exxon-valdez-oil-spill.html){:target="_blank"}. Vale's figures come from its [annual report on Form 20-F for 2019](https://www.sec.gov/Archives/edgar/data/917851/000104746920002065/a2240808z20-f.htm){:target="_blank"}, its [report on the settlement of 4 February 2021](https://www.sec.gov/Archives/edgar/data/917851/000110465921011997/tm214989d3_6k.htm){:target="_blank"} and its [financial statements for 2020](https://www.sec.gov/Archives/edgar/data/917851/000110465921028428/tm212148d1_6k.htm){:target="_blank"}.

**How the series is built:** the share prices are adjusted for later share splits, and the price charts leave dividends out. Exxon's total return reinvests each dividend on the day the shares went ex-dividend, and the S&P 500 Total Return index does the same for the companies in the index. Its data starts on 4 January 1988. Both companies report per calendar year, and Vale reports in US dollars.

**What I did to it:** each pair of lines is set to 100 on the last close before the event, which is 23 March 1989 for Exxon and 24 January 2019 for Vale. The ratio to the index is the rebased line of the company divided by the rebased index, times 100. The market value of Exxon is the weighted number of shares of 1989 in the statements, divided by four for the splits of 1997 and 2001, times the close of 23 March 1989 in dollars of the time.

**Limits:** the prices of 1989 are rounded to whole cents after the split adjustment, about 0.1% of the price. Exxon's provision is after tax, and the statements show the spill only inside the wider line of other income and expenses, so the pre-tax cost can't be read from them. The reasons I give for the calm in 1989 are readings that these numbers can't test. Sources differ on the second-quarter charge of 1989, which UPI gave as $850 million in July and as $880 million in October.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Supreme Court of the United States, "[Exxon Shipping Co. v. Baker](https://www.law.cornell.edu/supct/html/07-219.ZO.html){:target="_blank"}" (554 U.S. 471, 25 June 2008), with the history of the case. Dennis Patten and Jeffrey Nance, "[Regulatory cost effects in a good news environment: The intra-industry reaction to the Alaskan oil spill](https://bearworks.missouristate.edu/articles-cob/1176){:target="_blank"}" (*Journal of Accounting and Public Policy*, 1998). Bruce Herbst, John Marshall and John Wingender, "[An analysis of the stock market's response to the Exxon Valdez disaster](https://ideas.repec.org/a/eee/glofin/v7y1996i1p101-114.html){:target="_blank"}" (*Global Finance Journal*, 1996).

{% include ft-charts-script.html %}
