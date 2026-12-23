---
title: "Microsoft's Lost Decade: Earnings Tripled, the Shares Stalled"
seo_title: "Microsoft's Lost Decade: Why the Stock Went Nowhere"
date: 2027-11-02 15:00:00 +0100
last_modified_at: 2027-05-18
permalink: /articles/microsoft-lost-decade
excerpt: "Under Steve Ballmer, Microsoft's earnings per share tripled, and its shareholders waited almost 17 years for the share price to pass its 1999 record."
description: "Microsoft's lost decade in numbers: earnings per share tripled from 2000 to 2014, the P/E fell from 47 to 16 and the share price took until 2016 to pass its 1999 high."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "At the end of 1999 Microsoft's software ran on almost every office computer in the world, and its shares had never been worth more. Then a new chief executive took over."
cover:
  image: /assets/images/articles/microsoft-lost-decade/cover.jpg
  alt: "The glass and brick entrance of building 17 on Microsoft's main campus in Redmond, with wide concrete steps, a paved forecourt and white flowers in a planter on the right."
  credit: "Microsoft building 17 front door, Derrick Coetzee, April 2005, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Microsoft_building_17_front_door.jpg"
  position: "50% 55%"
  creator: "Derrick Coetzee"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of the 1990s Microsoft was the company of the personal computer. Windows started up almost every office and home computer in the world, Office was the software people used on it, and the shares had risen year after year as more of those computers were sold. On 27 December 1999 they closed at a record price (adjusted for later share splits). A few weeks later, in January 2000, Bill Gates handed the job of chief executive to Steve Ballmer, his friend from Harvard, who had joined Microsoft in 1980 as one of its first managers.

What followed is one of the odder stretches in the history of a large company. Under Ballmer Microsoft kept selling more software and in the end earned far more on each share, yet the people who owned those shares had almost nothing to show for it. How can a business keep growing while its share price goes nowhere for so long? To answer that, I follow Microsoft's share price from 1998 and its annual accounts up to 2014, the year Ballmer left.

## A Courtroom and a Bursting Bubble

The first year under Ballmer went wrong on two fronts at once. The American government had taken Microsoft to court for the way it used its hold over Windows against rivals such as the Netscape browser, and in the spring of 2000 the case came to a ruling. Microsoft's share price and the S&P 500, both set to 100 at the record of December 1999:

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

**Within a year Microsoft's shares had lost almost two thirds of their value, a far deeper fall than the market as a whole.**

On 3 April 2000 Judge Thomas Penfield Jackson ruled that Microsoft had broken the Sherman Act, the American competition law, by protecting its Windows monopoly, and the shares lost about a seventh of their value that day while the S&P 500 rose.[^ruling] Next to that, the internet bubble of the late 1990s was bursting. Investors had paid almost any price for technology companies, and as that faith went, the prices of the largest software and hardware companies came down with everything else.

The shares never really recovered under Ballmer. In March 2009, in the depths of the financial crisis, they were three quarters below their record. When he handed over to Satya Nadella in February 2014, Microsoft was still well below its level of December 1999, while the S&P 500 stood above it.[^nadella] Only in the autumn of 2016 did the share price close above its old record. In December 2025, after more than a decade under Nadella, the shares were worth about eight times their record close of 1999, while the S&P 500 was at less than five times its level of that day (the third tab), in both cases without dividends.

## The Business Kept Growing

Anyone who read only Microsoft's annual reports in those years would have seen a company in good health. Its revenue, net income and earnings per share for the fiscal years to June 1995 to 2014:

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

**Under Ballmer Microsoft's earnings per share tripled.**

Revenue rose from about $23 billion to almost four times as much. Windows and Office kept selling with every new computer, its server and database software grew into a business that companies came to depend on, and in 2001 it launched the Xbox. The only year revenue fell was the one to June 2009, the recession, when companies put off buying new computers. Earnings per share grew faster than profit itself, because Microsoft had fewer shares at the end of these years than at the start, so each share held a larger part of the profit. Where those shares went is a story of its own, and I come back to it below.

## Investors Stopped Paying for the Future

The share price is the earnings per share times the price-to-earnings ratio, the number of years of current earnings that investors are willing to pay for a share. If earnings triple and the price stays put, the ratio has to fall by two thirds. Microsoft's ratio at the end of each fiscal year, and the price split into those two parts:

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

**In the summer of 2000 a Microsoft share cost 47 times its yearly earnings, and by 2014 it cost 16 times.**

The two movements cancelled each other almost exactly, which left the share price in the summer of 2014 only 4% higher than 14 years earlier. My reading is that the market of 1999 had priced Microsoft as if the growth of the 1990s would carry on for another decade or two. In the second half of the 1990s its net income grew more than sixfold, as the PC spread from offices into homes. From 2000 its profit grew at about 6% a year, which is a good rate for a mature company and far below what a ratio of 47 assumes.

Next to that, the market changed its mind about what Microsoft was. In the late 1990s it was priced as the platform the internet would run on. Then Google took search, Apple's iPhone of 2007 and iPad of 2010 put computing in people's pockets, and those devices did not run Windows. By the time the ratio reached its low in 2011, investors seemed to see Microsoft as a seller of licences to a PC market that had stopped growing. The numbers show that the ratio fell, but they can't show which of those reasons weighed most.

I wrote about the same arithmetic for a group of companies in [the 1973 and 1974 bear market](/articles/stock-market-crash-1973-1974), when the Nifty Fifty kept growing their profits while their multiples halved.

## The Cash Went Back to the Shareholders

A company that earns more than it can put to good use inside the business has little choice but to hand the money back, and in these years Microsoft became such a company. Its buybacks and dividends per fiscal year, and its number of shares:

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

**From 2001 to 2014 Microsoft spent close to $230 billion on buybacks and dividends, the large majority of the cash its business brought in.**

For most of its history Microsoft had paid no dividend at all, as a growing company that kept its cash. That changed in January 2003, when it declared its first dividend on its common shares. In the summer of 2004 the board went much further, with a one-off special dividend of $3 a share and a plan to buy back up to $30 billion of shares over four years.[^special] The special dividend, paid that December, came to more than $32 billion and took a large bite out of the cash pile Microsoft had built up in the 1990s. Buybacks then became a fixed part of the years under Ballmer, which is where the shrinking number of shares in the earnings chart came from.

The share price alone leaves that cash out. With every dividend put back into the shares, an investor from December 1999 was back at the old record in the summer of 2014, more than two years before the share price got there (the second tab of the first chart). Over 14 and a half years that is a return of about nothing, dividends included, for someone who held on through all of it.

## Then and Now: Disney and the Cable Bundle

A business that keeps growing while the market cuts what it pays for that growth is not unique to Microsoft. In the summer of 2015 the same thing started at Disney. Its cable channels, with ESPN as the largest, earned much of its profit, because almost every American household with cable television paid for them in its monthly bill. More and more people, though, were cancelling cable and watching online. In August 2015 Disney lowered its outlook for the profit growth of its cable networks, and its chief executive, Bob Iger, spoke of 'modest' subscriber losses at ESPN.[^disney] Disney's shares against the S&P 500 to the end of 2018, and its earnings per share and price-to-earnings ratio:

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

**Disney earned about 70% more per share over the next three years, and its shares still ended 2018 lower than before that announcement.**

The ratio investors paid for its earnings fell by a third in those years, while the market around it rose. Part of the jump in 2018 came from the lower American corporate tax rate, but Disney's operating profit before tax kept growing as well. The two cases differ in size and in where the ratio started. Microsoft began at 47 times earnings and needed 14 years of growth to make up for the fall, while Disney began at 21 times and almost made it up in three.

In both, the market stopped paying for the growth of the old business, the PC for Microsoft and the cable bundle for Disney, before the accounts showed any sign of trouble. Based on these two cases, I would read a company's price-to-earnings ratio against its own history, together with the growth of the part of the business that investors worry about, here Windows licences and cable subscribers. However, neither of these says what the shares are worth.

I wrote about Microsoft's whole history as a listed company, including the years under Nadella, in [how Microsoft has changed since its IPO](/articles/microsoft-financial-history-finance-toolkit).

[^ruling]: [US Department of Justice, Conclusions of Law in U.S. v. Microsoft, 3 April 2000](https://www.justice.gov/atr/cases/ms_conclusions.htm){:target="_blank"}
[^nadella]: [Microsoft, release of 4 February 2014](https://news.microsoft.com/2014/02/04/microsoft-board-names-satya-nadella-as-ceo/){:target="_blank"}
[^special]: [Microsoft, annual report on Form 10-K for the fiscal year to June 2004](https://www.sec.gov/Archives/edgar/data/789019/000119312504150689/0001193125-04-150689-index.htm){:target="_blank"}
[^disney]: [Reuters on Disney's results of 4 August 2015, as republished by Business Standard](https://www.business-standard.com/article/reuters/disney-shares-drop-after-company-lowers-cable-outlook-115080500062_1.html){:target="_blank"}

### Data and method

**Source:** the daily closing prices of Microsoft on Nasdaq, of Disney on the New York Stock Exchange and of the S&P 500, Microsoft's dividends, and the annual statements and price-to-earnings ratios of Microsoft for its fiscal years to June 1995 to 2014 and of Disney for its fiscal years 2014 to 2018, all from FinancialModelingPrep. The third tab of the first chart and that chart's Python button use the daily prices of Yahoo Finance. The ruling of 3 April 2000 is the [Conclusions of Law and Final Order in U.S. v. Microsoft](https://www.justice.gov/atr/cases/ms_conclusions.htm){:target="_blank"} on the Department of Justice's website. Ballmer's appointment in January 2000 is from Microsoft's [annual report on Form 10-K for the fiscal year to June 2000](https://www.sec.gov/Archives/edgar/data/789019/000103221000001961/0001032210-00-001961-index.htm){:target="_blank"}, the first dividend from the [10-K for 2003](https://www.sec.gov/Archives/edgar/data/789019/000119312503045632/d10k.htm){:target="_blank"}, the decisions of 20 July 2004 from the [10-K for 2004](https://www.sec.gov/Archives/edgar/data/789019/000119312504150689/0001193125-04-150689-index.htm){:target="_blank"}, the payment of the special dividend and the cash and short-term investments from the [10-K for 2005](https://www.sec.gov/Archives/edgar/data/789019/000119312505174825/d10k.htm){:target="_blank"}, and the goodwill write-down from the [10-K for 2012](https://www.sec.gov/Archives/edgar/data/789019/000119312512316848/d347676d10k.htm){:target="_blank"}. Nadella's appointment is from [Microsoft's release of 4 February 2014](https://news.microsoft.com/2014/02/04/microsoft-board-names-satya-nadella-as-ceo/){:target="_blank"}. Disney's results of 4 August 2015 are from [Reuters' report of that day](https://www.business-standard.com/article/reuters/disney-shares-drop-after-company-lowers-cable-outlook-115080500062_1.html){:target="_blank"}, as republished by Business Standard.

**How the series is built:** the share prices are in dollars, adjusted for splits and without dividends, except the second tab of the first chart, which reinvests Microsoft's dividends. The S&P 500 is a price index. Microsoft's fiscal year ends on 30 June and Disney's on the Saturday nearest 30 September. Earnings per share are diluted.

**What I did to it:** the share prices are set to 100 on 27 December 1999 for Microsoft and on 4 August 2015 for Disney, and the charts show the last close of each week. The price-to-earnings ratio divides the share price on the last trading day of the fiscal year by the diluted earnings per share of that year. In the split of the share price, price, earnings per share and ratio are each set to 100 in the fiscal year to June 2000, so the price line is the product of the other two. Buybacks are the cash paid for Microsoft's own shares in the cash flow statement, and the total of close to $230 billion ($227.6 billion, to be precise) is these buybacks plus the dividends paid for the fiscal years 2001 to 2014, the first full fiscal year under Ballmer to his last.

**Limits:** the daily prices of Microsoft in the source start in February 1998, so the share price chart and the price-to-earnings ratio start in 1998. The price-to-earnings ratio uses the earnings of the year just ended, so one-off charges such as the write-down of 2012 lift it for a year. Microsoft's statements for the early 2000s are as restated later, including the expense for employee stock options, so they can differ from the figures first published. The reasons I give for the fall in the ratio are readings that these numbers can't test.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit), [price-to-earnings ratio](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Y. Campbell and Robert J. Shiller, "[Stock Prices, Earnings and Expected Dividends](https://www.nber.org/papers/w2511){:target="_blank"}" (NBER working paper 2511, 1988, published in the Journal of Finance the same year), on what the ratio of price to earnings says about the returns that follow. Jeremy J. Siegel, "[The Nifty-Fifty Revisited](https://doi.org/10.3905/jpm.1995.8){:target="_blank"}" (Journal of Portfolio Management, 1995), on how much growth a high multiple needs to pay off. Microsoft, [annual report on Form 10-K for the fiscal year to June 2004](https://www.sec.gov/Archives/edgar/data/789019/000119312504150689/0001193125-04-150689-index.htm){:target="_blank"}, with the plan of 20 July 2004 for the special dividend and the buybacks.

{% include ft-charts-script.html %}
