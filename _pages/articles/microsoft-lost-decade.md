---
title: "Microsoft's Lost Decade: Earnings Tripled, the Shares Stalled"
seo_title: "Microsoft's Lost Decade: Why the Stock Went Nowhere"
date: 2027-05-18 15:00:00 +0200
last_modified_at: 2027-05-18
permalink: /articles/microsoft-lost-decade
excerpt: "Microsoft's earnings per share tripled between the fiscal years to June 2000 and June 2014, while the share price rose 4%. The price-to-earnings ratio fell from 47 to 16, and the shares only closed above their record of 27 December 1999 again on 21 October 2016."
description: "Microsoft's lost decade in numbers: earnings per share tripled from 2000 to 2014, the P/E fell from 47 to 16 and the share price took until 2016 to pass its 1999 high."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Under Steve Ballmer, Microsoft kept selling more software and earning more on every share. For 14 years its shareholders had almost nothing to show for it in the share price."
key_points:
  - "Microsoft's diluted earnings per share rose from $0.85 in the fiscal year to June 2000 to $2.63 in the year to June 2014, while the share price on the last day of those years went from $40.00 to $41.70."
  - "The price-to-earnings ratio fell from 47.1 to 15.9 over those years, which took about two thirds off the price and cancelled the tripling of earnings."
  - "Microsoft paid $227.6 billion in buybacks and dividends in the fiscal years 2001 to 2014, and with dividends reinvested the shares passed their 1999 high on 16 July 2014, more than two years before the share price did."
cover:
  image: /assets/images/articles/microsoft-lost-decade/cover.jpg
  alt: "The glass and brick entrance of building 17 on Microsoft's main campus in Redmond, with wide concrete steps, a paved forecourt and white flowers in a planter on the right."
  credit: "Microsoft building 17 front door, Derrick Coetzee, April 2005, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Microsoft_building_17_front_door.jpg"
  position: "50% 55%"
  creator: "Derrick Coetzee"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Microsoft's shares closed at $59.56 on 27 December 1999, adjusted for later splits. They did not close higher again until 21 October 2016, almost 17 years later, and in the meantime its earnings per share tripled.

How can a company earn three times as much per share while its share price goes nowhere? This is because of the multiple, the price investors pay for each dollar of earnings. At the end of its fiscal year to June 2000, Microsoft's shares cost 47 times its earnings per share of that year, and by June 2014 they cost 16 times. The fall in the multiple took away about everything the growth in earnings added. That makes Microsoft under Steve Ballmer, who became chief executive in January 2000 and handed over to Satya Nadella on 4 February 2014, the clearest case I know of a growing business whose shares had been priced for far more growth. I follow it through Microsoft's daily share price against the S&P 500 from March 1998 to 2016 and its annual statements for the fiscal years to June 1995 to 2014.

## The Shares Lost 64% in One Year

Microsoft entered 2000 at 84 times the earnings per share of its fiscal year to June 1999. Microsoft and the S&P 500 from March 1998 to 2016, both set to 100 at that record close, where Microsoft falls much further and stays down for much longer:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-03-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="YahooFinance")

history = toolkit.get_historical_data()
prices = history[["Close", "Adj Close"]].dropna()
prices.index = prices.index.astype(str)

# set to 100 on 27 December 1999, Microsoft's record close
rebased = prices / prices.loc["1999-12-27"] * 100

ruling_day = prices.loc["2000-04-03", "Close"] / prices.loc["2000-03-31", "Close"] - 1
end_of_2000 = rebased.loc["2000-12-29", "Close"]
lowest = rebased.loc[:"2016-12-31", "Close"]["MSFT"].agg(["min", "idxmin"])
price_back = prices["Close"]["MSFT"].loc["2000":].ge(prices.loc["1999-12-27", ("Close", "MSFT")]).idxmax()
with_dividends_back = prices["Adj Close"]["MSFT"].loc["2000":].ge(prices.loc["1999-12-27", ("Adj Close", "MSFT")]).idxmax()

# the first two tabs stop at the end of 2016, the third runs to the end of 2025
to_2016 = rebased.loc[:"2016-12-31"]
end_of_2025 = rebased.loc["2025-12-31", "Close"]
close_2025 = prices.loc["2025-12-31", ("Close", "MSFT")]
```
{% endcapture %}
{% include ft-chart.html id="mld-price" src="/assets/data/article-charts.json" label="Share price of Microsoft and the S&P 500, weekly closing prices with 27 December 1999 set to 100, March 1998 to December 2016 and to December 2025, and Microsoft with dividends reinvested to December 2016" code=code_price mcp="What were the daily closing prices of Microsoft (MSFT) and the S&P 500 (^GSPC) from 1 March 1998 to 31 December 2025 according to Yahoo Finance, how far below its close of 27 December 1999 was Microsoft at the end of 2000 and at its lowest, on which date did it first close above that level again, and where did both stand at the end of 2025 compared with 27 December 1999?" %}

**By the end of 2000 Microsoft's shares were 63.6% below their record, while the S&P 500 was 9.4% lower.** The court and the market turned against it in the same months. On 3 April 2000 Judge Thomas Penfield Jackson ruled that Microsoft had broken the Sherman Act by protecting its Windows monopoly, and the shares lost 14.5% that day while the S&P 500 rose 0.5%. Next to that, the technology bubble of the late 1990s was deflating, which took the multiples of every large software and hardware company down with it.

The lowest close came on 9 March 2009, at $15.15, or 74.6% below the record, when the S&P 500 was 53.6% down. On the day Nadella took over, the shares were still 39.0% below their 1999 level, while the S&P 500 was 20.5% above it.

Under Nadella the shares climbed far past their old record. In December 2025 they ended the year at $483.62, 8.1 times their close of 27 December 1999, while the S&P 500 was at 4.7 times its level of that day, both without dividends.

## Earnings Per Share Tripled

Nothing in Microsoft's accounts points to a company in trouble. Revenue grew in every fiscal year but one, and profits went up with it. Its revenue, net income and diluted earnings per share for the fiscal years to June 1995 to 2014, where both lines keep climbing through the years the shares went nowhere:

{% capture code_earnings %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2014-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Net Income", "EPS Diluted", "Weighted Average Shares Diluted"], "1995":"2014"]

growth_2000_to_2014 = income["2014"] / income["2000"]
```
{% endcapture %}
{% include ft-chart.html id="mld-earnings" src="/assets/data/article-charts.json" label="Revenue, net income and diluted earnings per share of Microsoft per fiscal year to June, 1995 to 2014" code=code_earnings mcp="What were the revenue, net income, diluted earnings per share and diluted number of shares of Microsoft (MSFT) in each fiscal year from 1995 to 2014, and how much did each change between 2000 and 2014?" %}

**Diluted earnings per share went from $0.85 in the fiscal year to June 2000 to $2.63 in the year to June 2014, 3.1 times as much.** Revenue grew from $23.0 billion to $86.8 billion. The one year it fell was the year to June 2009, the recession year in which companies stopped buying new computers.

Net income grew more slowly than earnings per share, from $9.4 billion to $22.1 billion, or 2.3 times as much. The rest came from a smaller number of shares: the diluted count fell from 11.1 billion to 8.4 billion, so each share held a 32% larger part of the profit. The dip in the year to June 2012 is a $6.2 billion write-down of goodwill in Microsoft's online services business, which took $0.73 off earnings per share.

## The Multiple Fell From 47 to 16

The price-to-earnings ratio is the share price divided by earnings per share, here the price on the last trading day of June divided by the earnings of the fiscal year that ended that day. It says how many years of current earnings the market pays for a share. Microsoft's ratio for the fiscal years 1998 to 2014, and the price split into its two parts:

{% capture code_pe %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-03-01", end_date="2014-12-31", enforce_source="FinancialModelingPrep")

price_to_earnings = toolkit.ratios.get_price_to_earnings_ratio()
price_to_earnings = price_to_earnings.loc[:, "1998":"2014"]

earnings_per_share = toolkit.get_income_statement().loc["EPS Diluted", "2000":"2014"]

# the share price is the earnings per share times the ratio, so the three can be set to 100 in 2000
split = {
    "earnings per share": earnings_per_share["2014"] / earnings_per_share["2000"],
    "price-to-earnings": price_to_earnings.loc["MSFT", "2014"] / price_to_earnings.loc["MSFT", "2000"],
}
split["share price"] = split["earnings per share"] * split["price-to-earnings"]
```
{% endcapture %}
{% include ft-chart.html id="mld-pe" src="/assets/data/article-charts.json" label="Price-to-earnings ratio of Microsoft at the end of each fiscal year, 1998 to 2014, and the share price, earnings per share and ratio with 2000 set to 100" code=code_pe mcp="What was the price-to-earnings ratio of Microsoft (MSFT) at the end of each fiscal year from 1998 to 2014, and how much did its diluted earnings per share and its share price on the last day of each fiscal year change between 2000 and 2014?" %}

**The ratio fell from 47.1 in June 2000 to 15.9 in June 2014, a fall of 66%, and earnings per share rose 209%.** Multiply the two and the share price comes out 4% higher, from $40.00 to $41.70 over 14 years. The low point of the ratio was 9.7, in June 2011.

My reading is that the market of 1999 priced Microsoft as if the growth of the 1990s would carry on for another decade or two. In the fiscal years 1995 to 2000, net income grew more than sixfold. From 2000 to 2014 it grew at about 6% a year, which is a good rate for a mature company and far from what a ratio of 47 assumes. The rest was the market moving Microsoft from one group of companies to the other: in the late 1990s it was priced as the platform of the internet, and by 2011 as a seller of Windows and Office licences to a PC market that had stopped growing. The data shows that the ratio fell, but it can't show which of those reasons weighed most.

I wrote about the same arithmetic for a group of companies in [the 1973 and 1974 bear market](/articles/stock-market-crash-1973-1974), when the Nifty Fifty kept growing their profits as their multiples halved.

## Microsoft Handed Back $228 Billion

A company that earns more than it can reinvest at a high return gives the cash back, and Microsoft became such a company in these years. Its buybacks and dividends per fiscal year, and its number of shares:

{% capture code_payout %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2014-12-31", enforce_source="FinancialModelingPrep")

cash_flow = toolkit.get_cash_flow_statement()
cash_flow = cash_flow.loc[["Common Stock Purchased", "Dividends Paid", "Free Cash Flow"], "1995":"2014"] / 1e9

paid_out_2001_to_2014 = -cash_flow.loc[["Common Stock Purchased", "Dividends Paid"], "2001":"2014"].sum(axis=1)
free_cash_flow_2001_to_2014 = cash_flow.loc["Free Cash Flow", "2001":"2014"].sum()
```
{% endcapture %}
{% include ft-chart.html id="mld-payout" src="/assets/data/article-charts.json" label="Buybacks and dividends paid by Microsoft per fiscal year to June in billions of dollars, and its diluted number of shares, 1995 to 2014" code=code_payout mcp="How much did Microsoft (MSFT) spend on buying back its own shares and on dividends in each fiscal year from 1995 to 2014, how did its diluted number of shares change, and what was its free cash flow over the fiscal years 2001 to 2014?" %}

**In the fiscal years 2001 to 2014 Microsoft spent $140.6 billion on buybacks and $87.0 billion on dividends, $227.6 billion in total and 87% of its free cash flow of those years.** In January 2003 it declared its first dividend on its common shares. On 20 July 2004 its board approved a special dividend of $3.00 a share and a plan to buy back up to $30 billion of shares over four years. The special dividend came to $32.6 billion, paid on 2 December 2004, and it took Microsoft's cash and short-term investments from $60.6 billion to $37.8 billion in a year.

The share price on its own leaves that cash out. With every dividend reinvested in the shares, Microsoft passed its record of 27 December 1999 on 16 July 2014, more than two years before the share price did (the second tab of the first chart). For shareholders who held on through those 14 and a half years, that is a return of about zero, dividends included.

## Then and Now: Disney Earned 71% More and Its Shares Fell

The same mechanism, a business that keeps growing while the market cuts what it pays for that growth, showed up at Disney. After the close on 4 August 2015 Disney lowered its forecast for operating income growth at its cable networks to the mid-single digits from the high single digits, and its chief executive, Bob Iger, said ESPN had seen 'modest' subscriber losses as viewing moved to digital platforms. Disney's shares against the S&P 500 to the end of 2018, and its earnings per share and price-to-earnings ratio per fiscal year:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["DIS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2018-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on 4 August 2015, the last close before the shares reacted to the results
rebased = prices.loc["2015-08-01":] / prices.loc["2015-08-04"] * 100
next_day = prices.loc["2015-08-05", "DIS"] / prices.loc["2015-08-04", "DIS"] - 1
end_of_2018 = rebased.loc["2018-12-31"]

earnings_per_share = toolkit.get_income_statement().loc["EPS Diluted", "2014":"2018"]
price_to_earnings = toolkit.ratios.get_price_to_earnings_ratio()
```
{% endcapture %}
{% include ft-chart.html id="mld-then-now" src="/assets/data/article-charts.json" label="Share price of Disney and the S&P 500, weekly closing prices with 4 August 2015 set to 100, August 2015 to December 2018, and Disney's diluted earnings per share and price-to-earnings ratio per fiscal year, 2014 to 2018" code=code_then_now mcp="What were the daily closing prices of Disney (DIS) and the S&P 500 (^GSPC) from 1 August 2015 to 31 December 2018, how much did Disney fall on 5 August 2015, and what were its diluted earnings per share and price-to-earnings ratio in each fiscal year from 2014 to 2018?" %}

**Disney's shares fell 9.2% on 5 August 2015 and closed 2018 9.9% below their level of 4 August 2015, while the S&P 500 was 19.8% higher.** Over the same years diluted earnings per share rose from $4.90 in fiscal 2015 to $8.36 in fiscal 2018, 71% more, and the price-to-earnings ratio fell from 21.0 to 14.0. Part of the rise in 2018 came from the lower US corporate tax rate that applied from January of that year, but operating income, before tax, still grew 12% over the three years, and the number of shares fell 12%.

The two cases differ in size and in where the multiple started. Microsoft began at 47 times earnings and needed 14 years for its earnings to make up the fall in the ratio. Disney began at 21 times, and three years of earnings growth almost made up for a ratio that fell by a third. In both the market had stopped paying for the growth of the old business, the PC for Microsoft and the cable bundle for Disney, and the accounts showed no sign of it yet. Based on these two cases, I would read the price-to-earnings ratio against its own history, together with the growth of earnings per share as a whole and of the part of the business the market worries about, here Windows licences and cable subscribers. However, none of these says what the shares are worth.

I wrote about Microsoft's whole history as a listed company, including the years under Nadella, in [how Microsoft has changed since its IPO](/articles/microsoft-financial-history-finance-toolkit).

### Data and method

**Source:** the daily closing prices of Microsoft on Nasdaq, of Disney on the New York Stock Exchange and of the S&P 500, Microsoft's dividends, and the annual statements and price-to-earnings ratios of Microsoft for its fiscal years to June 1995 to 2014 and of Disney for its fiscal years 2014 to 2018, all from FinancialModelingPrep. The third tab of the first chart and that chart's Python button use the daily prices of Yahoo Finance. The ruling of 3 April 2000 is the [Conclusions of Law and Final Order in U.S. v. Microsoft](https://www.justice.gov/atr/cases/ms_conclusions.htm){:target="_blank"} on the Department of Justice's website. Ballmer's appointment in January 2000 is from Microsoft's [annual report on Form 10-K for the fiscal year to June 2000](https://www.sec.gov/Archives/edgar/data/789019/000103221000001961/0001032210-00-001961-index.htm){:target="_blank"}, the first dividend from the [10-K for 2003](https://www.sec.gov/Archives/edgar/data/789019/000119312503045632/d10k.htm){:target="_blank"}, the decisions of 20 July 2004 from the [10-K for 2004](https://www.sec.gov/Archives/edgar/data/789019/000119312504150689/0001193125-04-150689-index.htm){:target="_blank"}, the payment of the special dividend and the cash and short-term investments from the [10-K for 2005](https://www.sec.gov/Archives/edgar/data/789019/000119312505174825/d10k.htm){:target="_blank"}, and the goodwill write-down from the [10-K for 2012](https://www.sec.gov/Archives/edgar/data/789019/000119312512316848/d347676d10k.htm){:target="_blank"}. Nadella's appointment is from [Microsoft's release of 4 February 2014](https://news.microsoft.com/2014/02/04/microsoft-board-names-satya-nadella-as-ceo/){:target="_blank"}. Disney's results of 4 August 2015 are from [Reuters' report of that day](https://www.business-standard.com/article/reuters/disney-shares-drop-after-company-lowers-cable-outlook-115080500062_1.html){:target="_blank"}, as republished by Business Standard.

**How the series is built:** the share prices are in dollars, adjusted for splits and without dividends, except the second tab of the first chart, which reinvests Microsoft's dividends. The S&P 500 is a price index. Microsoft's fiscal year ends on 30 June and Disney's on the Saturday nearest 30 September. Earnings per share are diluted.

**What I did to it:** the share prices are set to 100 on 27 December 1999 for Microsoft and on 4 August 2015 for Disney, and the charts show the last close of each week. The price-to-earnings ratio divides the share price on the last trading day of the fiscal year by the diluted earnings per share of that year. In the split of the share price, price, earnings per share and ratio are each set to 100 in the fiscal year to June 2000, so the price line is the product of the other two. Buybacks are the cash paid for Microsoft's own shares in the cash flow statement, and the $227.6 billion adds them to the dividends paid for the fiscal years 2001 to 2014, the first full fiscal year under Ballmer to his last. The 84 times earnings divides the close of 27 December 1999 by the earnings per share of the fiscal year to June 1999.

**Limits:** the daily prices of Microsoft in the source start in February 1998, so the share price chart and the price-to-earnings ratio start in 1998. The price-to-earnings ratio uses the earnings of the year just ended, so one-off charges such as the write-down of 2012 lift it for a year. Microsoft's statements for the early 2000s are as restated later, including the expense for employee stock options, so they can differ from the figures first published. The reasons I give for the fall in the ratio are readings that these numbers can't test.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit), [price-to-earnings ratio](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Y. Campbell and Robert J. Shiller, "[Stock Prices, Earnings and Expected Dividends](https://www.nber.org/papers/w2511){:target="_blank"}" (NBER working paper 2511, 1988, published in the Journal of Finance the same year), on what the ratio of price to earnings says about the returns that follow. Jeremy J. Siegel, "[The Nifty-Fifty Revisited](https://doi.org/10.3905/jpm.1995.8){:target="_blank"}" (Journal of Portfolio Management, 1995), on how much growth a high multiple needs to pay off. Microsoft, [annual report on Form 10-K for the fiscal year to June 2004](https://www.sec.gov/Archives/edgar/data/789019/000119312504150689/0001193125-04-150689-index.htm){:target="_blank"}, with the plan of 20 July 2004 for the special dividend and the buybacks.

{% include ft-charts-script.html %}
